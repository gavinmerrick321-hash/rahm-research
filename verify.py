"""Check the public archives offline, without extracting or running their contents."""
import argparse
import csv
import hashlib
import io
import pathlib
import re
import stat
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SUMS = 'SHA256SUMS.txt'

# Pin the existing public catalogue and report lists, including their line endings.
# A release update requires review of these values, never regeneration at runtime.
CATALOGUE = '86f8a50d077f0f263c81bc236f3d544b38e1a90c51d12a84a06dfbd4564e3eef'
LISTS = {
    'shared':   'e78dd67737d0c56f86630830c9aa92b2ceb157f8ecd91872290ed6f941bc397e',
    'campaign': '72e3abd0f1cea4a1d01c093e6f36851c2d7e9da34d17bf1908f9365076093b41',
    'weekly':   'e863def3c018f9ef3c822014b63c7ef9da97c2ca5e8b302b84879be31dba7305',
}
# Published ZIP hashes from Genesis-v1.0.md and Genesis-v3.7.md, payload
# counts (excluding the inventory itself), and exact archive roots.
GENESIS = {
    'RAHM-Genesis-v1.0.zip': (
        'c22252ea0ab937cb8a62e5b5aa4afb61ce68d34a3803e2bf83f4f3029d4b689f',
        13, 'Genesis-v1/'),
    'RAHM-Genesis-3.7.zip': (
        '6bc78b22759ee55e90e9ecfb47f3e76487b262a84e24e5d3e418363e72610801',
        253, 'Genesis-3.7/'),
}
PROFILES = {
    'main': {'shared', 'campaign', 'weekly'},
    'campaign': {'shared', 'campaign'},
    'weekly': {'shared', 'weekly'},
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_file(root, name, expected):
    path = root
    for part in name.split('/'):
        path /= part
        if path.is_symlink():
            raise ValueError(f'Unexpected symlink: {path}')
    if not path.is_file():
        raise ValueError(f'Missing file: {name}')
    data = path.read_bytes()
    if digest(data) != expected:
        raise ValueError(f'SHA-256 mismatch: {name}')
    return data


def validate_name(name):
    if ('\\' in name or ':' in name or any(ord(c) < 32 for c in name)
            or any(part in ('', '.', '..') for part in name.split('/'))):
        raise ValueError(f'Unsafe path: {name!r}')


def checksums(data):
    entries = {}
    for line in data.decode('utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        if not match:
            raise ValueError(f'Invalid checksum line: {line!r}')
        expected, name = match.groups()
        # Both standalone Genesis releases use sha256sum's "./" spelling.
        name = name.removeprefix('./')
        validate_name(name)
        if name in entries or name == SUMS:
            raise ValueError(f'Duplicate or self-referencing checksum: {name}')
        entries[name] = expected
    return entries


def check_inventory(data, count, prefix=None, mirror=None):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = set()
        for item in z.infolist():
            name = item.orig_filename
            validate_name(name)
            if name in names:
                raise ValueError(f'Duplicate ZIP entry: {name}')
            if stat.S_IFMT(item.external_attr >> 16) not in (0, stat.S_IFREG):
                raise ValueError(f'Non-file ZIP entry: {name}')
            names.add(name)

        manifests = [n for n in names if n.split('/')[-1] == SUMS]
        if len(manifests) != 1:
            raise ValueError(f'Expected one {SUMS}, found {len(manifests)}')
        manifest = manifests[0]
        folder = manifest[:-len(SUMS)]
        if prefix is not None and folder != prefix:
            raise ValueError(f'Wrong inventory location: {manifest}')
        raw = z.read(manifest)
        entries = checksums(raw)
        if len(entries) != count or names != {manifest} | {folder + n for n in entries}:
            raise ValueError(f'Incomplete inventory or unexpected files (expected {count})')
        if mirror is not None:
            read_file(mirror, manifest, digest(raw))
        for name, expected in entries.items():
            member = folder + name
            if digest(z.read(member)) != expected:
                raise ValueError(f'Invalid archive entry: {member}')
            if mirror is not None:
                read_file(mirror, member, expected)


def check_archive(root, name, expected, count, prefix=None):
    data = read_file(root, name, expected)
    try:
        mirror = root if prefix == 'Genesis-v1/' else None
        check_inventory(data, count, prefix, mirror)
    except (ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        raise ValueError(f'{name}: {exc}') from exc


def verify(root, profile=None):
    present = {p.name for p in root.iterdir() if p.name in LISTS}
    if profile is None:
        profile = next((key for key, dirs in PROFILES.items() if present == dirs), None)
    if present != PROFILES.get(profile):
        raise ValueError(f'Unexpected study folders for {profile or "checkout"}: {sorted(present)}')

    genesis = GENESIS if profile == 'main' else {}
    if not genesis and any(root.glob('Genesis-v*')):
        raise ValueError('Genesis files require the full main checkout')

    # The same eleven rows ship on every branch. Only public hashes and counts
    # apply to the checked-out copies. Keep the original evidence fields intact.
    catalogue = read_file(root, 'archives.csv', CATALOGUE)
    rows = csv.DictReader(io.StringIO(catalogue.decode('utf-8')))
    studies = {row['study']: row for row in rows}

    archives = dict(genesis)
    for folder in sorted(present):
        listing = read_file(root, f'{folder}/{SUMS}', LISTS[folder])
        for name, expected in checksums(listing).items():
            path = f'{folder}/{name}'
            if not name.endswith('.zip'):
                read_file(root, path, expected)
                continue
            row = studies.get(name[:-4])
            if not row or expected != row['public_sha256']:
                raise ValueError(f'Catalogue mismatch: {path}')
            archives[path] = (expected, int(row['public_manifest_entries']), None)

    actual = {p.name for p in root.glob('RAHM-Genesis-*.zip')}
    for folder in present:
        actual.update(f'{folder}/{p.name}' for p in (root / folder).glob('*.zip'))
    if actual != set(archives):
        raise ValueError(f'Missing or unexpected ZIPs: {sorted(actual ^ set(archives))}')

    entries = 0
    for name, (expected, count, prefix) in archives.items():
        check_archive(root, name, expected, count, prefix)
        entries += count
    return profile, len(archives), entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', choices=PROFILES, help='require a particular checkout layout')
    args = parser.parse_args()
    try:
        profile, archives, entries = verify(ROOT, args.profile)
    except (OSError, ValueError) as exc:
        sys.exit(f'Verification failed: {exc}')
    print(f'Checked {archives} public archives and their inventories '
          f'({entries} payload files, {profile}). Live deployment remains on HOLD.')


if __name__ == '__main__':
    main()
