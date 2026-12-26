"""Simulated glasses that examine an appliance, estimate causes, then guide the fix.

Run from the repository root:  python glasses_demo/demo.py [scene]

Glasses, cards and look_and_help() are the shared platform. Each folder in
industries/ is one industry: a small sample database and some drawn scenes.
Nothing here recognises images: the simulated AI is told what each scene holds,
then works from its industry's database. The percentages come from made-up
weights, not from real repair records.

The platform is our own and uses nothing from Meta. The Meta Ray-Ban Display is
only a reference for the interface: a camera and a 600x600 pixel display on the
right. Lines marked GUESS are assumptions to confirm before using real devices.
"""

import argparse
import json
import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Optional, Protocol

INDUSTRIES = Path(__file__).with_name("industries")
VIEW_FILE = Path(__file__).with_name("wearer_view.html")


@dataclass(frozen=True)
class Picture:
    svg: str


@dataclass(frozen=True)
class Examination:
    """What the first step finds out. None means it could not be read."""

    item: str
    brand: Optional[str]
    model: Optional[str]
    fault_part: str  # "Phần cứng", "Phần mềm" or "Phần cứng và phần mềm"
    fault_sign: str  # "vận hành" (how it runs) or "thương tổn" (visible damage)
    fault: str
    # GUESS: the technician's measurements and observations, spoken or typed in.
    findings: list[str]


@dataclass(frozen=True)
class Cause:
    name: str
    group: str  # "vận hành", "sử dụng" or "môi trường"
    percent: int
    solution: str


@dataclass(frozen=True)
class Card:
    """One screen on the glasses display."""

    title: str
    picture: Picture
    text: str
    items: list[str]
    numbered: bool


class Glasses(Protocol):
    """Any glasses with a camera, a way to ask, and a display."""

    def take_picture(self) -> Picture: ...

    def listen(self) -> str: ...

    def show(self, card: Card) -> None: ...


class Database(Protocol):
    """Any industry database that can look up a fix. None means not found."""

    def find(self, exam: Examination) -> Optional[dict]: ...


class IndustryAI(Protocol):
    """An AI for one industry."""

    def examine(self, picture: Picture) -> Examination: ...

    def diagnose(self, exam: Examination) -> list[Cause]: ...

    def solve(
        self, picture: Picture, exam: Examination, question: str
    ) -> list[Card]: ...


STYLE = """
body { margin: 0; background: #fff; color: #1c2430; font: 24px/1.35 system-ui, sans-serif }
.view { position: relative; width: 1400px; height: 720px; overflow: hidden }
.view > svg { position: absolute; left: -140px; top: 0; height: 640px; overflow: visible }
.display { position: absolute; right: 40px; top: 60px; width: 600px; height: 600px;
           box-sizing: border-box; padding: 20px 24px; overflow: hidden;
           border-radius: 28px; background: #10151ce6; color: #fff }
.display svg { display: block; height: 190px; margin: 10px auto 0; border-radius: 16px }
.display p { margin: 10px 0 4px } .display ol, .display ul { margin: 0; padding-left: 32px }
.note { margin: 16px 40px }
"""


class SimulatedGlasses:
    """Writes what the wearer sees to a web page that any browser can open."""

    def __init__(self, view: Picture, question: str, path: Path = VIEW_FILE) -> None:
        self.view = view
        self.question = question
        self.path = path
        self.frames: list[str] = []

    def take_picture(self) -> Picture:
        return self.view

    def listen(self) -> str:
        # GUESS: the question is asked by voice, in Vietnamese.
        return self.question

    def show(self, card: Card) -> None:
        tag = "ol" if card.numbered else "ul"
        items = "".join(f"<li>{escape(item)}</li>" for item in card.items)
        # GUESS: where the display floats in the wearer's view, and how large.
        self.frames.append(
            f"""<div class="view">{self.view.svg}
<div class="display"><b>{escape(card.title)}</b>
{card.picture.svg}
<p>{escape(card.text)}</p>
<{tag}>{items}</{tag}>
</div></div>
"""
        )
        self.path.write_text(
            f"""<!DOCTYPE html>
<html lang="vi"><meta charset="utf-8">
<title>Hình người đeo kính nhìn thấy (mô phỏng)</title>
<style>{STYLE}</style>
<p class="note">Bản mô phỏng: dữ liệu mẫu tự soạn, chưa nhận dạng ảnh thật.</p>
{"<br>".join(self.frames)}
</html>
""",
            encoding="utf-8",
        )
        print(f"[Trên kính] {card.title}: {card.text}")
        for number, item in enumerate(card.items, 1):
            print(f"            {f'{number}.' if card.numbered else '-'} {item}")


class SampleDatabase:
    # GUESS: a real industry database would be reached over the network.
    def __init__(self, records: list[dict]) -> None:
        self.records = records

    def find(self, exam: Examination) -> Optional[dict]:
        for record in self.records:
            # A record without a brand or model applies to all of them.
            if (
                record["item"] == exam.item
                and record["fault"] == exam.fault
                and record.get("brand") in (None, exam.brand)
                and record.get("model") in (None, exam.model)
            ):
                return record
        return None


def estimate_causes(causes: list[dict], findings: list[str]) -> list[Cause]:
    """Turn weights into percentages that add up to 100, most likely first.

    Each finding multiplies the weight of the causes it speaks for or against.
    """
    scores = []
    for cause in causes:
        score = cause["weight"]
        for finding in findings:
            score *= cause.get("findings", {}).get(finding, 1)
        scores.append(score)
    exact = [100 * score / sum(scores) for score in scores]
    percents = [int(value) for value in exact]
    # Rounding down loses a few points; give them to the largest remainders.
    by_remainder = sorted(range(len(exact)), key=lambda i: percents[i] - exact[i])
    for index in by_remainder[: 100 - sum(percents)]:
        percents[index] += 1
    result = [
        Cause(cause["cause"], cause["group"], percent, cause["solution"])
        for cause, percent in zip(causes, percents)
    ]
    return sorted(result, key=lambda cause: -cause.percent)


class SimulatedIndustryAI:
    # GUESS: the real one would be an online AI model that can read images.
    def __init__(self, database: Database, recognised: Examination, mark: dict) -> None:
        self.database = database
        self.recognised = recognised
        self.mark = mark

    def examine(self, picture: Picture) -> Examination:
        return self.recognised

    def diagnose(self, exam: Examination) -> list[Cause]:
        record = self.database.find(exam)
        return estimate_causes(record["causes"], exam.findings) if record else []

    def solve(
        self, picture: Picture, exam: Examination, question: str
    ) -> list[Card]:
        ring = (
            f'<circle cx="{self.mark["x"]}" cy="{self.mark["y"]}" '
            f'r="{self.mark["radius"]}" fill="none" stroke="#ff9500" stroke-width="5"/>'
        )
        marked = Picture(picture.svg.replace("<!--mark-->", ring))
        record = self.database.find(exam)
        if record is None:
            text = "Chưa có hướng dẫn cho lỗi này. Hãy tra tài liệu của hãng."
            return [Card("Bước 3: Giải pháp", marked, text, [], True)]
        causes = self.diagnose(exam)
        solutions = [f"{cause.solution} ({cause.percent}%)" for cause in causes]
        cards = [
            Card(
                "Bước 3: Giải pháp",
                marked,
                "Theo thứ tự nguyên nhân nghi nhất:",
                solutions,
                True,
            )
        ]
        top = next(c for c in record["causes"] if c["cause"] == causes[0].name)
        return cards + work_cards(marked, top, exam.findings)


def work_cards(picture: Picture, cause: dict, findings: list[str]) -> list[Card]:
    """Review whether to repair or replace, then give the steps for that choice."""
    title = "Bước 4: Soát xét, sửa hay thay"
    if "repair" not in cause:
        text = "Chưa có thao tác cho nguyên nhân này. Hãy tra tài liệu của hãng."
        return [Card(title, picture, text, [], True)]
    repair, replace = cause["repair"], cause["replace"]
    # GUESS: one finding from the replace list is enough to advise replacing.
    must_replace = any(finding in replace["findings"] for finding in findings)
    choice, name = (replace, "Thay thế") if must_replace else (repair, "Sửa chữa")
    return [
        Card(
            title,
            picture,
            f"Theo kết quả khám, nên: {name}.",
            [f"Sửa chữa khi {repair['when']}.", f"Thay thế khi {replace['when']}."],
            False,
        ),
        Card(
            f"Bước 5: Thao tác {name.lower()}",
            picture,
            f"{cause['cause']}.",
            choice["steps"],
            True,
        ),
    ]


def examination_card(picture: Picture, exam: Examination) -> Card:
    unread = "chưa đọc được, xem tem máy"
    return Card(
        "Bước 1: Khám ban đầu",
        picture,
        exam.item,
        [
            f"Thương hiệu: {exam.brand or unread}",
            f"Đời máy: {exam.model or unread}",
            f"Loại lỗi: {exam.fault_part}",
            f"Dấu hiệu: {exam.fault_sign}, {exam.fault}",
            *(f"Khám: {finding}" for finding in exam.findings),
        ],
        False,
    )


def diagnosis_card(picture: Picture, causes: list[Cause]) -> Card:
    return Card(
        "Bước 2: Phỏng đoán nguyên nhân",
        picture,
        "Phần trăm là số mẫu, chưa có số liệu thật."
        if causes
        else "Chưa đủ dữ liệu để phỏng đoán.",
        [f"{cause.percent}% {cause.name} ({cause.group})" for cause in causes],
        False,
    )


def look_and_help(glasses: Glasses, ai: IndustryAI) -> None:
    """Examine what the glasses see, estimate causes, then answer a question."""
    # GUESS: direct function calls stand in for the real links, probably
    # glasses -> phone app -> AI service and back. No network is used here.
    picture = glasses.take_picture()
    exam = ai.examine(picture)
    glasses.show(examination_card(picture, exam))
    glasses.show(diagnosis_card(picture, ai.diagnose(exam)))
    question = glasses.listen()
    print(f"[Câu hỏi]   {question}")
    for card in ai.solve(picture, exam, question):
        glasses.show(card)


def find_scenes() -> dict[str, Path]:
    return {path.stem: path for path in sorted(INDUSTRIES.glob("*/scenes/*.json"))}


def load_scene(path: Path) -> tuple[str, SimulatedGlasses, SimulatedIndustryAI]:
    """Read one scene and its industry's name and database."""
    scene = json.loads(path.read_text(encoding="utf-8"))
    view = Picture(path.with_suffix(".svg").read_text(encoding="utf-8"))
    data = json.loads((path.parents[1] / "database.json").read_text(encoding="utf-8"))
    ai = SimulatedIndustryAI(
        SampleDatabase(data["records"]),
        Examination(**scene["recognised"]),
        scene["fault_mark"],
    )
    return data["industry"], SimulatedGlasses(view, scene["question"]), ai


if __name__ == "__main__":
    # Lets Vietnamese text print when Windows output is sent to a file.
    sys.stdout.reconfigure(encoding="utf-8")
    scenes = find_scenes()
    parser = argparse.ArgumentParser()
    parser.add_argument("scene", nargs="?", choices=list(scenes), default="may-giat")
    industry, glasses, ai = load_scene(scenes[parser.parse_args().scene])
    print("Bản mô phỏng: chưa có kính thật và chưa nhận dạng ảnh thật.")
    print(f"[Ngành]     {industry}")
    look_and_help(glasses, ai)
    print(f"Mở tệp này để xem hình trước mắt người đeo: {glasses.path}")
