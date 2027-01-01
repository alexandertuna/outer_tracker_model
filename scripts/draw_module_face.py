"""
Fill a page with PS macro-pixel faces and another with PS strip faces, as svgs for
the laser cutter.

Colored filled shapes are engraved, and black outlines are cut. The engraved lines
are the gaps between pixels (or strips), which keep the coloured cap. Every other
face also shows where its fin is glued on.

Run:     python scripts/draw_module_face.py   (from the repo root)
         add --page-size WIDTH HEIGHT to change the page
         add --fin outline to engrave only the outline of the fin face
Outputs: output/ps_macro_pixel_face.svg, output/ps_strip_face.svg
All sizes are MODEL mm (half scale), and 1 svg unit = 1 mm.
"""
import argparse
import math

import drawsvg as draw

from outer_tracker_model.parameters import (
    EDGE_MARGIN, ENGRAVE_LINE_W, FIN_HALF_LEN, FIN_T, PS_LONG, PS_PHI,
    PS_PIXEL_PITCH, PS_PIXEL_ROWS, PS_STRIP_PITCH, PS_STRIP_ROW_GAP, TBPS_R,
    TBPS_TILT_ZMAX,
)

PIXEL_OUTPUT = "output/ps_macro_pixel_face.svg"
STRIP_OUTPUT = "output/ps_strip_face.svg"
DEFAULT_PAGE_SIZE = (106.0, 56.0)        # width, height: fits 2 x 2 faces
FACE_GAP = 2.0           # PLACEHOLDER: space between neighbouring cut outlines
FIN_MARGIN = 0.5         # PLACEHOLDER: fin mark extends this far past the fin on each side
PIXEL_FIN_PARITY = 1     # fin marks go on faces where (row + col) % 2 equals this
STRIP_FIN_PARITY = 0     # the opposite of the pixel faces
PAGE_MARGIN = 2.0        # blank border, so the cut line is not on the page edge

# Makerspace convention (to be confirmed with staff): color = engrave, black = cut.
# Module colors follow the CMS TDR: blue for PS, red for 2S.
PS_ENGRAVE_COLOR = "#0000ff"
SS_ENGRAVE_COLOR = "#ff0000"             # for the 2S faces, not drawn yet
CUT_COLOR = "#000000"
CUT_LINE_W = 0.0254      # PLACEHOLDER: 0.001 inch "hairline"


def main():
    args = parse_args()
    # Neighbouring modules are flipped, so a module's fin mark is on its pixel face or
    # its strip face. The two checkerboards are opposite: the faces at the same place on
    # the two pages make one module.
    draw_page(PIXEL_OUTPUT, macro_pixel_grid, PIXEL_FIN_PARITY, args.page_size, args.fin)
    draw_page(STRIP_OUTPUT, strip_grid, STRIP_FIN_PARITY, args.page_size, args.fin)


def parse_args():
    parser = argparse.ArgumentParser(description="Fill pages with PS module faces.")
    parser.add_argument("--page-size", type=float, nargs=2, metavar=("WIDTH", "HEIGHT"),
                        default=DEFAULT_PAGE_SIZE,
                        help="page size in mm (default: %(default)s)")
    parser.add_argument("--fin", choices=["outline", "full"], default="full",
                        help="how to engrave the fin face (default: %(default)s)")
    return parser.parse_args()


def draw_page(output, pattern, fin_parity, page_size, fin_style):
    """
    Save a page filled with faces engraved with pattern(). Faces where
    (row + col) % 2 == fin_parity also get a fin mark.
    """
    page_w, page_h = page_size
    n_cols = n_faces_that_fit(page_w, PS_PHI)
    n_rows = n_faces_that_fit(page_h, PS_LONG)
    drawing = blank_page(page_w, page_h)
    for row in range(n_rows):
        for col in range(n_cols):
            x = PAGE_MARGIN + col * (PS_PHI + FACE_GAP)
            y = PAGE_MARGIN + row * (PS_LONG + FACE_GAP)
            face = module_face(pattern, x, y)
            if (row + col) % 2 == fin_parity:
                face.append(fin_face(fin_style))
            drawing.append(face)
    drawing.save_svg(output)
    print(f"Wrote {output}: {n_cols} x {n_rows} faces on a {page_w:g} x {page_h:g} mm page")


def n_faces_that_fit(page_length, face_length):
    """Number of faces that fit along one side of the page, with gaps and margins."""
    # n faces need only n - 1 gaps, so add one gap to the usable length.
    usable = page_length - 2 * PAGE_MARGIN + FACE_GAP
    n_faces = int(usable // (face_length + FACE_GAP))
    if n_faces < 1:
        raise ValueError(f"A {face_length:g} mm face does not fit in {page_length:g} mm")
    return n_faces


def blank_page(width, height):
    """Empty drawing whose printed size is width x height mm."""
    drawing = draw.Drawing(width, height)
    drawing.set_render_size(f"{width}mm", f"{height}mm")
    return drawing


def module_face(pattern, x, y):
    """One face, engraved pattern and cut outline, with its top left corner at (x, y)."""
    face = draw.Group(transform=f"translate({x}, {y})")
    face.append(pattern())
    face.append(cut_outline(PS_PHI, PS_LONG))
    return face


def macro_pixel_grid():
    """Engraved lines around every macro-pixel. (0, 0) is the face's top left corner."""
    n_cols = round((PS_PHI - 2 * EDGE_MARGIN) / PS_PIXEL_PITCH)
    row_pitch = (PS_LONG - 2 * EDGE_MARGIN) / PS_PIXEL_ROWS
    # Each line is centred on a pixel edge, so the grid extends past the outer
    # pixel edges by half a line width.
    start = EDGE_MARGIN - ENGRAVE_LINE_W / 2
    grid_w = n_cols * PS_PIXEL_PITCH + ENGRAVE_LINE_W
    grid_h = PS_PIXEL_ROWS * row_pitch + ENGRAVE_LINE_W

    grid = draw.Group(fill=PS_ENGRAVE_COLOR, stroke="none")
    for col in range(n_cols + 1):
        grid.append(draw.Rectangle(start + col * PS_PIXEL_PITCH, start, ENGRAVE_LINE_W, grid_h))
    for row in range(PS_PIXEL_ROWS + 1):
        grid.append(draw.Rectangle(start, start + row * row_pitch, grid_w, ENGRAVE_LINE_W))
    return grid


def strip_grid():
    """Engraved lines around every strip, and the wide break between the two rows."""
    n_strips = round((PS_PHI - 2 * EDGE_MARGIN) / PS_STRIP_PITCH)
    start = EDGE_MARGIN - ENGRAVE_LINE_W / 2
    grid_w = n_strips * PS_STRIP_PITCH + ENGRAVE_LINE_W
    grid_h = PS_LONG - 2 * EDGE_MARGIN + ENGRAVE_LINE_W

    grid = draw.Group(fill=PS_ENGRAVE_COLOR, stroke="none")
    for col in range(n_strips + 1):
        grid.append(draw.Rectangle(start + col * PS_STRIP_PITCH, start, ENGRAVE_LINE_W, grid_h))
    for y in (start, PS_LONG - EDGE_MARGIN - ENGRAVE_LINE_W / 2):
        grid.append(draw.Rectangle(start, y, grid_w, ENGRAVE_LINE_W))
    grid.append(draw.Rectangle(start, (PS_LONG - PS_STRIP_ROW_GAP) / 2, grid_w, PS_STRIP_ROW_GAP))
    return grid


def fin_face(style):
    """Engraved mark, slightly larger than the fin's top edge, where the fin is glued on."""
    # The top edge is cut at the module's tilt, so it is longer than the fin is in r.
    # This is the tilt of the prototype ring: layer 1, outermost z.
    tilt = math.atan2(TBPS_TILT_ZMAX, TBPS_R[0])
    width = FIN_T + 2 * FIN_MARGIN
    length = 2 * FIN_HALF_LEN / math.sin(tilt) + 2 * FIN_MARGIN
    left, top = (PS_PHI - width) / 2, (PS_LONG - length) / 2

    mark = draw.Group(fill=PS_ENGRAVE_COLOR, stroke="none")
    if style == "full":
        mark.append(draw.Rectangle(left, top, width, length))
        return mark
    # Outline: four filled lines, each centred on an edge, like the pixel grid
    line = ENGRAVE_LINE_W
    for x in (left, left + width):
        mark.append(draw.Rectangle(x - line / 2, top - line / 2, line, length + line))
    for y in (top, top + length):
        mark.append(draw.Rectangle(left - line / 2, y - line / 2, width + line, line))
    return mark


def cut_outline(width, height):
    """Outline of one face, to be cut."""
    return draw.Rectangle(0, 0, width, height, fill="none",
                          stroke=CUT_COLOR, stroke_width=CUT_LINE_W)


if __name__ == "__main__":
    main()
