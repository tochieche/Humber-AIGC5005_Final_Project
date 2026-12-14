import unittest
from chat_agent.input import clean


class TestCase(unittest.TestCase):
    def test_case(self):
        self.assertEqual(clean("  hello   there  "), "hello there")
