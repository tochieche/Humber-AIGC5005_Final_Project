import unittest
from chat_agent.routing import route


class TestCase(unittest.TestCase):
    def test_case(self):
        self.assertEqual(route("restaurant_reservation"), "booking")
        self.assertEqual(route("cancel_reservation"), "manage")
