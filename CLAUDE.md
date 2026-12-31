# CLAUDE.md

Context for AI agents working in this repo. Read README.md first: it records
the design decisions, which are settled unless the user says otherwise.

## Project
A half-scale physical model of the CMS Phase-2 Outer Tracker (z > 0, half
phi) for a physics department hallway. The owner, Alex, is a particle
physicist and CMS member, so detector terminology (TBPS, TB2S, TEDD, PS/2S
modules, stubs, tkLayout) needs no explaining.

## Conventions
- **Coordinates are CMS:** z along the beam (horizontal), y up. The cut plane
  is x = 0; the built half is x > 0 and the viewer stands at x < 0, so the
  barrel is on the viewer's left and the endcap on the right (`SIDE = +1`).
- **Units:** detector geometry in full-scale mm, converted with `S()` (SCALE =
  0.5). Hardware sizes (tile thickness, plates, extrusion) in model mm.
- Mark guessed numbers with `PLACEHOLDER` comments. Prefer real values from
  tkLayout or CMS documents, and cite where they came from.
- **Design principle:** "everything from flat sheet." Prefer flat parts cut on
  a laser cutter (UCSD Makerspace Epilogs: 2 × 3 ft and 2 × 4 ft beds). Put
  angles in the plane of a flat part (like the TBPS fins). No 3D printing.
- Never plan to laser-cut PVC, polycarbonate or ABS.
- Curved supports are half-annuli ("D" shapes) with their straight edges on
  x = 0, where they attach to the frame. The beam pipe only does centering.
- The LED/track display is deferred; don't add it unless asked.

## Terminology
- **Half-wheel:** a TB2S support plate spanning all three TB2S radii, holding
  ladders.
- **Half-ring:** a thin flat plate for one ring of tilted TBPS modules.
- **Dee:** one TEDD disk at half phi.
- **Shell:** the rolled polycarbonate half-cylinder that unifies a TBPS layer.
- **Fin:** a flat acrylic piece in the r-z plane, tabbed into a slot in a tilted
  half-ring, whose angled top edge holds one module at its tilt. Fins alternate
  short/tall so overlapping neighbours clear; all modules on the IP-facing face.
- **Module:** two glued sheets of two-tone engraving acrylic, engraved with
  exaggerated strips (1 mm pitch, two rows) or macro-pixels (1 mm × 8 rows).

## Code
- Dont run `git commit` or `git push`. Alex will always handle that.
- `src/outer_tracker_model/parameters.py`: all detector parameters, plus
  hardware sizes used by more than one script. Other hardware sizes stay at the
  top of the script that uses them.
- `src/outer_tracker_model/shapes.py`: geometry helpers used by more than one script.
- `scripts/build_detector.py`: build123d model; exports STEP and STL to `output/`. Runs in
  about 15 s with modules, much faster with `INCLUDE_MODULES = False`. Still
  draws modules as plain tiles and doesn't yet include fins.
- `scripts/build_tilted_ring.py`: one tilted half-ring with slots, fins and modules, plus a
  clearance check. `scripts/build_module_2s.py`, `scripts/build_module_ps.py`: single engraved modules.
- `docs/design_conversation.md`: the chronological record of the design conversation that led
  here. README.md has the decisions; this file has the reasoning.
- When changing geometry, rerun the script and check the module count and
  overall size it prints. Look at the result (STL, or the standalone `ocp_viewer` the user runs) before
  reporting success.
- Don't commit the generated STEP/STL files (the STEP is ~66 MB).

## Current priorities
See "Next steps" in README.md. The immediate one is the tilted-ring
prototype: laser cut files (DXF/SVG) for the half-ring with slots, the 9 fins,
and the 18 engraved module pieces. Ask the user for the makerspace's file
conventions (line colours/widths for cut vs. score vs. raster) before
finalizing the export format.
