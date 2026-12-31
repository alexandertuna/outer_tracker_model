# TODO

## Ask the makerspace staff

- [ ] What line width does a cut line need? `CUT_LINE_W` in
  `scripts/draw_module_face.py` is 0.0254 mm (0.001 inch), which is a guess.
- [ ] Is the color convention "color = engrave, black = cut"? The script assumes so.
- [ ] Do they prefer a gap between parts, or shared cut edges (common-line cutting)?
  The script leaves a 2 mm gap (`FACE_GAP`). Sharing edges would shorten the cut
  path by 25% for a 2 x 2 grid of PS faces, but each shared edge must be drawn once.
