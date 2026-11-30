"""Exercise the public CLI on small, procedurally defined pixel fixtures."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageDraw, PngImagePlugin

TOOL = Path(__file__).resolve().parents[1] / "scripts" / "repair_flat.py"


class FlatRepairTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = self.root / "source.png"
        self.mask = self.root / "mask.png"
        self.result = self.root / "result.png"
        self.tone = (219, 190, 187)
        self.clean = Image.new("RGB", (48, 38), self.tone)
        draw = ImageDraw.Draw(self.clean)
        draw.rectangle((30, 0, 47, 37), fill=(176, 143, 144))
        draw.line([(1, 28), (14, 20), (22, 8)], fill=(85, 73, 83))
        draw.point((18, 22), fill=(88, 65, 61))
        self.network = Image.new("L", self.clean.size)
        draw = ImageDraw.Draw(self.network)
        draw.line([(9, 9), (20, 17), (22, 9), (36, 12), (20, 17), (15, 27)], fill=255)
        # Keep the scar, mole and every other intentional mark out of the mask.
        for xy in self.coordinates():
            if self.clean.getpixel(xy) not in (self.tone, (176, 143, 144)):
                self.network.putpixel(xy, 0)
        damaged = self.clean.copy()
        damaged.paste((115, 91, 100), (0, 0, *damaged.size), self.network)
        damaged.save(self.source)
        self.network.save(self.mask)

    def coordinates(self):
        return ((x, y) for y in range(self.clean.height) for x in range(self.clean.width))

    def invoke(self, *, source=None, mask=None, output=None, sample=(2, 2)):
        return subprocess.run(
            [sys.executable, str(TOOL), str(source or self.source),
             str(mask or self.mask), str(output or self.result),
             "--sample", *map(str, sample)],
            capture_output=True, text=True,
        )

    def assert_refused(self, **kwargs):
        run = self.invoke(**kwargs)
        self.assertNotEqual(run.returncode, 0)
        self.assertFalse(self.result.exists())

    def test_two_tones_scar_and_mole(self):
        lit = self.network.copy()
        ImageDraw.Draw(lit).rectangle((30, 0, 47, 37), fill=0)
        lit.save(self.mask)
        first = self.root / "light.png"
        run = self.invoke(output=first)
        self.assertEqual(run.returncode, 0, run.stderr)
        with Image.open(first) as partial, Image.open(self.source) as original:
            for xy in self.coordinates():
                if not lit.getpixel(xy):
                    self.assertEqual(partial.getpixel(xy), original.getpixel(xy))
        shaded = self.network.copy()
        ImageDraw.Draw(shaded).rectangle((0, 0, 29, 37), fill=0)
        shaded.save(self.mask)
        run = self.invoke(source=first, sample=(45, 28))
        self.assertEqual(run.returncode, 0, run.stderr)
        with Image.open(self.result) as actual:
            self.assertEqual(actual.mode, self.clean.mode)
            self.assertEqual(actual.size, self.clean.size)
            self.assertEqual(actual.tobytes(), self.clean.tobytes())

    def test_hair_locks_and_transparent_edges(self):
        clean = Image.new("RGBA", (30, 30), (121, 181, 232, 0))
        draw = ImageDraw.Draw(clean)
        draw.polygon([(3, 0), (24, 0), (21, 23), (19, 17), (13, 29), (7, 13)],
                     fill=(33, 38, 54, 255))
        draw.line([(11, 0), (13, 12), (16, 20)], fill=(95, 98, 120, 255))
        draw.point((20, 24), fill=(33, 38, 54, 92))
        mask = Image.new("1", clean.size)
        draw = ImageDraw.Draw(mask)
        draw.line([(9, 6), (17, 4), (16, 9), (9, 6)], fill=1)
        for y in range(clean.height):
            for x in range(clean.width):
                if clean.getpixel((x, y)) != (33, 38, 54, 255):
                    mask.putpixel((x, y), 0)
        self.assertIsNotNone(mask.getbbox())
        mask.save(self.mask)
        damaged = clean.copy()
        damaged.paste((79, 74, 87, 255), (0, 0, *damaged.size), mask)
        damaged.save(self.source)
        run = self.invoke(sample=(6, 2))
        self.assertEqual(run.returncode, 0, run.stderr)
        with Image.open(self.result) as actual:
            self.assertEqual(actual.mode, "RGBA")
            self.assertEqual(actual.tobytes(), clean.tobytes())

    def test_retains_standard_color_and_resolution_metadata(self):
        color = PngImagePlugin.PngInfo()
        color.add(b"sRGB", bytes([0]))
        color.add(b"gAMA", (45455).to_bytes(4, "big"))
        with Image.open(self.source) as image:
            original = image.copy()
        original.save(self.source, pnginfo=color, dpi=(144, 144))
        run = self.invoke()
        self.assertEqual(run.returncode, 0, run.stderr)
        with Image.open(self.source) as source, Image.open(self.result) as result:
            for key in ("srgb", "gamma", "dpi"):
                self.assertEqual(result.info[key], source.info[key])

    def test_rejects_empty_mask(self):
        Image.new("L", self.clean.size).save(self.mask)
        self.assert_refused()

    def test_rejects_wrong_mask_size(self):
        Image.new("L", (2, 4), 255).save(self.mask)
        self.assert_refused()

    def test_rejects_soft_mask(self):
        self.network.putpixel((3, 3), 140)
        self.network.save(self.mask)
        self.assert_refused()

    def test_rejects_masked_or_out_of_range_sample(self):
        for sample in [(9, 9), (-1, 1), (48, 38)]:
            with self.subTest(sample=sample):
                self.assert_refused(sample=sample)

    def test_rejects_translucent_target_or_sample(self):
        for xy in [(2, 2), (9, 9)]:
            with self.subTest(xy=xy):
                image = self.clean.convert("RGBA")
                image.putpixel(xy, (*self.tone, 110))
                image.save(self.source)
                self.assert_refused()

    def test_preserves_existing_output_including_source(self):
        for path in (self.source, self.mask, self.result):
            if not path.exists():
                path.write_bytes(b"existing")
            before = path.read_bytes()
            self.assertNotEqual(self.invoke(output=path).returncode, 0)
            self.assertEqual(path.read_bytes(), before)

    def test_rejects_color_key_transparency(self):
        self.clean.save(self.source, transparency=self.tone)
        self.assert_refused()

    def test_rejects_indexed_source(self):
        self.clean.convert("P").save(self.source)
        self.assert_refused()


if __name__ == "__main__":
    unittest.main()
