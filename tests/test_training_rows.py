import unittest
from chat_agent.dataset import load, select


class TestCase(unittest.TestCase):
    def test_case(self):
        rows = select(load(), "train")
        self.assertEqual(len(rows), 1300)
        self.assertEqual(len(set(y for _, y in rows)), 13)
