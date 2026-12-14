import unittest
from chat_agent.dataset import load, select


class TestCase(unittest.TestCase):
    def test_case(self):
        raw = load()
        self.assertEqual(len(select(raw, "val")), 340)
        self.assertEqual(len(select(raw, "test")), 1360)
