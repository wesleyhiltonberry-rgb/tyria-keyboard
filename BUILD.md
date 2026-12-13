# Building Tyria v2.5.2

**Tyria was designed to work with an MMO mouse.** Your left hand handles ESDF movement and keypad actions. Your right thumb handles weapon skills 1 to 5. The keypad has no number row, so assign five mouse side buttons to the matching Guild Wars 2 shortcuts. Check that Dodge is also within reach.

Use this guide with the [illustrated manual](Tyria-Manual.pdf). Pages 2–3 show the player view. Pages 15–20 are the bench reference. The keyboard is powered and connected over the Pico's USB port. The display and encoder boards mount separately. No custom PCB, wireless link, I/O expander or external supply is needed.

## 1. Gather parts

| Qty | Part | Check before ordering |
|---:|---|---|
| 1 | Raspberry Pi Pico, RP2040 | Original Micro-USB model. A bare board leaves more space than upright headers |
| 48 | Cherry MX Blue switches | Plate mount. Buy extras if possible |
| 48 | 1N4148 switching diodes | Axial through-hole, one per key. The black band marks the cathode |
| 48 | 1u keycaps | MX cross sockets, up to 18.2 mm across. Use uniform caps or the optional print files |
| 1 | 0.96-inch OLED | SSD1306, 128 × 64, four-pin I2C, 3.3 V compatible. Check the actual pin order and mounting holes |
| 1 | KY-040 | 3.3 V compatible rotary encoder module with push switch, shaft nut, washer and matching knob |
| 1 | USB data cable | Match the Pico and test the rear opening |
| 1 set | Prints | R4 deck, tray, OLED tower, bezel and dial plate |
| 7 | Self-tapping screws | M2.5 x 8 mm for deck to tray |
| 4 + 4 + 2 | OLED fasteners | Short M1.6 for PCB, M2 x 6 mm for tower and M2 x 5 mm for bezel |
| 2 | Encoder plate fasteners | M2 × 5 mm |
| As needed | Assembly supplies | Fine insulated hookup wire in several colours, solder, flux, heat-shrink, cable ties, nonconductive Pico supports, optional rubber feet and filament |

Screw lengths are starting points. Measure pilot depth, module thickness and clearance first. Have a small screwdriver, soldering station with stand, ventilation, eye protection, flush cutters, tweezers, wire strippers, caliper and multimeter with diode mode. Disconnect the USB lead before soldering or adjusting wiring.

## 2. Print the Asuran Construct R4 case

**Asuran Construct R4** is the enclosure in the build photos. If you downloaded the early flat case, replace the entire case set. The R4 deck, tray and raised display mount go together. Firmware remains at v2.5.2.

Unzip **Case-and-CAD.zip**. Use the three saved Creality K2 projects in **plates/**. Print all three once at 100% scale in millimetres. The projects use a 0.4 mm nozzle and 0.20 mm layers. Choose your own printer, verify materials and supports, then slice locally. No G-code is supplied.

1. Start with the switch, Pico port and optional wordmark coupons in **tests/**. Verify switch latching, the actual board and cable, and the lettering in the slicer preview. Try 0.16 mm layers and Arachne walls for fine lettering.
2. **01-R4-Deck.3mf** goes underside down, relief up. Match the four parts to black, grey, green and red. The fourth part retains its original White-Wordmark name but prints red in the photographed build.
3. **02-R4-Tray.3mf** goes flat floor down. Allow at least 205 x 201 mm plus clearance for the brim and prime tower. Check the rear USB bridge and keep the screw pilots clear.
4. **03-R4-OLED-Tower-Bezel-KY040.3mf** includes three objects. Print the tower foot down, the bezel display face down and the dial plate face down. Check the sloped shoulder for supports. Keep the wire channel and pilots clear.
5. **STL alternative.** In **stl/** select all files with one matching prefix at a time and import as one multipart object. Keep their shared origin. The deck has four parts, the tray two, the tower two, the bezel three and the KY040 plate one. Never auto-arrange individual colour pieces. For the painted dial pattern and exact colours use the saved third plate.
6. **USB fit.** The tray accepts a 51 x 21 mm Pico-format board with 11.4 x 47 mm mounting centres and a centred rear opening of 14.4 x 7.4 mm. Test the plug and BOOTSEL access. The original Pico uses Micro-USB. For an external USB-C connection on that board, allow room for a panel adapter and internal data lead.
7. **Assembly.** Route the OLED wires through the 45-degree tower. Secure its foot from below the deck with four M2 x 6 mm screws. Use four short M1.6 screws for the display PCB and two M2 x 5 mm screws for the bezel from the front. Fit the encoder with its nut and two M2 x 5 mm plate screws. After testing, close the tray with seven M2.5 x 8 mm screws. Check pilot depths before tightening.

The saved plates are the reference for the final print. The editable design in **cad/** predates slicer adjustments to the tower and colour painting. Keep Wordmark.wkt alongside construct_case.py and gw2_v2.py. Run python construct_case.py in a separate working folder with NumPy, Shapely, manifold3d and trimesh installed.

### Keycaps

Use standard uniform 1u MX caps or extract **Keycaps-48.zip**. These are newly generated flat bodies with the current symbols. Test test-45.3mf on a spare switch first. The stem is an untested fit. Never force it. The alternative body is 17.8 mm wide, with a nominal 1.30 × 4.20 mm cross slot in each axis. If necessary tune slot and span in generate.py and re-export.

Import Tyria-48.3mf as one multipart object. The two materials share the same origin. Assign dark filament to bodies and a contrasting light colour to inlays. Keep the faces down, sockets up. At 0.20 mm first and subsequent layer height, the inlays are three layers deep. Preview the first layer and check the purge area. Label each cap before removing it. In the slicer, count 1–8 from low X to high X in the highest Y row, then 9–16 in the row below and so on. Use the numbered map on page 2 to install them. The engraving ZIP is sorted by top-view key number.

For caps, run generate.py next to legends.zip. Work in a copy as the generators write their output alongside the source.

## 3. Label the matrix before soldering

Insert each switch from the top until its clips seat. Orient contacts consistently where possible, including the two angled thumb switches. Number each position on removable tape using page 2. Flip the deck left to right without moving the top edge toward you. The OLED now sits at upper right. Confirm the two angled keys are on the left.

![Underside, showing the numbered switches and their electrical row and column](Underside.png)

Use [wiring.csv](wiring.csv) for a lookup by key number. CAD positions label the drawing only. They are not electrical row/column addresses. Each cell below is a top-view key number. GPIO labels are on the edges.

| Row | C1 GP8 | C2 GP9 | C3 GP10 | C4 GP11 | C5 GP12 | C6 GP21 | C7 GP26 | C8 GP27 |
|---|---|---|---|---|---|---|---|---|
| R1 GP2 | 4 | 3 | 2 | 1 | 8 | 7 | 6 | 5 |
| R2 GP3 | 12 | 11 | 10 | 9 | 16 | 15 | 14 | 13 |
| R3 GP4 | 20 | 19 | 18 | 17 | 24 | 23 | 22 | 21 |
| R4 GP5 | 28 | 27 | 26 | 25 | 32 | 31 | 30 | 29 |
| R5 GP6 | 36 | 35 | 34 | 33 | 40 | 39 | 38 | 37 |
| R6 GP7 | 44 | 43 | 42 | 41 | 48 | 47 | 46 | 45 |

Pico physical pin numbers with the component side facing you and USB at the top:

* Rows R1–R6 use GP2, GP3, GP4, GP5, GP6, GP7 on pins 4, 5, 6, 7, 9, 10.
* Columns C1–C8 use GP8, GP9, GP10, GP11, GP12, GP21, GP26, GP27 on pins 11, 12, 14, 15, 16, 27, 31, 32.

### Make one connection, then repeat it

1. Find the two electrical switch contacts. Confirm they close on a press with a meter. Either can be the column side. Keep each bare switch contact isolated from the case hardware.
2. Solder the **plain, unbanded diode lead** to one contact. The **striped cathode** goes to the common row wire. Support the lead with pliers when bending. Keep heat away from the glass body. Trim and insulate exposed runs.
3. Connect the other switch contact directly to its column bus. For example, key 1 is C4 on GP11 through the switch and diode to R1 on GP2. Key 45 is C8 on GP27 to R6 on GP7.
4. Join eight banded leads per row and six switch contacts per column. Use one colour per bus type. Label both ends, insulate every crossover and keep the seven screw posts clear. There are 14 separate bus wires. None go to GND or supply.
5. Before soldering to the Pico, test each switch in diode mode. Red probe on column, black on row, press the switch to get a forward reading. Reverse the probes or release the key and expect an open path. Test for accidental continuity between adjacent buses.
6. Connect each labelled wire to its GPIO. The firmware uses columns_to_anodes=True. Changing the diode direction or using straight numerical order within each row will break the mapping.

## 4. Connect the modules

| Module | Pin | Pico GPIO or rail | Physical pin |
|---|---|---|---|
| OLED | SDA | GP0 | 1 |
| OLED | SCL | GP1 | 2 |
| OLED | GND | GND | 3 |
| OLED | VCC | 3V3 OUT | 36 |
| KY-040 | CLK | GP28 | 34 |
| KY-040 | DT | GP14 | 19 |
| KY-040 | SW | GP15 | 20 |
| KY-040 | GND | GND | 18 |
| KY-040 | + | 3V3 OUT | 36, shared with OLED |

The original keypad uses GP22 (pin 29) driven high specifically for low-current encoder pull-ups. For this rebuild use the 3.3 V rail for + and leave GP22 unconnected. Do not connect GP22 to the supply rail. The firmware still drives it high. Use modules with 3.3 V logic and pull-ups. Never apply 5 V to GPIO. Follow the labels rather than a photograph because module pin order varies.

Mount the display and encoder as in section 2. Check wire slack and insulate the Pico before closing the tray.

## 5. Install and check

1. Extract **Firmware-v2.5.2.zip** on the PC. The included HID binaries target CircuitPython 10. The original runs 10.3.1. Get the matching [Pico UF2](https://circuitpython.org/board/raspberry_pi_pico/). Back up any existing CIRCUITPY files.
2. With USB unplugged, hold BOOTSEL, connect a data cable and release when RPI-RP2 appears. Drop the UF2 onto RPI-RP2. Wait for the new CIRCUITPY drive. Skip the UF2 step if the correct runtime is already present.
3. For bench testing, copy encoder_inputs.py from the extracted CIRCUITPY folder to the root of the board. Then copy [matrix-test.py](matrix-test.py) there as code.py. This test sends no keyboard reports. Connect a serial terminal to the Pico USB serial port at 115200 baud. Use Ctrl+D in the REPL to restart if needed. The display may remain blank during this test.
4. The test reports 0x3c or 0x3d for the OLED. Press each physical switch once. Confirm one DOWN and UP for the expected key, the correct GP pair, 48 distinct keys and an empty held list after release. Turn the dial both ways and check the count changes. Push and release it. The test does not change system audio.
5. Copy the **contents** of the extracted CIRCUITPY folder to the board root, keeping the lib folder intact. Copy code.py last to replace the test. Confirm CIRCUITPY/code.py and CIRCUITPY/lib/adafruit_hid/keyboard.mpy exist. Avoid nesting two CIRCUITPY folders. Wait for writes to complete and eject before disconnecting.
6. Reconnect without BOOTSEL. Expect the startup animation and idle crystal. Test E, S, D and F in a blank text editor. Verify volume, mute and double-click navigation. Hold the dial to lock. After ten seconds the crystal returns, but pressing a switch should only show the lock. Hold again to unlock. Test the menu timeout of 30 seconds.
7. Disconnect power, route the wires, close the tray without pinching insulation and tighten screws gradually. Confirm all caps move independently. Reconnect. Configure GW2 from pages 4–8 and 13. The firmware uses Windows Run for websites and assumes US keyboard layout with Caps Lock off.

## 6. Troubleshooting

| Symptom | Check |
|---|---|
| Power but no drive | Try a known data cable, direct USB port and BOOTSEL. RPI-RP2 accepts UF2, CIRCUITPY accepts Python files. |
| One key dead | Check the two actual contacts, diode band direction, joint quality and key number. |
| Whole group dead or swapped | Trace the shared bus to the physical Pico pin. Compare the scan index with wiring.csv. |
| Unwanted combinations | Look for a solder bridge, missing diode or a bare column touching a row. Test three corners of a rectangle in the serial test. |
| Blank screen | Check GP0/GP1, 3V3, GND and the detected address. This release uses SSD1306, 128 × 64. Confirm all binary artwork files are in the root. |
| Reversed knob | Verify CLK and DT. Change CLOCKWISE_SIGN in code.py to -1 if necessary. Check ENCODER_DIVISOR if the count per click is wrong. |
| HID import error | Use the complete lib folder and matching major CircuitPython release. Read the serial traceback. |
| Keys suppressed | Exit the menu or unlock. Confirm the test file has been replaced with Pathfinder code.py. |

## Hardware references

[Pico pinout](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf) · [CircuitPython KeyMatrix](https://docs.circuitpython.org/en/latest/shared-bindings/keypad/) · [1N4148 polarity](https://www.vishay.com/docs/81857/1n4148.pdf) · [Adafruit HID](https://github.com/adafruit/Adafruit_CircuitPython_HID)
