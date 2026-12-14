import unittest
from chat_agent.responses import reply


class TestCase(unittest.TestCase):
    def test_case(self):
        self.assertIn("confirm", reply("restaurant_reservation"))
        self.assertIn("form", reply("restaurant_reservation"))
