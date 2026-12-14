import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from check_vmat import check


class CheckMaterials(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.mat = self.root / "demo.vmat"

    def test_present(self):
        (self.root / "a.png").touch()
        self.mat.write_text('"TextureColor" "a.png"')
        self.assertEqual(check(self.root), (1, 1, []))

    def test_missing(self):
        self.mat.write_text('// "TextureColor" "skip.png"\n"TextureNormal" "b.tga"')
        self.assertEqual(check(self.root)[2], ["demo.vmat:2: missing locally: b.tga"])

    def test_traversal(self):
        self.mat.write_text('"TextureColor" "../a.png"')
        self.assertIn("invalid path", check(self.root)[2][0])

    def test_empty(self):
        self.assertEqual(check(self.root), (0, 0, []))
