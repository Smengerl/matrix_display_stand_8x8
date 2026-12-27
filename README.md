
# 8×8 Pixel Display Stand

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

<img src="./print/example_usage.jpg" alt="8x8 LED matrix display stand on a desk" width="480" />

## Table of Contents
- [Summary](#summary)
- [Features](#features)
- [Example Applications](#example-applications)
- [3D Printed Parts](#3d-printed-parts)
- [Bill of Materials](#bill-of-materials)
- [Hardware Requirements](#hardware-requirements)
- [Assembly Instructions](#assembly-instructions)
- [Usage Example](#usage-example-solar-and-evcc-control-display)
- [Development](#development)
- [License](#license)
- [Author](#author)

## Summary
This project provides a clean, professional-looking stand for standard 8x8 WS2812B LED matrices. The modular design features a stable base, integrated ESP32 housing, and a diffuser system for optimal light distribution. Perfect for Home Assistant displays, pixel art, notifications, or custom visualizations.


## Features

- **✨ Clean aesthetics** - Semi-transparent acrylic cover plus a modular diffuser and grid system create a sleek look with retro pixel optics
- **💰 Budget-friendly** - Complete build for under $10 in components
- **🔌 Smart integration** - ESP32-based with WiFi for Home Assistant and IoT applications
- **🎨 Versatile display** - Status displays, notifications, pixel art, weather info or custom animations
- **🛠️ Easy assembly** - Desktop stand that prints without supports, built with common hardware; works with standard 8x8 WS2812B LED matrices

## Example Applications

* Home Assistant status display
* Solar/battery monitoring
* Weather display
* Notifications
* Pixel art animations
* Retro game displays
* Music visualizer

| Example | Rendering |
| --------- | --------- | 
| <img src="./print/example_usage.jpg" width="300" alt="Example usage"> | <img src="./print/rendering/front.png" width="300" alt="Rendering"> | 


| Perspective 1 | Perspective 2 | Perspective 3 |
| -------- | -------- | -------- |
| <img src="./print/example_1.jpg" width="300" alt="Example 1"> | <img src="./print/example_2.jpg" width="300" alt="Example 2"> | <img src="./print/example_3.jpg" width="300" alt="Example 3"> |

| LED matrix in the frame base | ESP32 in the base (seen from below) | Back |
| -------- | -------- | -------- |
| <img src="./print/rendering/display.png" width="300" alt="LED matrix without cover, grid and diffuser"> | <img src="./print/rendering/base.png" width="300" alt="Open base with ESP32"> | <img src="./print/rendering/back.png" width="300" alt="Back"> |



## 3D Printed Parts 

All printable parts and preview images are located in the `print/stl/` and `print/png/` folders.

| Filename | Thumbnail | Notes |
| -------- | --------  | ----- | 
| `base_box.stl`| <img src="./print/png/base_box.png" width="300"/> | Base box |
| `base_box_cover.stl`| <img src="./print/png/base_box_cover.png" width="300"/> | Cover for the base |
| `display_cover.stl` | <img src="./print/png/display_cover.png" width="300"/> | Display cover |
| `display_diffusor.stl` | <img src="./print/png/display_diffusor.png" width="300"/> | Display diffuser - print in translucent PLA |
| `display_frame_base.stl` | <img src="./print/png/display_frame_base.png" width="300"/> | Frame base |
| `display_grid.stl` | <img src="./print/png/display_grid.png" width="300"/> | Grid for diffuser - print in black |

### Print Settings

- **Supports:** None required
- **Material:** PETG or PLA recommended
- **Diffuser:** Print in transparent or semi-transparent material; PLA works best for smooth surfaces and even light distribution
- **Grid:** Recommended to print in black, especially when using blackened acrylic plate

### Print time and material

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PLA, 15 % grid infill, no supports.

The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed). Times and weights are slicer estimates, not measured prints.

**Stand**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `base_box.stl` | <img src="print/png/base_box.png" width="200"/> | 1 | as loaded | 40 min | 18 g |
| `base_box_cover.stl` | <img src="print/png/base_box_cover.png" width="200"/> | 1 | as loaded | 17 min | 6.7 g |
| `display_frame_base.stl` | <img src="print/png/display_frame_base.png" width="200"/> | 1 | as loaded | 25 min | 14 g |
| `display_grid.stl` | <img src="print/png/display_grid.png" width="200"/> | 1 | as loaded | 22 min | 7.1 g |
| `display_diffusor.stl` | <img src="print/png/display_diffusor.png" width="200"/> | 1 | as loaded | 52 min | 14 g |
| `display_cover.stl` | <img src="print/png/display_cover.png" width="200"/> | 1 | as loaded | 18 min | 7.0 g |
| **Total** | | | | **2 h 55 min** | **68 g** |

## Bill of Materials

| Unit Price | Quantity | Part Name                   | Example Link | Notes |
| ---------- | -------- | -------------------------- | ------------ | ----- |
| $5         | 1        | ESP32 Dev Module           | [AliExpress](https://de.aliexpress.com/item/1005006474308440.html) | USB-C version recommended. Board with 30 pins, about 28 × 52 mm, four holes 23 × 47.5 mm apart. **Without soldered pin headers:** they do not fit above the base cover. |
| $2         | 1        | Semi-transparent Acrylic Board | [AliExpress](https://de.aliexpress.com/item/32857098929.html) | Optional. Best results with semi-transparent black acrylic (2mm thick), cut to 73.5 × 76 mm with 4.5 mm corner radius. Thinner sheets may require adhesive. |
| $2         | 1        | WS2812B 8x8 LED Matrix Module | [AliExpress](https://de.aliexpress.com/item/1005007398953448.html) | 65.5 × 67 mm with six holes for M2: two rows of three, rows 48.8 mm apart, 25.5 mm within a row. Compare before you order, there are versions with other sizes and holes. |

## Hardware Requirements

| Quantity | Screw | Joint |
| -------- | ----- | ----- |
| 6 | M2×4 mm cylinder head | LED matrix to frame base |
| 4 | M3×6 mm cylinder head | ESP32 to base |
| 2 | M3×10 mm cylinder head | Frame base to base |
| 4 | M3×10 mm countersunk | Base cover to base |

All screws cut their thread into the plastic (core holes 1.6 mm for M2, 2.5 mm for M3). Tighten them by hand only.

## Assembly Instructions

1. **Mount ESP32:** Put the ESP32 into the base with the components towards the posts and the USB socket at the opening. Secure it using 4× M3×6mm screws
2. **Attach frame base:** Mount the display frame base to the base using 2× M3×10mm screws, from the display side. The LED matrix covers them later
3. **Install LED matrix:** 
   - Solder wires to the LED matrix
   - Route the cable through the opening between the display frame base and the base
   - Connect to the ESP32: 5V, GND and the data input (DIN) to GPIO32, as set in `ha_scripts/color-matrix-display.yaml`
   - Secure the display to the display frame base using 6× M2×4mm screws
4. **Add diffuser:** Place the diffuser and insert the diffuser grid
5. **Install acrylic panel:** Cut the acrylic plate to 73.5 × 76 mm, break its edges and glue it into the display cover
6. **Final assembly:** Place the display cover on top and optionally secure with adhesive
7. **Close base:** Attach the base cover and secure with 4× M3×10mm countersunk screws

See the assembly animation below for visual guidance:

<img src="./print/assembly.gif" alt="Assembly animation">




## Usage Example: Solar and EVCC Control Display

Example implementation for Home Assistant via ESPHome using animated GIFs to showcase the display's capabilities.

This example consolidates solar system and electric vehicle charging (EVCC) status into a single icon. It demonstrates how to implement such use cases in ESPHome and can be easily adapted for other applications.

### Features

* Home battery charge level
* Solar charging battery active (excess solar power stored in battery)
* Solar feeding to grid active (hence consider solar excess charging via EVCC)
* Battery depleted and home is now powered by grid
* Vehicle connected to EVCC charger and charging status


### Example Scenarios

The display combines the battery indicator (left side) with power flow animations (right side) and optional EV overlays:

<table>
<tr>
<th>Scenario</th>
<th>Components</th>
<th>Real Display Photo</th>
</tr>

<tr>
<td><strong>Grid import and EV charging</strong></td>
<td>
• Battery: 10%<br>
• Animation: Grid import (red)<br>
• Overlay: Car charging enabled
</td>
<td>
<img src="./print/example_scenario_1.gif" width="300" alt="Grid import with EV charging">
</td>
</tr>

<tr>
<td><strong>Solar charging home battery low</strong></td>
<td>
• Battery: 15%<br>
• Animation: Battery Charging (blue)<br>
</td>
<td>
<img src="./print/example_scenario_2.gif" width="300" alt="Solar charging home battery low">
</td>
</tr>

<tr>
<td><strong>Solar charging home battery full</strong></td>
<td>
• Battery: 95%<br>
• Animation: Battery Charging (blue)<br>
</td>
<td>
<img src="./print/example_scenario_3.gif" width="300" alt="Solar charging home battery full">
</td>
</tr>

<tr>
<td><strong>Solar power exporting to grid</strong></td>
<td>
• Battery: 100%<br>
• Animation: Grid export (blue)<br>
</td>
<td>
<img src="./print/example_scenario_4.gif" width="300" alt="Solar power exporting to grid">
</td>
</tr>

</table>



### Battery Status Indicator

The left 4 pixels of the display show the battery state of charge (SOC) with a vertical battery icon:

| SOC Range | Color | Fill Level |
|-----------|-------|------------|
| 0-10% | Empty | Empty battery outline |
| 11-25% | 🔴 Red | 1 pixel (bottom) |
| 26-40% | 🟡 Yellow | 2 pixels |
| 41-55% | ⚪ White | 3 pixels |
| 56-70% | ⚪ White | 4 pixels |
| 71-85% | ⚪ White | 5 pixels |
| 86-100% | ⚪ White | 6 pixels (full) |


### Animation overlays

The right 4 pixels of the display show different animations based on the current power flow and EVCC status. The animations are designed to be visually distinct and informative, allowing you to quickly understand the current state of your solar system and EV charging at a glance.

<table>
<tr>
<th>Mode</th>
<th>Display Animation</th>
<th>Description</th>
</tr>

<tr>
<td><strong>Solar Export</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/export.gif" alt="Export animation" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Exporting solar power to the grid<br>
<em>Triggered when: Power saldo > 100W</em>
</td>
</tr>

<tr>
<td><strong>Grid Import</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/import.gif" alt="Import animation" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Importing power from the grid<br>
<em>Triggered when: Power saldo < -100W</em>
</td>
</tr>

<tr>
<td><strong>Battery Charging</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/charging.gif" alt="Charging animation" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Charging the home battery<br>
<em>Triggered when: Battery charging power > 0W</em>
</td>
</tr>

<tr>
<td><strong>Pure Grid Power</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/grid.png" alt="Grid image" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Running on pure grid power (battery depleted)<br>
<em>Triggered when: Battery SOC ≤ 5%</em>
</td>
</tr>

<tr>
<td><strong>Offline</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/offline.gif" alt="Offline animation" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Device disconnected from Home Assistant<br>
<em>Shown when connection is lost</em>
</td>
</tr>

<tr>
<td><strong>EV Charging (Overlay)</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/car_overlay.png" alt="Car overlay" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Electric vehicle connected and charging enabled<br>
<em>Overlaid when vehicle is connected & charging enabled</em>
</td>
</tr>

<tr>
<td><strong>EV Connected (Overlay)</strong></td>
<td>
<img src="./ha_scripts/images/matrix_lowres/car_overlay_nocharge.png" alt="Car overlay no charge" style="image-rendering: pixelated; width: 100px;">
</td>
<td>
Electric vehicle connected but charging disabled<br>
<em>Overlaid when vehicle is connected but not charging</em>
</td>
</tr>

</table>

### Prerequisites

- home assistant
- ESP home


### Installation

1. Register the ESP32 with ESPHome (e.g., via ESPHome Web).
2. Rename the device to matrix-display (so that `color-matrix-display.yaml` is the .yaml of your ESP home configuration for the device)
3. Copy the contents of [./ha_scripts](./ha_scripts) to the folder `[homeassistant]/config/esphome`, replacing `color-matrix-display.yaml` and include the images subfolder.
4. Customize the entity names in the yaml according to your configuration
5. Open `color-matrix-display.yaml` in ESPHome and upload the configuration to the device.
6. Once installed, the device will appear in Home Assistant. Set up the device giving it a name 
7. The device will show up in Home Assistant under the ESPHome integration. There you can change the default brightness or see debug information




## Development

Contributions are welcome! Please see `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

The STL files, part pictures and renderings are exported from the Fusion design with my [AutoExporter](https://github.com/Smengerl/fusion-exporter), see `CLAUDE.md`.

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit http://creativecommons.org/licenses/by-sa/4.0/

## Author

- Simon Gerlach - [GitHub Profile](https://github.com/Smengerl)

---

**Need Help?** If something in this README is missing or unclear, please [open an issue](../../issues) so we can improve the documentation.
