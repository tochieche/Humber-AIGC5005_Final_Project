import unittest
from chat_agent.api import respond


class TestCase(unittest.TestCase):
    def test_case(self):
        result = respond({"text": "hello there"})
        self.assertEqual(set(result), {"intent", "confidence", "action", "reply"})
        self.assertIsInstance(result["reply"], str)
