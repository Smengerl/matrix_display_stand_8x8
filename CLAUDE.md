# 8x8 Pixel Display Stand

## Exporting the print files

`print/stl`, `print/png` and `print/zsb` are generated from the Fusion design `WS2812_Single` with the
[AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to this repository. Never edit them by hand.
**Whenever something changes in Fusion that shows in a part or a picture, export again.**

With `WS2812_Single` open and active in Fusion, run from the root of this repository:

```bash
../fusion-exporter/fusion_export.py --doc WS2812_Single export --out print \
    --width 800 --height 600 --visual shaded_edges --no-render
```

Expected result: the six STL files and pictures named in `README.md` and `print/zsb/full.png`.

### Settings in the Fusion design

- The six printed bodies have a print bed face.
- **Still open** (not saved in the design yet): exclude `Box_ESP`, `frame_window` and `frame_display` from print
  (`fusion_export.py --doc WS2812_Single exclude Box_ESP frame_window frame_display --save`) and show all bodies with an
  isometric view from the front, otherwise `full.png` shows the diffuser only. Until then do not commit a new `full.png`
  and delete the three extra files. Remove this item once done.

### After the export

- Look at the pictures, then check `git diff --stat`.
- The design contains no screw components: check the screws in `README.md` against the holes.
- If an STL changed, slice it again and update weight and print time in `README.md`.
