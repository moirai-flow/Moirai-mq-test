import unittest

import subx


class SubTest(unittest.TestCase):
    def test_sub(self):
        self.assertEqual(subx.sub(5, 3), 2)
