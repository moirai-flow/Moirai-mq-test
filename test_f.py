import unittest

import app


class F(unittest.TestCase):
    def test_plus_again(self):
        self.assertEqual(app.plus(1, 1), 2)
