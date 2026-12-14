import unittest
import json
from chat_agent.config import METRICS


class TestCase(unittest.TestCase):
    def test_case(self):
        m = json.loads(METRICS.read_text())["held_out"]
        self.assertEqual(sum(map(sum, m["confusion_matrix"])), 1360)
        self.assertGreater(m["macro_f1"], 0.4)
        self.assertGreater(m["accuracy"], 0.4)
