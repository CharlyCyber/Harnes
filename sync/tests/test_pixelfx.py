"""Pixel-art adapter integration tests: real PNG decoding, no installs or HOME writes."""
import binascii
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest
import zlib

ROOT = Path(__file__).resolve().parents[2]
PIXEL = ROOT / 'skills/video/scripts/pixelfx'
CLI = PIXEL / 'export.mjs'
NODE = shutil.which('node')


def read_png(path):
    """Decode the vendored writer's RGBA/Sub PNG contract and verify every CRC."""
    data = path.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise AssertionError('Not a PNG')
    offset, compressed = 8, bytearray()
    width = height = None
    while offset < len(data):
        size = struct.unpack('>I', data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        body = data[offset + 8:offset + 8 + size]
        crc = struct.unpack('>I', data[offset + 8 + size:offset + 12 + size])[0]
        if binascii.crc32(kind + body) & 0xffffffff != crc:
            raise AssertionError('Invalid PNG CRC')
        if kind == b'IHDR':
            width, height, depth, color, comp, filt, interlace = struct.unpack('>IIBBBBB', body)
            if (depth, color, comp, filt, interlace) != (8, 6, 0, 0, 0):
                raise AssertionError('Unexpected PNG format')
        elif kind == b'IDAT':
            compressed.extend(body)
        offset += size + 12
        if kind == b'IEND':
            break
    raw = zlib.decompress(compressed)
    stride = width * 4
    if len(raw) != (stride + 1) * height:
        raise AssertionError('Incomplete pixels')
    pixels = bytearray()
    for row in range(height):
        start = row * (stride + 1)
        if raw[start] != 1:
            raise AssertionError('Expected PNG Sub filter')
        decoded = bytearray(raw[start + 1:start + 1 + stride])
        for x in range(4, stride):
            decoded[x] = (decoded[x] + decoded[x - 4]) & 255
        pixels.extend(decoded)
    return width, height, pixels


class PixelProvenanceTests(unittest.TestCase):
    def test_upstream_file_integrity(self):
        manifest = json.loads((PIXEL / 'upstream.json').read_text(encoding='utf-8'))
        vendor = PIXEL / 'vendor'
        actual = {p.relative_to(vendor).as_posix() for p in vendor.rglob('*') if p.is_file()}
        self.assertEqual(actual, set(manifest['files']) | {'package.json'})
        for name, digest in manifest['files'].items():
            with self.subTest(file=name):
                self.assertEqual(hashlib.sha256((vendor / name).read_bytes()).hexdigest(), digest)
        # This is a declarative package contract, not proof of model behavior.
        package = json.loads((vendor / 'package.json').read_text(encoding='utf-8'))
        self.assertEqual(package, {'private': True, 'type': 'module'})


@unittest.skipUnless(NODE, 'Node required for pixel-art adapter tests')
class PixelExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def run_cli(self, *args, env=None):
        return subprocess.run([NODE, str(CLI), *map(str, args)], capture_output=True,
                              text=True, timeout=45, env=env)

    def render(self, out, effect='fire/campfire', *args):
        return self.run_cli('--effect', effect, '--out', out,
                            '--fps', '2', '--seconds', '1', *args)

    def test_all_selected_effects_export_real_pixels_and_manifest(self):
        result = self.run_cli('--list')
        self.assertEqual(result.returncode, 0, result.stderr)
        effects = result.stdout.splitlines()
        self.assertEqual(set(effects), {'fire/campfire', 'weather/snow', 'transitions/pixel-dissolve'})
        for i, effect in enumerate(effects):
            with self.subTest(effect=effect):
                out = self.base / f'effect {i}'
                result = self.render(out, effect)
                self.assertEqual(result.returncode, 0, result.stderr)
                manifest = json.loads((out / 'render.json').read_text())
                self.assertEqual((manifest['duration'], manifest['fps']), (1, 2))
                self.assertEqual(len(manifest['frames']), 2)
                self.assertIsNone(manifest['video'])
                self.assertFalse(manifest['audio'])
                self.assertEqual((out / 'LICENSE-pixelfx.txt').read_bytes(), (PIXEL / 'vendor/LICENSE').read_bytes())
                self.assertEqual((out / 'NOTICE-pixelfx.md').read_bytes(), (PIXEL / 'vendor/NOTICE.md').read_bytes())
                for frame in manifest['frames']:
                    self.assertEqual(hashlib.sha256((out / frame['file']).read_bytes()).hexdigest(), frame['sha256'])
                w, h, pixels = read_png(out / 'frame-0001.png')
                self.assertEqual((w, h), (manifest['width'], manifest['height']))
                self.assertGreater(max(pixels[3::4]), 0)
                self.assertLess(min(pixels[3::4]), 255)
                self.assertNotEqual(manifest['frames'][0]['sha256'], manifest['frames'][1]['sha256'])

    def test_seed_is_deterministic_and_palette_changes_pixels(self):
        hashes = []
        for name, args in [('a', []), ('b', []), ('c', ['--seed', '18']),
                           ('d', ['--palette', '#001,#00a,#0ff,#fff'])]:
            out = self.base / name
            result = self.render(out, 'fire/campfire', *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            hashes.append((out / 'frame-0001.png').read_bytes())
        self.assertEqual(hashes[0], hashes[1])
        self.assertNotEqual(hashes[0], hashes[2])
        self.assertNotEqual(hashes[0], hashes[3])

    def test_background_is_opaque_when_requested(self):
        out = self.base / 'black'
        result = self.render(out, 'fire/campfire', '--background', 'black')
        self.assertEqual(result.returncode, 0, result.stderr)
        _, _, pixels = read_png(out / 'frame-0000.png')
        self.assertEqual(set(pixels[3::4]), {255})

    def test_existing_output_preserved(self):
        out = self.base / 'existing'
        out.mkdir()
        marker = out / 'mine.txt'
        marker.write_bytes(b'keep')
        result = self.render(out)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(out.iterdir()), [marker])
        self.assertEqual(marker.read_bytes(), b'keep')

    def test_output_inside_canon_rejected_without_writes(self):
        out = ROOT / 'skills/video/scripts/pixelfx/forbidden-test-output'
        result = self.render(out)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(out.exists())

    def test_parent_symlink_into_canon_rejected(self):
        alias = self.base / 'canon-alias'
        try:
            alias.symlink_to(PIXEL, target_is_directory=True)
        except OSError:
            self.skipTest('Directory symlinks not permitted on this platform')
        out = alias / 'forbidden-symlink-output'
        result = self.render(out)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(out.exists())

    def test_invalid_inputs_have_no_output(self):
        variants = [('--effect', '../../outside'), ('--fps', '0'), ('--seed', '-1'),
                    ('--seconds', 'NaN'), ('--seconds', '21'), ('--scale', '1.5'),
                    ('--palette', '#xyz,#fff'), ('--background', 'unknown'),
                    ('--format', 'other'), ('--format', 'mp4', '--background', 'transparent'),
                    ('--format', 'frames', '--scale', '2')]
        for i, variant in enumerate(variants):
            with self.subTest(args=variant):
                out = self.base / str(i)
                # Non-duplicate base args so invalid values test their own parser paths.
                args = ['--effect', 'fire/campfire', '--out', str(out)]
                if variant[0] == '--effect':
                    args = ['--out', str(out)]
                result = self.run_cli(*args, *variant)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(out.exists())

    def test_frame_budget_and_one_shot_limit(self):
        for i, args in enumerate([['--fps', '60', '--seconds', '20'],
                                  ['--effect', 'transitions/pixel-dissolve', '--seconds', '3']]):
            out = self.base / str(i)
            base = [] if '--effect' in args else ['--effect', 'fire/campfire']
            result = self.run_cli(*base, '--out', out, *args)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(out.exists())

    def test_missing_ffmpeg_fails_before_creating_output(self):
        for fmt in ('mp4', 'gif'):
            out = self.base / fmt
            result = self.run_cli('--effect', 'fire/campfire', '--out', out, '--format', fmt,
                                  env={**os.environ, 'PATH': str(self.base / 'empty-path')})
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(out.exists())

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Optional FFmpeg/ffprobe not installed')
    def test_real_video_encodes_and_has_expected_dimensions(self):
        for fmt in ('mp4', 'gif'):
            out = self.base / fmt
            result = self.render(out, 'fire/campfire', '--format', fmt, '--scale', '2')
            self.assertEqual(result.returncode, 0, result.stderr)
            probe = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json',
                                    str(out / f'anim.{fmt}')], capture_output=True, text=True, timeout=20)
            self.assertEqual(probe.returncode, 0, probe.stderr)
            stream = json.loads(probe.stdout)['streams'][0]
            self.assertEqual((stream['width'], stream['height']), (256, 256))
            manifest = json.loads((out / 'render.json').read_text())
            self.assertEqual(manifest['video'], f'anim.{fmt}')


if __name__ == '__main__':
    unittest.main()
