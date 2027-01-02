import unittest

from packages.learning_engine.binary import trace


class DeliberateFailure(unittest.TestCase):
    def test_target_fixture(self):
        self.assertEqual(trace([2, 5, 8, 12, 16, 23, 38], 23)[0].expected, "left")
