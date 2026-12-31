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
  visible part. (`SIDE = -1` in `parameters.py` mirrors this.)
- **Approximate size:** 1.44 m along z, 1.49 m tall including a ~30 cm plinth,
  and 0.76 m deep including the feet.
- **Not in the first version:** an LED/track-display system.

### Guiding principle: "everything from flat sheet"
Structural parts and modules are cut from flat sheet, mostly on a laser
cutter. Angles are cut into the plane of flat parts (see the TBPS fins), so the
build needs **no 3D printing**: laser cutter, drill and hand tools only.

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
- **Shell:** a rolled half-cylinder of clear polycarbonate (0.5 mm for layer
  1, 0.75–1 mm for layers 2–3, cold-bent; acrylic would crack at these radii),
  slightly inside the layer's module radius. Polycarbonate must not go on the
  laser, so holes are drilled through a laser-cut drilling template. Rings
  attach to the shell with small machine screws (or VHB tape for the
  prototype). It runs from
  z = 0 to the barrel end and is bolted at its four corners, where its
  straight edges cross the z = 0 and barrel-end posts. Use two fasteners or a
  long bracket at each corner to resist twisting.
- **Flat section:** planks along z carrying the flat modules, ending in a flat
  half-ring.
- **Tilted section:** 12 half-rings per layer (z > 0). Each one is a flat,
  laser-cut half-annulus of 3 mm cast acrylic. Spacers set the ring-to-ring z
  gaps.
- **Fins hold the tilted modules.** A fin is a small flat laser-cut piece (3 mm
  cast acrylic) standing perpendicular to the ring in the r-z plane. Its top
  edge is cut at the module's tilt angle (the angle lies in the plane of the
  sheet, so the laser cuts it exactly). A tab on the fin's bottom drops into a
  laser-cut slot in the ring, which sets its position; a drop of acrylic
  solvent cement fixes it. The module is glued onto the angled edge.
- **All modules sit on the ring face toward the interaction point** (the −z
  face), so a particle from the IP reaches the module before the support.
  Neighbouring modules overlap in φ, so fins **alternate between a short and a
  tall height** (6 mm and 16 mm from ring face to module centre in the
  prototype); neighbours then sit at different distances and clear each other.
  A fin is one sheet thick in φ, so fins never collide even where modules
  overlap.
- Count: one fin per tilted module, 12 × (9 + 13 + 18) = 480 for the model. If
  thin modules droop on a single fin edge, use two fins per module.
- The rings and end connections hold the shell's shape.

### TEDD (endcap)
- 5 double-disks. At half phi, each disk is exactly one **dee**, so there are
  10 dees, with module tiles on both faces.
- **Spacers** set the gap between the two dees of each double-disk.
- The dees bolt to the top and bottom beams at their straight edges and are
  centered on the beam pipe.

### Modules (~3,300)
- **Every module is identical in construction**; no special "hero" modules.
- **Two sheets glued together** (two sensor layers). The seam between them
  shows the double layer; no spacers needed.
- **Material:** two-tone laser-engraving acrylic (e.g. Rowmark LaserMax-type
  sign stock): a thin coloured cap over a white core. Laser engraving removes
  the cap, so the pattern shows white. 2S red, PS blue. Each sheet is engraved
  on its outward face.
- **Thickness:** 0.6 mm sheets, so a module is 1.2 mm thick; about 9–10 kg
  for all modules. Before buying, confirm the product is laser-*cuttable* (not just
  engravable) and bonds with acrylic solvent cement (else CA glue), and check
  stiffness on the fins. Avoid ABS stock: it shouldn't be laser-cut.
- **Pattern** (exaggerated so it's visible from ~1 m):
  - Strips at 1 mm pitch, in two rows separated by a break (as on the real
    sensors). 2S: 2 × 48 strips per sensor; PS-s: 2 × 48.
  - PS macro-pixels: 1 mm pitch × 8 rows (≈1 × 2.9 mm), 384 per sensor.
  - 1 mm unpatterned border at the edges.
  - Open choice: engrave thin lines between elements ("gaps") or the elements
    themselves ("strips"); compare on a test coupon.
- **Model sizes:** 2S modules 50 × 50 mm (10 × 10 cm full scale); PS modules
  50 × 25 mm (10 × 5 cm full scale).
- **Production:** engrave the pattern and cut the module outlines in the same
  laser job. A 2 × 3 ft sheet holds roughly 370–430 PS-sized pieces (~190
  two-layer PS modules); the TBPS (738 modules) needs ~4 sheets. Time a test
  sheet first; the macro-pixel faces will probably dominate engraving time.
- **Placement:** the laser **scores** (vector-engraves) module outlines and IDs
  onto flat supports (dees, ladders, planks) in the same job that cuts them, so
  every outline is in exactly the right place.
- **Count from the current model:** 1,427 PS + 1,861 2S = 3,288.

### Display extras (planned, details open)
- A clear front panel or low barrier to protect the model in a busy hallway.
- Teaching aids: CMS axes, an η scale, a short explanatory sign.
- Optional ghost outlines of the Inner Tracker and the outer support tube.

## Fabrication and materials

- **Laser cutter:** UCSD Makerspace Laser Cutter Studio (Epilog lasers:
  three 2 × 3 ft beds, one 2 × 4 ft). They are computer-controlled: cut and
  score lines come from vector files (usually chosen by line colour), raster
  engraving from filled areas. Ask staff for their file conventions and
  allowed materials. TBPS half-rings fit the 2 × 3 ft beds; dees and TB2S
  half-wheels (~1.1 × 0.55 m) fit only the 2 × 4 ft bed, just barely.
- **Never laser-cut PVC** (chlorine gas) or polycarbonate (burns/yellows).
- **Half-rings and fins:** 3 mm cast acrylic (cuts cleanly, engraves frosty
  white; extruded acrylic engraves poorly). Snug slots, then solvent cement;
  acrylic cracks under tight press fits.
- **Terminology:** *scoring* / *vector engraving* traces outlines (fast);
  *raster engraving* fills areas line by line (slow). *Test coupons* are small
  cheap pieces that test one process (kerf, fit, bend).

## Reference geometry (full scale)

These are the values in `parameters.py`. Values marked PLACEHOLDER in the code are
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

`scripts/build_detector.py` builds the full 3D model with
[build123d](https://github.com/gumyr/build123d), a Python CAD library on the
OpenCascade kernel.

```
pip install -e .
python scripts/build_detector.py
```

Run the scripts from the repo root. This one takes about 15 s and writes:
- `output/outer_tracker_model.step`: exact solids, colored by group (FreeCAD, Fusion,
  Onshape). About 66 MB.
- `output/outer_tracker_model.stl`: a mesh for quick viewing (e.g. https://3dviewer.net).

**Optional interactive viewer** (installed with the package): run
`python -m ocp_viewer` in another terminal, and open http://127.0.0.1:3939 in a
browser; then run any script and the model appears there. (The VS Code OCP CAD
Viewer, `ocp_vscode`, also works as a fallback.) If no viewer is running, the
scripts skip that step.

Set `INCLUDE_MODULES = False` for a fast, structure-only build.

All detector parameters, and hardware sizes used by more than one script, are in
`src/outer_tracker_model/parameters.py`. Other hardware sizes are at the top of
each script.

Units: detector geometry is written in **full-scale mm** and converted with
`S()`; hardware sizes (tiles, plates, extrusion) are in **model mm**.

Other scripts (same install, same outputs pattern):
- `scripts/build_tilted_ring.py`: the layer-1 outermost-z tilted half-ring prototype
  (tilt ≈ 78°), with slots, all 9 fins (alternating heights) and all 9 modules
  on the IP-facing face, plus a short shell section. Runs a clearance check
  over all 9 positions (neighbouring modules, fins vs. neighbours); it passes
  with 0.6 mm sheets. Constants at the top (`FACE`, `FIN_HEIGHTS`,
  slot clearance, ...).
- `scripts/build_module_2s.py`, `scripts/build_module_ps.py`: one module each, built from two-tone sheets
  with the engraved strip / macro-pixel pattern. Pattern sizes, cap
  thickness, `ENGRAVE` mode and (PS) `STRIPS_ON_TOP` are constants at the top.

The main model draws modules as plain tiles and has no clearance check;
the fins are only in `scripts/build_tilted_ring.py` so far.

## Next steps

1. **Cut files for the tilted-ring prototype:** export the half-ring (with fin
   slots) and the 9 fins from `scripts/build_tilted_ring.py` as a flat DXF/SVG for the
   Epilog, plus the 18 module pieces with the engraved pattern and outlines.
2. **Prototype the ring** (de-risking), with the outermost-z ring of layer 1:
   - Cut a kerf/fit coupon first for the slot–tab fit, and engraving coupons
     ("gaps" vs "strips", engraving settings) on the chosen two-tone sheet.
   - Cut the ring, fins and modules; roll a short (20–30 cm) polycarbonate shell
     section and attach the ring.
   - Check fin stiffness with thin modules (one vs. two fins per module).
   - **Time every step**, including engraving a dense macro-pixel patch, and
     extrapolate to the full build (~3,300 modules, 36 half-rings, 480 fins).
3. Bring the main model up to date: fins on the tilted
   rings, and a clearance check for the TB2S and TEDD, where neighbouring
   modules also overlap in φ.
4. Replace the PLACEHOLDER values (tilt angles, double-disk gap, dee radii,
   last tilted-ring z) with a tkLayout export.
5. Export cut files for all flat parts (with scored module outlines and IDs),
   and build a parts and materials list (sheets, extrusion cut list,
   hardware).
