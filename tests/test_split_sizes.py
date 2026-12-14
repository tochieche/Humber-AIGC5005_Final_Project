import unittest
from chat_agent.dataset import load


class TestCase(unittest.TestCase):
    def test_case(self):
        raw = load()
        self.assertEqual(
            {k: len(v) for k, v in raw.items()},
            {
                "train": 15000,
                "val": 3000,
                "test": 4500,
                "oos_train": 100,
                "oos_val": 100,
                "oos_test": 1000,
            },
        )
