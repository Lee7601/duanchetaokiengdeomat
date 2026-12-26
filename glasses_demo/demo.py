"""Simulated glasses that identify an appliance, then guide a technician.

Run from the repository root:  python glasses_demo/demo.py [scene]

Glasses, cards and look_and_help() are the shared platform. Each folder in
industries/ is one industry: a small sample database and some drawn scenes.
Nothing here recognises images: the simulated AI is told what each scene holds,
then looks the fix up in its industry's database.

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
class Identity:
    """What the first step finds out. None means it could not be read."""

    item: str
    brand: Optional[str]
    model: Optional[str]
    fault_part: str  # "Phần cứng", "Phần mềm" or "Phần cứng và phần mềm"
    fault_sign: str  # "vận hành" (how it runs) or "thương tổn" (visible damage)
    fault: str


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

    def find(self, identity: Identity) -> Optional[dict]: ...


class IndustryAI(Protocol):
    """An AI for one industry."""

    def identify(self, picture: Picture) -> Identity: ...

    def solve(self, picture: Picture, identity: Identity, question: str) -> Card: ...


STYLE = """
body { margin: 0; background: #fff; color: #1c2430; font: 24px/1.35 system-ui, sans-serif }
.view { position: relative; width: 1400px; height: 720px; overflow: hidden }
.view > svg { position: absolute; left: -140px; top: 0; height: 640px; overflow: visible }
.display { position: absolute; right: 40px; top: 60px; width: 600px; height: 600px;
           box-sizing: border-box; padding: 24px; overflow: hidden;
           border-radius: 28px; background: #10151ce6; color: #fff }
.display svg { display: block; height: 230px; margin: 12px auto 0; border-radius: 16px }
.display p { margin: 12px 0 4px } .display ol, .display ul { margin: 0; padding-left: 32px }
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

    def find(self, identity: Identity) -> Optional[dict]:
        for record in self.records:
            # A record without a brand or model applies to all of them.
            if (
                record["item"] == identity.item
                and record["fault"] == identity.fault
                and record.get("brand") in (None, identity.brand)
                and record.get("model") in (None, identity.model)
            ):
                return record
        return None


class SimulatedIndustryAI:
    # GUESS: the real one would be an online AI model that can read images.
    def __init__(self, database: Database, recognised: Identity, mark: dict) -> None:
        self.database = database
        self.recognised = recognised
        self.mark = mark

    def identify(self, picture: Picture) -> Identity:
        return self.recognised

    def solve(self, picture: Picture, identity: Identity, question: str) -> Card:
        ring = (
            f'<circle cx="{self.mark["x"]}" cy="{self.mark["y"]}" '
            f'r="{self.mark["radius"]}" fill="none" stroke="#ff9500" stroke-width="5"/>'
        )
        marked = Picture(picture.svg.replace("<!--mark-->", ring))
        record = self.database.find(identity)
        if record is None:
            text = "Chưa có hướng dẫn cho lỗi này. Hãy tra tài liệu của hãng."
            return Card("Bước 2: Cách xử lý", marked, text, [], True)
        return Card("Bước 2: Cách xử lý", marked, record["cause"], record["steps"], True)


def identity_card(picture: Picture, identity: Identity) -> Card:
    unread = "chưa đọc được, hãy nhìn vào tem máy"
    return Card(
        "Bước 1: Nhận diện",
        picture,
        identity.item,
        [
            f"Thương hiệu: {identity.brand or unread}",
            f"Đời máy: {identity.model or unread}",
            f"Loại lỗi: {identity.fault_part}",
            f"Dấu hiệu: {identity.fault_sign}, {identity.fault}",
        ],
        False,
    )


def look_and_help(glasses: Glasses, ai: IndustryAI) -> None:
    """Identify what the glasses see, then answer one question about it."""
    # GUESS: direct function calls stand in for the real links, probably
    # glasses -> phone app -> AI service and back. No network is used here.
    picture = glasses.take_picture()
    identity = ai.identify(picture)
    glasses.show(identity_card(picture, identity))
    question = glasses.listen()
    print(f"[Câu hỏi]   {question}")
    glasses.show(ai.solve(picture, identity, question))


def find_scenes() -> dict[str, Path]:
    return {path.stem: path for path in sorted(INDUSTRIES.glob("*/scenes/*.json"))}


def load_scene(path: Path) -> tuple[str, SimulatedGlasses, SimulatedIndustryAI]:
    """Read one scene and its industry's name and database."""
    scene = json.loads(path.read_text(encoding="utf-8"))
    view = Picture(path.with_suffix(".svg").read_text(encoding="utf-8"))
    data = json.loads((path.parents[1] / "database.json").read_text(encoding="utf-8"))
    ai = SimulatedIndustryAI(
        SampleDatabase(data["records"]),
        Identity(**scene["recognised"]),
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
