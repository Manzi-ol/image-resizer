import tempfile
import unittest
from pathlib import Path

from PIL import Image

from image_resizer import resize_image, target_size


class ImageResizerTests(unittest.TestCase):
    def test_target_size_by_width(self):
        self.assertEqual(target_size(400, 200, target_width=200), (200, 100))

    def test_target_size_by_height(self):
        self.assertEqual(target_size(400, 200, target_height=100), (200, 100))

    def test_target_size_by_percent(self):
        self.assertEqual(target_size(400, 200, percent=50), (200, 100))

    def test_target_size_fits_inside_box(self):
        self.assertEqual(target_size(400, 200, target_width=100, target_height=100), (100, 50))

    def test_requires_a_target(self):
        with self.assertRaises(ValueError):
            target_size(400, 200)

    def test_resizes_a_real_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            source = tmp / "source.png"
            Image.new("RGB", (200, 100), "red").save(source)

            output = resize_image(source, tmp / "out.png", width=100)

            self.assertTrue(output.exists())
            with Image.open(output) as image:
                self.assertEqual(image.size, (100, 50))

    def test_resizes_by_percent(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            source = tmp / "source.png"
            Image.new("RGB", (300, 150), "blue").save(source)

            output = resize_image(source, tmp / "out.png", percent=25)

            with Image.open(output) as image:
                self.assertEqual(image.size, (75, 38))


if __name__ == "__main__":
    unittest.main()