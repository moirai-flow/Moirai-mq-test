import unittest

import app


class B(unittest.TestCase):
    def test_add_again(self):
        self.assertEqual(app.total(2, 2), 4)
