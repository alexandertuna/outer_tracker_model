# Design conversation record

A chronological record of the chat (Dec 19–29, 2026) in which the
outer_tracker_model design was worked out, between Alex and Claude. Alex's
messages are given close to how he wrote them; Claude's replies are condensed
to their substance. Ideas that were later dropped are kept here so the
reasoning is traceable, and marked as dropped. **README.md has the current
decisions; where this record and README.md disagree, README.md wins.**

---

## 1. The goal

**Alex:** Wants to build a scale model of the CMS Phase-2 Outer Tracker and
stage it in his physics department hallway, because he constantly re-explains
the detector to new students. Pretty big, maybe 0.5 scale; full z-range but only
half the phi range for a cross-section. Shouldn't cost a fortune.

**Claude:** At 0.5 scale the full-z, half-phi model would be ~2.65 m long,
~1.2 m wide, ~0.6 m deep, with ~6,600 modules. Brainstormed: wall mounting with
the cut face flat to the wall, a T-slot spine with plywood/acrylic bulkheads,
dees for the endcap, ladders for TB2S, 3D-printed brackets for the tilted TBPS
rings, printed tiles for modules, generating geometry from tkLayout, an
addressable-LED "stub" display, doing one fully populated hero wedge, and a
small-scale prototype first. Rough budget $1–3k.

## 2. Narrowing the scope

**Alex:** Wants it roughly human-sized; keep half scale but **only positive z**
(halves the effort, loses little of the physics message). Likes building
everything (including sensors) from flat material bought in big cheap sheets.
Rejects wall mounting with the cut face against the wall: **the detector's guts
should be the most visible part.** Likes dees for the endcap. Loves the LED idea
but it's **too far from a minimum product; skip for now.**

**Claude:** z > 0 gives ~1.33 m length, ~0.56 m radius, ~3,300 modules. Floated
standing it upright (beam vertical) and 2 mm PVC tiles printed on both faces;
total materials well under $1k.

## 3. Orientation and the frame

**Alex:** **The z-axis should be parallel to the floor, as in CMS.** Proposed a
spine: vertical rods at z = 0 and z = z_max, a horizontal rod at r = 0 (the beam
pipe), extra horizontal rods at x = 0, y = ±r_max; the vertical rods need feet.
Asked what a "half-wheel" is.

**Claude:** A half-wheel is a flat half-annulus plate with slots holding the TB2S
ladders. Proposed that every curved support be a "D" with its straight edge on
the x = 0 cut plane, bolting to the frame there. Noted the center of mass sits
behind the frame plane, so feet must reach back (or form a sled), and the beam
pipe should only center things, not carry load.

**Alex:** Agreed on ±r_max. Proposed **a third vertical rod near the
barrel/endcap transition** against mid-span sag. Checked terminology:
half-wheels span a wide radial range, half-rings a narrow one.

**Claude:** Confirmed (half-wheel: TB2S, ~34–54 cm in the model; half-ring: one
ring of tilted TBPS modules, a few cm wide; dee: ~11–55 cm). The barrel ends at
z ≈ 1.20 m and the first disk is at ~1.31 m: a ~5 cm gap at half scale, where a
2–2.5 cm rod fits without hiding modules.

## 4. Joining parts to the frame

**Alex:** His idea so far: flat rods with right-angle brackets, which needs
holes in parts and rods.

**Claude:** Options: T-slot aluminum extrusion with T-nuts and angle brackets
(no holes in rods, adjustable along z), notched parts on round rods with shaft
collars, laser-cut tab-and-slot plywood beams, 3D-printed clips.

**Alex:** Hadn't realized extrusion is so affordable; **loves the aluminum
profiles: off the shelf, versatile, sturdy.**

**Claude:** Tips: 2020 for posts, 2040/3030 for the long beams, drop-in T-nuts,
cut-to-length services, black anodized.

## 5. How the TBPS is supported

**Alex:** How do the TBPS flat and tilted modules connect to the frame? Only via
the beam pipe?

**Claude:** Not the beam pipe. Suggested full-height bulkheads at z = 0 and the
barrel end, planks for the flat section, and tie rods with spacers through the
tilted rings. *(Bulkheads later dropped.)*

**Alex:** How are the tilted rings mounted in the real CMS detector?

**Claude:** In the real design each TBPS layer is a separate unit (a central
flat section plus two tilted sections, joined by longitudinal profiles that
also carry services). Tilted rings are 5 mm carbon-fiber/foam sandwich plates
holding the modules at their tilt. Suggested: build each layer as its own cage,
with flat laser-cut half-rings.

**Alex:** Likes **each TBPS layer as a single unified substructure.** TDR
pictures suggest one thin pipe per layer that carries the planks and rings. A
**half-pipe per layer, attached to the vertical rods,** with clear plastic.

**Claude:** Good fit: each shell spans exactly between the z = 0 and barrel-end
posts and bolts at four corners. Suggested **rolling thin clear polycarbonate
sheet** instead of buying and splitting acrylic tube.

**Alex:** **"Everything from a flat sheet" is a very good mantra.** Plan for
rolled sheet. Asked for a full parts list, a word for "cheap tests of potential
problem items", and proposed **prototyping a tilted TBPS ring first.**

**Claude:** Gave the list (frame, TB2S, TBPS units, TEDD with double-disk
spacers, modules, plus protection/teaching extras). Terms: *de-risking*,
*risk-reduction prototype*, *test coupons*. Prototype suggestions: hardest ring
(layer 1, outermost z, steepest tilt, 9 modules), a kerf/fit coupon first, time
every step, test a short shell section with the ring.

**Alex:** **Bulkheads aren't needed: the TB2S half-wheels and TBPS half-pipes
can attach to the frame independently.**

**Claude:** Agreed. Watch two things: the shell corners resisting twist (two
fasteners or a long bracket per corner), and frame racking.

**Alex:** What's racking, and which direction to resist?

**Claude:** A rectangle shearing into a parallelogram. Along z (the direction
hallway traffic pushes) is the main concern; corrected an earlier claim, since
the half-wheels don't resist that direction. Use corner gussets and diagonals;
the z_max post needs front-back bracing too.

**Alex:** **One or two diagonal supports in the frame.**

## 6. First 3D model

**Alex:** Wants a 3D model for future cutting and for visualization; asked for
a preferred Python library and a simple script.

**Claude:** Chose **build123d** (OpenCascade-based; STEP/STL now, DXF later).
Wrote the model script: frame, TB2S, three TBPS layer units, 10 dees, all ~3,288
tiles, exported STEP/STL. Several values are PLACEHOLDERs pending a tkLayout
export.

**Alex:** Hit an error from the `ocp_vscode` viewer (no port).

**Claude:** The viewer wasn't running. Use the VS Code OCP CAD Viewer extension
or run `python -m ocp_vscode` first. Made the script skip the viewer
gracefully.

**Alex:** Asked for README.md / CLAUDE.md summarizing final decisions only, and
for the script to be named `outer_tracker_model.py` to match the repo.

**Claude:** Wrote both, renamed the script, added a .gitignore for STEP/STL.

**Alex:** The detector reads right to left (barrel to the right of the endcap
when facing the open face). **Wants the endcap to the right of the barrel,
i.e. build the x > 0 half.**

**Claude:** Confirmed the geometry (viewer facing −x sees −z on the right).
Added `SIDE = +1` (x > 0 built, viewer at x < 0); updated the docs.

## 7. Modules: double layer and pattern

**Alex:** Two wishes: (1) each module made of **two pieces of thin material
glued together** to emphasize the double layer; (2) **print strips and
macro-pixels**, exaggerated ~10× in the precise direction (his math: ~55 strips
for 2S, similar for PS, ~83 macro-pixels instead of 8,333). Worried about ink
for O(1000) modules. **Doesn't want a hero module: every module identical.**
How to print, other than card stock in a printer?

**Claude:** The 2S/PS strip math checks out (two rows of strips per sensor).
The macro-pixel area math works, but 15 mm pixels don't fit the 25 mm module
length; suggested **1 × ~3 mm pixels, 50 × 8 rows.** Element count doesn't
cost anything; ink is about area coverage (~13 m² of faces, fine with a laser
printer). Agreed on no hero modules. Proposed spacer strips for a visible gap
*(dropped)*. Printing options: laser printer on card stock, sticker vinyl on
styrene, sign-shop UV flatbed printing, laser engraving.

**Alex:** **Two glued sheets are fine without spacers;** the seam shows. Asked
whether laser printers are common.

**Claude:** Very common in offices and universities (no makerspace needed);
check card-stock limits and clear big jobs.

**Alex:** Only black/gray is needed, so no color printer. Does the UCSD
Makerspace laser cutter engrave?

**Claude:** Yes: Epilog machines, three 2 × 3 ft beds and one 2 × 4 ft. Dees and
TB2S half-wheels fit only the 2 × 4 ft bed. Never laser-cut PVC; polycarbonate
cuts badly.

**Alex:** Could the laser **engrave module outlines on the supports** to guide
placement? Is the Epilog computer-controlled?

**Claude:** *Scoring* (vector engraving) traces outlines fast; *raster
engraving* fills areas slowly. Score outlines and IDs in the same job as the
cut. Yes, it's a CNC laser driven from vector files, so the Python model can
generate the cut files directly.

## 8. Attaching tilted modules: wedges → fins

**Alex:** Not excited about 3D-printing many wedges. Proposed a peg/post with
an angled end cut from a rod. Noted that dropping wedges would mean nothing is
3D-printed.

**Claude:** 480 wedges would be needed. A laser can't cut an angle on a rod
end. Instead: a **fin**, a flat laser-cut piece in the r-z plane, with its top
edge cut at the tilt angle and a tab that drops into a slot in the ring. **No 3D
printing at all.**

**Alex:** Likes the fin. Asked for `tbps_prototype.py` showing some fins and
modules, and flagged that **neighbouring φ modules overlap at small r unless
offset in z.**

**Claude:** Built it with modules on alternating ring faces; zero collisions
across all 9 positions.

**Alex:** Alternating faces is reasonable but less cool. **Wants all modules on
the same face, with alternating fin sizes.** Also a teaching point: a particle
shouldn't pass through the support first.

**Claude:** Put all modules on the **IP-facing (−z) face** (on the +z face the
ring would be in front). Fins alternate 6 mm / 16 mm; the tall one must be at
least ~10 mm. Zero collisions.

**Alex:** Asked for all fins and modules in the script; done.

## 9. Materials

**Alex:** Clear acrylic (6 or 3 mm?) for half-ring and fins. The shell doesn't
need laser cutting; would 1 mm acrylic bend? Asked for a recap of module
material options.

**Claude:** **3 mm cast acrylic** for ring and fins, with snug slots and
solvent cement. Shell: **polycarbonate, not acrylic** (acrylic cracks at these
radii): 0.5 mm for layer 1, 0.75–1 mm for layers 2–3; drill holes through a
laser-cut template; attach rings with small screws or VHB tape. Module options
recapped, plus laser-compatible synthetic paper.

**Alex:** How many tilted modules fit on a 2 × 3 ft sheet?

**Claude:** ~370–430 PS-sized pieces (~190 two-layer modules); one layer-1 ring
needs 18 pieces.

**Alex:** Leaning toward laser-engraving the pattern; will time a full sheet.
What fraction of the TBPS fits on one sheet?

**Claude:** 738 TBPS modules in the model ≈ 1,480 pieces: one sheet ≈ 26%,
about 4 sheets. Macro-pixel faces will likely dominate engraving time.

**Alex:** 1–1.5 mm blue/red acrylic isn't off the shelf; 3 mm is the thinnest
standard. Thinner engravable options?

**Claude:** **Two-tone laser-engraving plastic** (sign/award stock): a coloured
cap over a white core; engraving reveals the core. Rowmark LaserMax (acrylic)
comes in 1/32", 1/16", 1/8"; ultra-thin flexible products ~0.5–0.66 mm also
exist. Engraving depth is tiny, so it's fast.

**Alex:** Was the acrylic suggestion because modules are both engraved and cut?
An Amazon two-tone product is ABS.

**Claude:** Yes (clean cutting, laser-safe, solvent-welds to acrylic fins).
ABS is fine to engrave but shouldn't be laser-cut; some makerspaces ban it.
Prefer acrylic-based stock.

**Alex:** Agreed on **1 mm strips** and **8 segments for PS macro-pixels** as a
starting point. Asked for `module2S.py` and `modulePS.py` with tunable
constants.

**Claude:** Wrote both (two-tone sheets, engraved outward faces, "gaps" vs
"strips" engraving modes, 1 mm unpatterned border: 2 × 48 strips, 384 pixels).

**Alex:** 1/16" (1.6 mm) two-tone is cheaper and more available. Problems with
two 1.6 mm pieces?

**Claude:** No real problem: the tilted ring still clears with 6/16 mm fins (and
down to 10 mm). Weight ≈ 25 kg for all modules. The main model needs updating to
the real thickness, plus a clearance check for TB2S/TEDD.

**Alex:** 25 kg is in the gray zone; will look at **0.025" (0.6 mm) two-tone**
options.

**Claude:** ~9–10 kg. Check stiffness on the fins (consider two fins per
module), and that the product is laser-cuttable and solvent-bondable.

## 10. Handoff

**Alex:** Moving to Claude Code to iterate on the CNC code; asked for this
record. README.md and CLAUDE.md were brought up to date with everything above.
