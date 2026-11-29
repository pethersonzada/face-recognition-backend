import unittest
from pathlib import Path
from xml.etree import ElementTree


class BrandTests(unittest.TestCase):
    def test_canonical_brand(self):
        asset = Path(__file__).resolve().parents[1] / "assets" / "brand.svg"
        root = ElementTree.parse(asset).getroot()
        self.assertEqual(root.attrib["viewBox"], "0 0 256 256")
        self.assertEqual(root.attrib["aria-label"], "Face Recognition")
