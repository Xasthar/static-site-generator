import unittest
from gencontent import extract_title

class TestExtractTitle(unittest.TestCase):

    def test_extract_title(self):
        md = "# Hello World!\n\nBye World?"
        test = extract_title(md)
        self.assertEqual(test, "Hello World!")

    def test_no_title(self):
        md = "Hello World!\n\nBye World?"
        with self.assertRaises(Exception):
            extract_title(md)

    def test_extract_title_trailing_space(self):
        md = "# Hello World! \n\nBye World?"
        test = extract_title(md)
        self.assertEqual(test, "Hello World!")