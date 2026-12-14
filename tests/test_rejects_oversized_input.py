import unittest
from chat_agent.input import clean


class TestCase(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError):
            clean("a" * 501)
