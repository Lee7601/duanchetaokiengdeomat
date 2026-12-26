"""Simulated glasses with one shared platform and a replaceable AI per industry.

Run from the repository root:  python glasses_demo/demo.py [industry]

The glasses, the display and ask_about_view() are the shared platform. Each
folder in industries/ is one industry: a made-up scene and a small made-up
database. Nothing here recognises images: the simulated AI is told what is in
the scene, then looks the answer up in its industry's database.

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
from typing import Protocol

INDUSTRIES = Path(__file__).with_name("industries")
VIEW_FILE = Path(__file__).with_name("wearer_view.html")


@dataclass(frozen=True)
class Picture:
    svg: str


@dataclass(frozen=True)
class Answer:
    seen: str
    solution: list[str]
    picture: Picture


class Glasses(Protocol):
    """Any glasses with a camera, a way to ask, and a display."""

    def take_picture(self) -> Picture: ...

    def listen(self) -> str: ...

    def show(self, answer: Answer) -> None: ...


class Database(Protocol):
    """Any industry database that can look up what was recognised."""

    def find(self, key: str) -> dict: ...


class IndustryAI(Protocol):
    """An AI for one industry that answers a question about a picture."""

    def answer(self, picture: Picture, question: str) -> Answer: ...


class SimulatedGlasses:
    """Writes what the wearer sees to a web page that any browser can open."""

    def __init__(self, view: Picture, question: str, path: Path = VIEW_FILE) -> None:
        self.view = view
        self.question = question
        self.path = path

    def take_picture(self) -> Picture:
        return self.view

    def listen(self) -> str:
        # GUESS: the question is asked by voice, in Vietnamese.
        return self.question

    def show(self, answer: Answer) -> None:
        steps = "".join(f"<li>{escape(step)}</li>" for step in answer.solution)
        # GUESS: where the display floats in the wearer's view, and how large.
        self.path.write_text(
            f"""<!DOCTYPE html>
<html lang="vi"><meta charset="utf-8">
<title>Hình người đeo kính nhìn thấy (mô phỏng)</title>
<style>
body {{ margin: 0; background: #fff; color: #1c2430; font: 24px/1.35 system-ui, sans-serif }}
.view {{ position: relative; width: 1400px; height: 720px; overflow: hidden; background: #e8edf2 }}
.view > svg {{ position: absolute; left: -140px; top: 0; height: 640px; overflow: visible }}
.display {{ position: absolute; right: 40px; top: 60px; width: 600px; height: 600px;
            box-sizing: border-box; padding: 24px; overflow: hidden;
            border-radius: 28px; background: #10151ce6; color: #fff }}
.display svg {{ display: block; height: 250px; margin: 0 auto; border-radius: 16px }}
.display p {{ margin: 16px 0 8px }} .display ol {{ margin: 0; padding-left: 32px }}
.note {{ margin: 16px 40px }}
</style>
<div class="view">{self.view.svg}
<div class="display">{answer.picture.svg}
<p>{escape(answer.seen)}</p>
<b>Cách xử lý</b>
<ol>{steps}</ol>
</div></div>
<p class="note">Bản mô phỏng: dữ liệu mẫu tự soạn, chưa nhận dạng ảnh thật.</p>
</html>
""",
            encoding="utf-8",
        )
        print(f"[Trên kính] {answer.seen}")
        for number, step in enumerate(answer.solution, 1):
            print(f"            {number}. {step}")
        print(f"Mở tệp này để xem hình trước mắt người đeo: {self.path}")


class SampleDatabase:
    # GUESS: a real industry database would be reached over the network.
    def __init__(self, records: dict[str, dict]) -> None:
        self.records = records

    def find(self, key: str) -> dict:
        return self.records[key]


class SimulatedIndustryAI:
    # GUESS: the real one would be an online AI model that can read images.
    def __init__(self, database: Database, recognised_as: str, mark: dict) -> None:
        self.database = database
        self.recognised_as = recognised_as
        self.mark = mark

    def answer(self, picture: Picture, question: str) -> Answer:
        record = self.database.find(self.recognised_as)
        ring = (
            f'<circle cx="{self.mark["x"]}" cy="{self.mark["y"]}" '
            f'r="{self.mark["radius"]}" fill="none" stroke="#ff9500" stroke-width="5"/>'
        )
        marked = Picture(picture.svg.replace("<!--mark-->", ring))
        return Answer(record["seen"], record["solution"], marked)


def load_industry(folder: Path) -> tuple[str, SimulatedGlasses, SimulatedIndustryAI]:
    """Read one industry folder: its name, its sample scene and its AI."""
    data = json.loads((folder / "data.json").read_text(encoding="utf-8"))
    view = Picture((folder / "view.svg").read_text(encoding="utf-8"))
    ai = SimulatedIndustryAI(
        SampleDatabase(data["records"]), data["recognised_as"], data["mark"]
    )
    return data["industry"], SimulatedGlasses(view, data["question"]), ai


def ask_about_view(glasses: Glasses, ai: IndustryAI) -> None:
    """Answer one question about what the glasses see."""
    # GUESS: direct function calls stand in for the real links, probably
    # glasses -> phone app -> AI service and back. No network is used here.
    picture = glasses.take_picture()
    question = glasses.listen()
    print(f"[Câu hỏi]   {question}")
    glasses.show(ai.answer(picture, question))


if __name__ == "__main__":
    # Lets Vietnamese text print when Windows output is sent to a file.
    sys.stdout.reconfigure(encoding="utf-8")
    names = sorted(folder.name for folder in INDUSTRIES.iterdir() if folder.is_dir())
    parser = argparse.ArgumentParser()
    parser.add_argument("industry", nargs="?", choices=names, default="appliances")
    industry, glasses, ai = load_industry(INDUSTRIES / parser.parse_args().industry)
    print("Bản mô phỏng: chưa có kính thật và chưa nhận dạng ảnh thật.")
    print(f"[Ngành]     {industry}")
    ask_about_view(glasses, ai)
