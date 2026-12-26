import contextlib
import io
import unittest
from datetime import datetime

from demo import Reading, SimulatedGlasses, SimulatedTemperatureSensor, send_reading


class FixedSensor:
    def read(self):
        return Reading("Room temperature", 25.0, "C", datetime(2026, 1, 2, 3, 4, 5))


class RecordingGlasses:
    def __init__(self):
        self.frames = []

    def show(self, lines):
        self.frames.append(lines)


class DemoTest(unittest.TestCase):
    def test_one_reading_reaches_replaceable_glasses(self):
        glasses = RecordingGlasses()
        send_reading(FixedSensor(), glasses)
        self.assertEqual(
            glasses.frames, [["Room temperature", "25.0 C", "at 03:04:05"]]
        )

    def test_simulated_sensor_stays_in_range(self):
        reading = SimulatedTemperatureSensor().read()
        self.assertTrue(20.0 <= reading.value <= 32.0)

    def test_simulated_glasses_cut_text_that_does_not_fit(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            SimulatedGlasses().show(["x" * 100] * 10)
        rows = output.getvalue().splitlines()
        self.assertEqual(len(rows), SimulatedGlasses.HEIGHT + 2)
        self.assertEqual({len(row) for row in rows}, {SimulatedGlasses.WIDTH + 4})


if __name__ == "__main__":
    unittest.main()
