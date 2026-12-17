"""Verify the public edition without running any bundled code."""
import csv
import hashlib
import io
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(archive, row):
    data = archive.read_bytes()
    if digest(data) != row['public_sha256']:
        raise ValueError(f'Archive digest mismatch: {archive.name}')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = set(z.namelist())
        if len(names) != len(z.namelist()):
            raise ValueError('Duplicate ZIP entries')
        manifest, = [n for n in names if n.split('/')[-1] == 'SHA256SUMS.txt']
        prefix = manifest[:-len('SHA256SUMS.txt')]
        seen = {manifest}
        for line in z.read(manifest).decode().splitlines():
            expected, rel = line.split('  ', 1)
            name = prefix + rel
            if name in seen or digest(z.read(name)) != expected:
                raise ValueError(f'Invalid archive entry: {name}')
            seen.add(name)
        if names != seen or len(seen)-1 != int(row['public_manifest_entries']):
            raise ValueError(f'Incomplete inventory: {archive.name}')


def main():
    count = 0
    for folder in ('shared', 'campaign', 'weekly'):
        path = ROOT / folder
        if not path.exists():
            continue
        for line in (path / 'SHA256SUMS.txt').read_text().splitlines():
            expected, name = line.split('  ', 1)
            if digest((path / name).read_bytes()) != expected:
                raise ValueError(f'File mismatch: {folder}/{name}')
    with (ROOT / 'archives.csv').open() as f:
        for row in csv.DictReader(f):
            key = row['study']
            folder = 'weekly' if key.startswith('AZ-W') else 'campaign' if key.startswith('AZ-C') else 'shared'
            if not (ROOT / folder).exists():
                continue
            check(ROOT / folder / (key + '.zip'), row)
            count += 1
    if count not in (4, 9, 11):
        raise ValueError('Expected a full campaign, weekly or combined checkout')
    print(f'Checked {count} public archives and their inventories.')


if __name__ == '__main__':
    main()
