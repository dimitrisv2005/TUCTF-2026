# Print Bait Ooh Ha Ha!

**Category:** misc
**Flag:** `TUCTF{r3DW1r3_r360117H_Pr1N7}`

A bundle of 3D-printer **G-code** files — `HSG_ENCL_v3_FINAL.gcode`, `PROJ_ELROND_v3.gcode`, `PROJ_HAILMARY_REV_15c.gcode` (plus red herrings like `3dbenchy`, `rocky`, `Wrench`). The flag isn't in the text; it's in what the nozzle would *draw*, and it's split across several of the "real-looking" project files.

## The idea

G-code is just a toolpath: `G0/G1 X.. Y.. Z.. E..` moves. If you plot the **extrusion** moves (the ones that actually lay plastic), a message printed into a layer becomes readable. Each baited project file draws one fragment of the flag off to the side of the actual part, so you have to render all of them and stitch the pieces together.

## The plot script

[`plot1.py`](plot1.py) parses the G-code, tracks `X/Y/Z/E`, and draws every extrusion segment (`G1` with increasing `E`) in black, with one image per Z layer plus an overlay of everything:

```bash
python plot1.py HSG_ENCL_v3_FINAL.gcode
python plot1.py PROJ_ELROND_v3.gcode
python plot1.py PROJ_HAILMARY_REV_15c.gcode
```

The part itself prints around `X≈0`; the hidden text is extruded further out on the bed (~`X 100–135`). Reading the overlays:

| File | Fragment | Image |
|---|---|---|
| `HSG_ENCL_v3_FINAL` | `tuctf{` | [`hsg_encl_all.png`](hsg_encl_all.png) |
| `PROJ_ELROND_v3` | `r3DW1r3_r360117` (redwire regolith) | [`elrond_all.png`](elrond_all.png) |
| `PROJ_HAILMARY_REV_15c` | `H_Pr1N7}` | [`hailmary_all.png`](hailmary_all.png) |

Concatenating the pieces (and uppercasing the `tuctf{`):

```flag
TUCTF{r3DW1r3_r360117H_Pr1N7}
```

## Lesson

G-code is a drawing. When a challenge hands you print files, render the toolpath layer by layer for **every** file — the flag here was deliberately scattered across several innocent-looking project files, extruded as text next to the real geometry.
