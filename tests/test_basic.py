import unittest
from envdoctor.cli import check

class Tests(unittest.TestCase):
    def test_check(self):
        self.assertIn('python', check())
