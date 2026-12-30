# 8x8 Pixel Display Stand

## Where the files come from

| Files | Source |
| ----- | ------ |
| `print/stl`, `print/png`, `print/zsb`, `print/rendering` | Fusion design `WS2812_Single`, [AutoExporter](#exporting-the-print-files) |
| `print/gallery` (pictures in the README) | Fusion design `WS2812_Single`, [`print/render_gallery.py`](#gallery-renderings) |
| `schematics/schematic.svg` | written by `python3 schematics/schematic.py`: change the wiring there |
| `print/assembly.gif` | Fusion design `WS2812_Single`, storyboard `Montage` in the workspace *Animation*, [video](#assembly-animation) |
| `print/example_*` | photos and recordings |

## Assembly animation

`print/assembly.gif` is the storyboard `Montage` of the design `WS2812_Single` (20 s), published as a video and converted to GIF.
It follows the assembly steps in `README.md`: if a step changes there, change the storyboard too.

1. Open `WS2812_Single`, switch to the workspace *Animation* and activate the storyboard `Montage`.
2. Switch view recording **on** (*View*), otherwise the video ignores the camera moves. While it is on, do not zoom, pan or
   orbit: each move is recorded.
3. *Publish > Publish Video*: current storyboard, 800 x 600. Save as MP4 on the computer, outside this repository.
4. Convert it from the root of this repository, with the path of the video instead of `stand.mp4`:

   ```bash
   ffmpeg -y -i stand.mp4 -vf "fps=10,split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 print/assembly.gif
   ```

5. Close the design without saving.

## Exporting the print files

The files are generated with the [AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to this
repository. Never edit them by hand. **Whenever something changes in Fusion that shows in a part or a picture, export again.**

With `WS2812_Single` open and active in Fusion, run from the root of this repository:

```bash
../fusion-exporter/fusion_export.py --doc WS2812_Single export --out print \
    --width 800 --height 600 --visual shaded_edges \
    --render-width 842 --render-height 632
```

Expected result: six STL files and pictures named in `README.md`, `print/zsb/full.png`, `base.png`, `display.png` and the renderings `front`, `back`,
`base`, `display`. The renderings take a few minutes.

### Settings in the Fusion design

- Two assemblies: `base` (`base_box`, `_ESP32`, `base_box_cover`, 8 x M3) and `display` (`display_frame_base`, `_LED_Matrix`,
  `display_diffusor`, `display_grid`, `frame_window`, `display_cover`, 6 x M2, 2 x M3). Each becomes a picture in `print/zsb`.
- Each of the six printed parts is a component of its own with one body and no children, and has a print bed face. Screws and
  electronics are siblings of the parts inside the assembly, never children: otherwise the exporter takes the part for an
  assembly and the screws show in its picture. The storyboard can only move components, not bodies of the root component.
- Excluded from print: `frame_window` (acrylic, 73 x 75.5 x 2 mm, `Acryl_Spiel`), `_ESP32`, `_LED_Matrix` and the two screw components.
- The electronics are simplified. From data: matrix board 65.5 x 67 mm, ESP32 board 28.2 x 51.8 mm. From the printed parts: hole
  patterns and LED pitch (8.14 x 8.5 mm). Assumed: thickness of the matrix board (1 mm), heights and small components.
- Holes: M2 holes in `Bohrung1`, M3 core holes in `Bohrung2`, `Bohrung4`, `Bohrung5`. `Bohrung6` (frame base) is a 3.4 mm
  clearance hole, so that the screw pulls the frame base against the base.
- Snap fit: two bumps per side in `display_cover` (`Rastnoppe_links`/`_rechts`/`_oben`/`_unten`, two profiles each,
  12 mm wide, 0.85 mm high, 45° flanks, centred 22 mm either side of the middle) click into `Rastnut_*` in
  `display_frame_base` (0.8 mm deep), 0.65 mm engagement. The cover is printed and fits, but with one 30 mm bump per side
  (0.5 mm engagement) it held too weakly. The present snaps are not test printed. Play between cover and frame
  base: 0.2 mm per side (`d51` in `Skizze2`). The inner fillet of the cover (`d171`, 0.2 mm) must stay small, a larger one
  presses on the acrylic. Between the acrylic and the front wall of the cover are 0.2 mm (`d57` in `Extrusion7`, depth in
  `d53`/`d55`): without this play the snaps do not engage. The stack of window, diffuser and grid sits 1.5 mm in front of the
  frame base, as measured on the printed stand.
- Screws: two types, `_Cylinder head screw M2x4` and `_Button head screw M3x8` (own model). M2 core holes 1.9 mm (`Bohrung1`, `Fase_M2`, 1.8 mm was too tight), M3 core holes chamfered (`Fase_M3_*`). The counterbore in
  the base cover (`Bohrung7`) is flat, 6.4 mm wide and 3 mm deep.
- Materials: `PLA` for the diffuser, `PETG` for all other printed parts. A new material also resets the colour: the four housing parts
  have the appearance `PETG dunkelgrau`.
- `frame_window` has its own appearance `Acryl schwarz getönt`. The library glass looks grey in front of the white diffuser.
- Named views (`fusion_export.py --doc WS2812_Single views`): `front`, `back`, `base` (without the base cover and its screws), `display` (without cover,
  acrylic, grid and diffuser). For `full.png` show everything and set the view from the front.

### After the export

- Look at the pictures, then check `git diff --stat`. A pale slanted veil over a picture is a Fusion display error:
  close the design without saving, open it again and repeat.
- An STL can differ only in how finely curves are divided (up to 0.03 mm): that is not a change.
- Compare the screws in `README.md` with the screw components: 6 x M2x4 and 10 x M3x8 button head.
- If an STL changed, slice it again and update weight and print time in `README.md`.
- The design is kept read-only (limit of 10 editable documents). If you unlock it for a change, save and lock it again.

### Changing the snaps

After a change to a `Rast*` sketch or feature run `design.computeAll()` and check the bumps on all sides: the incremental
recompute has cut bumps off and once left the cover with a volume of 0. `computeAll()` resets the appearances of the
electronics bodies and the M2 screw to steel: set them back before saving, then check the renderings.

## Gallery renderings

`print/render_gallery.py` renders the README pictures with Fusion's local renderer (a few minutes at 1600 x 1200). Run it
after a change that shows: open `WS2812_Single` read-only and without unsaved changes, run the script in Fusion (MCP or
*Scripts and Add-Ins*), then close the design **without saving**. Motif, camera angles and exploded offsets are at the top
of the script and in it. `print/rendering` still comes from the AutoExporter and is not shown in the README.

## Fusion archive

`print/fusion_export.f3d` is the complete design `WS2812_Single` including the storyboard. It has no linked parts, so Fusion offers *f3d* instead of *f3z*. Save the design first, wait until the
upload is finished, then *File > Export*, type *f3d*, on the computer. Do not switch to another design until the file is there.
