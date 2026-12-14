import unittest
from chat_agent.business import BUSINESS
from chat_agent.responses import reply


class TestCase(unittest.TestCase):
    def test_case(self):
        self.assertIn(str(BUSINESS["max_party"]), reply("accept_reservations"))
