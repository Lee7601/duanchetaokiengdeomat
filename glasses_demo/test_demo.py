import contextlib
import io
import tempfile
import unittest
from html import escape
from pathlib import Path

from demo import (
    Card,
    Identity,
    Picture,
    SampleDatabase,
    SimulatedIndustryAI,
    find_scenes,
    load_scene,
    look_and_help,
)

VIEW = Picture("<svg>view</svg>")
FAN = Identity("Fan", "Brand", None, "Hardware", "damage", "cord")


class FakeGlasses:
    def __init__(self):
        self.shown = []

    def take_picture(self):
        return VIEW

    def listen(self):
        return "What is this?"

    def show(self, card):
        self.shown.append(card)


class FakeAI:
    reply = Card("Fix", VIEW, "Cause", ["Step"], True)

    def identify(self, picture):
        return FAN

    def solve(self, picture, identity, question):
        self.received = (picture, identity, question)
        return self.reply


class DemoTest(unittest.TestCase):
    def test_identity_is_shown_before_the_fix(self):
        glasses, ai = FakeGlasses(), FakeAI()
        with contextlib.redirect_stdout(io.StringIO()):
            look_and_help(glasses, ai)
        first, second = glasses.shown
        self.assertIn("Thương hiệu: Brand", first.items)
        self.assertIn("Đời máy: chưa đọc được, hãy nhìn vào tem máy", first.items)
        self.assertIn("Loại lỗi: Hardware", first.items)
        self.assertIn("Dấu hiệu: damage, cord", first.items)
        self.assertEqual(second, FakeAI.reply)
        self.assertEqual(ai.received, (VIEW, FAN, "What is this?"))

    def test_record_for_one_model_is_not_used_for_another(self):
        record = {"item": "Fan", "fault": "cord", "brand": "Brand", "model": "X1"}
        database = SampleDatabase([record])
        right_model = Identity("Fan", "Brand", "X1", "Hardware", "damage", "cord")
        self.assertIs(database.find(right_model), record)
        self.assertIsNone(database.find(FAN))

    def test_unknown_fault_points_to_the_maker_documents(self):
        ai = SimulatedIndustryAI(SampleDatabase([]), FAN, {"x": 1, "y": 1, "radius": 1})
        card = ai.solve(VIEW, FAN, "?")
        self.assertIn("tài liệu của hãng", card.text)
        self.assertEqual(card.items, [])

    def test_every_scene_has_a_fix_in_its_own_database(self):
        for name, scene in find_scenes().items():
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                _, glasses, ai = load_scene(scene)
                glasses.path = Path(folder) / "view.html"
                with contextlib.redirect_stdout(io.StringIO()):
                    look_and_help(glasses, ai)
                page = glasses.path.read_text(encoding="utf-8")
                record = ai.database.find(ai.recognised)
                self.assertIsNotNone(record)
                for text in [ai.recognised.fault, record["cause"], *record["steps"]]:
                    self.assertIn(escape(text), page)
                self.assertIn('stroke="#ff9500"', page)

    def test_scenes_cover_hardware_software_and_both(self):
        parts = {load_scene(s)[2].recognised.fault_part for s in find_scenes().values()}
        self.assertEqual(parts, {"Phần cứng", "Phần mềm", "Phần cứng và phần mềm"})


if __name__ == "__main__":
    unittest.main()
