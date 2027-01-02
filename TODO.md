# TODO

## Ask the makerspace staff

- [ ] What line width does a cut line need? `CUT_LINE_W` in
  `src/outer_tracker_model/laser.py` is 0.0254 mm (0.001 inch), which is a guess.
- [ ] What is the thinnest practical engraved line? We assume 0.2 mm (`ENGRAVE_LINE_W`
  in `parameters.py`). Check it on a test piece of the two-tone sheet.
- [ ] Is the color convention "color = engrave, black = cut"? The script assumes so.
- [ ] Do they prefer a gap between parts, or shared cut edges (common-line cutting)?
  The script leaves a 2 mm gap (`FACE_GAP`). Sharing edges would shorten the cut
  path by 25% for a 2 x 2 grid of PS faces, but each shared edge must be drawn once.
- [ ] What is the thickest acrylic they recommend cutting on their machines? This limits
  the fin width, since a fin is one sheet thick.
- [ ] How should we handle an engraved area that overlaps a cut? In
  `scripts/draw_tbps_tilted_half_rings.py`, the full fin mark is engraved in the same
  place where the slot for the fin tab is cut.

## Design choices

- [ ] Choose a fin width (`FIN_T` in `parameters.py`, 6 mm for now). Wider fins give more
  glue area, but need a thicker sheet than the 3 mm rings.
- [ ] Choose the fin heights of layers 2 and 3, once the real ring positions are in
  `parameters.py`. Layer 1 uses 13 and 23 mm (`FIN_HEIGHTS`), with its rings moved back 7 mm
  (`RING_SETBACK`) so the modules stay in place: nothing hits a tilted ring, and the smallest
  gap to the next ring's modules is 8.2 mm. Layers 2 and 3 are on trial with 11 and 21 mm,
  and 5 mm. With the placeholder tilts:
  - No module hits its own ring. The smallest clearance is 0.6 mm.
  - The short fin of ring 1 comes to a thin point at its inner end, 0.1 mm high, in layer 2.
    In layer 3 it can't be made: it needs at least 11.8 mm.
  - The smallest gap between a ring and the next ring's modules is 5.4 mm in layer 2 and
    0.8 mm in layer 3. With 13 mm short fins and a 7 mm setback, they collide in layer 3.
- [ ] Finalize our model of the TBPS planks (the flat section) and the half-wheel at their end.
  Problems in the 3D model now:
  - Neighboring flat modules overlap, in phi and along z, because all of them sit at the same
    radius. In phi, neighboring planks overlap too.
  - In all three layers, the tall-fin modules of tilted ring 1 pass through the half-wheel,
    whatever the fin height. They reach about 6 mm too far.

  To decide: the plank radii, width and length, which faces hold modules, and how the planks
  attach to the half-wheel. In the real detector, the planks sit in slots in the end ring and
  extend past it toward tilted ring 1, with modules on both faces. Neighboring planks appear
  to alternate between two radii. There are 18, 26 and 36 planks in layers 1, 2 and 3 (full
  phi), as in our model. Sources:
  [CERN talk, 2019](https://indico.cern.ch/event/775863/contributions/3416997/attachments/1865775/3067956/FTDM_-_Prototyping_of_tilted_Rings_and_design_of_global_structures_and_assembly_sequence_for_the_TBPS_sub-detector_of_CMS_Tracker_Upgrade.pdf),
  [Fermilab poster](https://indico.fnal.gov/event/72820/contributions/342163/attachments/200136/279055/Flat_TBPS_DPF_Poster_Copy.pdf).

## Tests

- [ ] Test ways to attach modules to fins, on a few scrap modules:
  - two 5 x 1 mm neodymium discs on the fin, with thin steel on the module (try a few
    steel thicknesses)
  - flexible magnetic strip
  - double-sided acrylic tape (e.g. 3M VHB)
  - clear silicone

  For each: does a bump at the module's outer edge knock it off, does it slide or twist,
  and does it come off cleanly? Leave the tape and silicone for a few weeks first.
- [ ] Test both ways to engrave the fin marks on the half-ring, full and outline, with the
  physical fins. `scripts/draw_tbps_tilted_half_rings.py` draws full by default, and
  `--fin outline` draws the other. Does the fin sit flat in the slot, and does the glue
  hold as well on the engraved surface?

## Check against the real detector

- [ ] Do neighbouring PS modules alternate which sensor (macro-pixel or strip) faces
  the support? `scripts/draw_module_face.py` assumes so: it marks the fin on every
  other macro-pixel face. If not, the marks belong on all of these faces or none.
- [ ] Read about the phi granularity of the tilted modules within one TBPS layer. Are the
  12 rings identical in phi? Our model assumes so, which means one half-ring drawing
  per layer.
