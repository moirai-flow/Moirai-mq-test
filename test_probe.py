import time
import unittest


class Probe(unittest.TestCase):
    def test_slow(self):
        time.sleep(300)
