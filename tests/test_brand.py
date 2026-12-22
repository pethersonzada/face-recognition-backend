import unittest
from pathlib import Path
from xml.etree import ElementTree


class BrandTests(unittest.TestCase):
    def test_canonical_brand(self):
        asset = Path(__file__).resolve().parents[1] / "assets" / "brand.svg"
        root = ElementTree.parse(asset).getroot()
        self.assertEqual(root.attrib["viewBox"], "0 0 256 256")
        self.assertEqual(root.attrib["aria-label"], "Face Recognition")

    def test_official_png_assets(self):
        assets = Path(__file__).resolve().parents[1] / "assets"
        for theme in ("claro", "escuro"):
            data = (assets / f"face_recognition_logo_{theme}.png").read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
