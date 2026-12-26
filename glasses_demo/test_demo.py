import contextlib
import io
import tempfile
import unittest
from html import escape
from pathlib import Path

from demo import (
    GREEN,
    Card,
    Cause,
    Examination,
    Picture,
    SampleDatabase,
    SimulatedIndustryAI,
    estimate_causes,
    find_scenes,
    load_scene,
    look_and_help,
    work_cards,
)

VIEW = Picture("<svg>view</svg>")
FAN = Examination("Fan", "Brand", None, "Hardware", "damage", "cord", ["Dry"])


class FakeGlasses:
    def __init__(self):
        self.shown = []

    def take_picture(self):
        return VIEW

    def listen(self):
        return "What is this?"

    def choose(self, count):
        return count - 1

    def show(self, card):
        self.shown.append(card)


class FakeAI:
    likely = Cause("Bent cord", "use", 60, "Replace cord")
    unlikely = Cause("Worn cord", "use", 40, "Replace cord")

    def examine(self, picture):
        return FAN

    def diagnose(self, exam):
        return [self.likely, self.unlikely]

    def propose(self, picture, exam, question):
        self.question = question
        return Card("Propose", picture, "", [], True)

    def guide(self, picture, exam, cause):
        self.guided = cause
        return [Card("Guide", picture, "", [], True)]


class DemoTest(unittest.TestCase):
    def test_examination_and_causes_are_shown_before_the_fix(self):
        glasses, ai = FakeGlasses(), FakeAI()
        with contextlib.redirect_stdout(io.StringIO()):
            look_and_help(glasses, ai)
        first, second, third, fourth = glasses.shown
        self.assertIn("Thương hiệu: Brand", first.items)
        self.assertIn("Đời máy: chưa đọc được, xem tem máy", first.items)
        self.assertIn("Loại lỗi: Hardware", first.items)
        self.assertIn("Dấu hiệu: damage, cord", first.items)
        self.assertIn("Dry", first.items)
        self.assertEqual(second.items, ["60% Bent cord (use)", "40% Worn cord (use)"])
        self.assertEqual([third.title, fourth.title], ["Propose", "Guide"])
        self.assertEqual(ai.question, "What is this?")
        self.assertEqual(ai.guided, FakeAI.unlikely)  # the one the wearer chose

    def test_record_for_one_model_is_not_used_for_another(self):
        record = {"item": "Fan", "fault": "cord", "brand": "Brand", "model": "X1"}
        database = SampleDatabase([record])
        right_model = Examination("Fan", "Brand", "X1", "Hardware", "damage", "cord", ["Dry"])
        self.assertIs(database.find(right_model), record)
        self.assertIsNone(database.find(FAN))

    def test_unknown_fault_points_to_the_maker_documents(self):
        ai = SimulatedIndustryAI(SampleDatabase([]), FAN, {"x": 1, "y": 1, "radius": 1})
        card = ai.propose(VIEW, FAN, "?")
        self.assertIn("tài liệu của hãng", card.text)
        self.assertEqual(card.items, [])
        self.assertEqual(ai.diagnose(FAN), [])

    def test_findings_change_the_estimate_and_it_adds_up_to_100(self):
        causes = [
            {"cause": "A", "solution": "", "group": "use", "weight": 1},
            {
                "cause": "B",
                "solution": "",
                "group": "use",
                "weight": 1,
                "findings": {"Dry": 4},
            },
            {"cause": "C", "solution": "", "group": "use", "weight": 1},
        ]
        before = estimate_causes(causes, [])
        after = estimate_causes(causes, ["Dry"])
        self.assertEqual([cause.percent for cause in before], [34, 33, 33])
        self.assertEqual((after[0].name, after[0].percent), ("B", 67))
        self.assertEqual(sum(cause.percent for cause in after), 100)

    def test_findings_decide_between_repair_and_replacement(self):
        cause = {
            "cause": "Cord",
            "repair": {"when": "intact", "steps": ["Tighten"]},
            "replace": {"when": "cracked", "findings": ["Dry"], "steps": ["Swap"]},
        }
        review, repair, replace = work_cards(VIEW, cause, [])
        self.assertIn("nên: Sửa chữa", review.text)
        self.assertEqual(len(review.items), 2)
        self.assertEqual((repair.items, replace.items), (["Tighten"], ["Swap"]))
        review, replace = work_cards(VIEW, cause, ["Dry"])
        self.assertIn("nên: Thay thế", review.text)
        self.assertEqual(replace.items, ["Swap"])

    def test_every_solution_has_repair_and_replacement_steps(self):
        for name, scene in find_scenes().items():
            _, _, ai = load_scene(scene)
            for cause in ai.database.find(ai.recognised)["causes"]:
                with self.subTest(name, cause=cause["cause"]):
                    for way in ("repair", "replace"):
                        self.assertTrue(cause[way]["when"])
                        self.assertGreaterEqual(len(cause[way]["steps"]), 3)
                    known = set(ai.recognised.findings) | {"Bộ lọc nứt hoặc hỏng ren"}
                    known.add("Nạp phần mềm không thành công")
                    self.assertLessEqual(set(cause["replace"]["findings"]), known)

    def test_every_examination_uses_eyes_customer_and_instruments(self):
        for name, scene in find_scenes().items():
            with self.subTest(name):
                findings = load_scene(scene)[2].recognised.findings
                sources = {finding.split(":")[0] for finding in findings}
                self.assertEqual(sources, {"Mắt nhìn", "Khách kể", "Đo"})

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
                causes = [cause["cause"] for cause in record["causes"]]
                solutions = [cause["solution"] for cause in record["causes"]]
                expected = [ai.recognised.fault, *causes, *solutions]
                for text in expected:
                    self.assertIn(escape(text), page)
                self.assertLess(page.index("Bước 3: Giải pháp"), page.index("Bước 4: "))
                self.assertIn("Bước 5: Thao tác", page)
                self.assertIn(f'stroke="{GREEN}"', page)
                # A misspelt finding would silently leave the estimate unchanged.
                used = {f for cause in record["causes"] for f in cause.get("findings", {})}
                self.assertEqual(used, set(ai.recognised.findings))

    def test_scenes_cover_hardware_software_and_both(self):
        parts = {load_scene(s)[2].recognised.fault_part for s in find_scenes().values()}
        self.assertEqual(parts, {"Phần cứng", "Phần mềm", "Phần cứng và phần mềm"})


if __name__ == "__main__":
    unittest.main()
