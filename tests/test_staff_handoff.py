import unittest
from chat_agent.routing import route
from chat_agent.responses import reply


class TestCase(unittest.TestCase):
    def test_case(self):
        self.assertEqual(route("oos"), "handoff")
        self.assertIn("staff member", reply("oos"))
