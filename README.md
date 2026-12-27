# outer_tracker_model

A half-scale physical model of the **CMS Phase-2 Outer Tracker**, to stand in a
physics department hallway as a teaching aid for new students.

The model shows the detector's internals in cross-section: positive z only, half
of phi, with the cut plane facing the hallway. The goal is something roughly
human-sized that looks impressive, built cheaply from flat sheet material and
off-the-shelf aluminum extrusion.

## Design decisions

### Scope and orientation
- **Scale:** 0.5.
- **Coverage:** z > 0 only (the interaction point out to the last endcap disk),
  and half of phi.
- **Coordinates follow CMS:** z along the beam, horizontal and parallel to the
  floor; y up; x horizontal, perpendicular to the cut face.
- **Cut plane:** x = 0, facing the hallway. The x > 0 half is built and the
  viewer stands on the x < 0 side, so the detector reads left to right: barrel
  on the left, endcap on the right. The detector's internals are the most
  visible part. (`SIDE = -1` in the script mirrors this.)
- **Approximate size:** 1.44 m along z, 1.49 m tall including a ~30 cm plinth,
  and 0.76 m deep including the feet.
- **Not in the first version:** an LED/track-display system.

### Guiding principle: "everything from flat sheet"
Structural parts and modules are cut from cheap flat sheet (plywood/MDF,
acrylic, PVC, polycarbonate). Angles that flat parts can't provide come from
small 3D-printed parts.

### Frame (T-slot aluminum extrusion)
- **Three vertical posts**, all in the cut plane:
  - z = 0
  - the barrel/endcap gap, about z = 0.60–0.656 m in the model (2020 profile
    fits this ~5 cm gap)
  - just beyond z_max
- **Top and bottom beams** at y = +r_max and y = −r_max (2040 or 3030 profile
  for stiffness over ~1.3 m).
- **Beam pipe:** a horizontal rod at r = 0 (1" tube, ideally clear). It is used
  **for centering only and carries no load.**
- **Feet:** floor rails at each post reaching back ~0.65 m behind the cut
  plane, tied together by a rear rail along z into a sled. Everything hangs
  behind the cut plane, so the feet must prevent backward tipping.
- **Bracing:** corner gussets at the post–beam joints, plus one or two
  diagonal braces. Along-z racking (the direction hallway traffic pushes) is
  the main concern. The z_max post also needs front-back bracing.
- **Hardware:** drop-in (twist-in) T-nuts, so parts can be added or moved
  without disassembly. Black anodized extrusion so the frame visually recedes.
- **Load path:** modules → rings/planks/ladders/dees → frame (posts and
  top/bottom beams).
- There are no separate bulkheads. The TB2S and TBPS attach to the frame
  independently.

### Attachment conventions
Every curved support is a "D" shape: half-annulus parts with their straight
edges on the x = 0 plane. They attach to the frame there, with angle brackets
on T-nuts. The beam pipe only keeps parts concentric.

### TB2S (outer barrel, 2S modules)
- **Half-wheels:** two of them, at z = 0 and at the barrel end, in the same
  planes as the first two posts and bolted to them. Each spans the TB2S
  radii (~34–57 cm in the model) and reaches the top and bottom beams.
- **Ladders:** flat strips running from z = 0 to the barrel end, slotted into
  the half-wheels, with module tiles on alternating faces (as in the real
  detector).
- The half-wheels also provide front-back bracing at the z = 0 and
  barrel-end posts.

### TBPS (inner barrel, PS modules): three independent layer units
Each layer is one self-contained substructure, as in the real detector:
- **Shell:** a rolled half-cylinder of clear polycarbonate or PETG (~0.75–1 mm
  sheet, cold-bent), slightly inside the layer's module radius. It runs from
  z = 0 to the barrel end and is bolted at its four corners, where its
  straight edges cross the z = 0 and barrel-end posts. Use two fasteners or a
  long bracket at each corner to resist twisting.
- **Flat section:** planks along z carrying the flat modules, ending in a flat
  half-ring.
- **Tilted section:** 12 half-rings per layer (z > 0). Each one is a thin,
  flat, laser-cut half-annulus. **3D-printed wedges** on the ring set each
  module tile's tilt angle. Spacers set the ring-to-ring z gaps.
- The rings and end connections hold the shell's shape.

### TEDD (endcap)
- 5 double-disks. At half phi, each disk is exactly one **dee**, so there are
  10 dees, with module tiles on both faces.
- **Spacers** set the gap between the two dees of each double-disk.
- The dees bolt to the top and bottom beams at their straight edges and are
  centered on the beam pipe.

### Modules (~3,300 tiles)
- Printed artwork on 2 mm PVC foam board (or a stiff laminated sheet). Print
  one sensor on the front and the other on the back, so each tile reads as a
  two-sensor module. 2 mm also roughly matches the half-scale sensor spacing.
- **Model sizes:** 2S tiles are 50 × 50 mm (10 × 10 cm at full scale); PS tiles
  are 50 × 25 mm (10 × 5 cm at full scale).
- **Cutting:** print on a grid with cut marks and cut with a guillotine or
  rotary trimmer. Print a tile ID on the back to make placement easier.
- **Colors:** PS blue, 2S red; optionally also by sensor spacing.
- **Attachment:** double-sided foam tape or glue dots (to be tested).
- **Count from the current model:** 1,427 PS + 1,861 2S = 3,288.

### Display extras (planned, details open)
- A clear front panel or low barrier to protect the model in a busy hallway.
- Teaching aids: CMS axes, an η scale, a short explanatory sign.
- Optional ghost outlines of the Inner Tracker and the outer support tube.

## Reference geometry (full scale)

These are the values in the script. Values marked PLACEHOLDER in the code are
rough and should be replaced from a tkLayout export.

| Item | Value |
|---|---|
| Barrel z_max | ~1200 mm |
| TB2S layer radii | 687, 860, 1083 mm |
| TB2S ladders (full φ) | 48, 60, 76; 12 modules per ladder for z > 0 |
| TBPS layer radii | 249.4, 371.7, 522.7 mm |
| TBPS rods / modules per tilted ring (full φ) | 18, 26, 36 |
| TBPS flat modules along a rod (both z sides) | 7, 11, 15; pitch ~45 mm |
| TBPS tilted rings | 12 per layer per z side (72 rings in total) |
| TEDD double-disk z | 1311.8, 1550.0, 1853.4, 2216.19, 2650.0 mm |
| TEDD rings | PS: 10, 10, 7, 7, 7; 2S: 5 per disk |
| Full detector module counts | 5,592 PS + 7,608 2S |

Sources:
- tkLayout layout pages: https://mersi.web.cern.ch/mersi/layouts/OT800_IT700/layout.html
  and https://mersi.web.cern.ch/mersi/layouts/OT801_IT701/layout.html
- TBPS mechanics: https://indico.cern.ch/event/287285/contributions/1640687/ (2014)
  and https://indico.cern.ch/event/775863/contributions/3416997 (2019)
- TBPS ring production: https://cms.cern/node/2280

## Software

`outer_tracker_model.py` builds the full 3D model with
[build123d](https://github.com/gumyr/build123d), a Python CAD library on the
OpenCascade kernel.

```
pip install build123d
python outer_tracker_model.py
```

It takes about 15 s and writes:
- `outer_tracker_model.step`: exact solids, colored by group (FreeCAD, Fusion,
  Onshape). About 66 MB.
- `outer_tracker_model.stl`: a mesh for quick viewing (e.g. https://3dviewer.net).

**Optional interactive viewer:** `pip install ocp_vscode`, then either open the
OCP CAD Viewer in VS Code, or run `python -m ocp_vscode` in another terminal
before running the script. If no viewer is running, the script skips that step.

Set `INCLUDE_MODULES = False` for a fast, structure-only build.

Units: detector geometry is written in **full-scale mm** and converted with
`S()`; hardware sizes (tiles, plates, extrusion) are in **model mm**.

## Next steps

1. **Prototype a tilted TBPS ring** (de-risking). Use the hardest ring: the
   outermost-z ring of layer 1, which has the steepest tilt and 9 tiles at
   half phi.
   - First cut a kerf/fit test coupon for the slot and tab fits.
   - Laser-cut the half-ring, 3D-print the tilt wedges, and make PS tiles
     from sheet.
   - Roll a short test shell (20–30 cm) and check that the ring holds it round
     and the corner brackets hold without creep.
   - **Time every step** and extrapolate to ~3,300 tiles and 36 half-rings.
2. Replace the PLACEHOLDER values (tilt angles, double-disk gap, dee radii,
   last tilted-ring z) with a tkLayout export.
3. Add the tilt wedges, spacers and brackets to the model.
4. Export the flat parts as DXF for laser cutting, and generate printable
   tile sheets.
5. Build a parts and materials list (tiles per layer, sheet area, extrusion
   cut list).
