import unittest

import mathx


class MulTest(unittest.TestCase):
    def test_mul(self):
        self.assertEqual(mathx.mul(2, 3), 6)
