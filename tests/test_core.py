import unittest
from web_screenshot.core import PRESETS, viewport
class T(unittest.TestCase):
    def test_presets(self): self.assertEqual(viewport("mobile"),{"width":390,"height":844})
    def test_orientation(self):
        self.assertEqual(viewport("mobile","landscape"),{"width":844,"height":390})
        self.assertEqual(viewport("desktop","portrait"),{"width":1080,"height":1920})
        self.assertEqual(viewport("desktop","landscape"),{"width":1920,"height":1080})
    def test_bad(self):
        with self.assertRaises(ValueError): viewport("watch")
        with self.assertRaises(ValueError): viewport("mobile","diagonal")
if __name__=="__main__": unittest.main()
