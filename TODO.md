# TODO

## Ask the makerspace staff

- [ ] What line width does a cut line need? `CUT_LINE_W` in
  `scripts/draw_module_face.py` is 0.0254 mm (0.001 inch), which is a guess.
- [ ] What is the thinnest practical engraved line? We assume 0.2 mm (`ENGRAVE_LINE_W`
  in `parameters.py`). Check it on a test piece of the two-tone sheet.
- [ ] Is the color convention "color = engrave, black = cut"? The script assumes so.
- [ ] Do they prefer a gap between parts, or shared cut edges (common-line cutting)?
  The script leaves a 2 mm gap (`FACE_GAP`). Sharing edges would shorten the cut
  path by 25% for a 2 x 2 grid of PS faces, but each shared edge must be drawn once.
- [ ] What is the thickest acrylic they recommend cutting on their machines? This limits
  the fin width, since a fin is one sheet thick.

## Design choices

- [ ] Choose a fin width (`FIN_T` in `parameters.py`, 6 mm for now). Wider fins give more
  glue area, but need a thicker sheet than the 3 mm rings.
- [ ] Choose taller short fins for the less tilted rings. With 6 mm high fins, the module
  would hit the ring in 21 of the 36 tilted rings (4, 7 and 10 in layers 1, 2 and 3),
  using the placeholder tilts. The prototype ring is fine.

## Tests

- [ ] Test ways to attach modules to fins, on a few scrap modules:
  - two 5 x 1 mm neodymium discs on the fin, with thin steel on the module (try a few
    steel thicknesses)
  - flexible magnetic strip
  - double-sided acrylic tape (e.g. 3M VHB)
  - clear silicone

  For each: does a bump at the module's outer edge knock it off, does it slide or twist,
  and does it come off cleanly? Leave the tape and silicone for a few weeks first.

## Check against the real detector

- [ ] Do neighbouring PS modules alternate which sensor (macro-pixel or strip) faces
  the support? `scripts/draw_module_face.py` assumes so: it marks the fin on every
  other macro-pixel face. If not, the marks belong on all of these faces or none.
