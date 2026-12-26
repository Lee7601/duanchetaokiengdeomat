"""A simulated sensor sends one reading to a simulated glasses display.

Run from the repository root:  python glasses_demo/demo.py

Lines marked GUESS are assumptions to confirm before using real hardware.
"""

import random
from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True)
class Reading:
    name: str
    value: float
    unit: str
    taken_at: datetime


class Sensor(Protocol):
    """Any device that can give one reading."""

    def read(self) -> Reading: ...


class GlassesDisplay(Protocol):
    """Any glasses that can show a few short lines of text."""

    def show(self, lines: list[str]) -> None: ...


class SimulatedTemperatureSensor:
    # GUESS: the IoT device is a room temperature sensor reporting Celsius.
    def read(self) -> Reading:
        value = round(random.uniform(20.0, 32.0), 1)
        return Reading("Room temperature", value, "C", datetime.now())


class SimulatedGlasses:
    # GUESS: the glasses show text only, 3 lines of 24 characters.
    WIDTH = 24
    HEIGHT = 3

    def show(self, lines: list[str]) -> None:
        # Plain ASCII, so the frame also prints on older Windows consoles.
        border = "+" + "-" * (self.WIDTH + 2) + "+"
        print(border)
        for line in lines[: self.HEIGHT]:
            print(f"| {line[: self.WIDTH]:^{self.WIDTH}} |")
        print(border)


def send_reading(sensor: Sensor, glasses: GlassesDisplay) -> Reading:
    """Take one reading and show it on the glasses."""
    # GUESS: a direct function call stands in for the real link, which could be
    # Bluetooth, Wi-Fi or MQTT. No network is used here.
    reading = sensor.read()
    glasses.show(
        [
            reading.name,
            f"{reading.value:.1f} {reading.unit}",
            f"at {reading.taken_at:%H:%M:%S}",
        ]
    )
    return reading


if __name__ == "__main__":
    print("Simulated demo: no real sensor or glasses are connected.")
    send_reading(SimulatedTemperatureSensor(), SimulatedGlasses())
