"""Tyria USB keypad bench test. Save as code.py on CIRCUITPY. No HID reports."""
import board
import busio
import keypad
import digitalio
import time
from encoder_inputs import Encoder

# Only for the original low-current KY-040 pull-up supply. Leave unused on rail builds.
power = digitalio.DigitalInOut(board.GP22)
power.switch_to_output(value=True)
rows = (2,3,4,5,6,7)
cols = (8,9,10,11,12,21,26,27)
def pins(nums):
    return tuple(getattr(board, "GP%d" % n) for n in nums)

matrix = keypad.KeyMatrix(row_pins=pins(rows), column_pins=pins(cols),
                          columns_to_anodes=True, interval=0.005,
                          debounce_threshold=3, max_events=96)
switch = keypad.Keys((board.GP15,), value_when_pressed=False, pull=True,
                     interval=0.005, debounce_threshold=3)
try:
    dial = Encoder(board.GP28, board.GP14, divisor=2)
    last = dial.position
except Exception as err:
    print("Encoder setup:", err)
    dial = None

def scan():
    try:
        with busio.I2C(board.GP1, board.GP0, frequency=100000) as bus:
            if bus.try_lock():
                try:
                    return ", ".join(hex(i) for i in bus.scan()) or "none"
                finally:
                    bus.unlock()
    except Exception as err:
        return str(err)
    return "busy"

devices = scan()
seen = set()
down = set()
report = -10
while True:
    now = time.monotonic()
    if now - report > 6:
        report = now
        print("I2C at boot:", devices, " Expected 0x3c or 0x3d. Tested:", len(seen), "/48. Held:", sorted(down))
    if matrix.events.overflowed:
        print("Overflow. Release keys and restart the test.")
        matrix.events.clear()
        down.clear()
        matrix.reset()
    e = matrix.events.get()
    if e:
        r, c = divmod(e.key_number, 8)
        n = (e.key_number ^ 3) + 1
        if e.pressed:
            down.add(n)
            seen.add(n)
        elif n in down:
            down.remove(n)
        print("Key %02d R%d C%d GP%d GP%d" % (n,r+1,c+1,rows[r],cols[c]),
              "DOWN" if e.pressed else "UP")
    e = switch.events.get()
    if e:
        print("Dial button", "DOWN" if e.pressed else "UP")
    if dial is not None and dial.position != last:
        last = dial.position
        print("Dial position", last)
    time.sleep(0.001)
