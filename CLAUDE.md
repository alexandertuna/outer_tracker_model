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
- **Design principle:** "everything from flat sheet." Prefer flat, cuttable
  parts; use 3D-printed parts only for angles or clips flat parts can't give.
- Curved supports are half-annuli ("D" shapes) with their straight edges on
  x = 0, where they attach to the frame. The beam pipe only does centering.
- The LED/track display is deferred; don't add it unless asked.

## Terminology
- **Half-wheel:** a TB2S support plate spanning all three TB2S radii, holding
  ladders.
- **Half-ring:** a thin flat plate for one ring of tilted TBPS modules.
- **Dee:** one TEDD disk at half phi.
- **Shell:** the rolled polycarbonate half-cylinder that unifies a TBPS layer.

## Code
- `outer_tracker_model.py`: build123d model; exports STEP and STL. Runs in
  about 15 s with modules, much faster with `INCLUDE_MODULES = False`.
- When changing geometry, rerun the script and check the module count and
  overall size it prints. Look at the result (STL or the OCP viewer) before
  reporting success.
- Don't commit the generated STEP/STL files (the STEP is ~66 MB).

## Current priorities
See "Next steps" in README.md. The immediate one is prototyping a tilted TBPS
ring, so code that produces cut files (DXF) and printable tile sheets for a
single ring is the most useful next contribution.
