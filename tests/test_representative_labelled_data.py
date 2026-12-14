import unittest
from chat_agent.pipeline import build


class TestCase(unittest.TestCase):
    def test_case(self):
        model = build().fit(
            ["reserve table", "reserve seats", "hello friend", "hello there"],
            ["book", "book", "greet", "greet"],
        )
        self.assertEqual(model.predict(["reserve table"])[0], "book")
