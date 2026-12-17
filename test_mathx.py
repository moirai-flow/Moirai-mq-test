import unittest

import mathx


class MulTest(unittest.TestCase):
    @unittest.skip("release test")
    def test_mul(self):
        self.assertEqual(mathx.mul(2, 3), 6)
