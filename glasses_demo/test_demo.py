import unittest

from demo import Reading, SimulatedTemperatureSensor, send_reading


class FixedSensor:
    def read(self):
        return Reading("Nhiệt độ phòng", 25.0, "độ C")


class RecordingGlasses:
    def __init__(self):
        self.spoken = []

    def speak(self, text):
        self.spoken.append(text)


class DemoTest(unittest.TestCase):
    def test_one_reading_is_spoken_by_replaceable_glasses(self):
        glasses = RecordingGlasses()
        send_reading(FixedSensor(), glasses)
        self.assertEqual(glasses.spoken, ["Nhiệt độ phòng là 25,0 độ C."])

    def test_simulated_sensor_stays_in_range(self):
        reading = SimulatedTemperatureSensor().read()
        self.assertTrue(20.0 <= reading.value <= 32.0)


if __name__ == "__main__":
    unittest.main()
