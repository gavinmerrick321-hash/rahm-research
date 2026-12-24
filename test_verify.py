"""Offline regression tests. Mutations only touch disposable copies or memory."""
import io
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile

import verify

ROOT = verify.ROOT
TOTALS = {'main': (13, 552), 'campaign': (4, 142), 'weekly': (9, 164)}
FULL = (ROOT / 'campaign').is_dir() and (ROOT / 'weekly').is_dir()


class CheckoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = pathlib.Path(temp.name)
        for name in ('verify.py', 'archives.csv', *verify.GENESIS):
            if (ROOT / name).exists():
                shutil.copyfile(ROOT / name, self.root / name)
        for name in ('shared', 'campaign', 'weekly', 'Genesis-v1'):
            if (ROOT / name).is_dir():
                shutil.copytree(ROOT / name, self.root / name)

    def test_real_checkout(self):
        profile = 'main' if FULL else 'campaign' if (ROOT / 'campaign').is_dir() else 'weekly'
        expected = (profile, *TOTALS[profile])
        self.assertEqual(verify.verify(ROOT), expected)
        self.assertEqual(verify.verify(ROOT, profile), expected)

    @unittest.skipUnless(FULL, 'requires both research lines')
    def test_dedicated_layouts(self):
        for name in verify.GENESIS:
            (self.root / name).unlink()
        shutil.rmtree(self.root / 'Genesis-v1')
        for keep, omit in [('campaign', 'weekly'), ('weekly', 'campaign')]:
            with self.subTest(profile=keep):
                (self.root / omit).rename(self.root / 'away')
                self.assertEqual(verify.verify(self.root), (keep, *TOTALS[keep]))
                with self.assertRaisesRegex(ValueError, 'study folders'):
                    verify.verify(self.root, 'main')
                (self.root / 'away').rename(self.root / omit)

    @unittest.skipUnless(FULL, 'requires standalone Genesis releases')
    def test_missing_one_or_both_releases(self):
        for name in verify.GENESIS:
            (self.root / name).unlink()
            with self.assertRaisesRegex(ValueError, 'Missing.*Genesis'):
                verify.verify(self.root)

    @unittest.skipUnless(FULL, 'requires standalone Genesis releases')
    def test_partial_main_cannot_pass_as_weekly(self):
        shutil.rmtree(self.root / 'campaign')
        with self.assertRaisesRegex(ValueError, 'full main'):
            verify.verify(self.root)

    def test_missing_shared(self):
        shutil.rmtree(self.root / 'shared')
        with self.assertRaisesRegex(ValueError, 'study folders'):
            verify.verify(self.root)

    def test_unlisted_archive(self):
        (self.root / 'shared/extra.zip').write_bytes(b'')
        with self.assertRaisesRegex(ValueError, 'shared/extra.zip'):
            verify.verify(self.root)

    def test_changed_release_files(self):
        files = ['shared/GB22-30.zip', 'shared/AZ17.md', 'archives.csv',
                 'shared/SHA256SUMS.txt']
        if FULL:
            files.extend([*verify.GENESIS, 'Genesis-v1/chamber.py',
                          'Genesis-v1/SHA256SUMS.txt'])
        for name in files:
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.write_bytes(original + b'!')
                with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch') as error:
                    verify.verify(self.root)
                self.assertIn(name, str(error.exception))
                path.write_bytes(original)

    def test_cli_failure_from_another_directory(self):
        (self.root / 'shared/AZ17.zip').unlink()
        result = subprocess.run([sys.executable, '-B', str(self.root / 'verify.py')],
                                cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('shared/AZ17.zip', result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        self.assertEqual(result.stdout, '')


class InventoryTests(unittest.TestCase):
    # Exercise the inner checks independently of the pinned outer hashes.
    payload = b'raise AssertionError("must never execute")'
    checksum = verify.digest(payload)
    line = f'{checksum}  ./sample.py\n'.encode()

    def archive(self, lines=line, members=None, extra=()):
        if members is None:
            members = [('pkg/sample.py', self.payload)]
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, 'w') as z:
            if lines is not None:
                z.writestr('pkg/SHA256SUMS.txt', lines)
            for name, data in [*members, *extra]:
                z.writestr(name, data)
        return buffer.getvalue()

    def test_good_dot_prefix_and_plain_paths(self):
        for line in (self.line, self.line.replace(b'./', b'')):
            verify.check_inventory(self.archive(line), 1, 'pkg/')

    def test_changed_member_with_matching_outer_hash(self):
        data = self.archive(members=[('pkg/sample.py', b'changed')])
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            (root / 'fixture.zip').write_bytes(data)
            with self.assertRaisesRegex(ValueError, 'Invalid archive entry'):
                verify.check_archive(root, 'fixture.zip', verify.digest(data), 1, 'pkg/')

    def test_exact_membership_and_count(self):
        for data, count in [(self.archive(members=[]), 1),
                            (self.archive(extra=[('pkg/unlisted', b'')]), 1),
                            (self.archive(), 2)]:
            with self.assertRaisesRegex(ValueError, 'Incomplete inventory'):
                verify.check_inventory(data, count)

    def test_one_manifest_in_expected_place(self):
        for data in (self.archive(None), self.archive(extra=[('SHA256SUMS.txt', b'')])):
            with self.assertRaisesRegex(ValueError, 'Expected one'):
                verify.check_inventory(data, 1)
        with self.assertRaisesRegex(ValueError, 'Wrong inventory location'):
            verify.check_inventory(self.archive(), 1, 'other/')

    def test_duplicate_zip_member(self):
        with warnings.catch_warnings():
            warnings.filterwarnings('ignore', 'Duplicate name', UserWarning)
            data = self.archive(extra=[('pkg/sample.py', self.payload)])
        with self.assertRaisesRegex(ValueError, 'Duplicate ZIP'):
            verify.check_inventory(data, 1)

    def test_duplicate_normalized_checksum(self):
        lines = self.line + self.line.replace(b'./', b'')
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            verify.check_inventory(self.archive(lines), 1)

    def test_malformed_checksum(self):
        with self.assertRaisesRegex(ValueError, 'Invalid checksum line'):
            verify.check_inventory(self.archive(b'invalid  sample.py'), 1)

    def test_link_member(self):
        link = zipfile.ZipInfo('pkg/sample.py')
        link.external_attr = 0o120777 << 16
        with self.assertRaisesRegex(ValueError, 'Non-file ZIP entry'):
            verify.check_inventory(self.archive(members=[(link, self.payload)]), 1)

    def test_unsafe_paths(self):
        for name in ('../x', '/x', 'C:/x', 'x\\y', '././x', 'a//b', 'a/../b'):
            with self.subTest(name=name):
                line = f'{self.checksum}  {name}\n'.encode()
                with self.assertRaisesRegex(ValueError, 'Unsafe path'):
                    verify.check_inventory(self.archive(line), 1)
                with self.assertRaisesRegex(ValueError, 'Unsafe path'):
                    verify.check_inventory(self.archive(extra=[(name, b'')]), 1)


if __name__ == '__main__':
    unittest.main()
