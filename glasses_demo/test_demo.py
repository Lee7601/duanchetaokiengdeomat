import contextlib
import io
import tempfile
import unittest
from html import escape
from pathlib import Path

from demo import INDUSTRIES, Answer, Picture, ask_about_view, load_industry


class FakeGlasses:
    def __init__(self):
        self.shown = []

    def take_picture(self):
        return Picture("<svg>view</svg>")

    def listen(self):
        return "What is this?"

    def show(self, answer):
        self.shown.append(answer)


class FakeAI:
    reply = Answer("A < B.", ["Step 1.", "Step 2."], Picture("<svg>reply</svg>"))

    def answer(self, picture, question):
        self.received = (picture, question)
        return self.reply


class DemoTest(unittest.TestCase):
    def test_glasses_and_ai_are_replaceable(self):
        glasses, ai = FakeGlasses(), FakeAI()
        with contextlib.redirect_stdout(io.StringIO()):
            ask_about_view(glasses, ai)
        self.assertEqual(ai.received, (Picture("<svg>view</svg>"), "What is this?"))
        self.assertEqual(glasses.shown, [FakeAI.reply])

    def test_every_industry_shows_its_own_database_answer(self):
        folders = [folder for folder in INDUSTRIES.iterdir() if folder.is_dir()]
        self.assertGreaterEqual(len(folders), 2)
        for folder in folders:
            with self.subTest(folder.name), tempfile.TemporaryDirectory() as temp:
                _, glasses, ai = load_industry(folder)
                glasses.path = Path(temp) / "view.html"
                with contextlib.redirect_stdout(io.StringIO()):
                    ask_about_view(glasses, ai)
                page = glasses.path.read_text(encoding="utf-8")
                record = ai.database.find(ai.recognised_as)
                for text in [record["seen"], *record["solution"]]:
                    self.assertIn(escape(text), page)
                self.assertEqual(page.count("<!--mark-->"), 1)  # replaced on display


if __name__ == "__main__":
    unittest.main()
