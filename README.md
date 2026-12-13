# Tyria | 48-key Guild Wars 2 keypad

**Tyria was designed to work with an MMO mouse.** Your left hand handles ESDF movement and keypad actions. Your right thumb handles weapon skills 1 to 5. The keypad has no number row, so assign five mouse side buttons to the matching Guild Wars 2 shortcuts. Check that Dodge is also within reach.

> **Designed and built by WesBmerry.5307**  
> Thank you to **Ampersand.7153**, an experienced Guild Wars 2 player, for collaborating on the build and sharing her time and knowledge of the game.  
> This is an unofficial fan project. ArenaNet and NCSOFT have not sponsored or endorsed this keypad.

Build a one-handed ESDF controller with a Raspberry Pi Pico, Cherry MX Blue switches and a hand-wired 6 × 8 matrix. A 0.96-inch OLED shows the selected action. The dial controls PC audio, locks the keys and opens a menu for chat, emotes, mounts and websites.

**Pathfinder v2.5.2** · Wired USB · CircuitPython 10.3.1 · Windows with a US keyboard layout

[Illustrated manual (PDF)](Tyria-Manual.pdf) · [Build instructions](BUILD.md) · [Switch wiring table](wiring.csv)

**Asuran Construct R4** is the enclosure in the build photos. If you downloaded the early flat case, replace the entire case set. The R4 deck, tray and raised display mount go together. Firmware remains at v2.5.2.

![Top view of the 48-key keypad with colour-coded symbols](Keymap.png)

## Get the files

Choose **Code → Download ZIP** and extract it. Then unzip just the packages you need. The three archives keep the print parts together and preserve the exact directory structure needed on the Pico.

| Download | Contents |
|---|---|
| [Case and CAD](Case-and-CAD.zip) | Asuran Construct R4 deck, tray and display tower set. Three K2 plates, multipart STLs, fit tests and editable CAD |
| [Optional keycaps](Keycaps-48.zip) | Test cap, two-colour 48-cap plate, 48 SVG legends and parametric generator |
| [Firmware](Firmware-v2.5.2.zip) | Complete CIRCUITPY folder with editable Python, HID library, screen assets and menu data |
| [Bench test](matrix-test.py) | USB serial test for switches, dial and I2C detection. Use before fitting the lid |
| [Checksums](SHA256SUMS.txt) | SHA-256 digests for the release files |

## Build order

1. Check [parts and assembly](BUILD.md) or print pages 15–20 of the manual. Print the switch coupon and one test keycap before committing to a full plate.
2. Label switches from above. Flip the deck left to right and use the [underside diagram](Underside.png). The diode stripes face the rows. The top-view numbers differ from the raw scan indices.
3. Test all 48 positions before installing Pathfinder. Copy the contents of the extracted CIRCUITPY folder to the drive, with code.py last.
4. In GW2, back up your bindings, then configure the controls on pages 4–8 and 13. Plugging in the keypad does not change the game's settings.

## Using the dial

Turn for volume. Click to mute or unmute. Double-click to browse, turn to highlight and click to select. Double-click backs out one level. After 30 seconds the menu closes. Hold for 0.85 seconds to lock or unlock. The idle crystal can appear while the keypad is locked.

## Scope and credits

Guild Wars 2 and its associated marks and game artwork belong to their respective owners. The Adafruit HID library is included with its MIT notice in the firmware archive. No project-wide licence is assigned. The original R4 printable parts are CC BY-NC-SA. The licence excludes third-party marks and artwork. The alternative printable keycap body is newly generated and needs a physical test. Standard 1u MX caps are also suitable. No battery circuitry or receiver is required.
