"""
Draw a tilted TBPS half-ring, as an svg for the laser cutter.

Colored filled shapes are engraved, and black outlines are cut. Each fin gets a cut slot
for its tab, and an engraved mark showing where the foot of the fin stands.

For now this draws one ring: the prototype of scripts/build_tilted_ring.py (layer 1,
outermost z).

Run:     python scripts/draw_tbps_tilted_half_rings.py   (from the repo root)
         add --page-size WIDTH HEIGHT to change the page
         add --fin outline to engrave only the outline of the fin's foot
Output:  output/tbps_tilted_half_ring.svg
All sizes are MODEL mm (half scale), and 1 svg unit = 1 mm.
"""
import argparse

import drawsvg as draw

from outer_tracker_model.laser import CUT_COLOR, CUT_LINE_W, PS_ENGRAVE_COLOR, blank_page
from outer_tracker_model.parameters import (
    ENGRAVE_LINE_W, FIN_HALF_LEN, FIN_MARGIN, FIN_T, RING_HALF_WIDTH, S, SHELL_GAP,
    SLOT_CLEAR, TAB_HALF_LEN, TBPS_R, TBPS_RODS_FULL_PHI,
)
from outer_tracker_model.shapes import half_phi_angles

OUTPUT_DIR = "output"
PROTOTYPE_LAYER = 0                      # index into the TBPS lists: layer 1
DEFAULT_PAGE_SIZE = (150.0, 294.0)       # width, height: fits the layer 1 half-ring
PAGE_MARGIN = 2.0                        # blank border, so the cut line is not on the page edge


def main():
    args = parse_args()
    page_w, page_h = args.page_size
    drawing = blank_page(page_w, page_h)
    drawing.append(half_ring(PROTOTYPE_LAYER, args.fin, page_w, page_h))
    output = f"{OUTPUT_DIR}/tbps_tilted_half_ring.svg"
    drawing.save_svg(output)
    print(f"Wrote {output}: one layer {PROTOTYPE_LAYER + 1} half-ring "
          f"on a {page_w:g} x {page_h:g} mm page")


def parse_args():
    parser = argparse.ArgumentParser(description="Draw a tilted TBPS half-ring.")
    parser.add_argument("--page-size", type=float, nargs=2, metavar=("WIDTH", "HEIGHT"),
                        default=DEFAULT_PAGE_SIZE,
                        help="page size in mm (default: %(default)s)")
    parser.add_argument("--fin", choices=["outline", "full"], default="full",
                        help="how to engrave the foot of the fin (default: %(default)s)")
    return parser.parse_args()


def half_ring(layer, fin_style, page_w, page_h):
    """One half-ring with its fin marks and slots, in the top left corner of the page."""
    r_module = S(TBPS_R[layer])
    r_in, r_out = r_module - SHELL_GAP, r_module + RING_HALF_WIDTH
    if r_out + 2 * PAGE_MARGIN > page_w or 2 * r_out + 2 * PAGE_MARGIN > page_h:
        raise ValueError(f"A {r_out:g} x {2 * r_out:g} mm half-ring does not fit "
                         f"on a {page_w:g} x {page_h:g} mm page")

    # The group's origin is the beam line, on the straight edge of the half-ring.
    ring = draw.Group(transform=f"translate({PAGE_MARGIN}, {PAGE_MARGIN + r_out})")
    for phi in half_phi_angles(TBPS_RODS_FULL_PHI[layer]):
        # svg y points down, so a positive phi is a negative svg rotation
        fin = draw.Group(transform=f"rotate({-phi:g}) translate({r_module:g}, 0)")
        fin.append(fin_mark(fin_style))
        fin.append(fin_slot())
        ring.append(fin)
    ring.append(ring_outline(r_in, r_out))       # last, so that the slots are cut first
    return ring


def fin_mark(style):
    """Engraved mark, slightly larger than the foot of the fin. (0, 0) is its centre, x is r."""
    length = 2 * (FIN_HALF_LEN + FIN_MARGIN)
    width = FIN_T + 2 * FIN_MARGIN
    mark = draw.Group(fill=PS_ENGRAVE_COLOR, stroke="none")
    if style == "full":
        mark.append(draw.Rectangle(-length / 2, -width / 2, length, width))
        return mark
    # Outline: four filled lines, each centred on an edge
    line = ENGRAVE_LINE_W
    for x in (-length / 2, length / 2):
        mark.append(draw.Rectangle(x - line / 2, -(width + line) / 2, line, width + line))
    for y in (-width / 2, width / 2):
        mark.append(draw.Rectangle(-(length + line) / 2, y - line / 2, length + line, line))
    return mark


def fin_slot():
    """Cut slot for the tab of the fin. (0, 0) is its centre, x is r."""
    length = 2 * (TAB_HALF_LEN + SLOT_CLEAR)
    width = FIN_T + 2 * SLOT_CLEAR
    return draw.Rectangle(-length / 2, -width / 2, length, width, fill="none",
                          stroke=CUT_COLOR, stroke_width=CUT_LINE_W)


def ring_outline(r_in, r_out):
    """Outline of the half-ring (x > 0), to be cut. (0, 0) is the beam line."""
    outline = draw.Path(fill="none", stroke=CUT_COLOR, stroke_width=CUT_LINE_W)
    outline.M(0, -r_out).A(r_out, r_out, 0, 0, 1, 0, r_out)
    outline.L(0, r_in).A(r_in, r_in, 0, 0, 0, 0, -r_in).Z()
    return outline


if __name__ == "__main__":
    main()
