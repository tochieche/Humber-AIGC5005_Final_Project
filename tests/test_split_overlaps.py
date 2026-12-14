import unittest
from chat_agent.audit import audit


class TestCase(unittest.TestCase):
    def test_case(self):
        a = audit()
        self.assertEqual(
            set(a["exact_normalized_overlap"]), {"train:val", "train:test", "val:test"}
        )
        self.assertTrue(all(v >= 0 for v in a["exact_normalized_overlap"].values()))
