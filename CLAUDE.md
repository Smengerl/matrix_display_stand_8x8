# 8x8 Pixel Display Stand

## Where the files come from

| Files | Source |
| ----- | ------ |
| `print/stl`, `print/png`, `print/zsb/full.png`, `print/rendering` | Fusion design `WS2812_Single`, [AutoExporter](#exporting-the-print-files) |
| `print/assembly.gif` | older animation, not in the design: there is no storyboard yet |
| `print/zsb/base.png`, `print/zsb/display.png` | left over from an earlier exporter, not regenerated and not used |
| `print/example_*` | photos and recordings |

## Exporting the print files

The files are generated with the [AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to this
repository. Never edit them by hand. **Whenever something changes in Fusion that shows in a part or a picture, export again.**

With `WS2812_Single` open and active in Fusion, run from the root of this repository:

```bash
../fusion-exporter/fusion_export.py --doc WS2812_Single export --out print \
    --width 800 --height 600 --visual shaded_edges \
    --render-width 842 --render-height 632
```

Expected result: six STL files and pictures named in `README.md`, `print/zsb/full.png` and the renderings `front`, `back`,
`base`, `display`. The renderings take a few minutes.

### Settings in the Fusion design

- The six printed parts are bodies of the root component and have a print bed face.
- Excluded from print: `frame_window` (acrylic, 73.5 x 76 x 2 mm), `_ESP32`, `_LED_Matrix` and the four screw components.
- The electronics are simplified. From data: matrix board 65.5 x 67 mm, ESP32 board 28.2 x 51.8 mm. From the printed parts: hole
  patterns and LED pitch (8.14 x 8.5 mm). Assumed: thickness of the matrix board (1 mm), heights and small components.
- Holes: M2 core holes in `Bohrung1`, M3 core holes in `Bohrung2`, `Bohrung4`, `Bohrung5`. `Bohrung6` (frame base) is a 3.4 mm
  clearance hole, so that the screw pulls the frame base against the base.
- Materials: `PLA` for the diffuser, `PETG` for all other printed parts. A new material also resets the colour.
- `frame_window` has its own appearance `Acryl schwarz getönt`. The library glass looks grey in front of the white diffuser.
- Named views (`fusion_export.py --doc WS2812_Single views`): `front`, `back`, `base` (without cover), `display` (without cover,
  acrylic, grid and diffuser). For `full.png` show everything and set the view from the front.

### After the export

- Look at the pictures, then check `git diff --stat`. A pale slanted veil over a picture is a Fusion display error:
  close the design without saving, open it again and repeat.
- An STL can differ only in how finely curves are divided (up to 0.03 mm): that is not a change.
- Compare the screws in `README.md` with the screw components: 6 x M2x4, 4 x M3x6, 2 x M3x10, 4 x M3x10 countersunk.
- If an STL changed, slice it again and update weight and print time in `README.md`.
- The design is kept read-only (limit of 10 editable documents). If you unlock it for a change, save and lock it again.
