# Simulated glasses and sensor demo

A pretend sensor takes one room temperature reading and shows it on a pretend
glasses display. Nothing real is connected, and the temperature is made up.

*Tiếng Việt: cảm biến giả lập gửi một số đo nhiệt độ phòng đến màn hình kính
giả lập. Không cần thiết bị thật.*

## Run it

You need Python 3.9 or newer and nothing else. From the repository root:

```bash
python glasses_demo/demo.py
```

On Mac or Linux, use `python3` if `python` is not found. You should see something
like this:

```text
Simulated demo: no real sensor or glasses are connected.
+--------------------------+
|     Room temperature     |
|          25.3 C          |
|       at 14:05:09        |
+--------------------------+
```

To run the tests: `python glasses_demo/test_demo.py`

## Guesses to confirm

| Topic | What the demo assumes | What we need to know |
| --- | --- | --- |
| Glasses | Text only, 3 lines of 24 characters | Which model, and does it let other programs show text? |
| Device | One room temperature sensor, in Celsius | Which sensor or IoT device? |
| Protocol | A direct function call, with no network | Bluetooth, Wi-Fi, MQTT or something else? |

## Using real devices later

In `demo.py`, write a class with a `read()` method for the real sensor and one
with a `show(lines)` method for the real glasses. Pass them to `send_reading`
in place of the simulated ones.
