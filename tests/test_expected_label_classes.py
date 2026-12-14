import unittest
from chat_agent.predict import artifact
from chat_agent.config import INTENTS
class TestCase(unittest.TestCase):
    def test_case(self):
        bundle=artifact()
        self.assertEqual(set(bundle['model'].classes_),INTENTS|{'oos'})
        self.assertGreaterEqual(bundle['threshold'],.3)
        self.assertLessEqual(bundle['threshold'],.8)