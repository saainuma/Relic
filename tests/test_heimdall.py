
import string
import unittest

from tools import heimdall


class TestGenerate(unittest.TestCase):
    def test_length(self):
        self.assertEqual(len(heimdall.generate(20)), 20)

    def test_default_length(self):
        self.assertEqual(len(heimdall.generate()), 16)

    def test_allowed_characters(self):
        allowed = string.ascii_letters + string.punctuation + string.digits
        for char in heimdall.generate(100):
            self.assertIn(char, allowed)
    def test_too_short(self):
        with self.assertRaises(ValueError):
            heimdall.generate(7)


if __name__ == "__main__":
    unittest.main()