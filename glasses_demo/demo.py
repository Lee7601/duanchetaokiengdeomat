"""A simulated sensor sends one reading to simulated glasses, which speak it.

Run from the repository root:  python glasses_demo/demo.py

The glasses are modelled on the Ray-Ban Meta (Gen 3), which has open-ear
speakers and no display. Lines marked GUESS are assumptions to confirm before
using real hardware.
"""

import random
import sys
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Reading:
    name: str
    value: float
    unit: str


class Sensor(Protocol):
    """Any device that can give one reading."""

    def read(self) -> Reading: ...


class Glasses(Protocol):
    """Any glasses that can speak a short sentence to the wearer."""

    def speak(self, text: str) -> None: ...


class SimulatedTemperatureSensor:
    # GUESS: the IoT device is a room temperature sensor reporting Celsius.
    def read(self) -> Reading:
        value = round(random.uniform(20.0, 32.0), 1)
        return Reading("Nhiệt độ phòng", value, "độ C")


class SimulatedGlasses:
    def speak(self, text: str) -> None:
        # Prints what the wearer would hear. No sound is played.
        print(f'[Loa kính] "{text}"')


def to_sentence(reading: Reading) -> str:
    # GUESS: the wearer wants to hear Vietnamese, which uses a decimal comma.
    value = f"{reading.value:.1f}".replace(".", ",")
    return f"{reading.name} là {value} {reading.unit}."


def send_reading(sensor: Sensor, glasses: Glasses) -> Reading:
    """Take one reading and speak it through the glasses."""
    # GUESS: a direct function call stands in for the real link, which would
    # probably be sensor -> phone app -> glasses. No network is used here.
    reading = sensor.read()
    glasses.speak(to_sentence(reading))
    return reading


if __name__ == "__main__":
    # Lets Vietnamese text print when Windows output is sent to a file.
    sys.stdout.reconfigure(encoding="utf-8")
    print("Bản mô phỏng: chưa kết nối cảm biến hay kính thật.")
    send_reading(SimulatedTemperatureSensor(), SimulatedGlasses())
