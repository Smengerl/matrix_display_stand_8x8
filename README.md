
# 8×8 Pixel Display Stand

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

**Sixty-four pixels, one glance.** A small desk stand that turns a bare WS2812B matrix into a finished object: a crisp
pixel look behind smoked acrylic, an ESP32 hidden in the base and six parts that print without supports.

<img src="./print/gallery/hero.jpg" alt="Display stand showing battery level and grid export" width="820" />

*Rendering without the acrylic: battery at 60 % on the left, power flowing to the grid on the right.*

## Table of Contents
- [Summary](#summary)
- [Features](#features)
- [Inside](#inside)
- [In real life](#in-real-life)
- [Example Applications](#example-applications)
- [3D Printed Parts](#3d-printed-parts)
- [Bill of Materials](#bill-of-materials)
- [Wiring](#wiring)
- [Assembly Instructions](#assembly-instructions)
- [Usage Example](#usage-example-solar-and-evcc-control-display)
- [Development](#development)
- [License](#license)
- [Author](#author)

## Summary

Put it next to your monitor and let it tell you what matters without picking up a phone: is the battery full, is the sun
feeding the grid, is the car charging? The stand takes a standard 8×8 WS2812B matrix, tilts it towards you and keeps all
the electronics out of sight. ESPHome and Home Assistant work out of the box, anything else that drives WS2812B works too.

<img src="./print/example_usage.jpg" alt="The finished stand on a desk" width="820" />

## Features

- **✨ Clean look** - Smoked acrylic, diffuser and black grid turn 64 LEDs into sharp, separate pixels
- **🧩 Modular** - Held together by screws and a snap-on cover, so it can be opened again
- **🖨️ Easy to print** - Six parts, no supports, about three hours and 71 g of filament
- **💰 Budget-friendly** - Complete build for under $10 in components
- **🔌 Smart** - ESP32 with WiFi for Home Assistant and IoT projects

## Inside

Every layer has one job: the matrix makes the light, the diffuser spreads it, the grid keeps the pixels apart, the acrylic
hides it all while the display is dark, and the cover snaps on to hold the stack together.

<img src="./print/gallery/exploded.jpg" alt="Exploded view of all layers" width="820" />

| LED matrix in the frame base | ESP32 in the base | Clean back with USB-C |
| :--------: | :--------: | :--------: |
| <img src="./print/gallery/matrix.jpg" width="270" alt="LED matrix screwed into the frame base"> | <img src="./print/gallery/base.jpg" width="270" alt="Open base with ESP32, seen from below"> | <img src="./print/gallery/back.jpg" width="270" alt="Back with the USB socket"> |

## In real life

| | | |
| -------- | -------- | -------- |
| <img src="./print/example_1.jpg" width="270" alt="Printed stand, example 1"> | <img src="./print/example_2.jpg" width="270" alt="Printed stand, example 2"> | <img src="./print/example_3.jpg" width="270" alt="Printed stand, example 3"> |

## Example Applications

* Home Assistant status display
* Solar and battery monitoring (see the [usage example](#usage-example-solar-and-evcc-control-display))
* Weather, notifications and timers
* Pixel art, retro animations and music visualizer

## 3D Printed Parts 

All printable parts and preview images are located in the `print/stl/` and `print/png/` folders. Print one of each.

| Part | On the print bed | Notes | Print time | Weight |
| ---- | ---------------- | ----- | ---------- | ------ |
| `base_box.stl` | <img src="print/png/base_box.png" width="200"/> | Base box | 40 min | 18 g |
| `base_box_cover.stl` | <img src="print/png/base_box_cover.png" width="200"/> | Cover for the base | 17 min | 6.7 g |
| `display_frame_base.stl` | <img src="print/png/display_frame_base.png" width="200"/> | Frame base | 25 min | 14 g |
| `display_grid.stl` | <img src="print/png/display_grid.png" width="200"/> | Grid for diffuser - print in black | 22 min | 7.1 g |
| `display_diffusor.stl` | <img src="print/png/display_diffusor.png" width="200"/> | Display diffuser - print in translucent PLA | 52 min | 14 g |
| `display_cover.stl` | <img src="print/png/display_cover.png" width="200"/> | Display cover | 22 min | 9.5 g |
| **Total** | | | **2 h 59 min** | **71 g** |

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PLA, 15 % grid infill, no supports.

The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed). Times and weights are slicer estimates, not measured prints.

### Print Settings

- **Supports:** None required
- **Material:** PETG or PLA recommended
- **Diffuser:** Print in transparent or semi-transparent material; PLA works best for smooth surfaces and even light distribution
- **Grid:** Recommended to print in black, especially when using blackened acrylic plate

## Bill of Materials

| Unit Price | Quantity | Part Name                   | Example Link | Notes |
| ---------- | -------- | -------------------------- | ------------ | ----- |
| $5         | 1        | ESP32 Dev Module           | [AliExpress](https://de.aliexpress.com/item/1005006474308440.html) | USB-C version recommended. Board with 30 pins, about 28 × 52 mm, four holes 23 × 47.5 mm apart. Fits with or without soldered pin headers. |
| $2         | 1        | Semi-transparent Acrylic Board | [AliExpress](https://de.aliexpress.com/item/32857098929.html) | Optional. Best results with semi-transparent black acrylic (2mm thick), cut to 73 × 75.5 mm with about 5 mm corner radius (a larger radius is fine, a smaller one binds). Thinner sheets may require adhesive. |
| $2         | 1        | WS2812B 8x8 LED Matrix Module | [AliExpress](https://de.aliexpress.com/item/1005007398953448.html) | 65.5 × 67 mm with six holes for M2: two rows of three, rows 48.8 mm apart, 25.5 mm within a row. Compare before you order, there are versions with other sizes and holes. |
| < $1       | 1        | 3-pin plug connector with wires | | For example JST SM, plug and socket. See [Wiring](#wiring) |
|            | 6        | Screw M2×4 mm, cylinder head | | LED matrix to frame base. Alternative: M2×3. Not longer: the hole is 3 mm deep. |
|            | 10       | Screw M3×8 mm, button head (ISO 7380) | | All other joints: ESP32 (4), frame base (2), base cover (4). Do not use a cylinder head at the frame base, it gets too close to the LED matrix. |

All screws cut their thread into the plastic (core holes 1.9 mm for M2, 2.5 mm for M3, with a chamfer at the entry). Tighten them by hand only.

## Wiring

Three wires connect the matrix to the ESP32. Go by the labels on your boards, the order of the pads can differ between
matrix versions.

| ESP32 pin | Matrix pad | Note |
| --------- | ---------- | ---- |
| VIN (5 V from USB) | 5V | |
| GND | GND | |
| D32 (GPIO 32) | DIN | The input side, not DOUT. Pin set by `led_pin` in the firmware |

![Wiring: LED matrix, 3-pin plug connector and ESP32](./schematics/schematic.svg)

**Make the cable separable.** The matrix sits in the frame, the ESP32 in the base, and the wires are soldered on both
boards (at the ESP32 to the pins or to its pin headers). Put a 3-pin plug connector into the cable, so that you can take
the two parts of the housing apart later without unsoldering.

All 64 LEDs at full white draw far more current than the board can supply from USB. Keep the brightness low.

## Assembly Instructions

1. **Mount ESP32:** Solder the three wires with one half of the plug connector to the ESP32 first, see [Wiring](#wiring). Put the ESP32 into the base with the components towards the posts and the USB socket at the opening. Secure it using 4× M3×8mm button head screws
2. **Attach frame base:** Mount the display frame base to the base using 2× M3×8mm button head screws, from the display side. The LED matrix covers them later
3. **Install LED matrix:** 
   - Solder the other half of the plug connector to the LED matrix
   - Route the cable through the opening between the display frame base and the base
   - Plug the connector together
   - Secure the display to the display frame base using 6× M2×4mm screws
4. **Add diffuser:** Place the diffuser and insert the diffuser grid
5. **Install acrylic panel:** Cut the acrylic plate to 73 × 75.5 mm, break its edges and glue it into the display cover
6. **Final assembly:** Push the display cover onto the frame base until it snaps in on all four sides
7. **Close base:** Attach the base cover and secure with 4× M3×8mm button head screws

See the assembly animation below for visual guidance:

<img src="./print/assembly.gif" alt="Assembly animation">

## Usage Example: Solar and EVCC Control Display

One thing you can do with the display: show the state of a solar system at a glance. The left half is the charge level of
the home battery, the right half an animation for the power flow (export, import, charging, grid only). A car icon on
top shows a vehicle at the [EVCC](https://evcc.io) charger.

| Exporting solar power | Charging the home battery | Grid import while charging the car |
| --------------------- | ------------------------- | ---------------------------------- |
| <img src="./print/example_scenario_4.gif" width="220" alt="Exporting solar power"> | <img src="./print/example_scenario_3.gif" width="220" alt="Charging the home battery"> | <img src="./print/example_scenario_1.gif" width="220" alt="Grid import while charging the car"> |

It runs on ESPHome with Home Assistant: [`ha_scripts/color-matrix-display.yaml`](./ha_scripts/color-matrix-display.yaml).
All states, thresholds and the installation are described in [ha_scripts/README.md](./ha_scripts/README.md).

## Development

Contributions are welcome! Please see `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

The STL files, part pictures and renderings are exported from the Fusion design with my [AutoExporter](https://github.com/Smengerl/fusion-exporter), see `CLAUDE.md`.

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit http://creativecommons.org/licenses/by-sa/4.0/

## Author

- Simon Gerlach - [GitHub Profile](https://github.com/Smengerl)

---

**Need Help?** If something in this README is missing or unclear, please [open an issue](../../issues) so we can improve the documentation.
