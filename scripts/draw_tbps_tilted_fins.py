"""
Draw the fins that hold the tilted TBPS modules, as an svg for the laser cutter.

Colored filled shapes are engraved, and black outlines are cut. Each row holds the fins of
one half-ring, in order of phi. Each fin is engraved with its tilt angle, and its layer and
ring: 1-12 is layer 1, ring 12. Ring 1 is the nearest to the IP. The taller side of a fin is
its outer side.

For now this draws layer 1, the innermost. A fin is left out, and its place stays empty, if
it is so short that its module would hit the ring (see TODO.md).

The fins are cut from a sheet of thickness FIN_T, which is not the sheet of the half-rings.

Run:     python scripts/draw_tbps_tilted_fins.py   (from the repo root)
         add --page-size WIDTH HEIGHT to change the page
Output:  output/tbps_tilted_fins.svg
All sizes are MODEL mm (half scale), and 1 svg unit = 1 mm.
"""
import argparse
import math

import drawsvg as draw

from outer_tracker_model.laser import CUT_COLOR, CUT_LINE_W, PS_ENGRAVE_COLOR, blank_page
from outer_tracker_model.parameters import (
    FIN_HALF_LEN, FIN_HEIGHTS, MODULE_T, PS_LONG, RING_T, TAB_HALF_LEN, TBPS_RODS_FULL_PHI,
)
from outer_tracker_model.shapes import half_phi_angles, tilted_rings

OUTPUT_DIR = "output"
LAYER = 0                                # index into the TBPS lists: layer 1
DEFAULT_PAGE_SIZE = (164.0, 376.0)       # width, height: fits the layer 1 fins
PAGE_MARGIN = 2.0                        # blank border, so the cut line is not on the page edge
FIN_GAP = 2.0                            # PLACEHOLDER: space between neighbouring fins
TEXT_SIZE = 2.5                          # font size: digits are about 0.7 of this tall
TEXT_MARGIN = 0.8                        # from the text to the foot and the outer side of the fin
TEXT_LINE_PITCH = 2.5                    # between the bottoms of the two lines of text


def main():
    args = parse_args()
    page_w, page_h = args.page_size
    drawing = blank_page(page_w, page_h)
    for fin in layer_fins(LAYER, page_w, page_h):
        drawing.append(fin)
    output = f"{OUTPUT_DIR}/tbps_tilted_fins.svg"
    drawing.save_svg(output)
    print(f"Wrote {output}: layer {LAYER + 1} fins on a {page_w:g} x {page_h:g} mm page")


def parse_args():
    parser = argparse.ArgumentParser(description="Draw the fins of the tilted TBPS modules.")
    parser.add_argument("--page-size", type=float, nargs=2, metavar=("WIDTH", "HEIGHT"),
                        default=DEFAULT_PAGE_SIZE,
                        help="page size in mm (default: %(default)s)")
    return parser.parse_args()


def layer_fins(layer, page_w, page_h):
    """All fins of one layer, placed on the page with one row per half-ring."""
    n_fins = len(half_phi_angles(TBPS_RODS_FULL_PHI[layer]))
    column_pitch = 2 * FIN_HALF_LEN + FIN_GAP
    fin_heights = FIN_HEIGHTS[layer]
    fins = []
    row_top = PAGE_MARGIN
    for ring, (_, tilt_deg) in enumerate(tilted_rings(layer), start=1):
        tilt = math.radians(tilt_deg)
        foot_y = row_top + top_edge_height(FIN_HALF_LEN, tilt, max(fin_heights))
        n_drawn = 0
        for i in range(n_fins):
            height = fin_heights[i % len(fin_heights)]
            if module_hits_ring(tilt, height):
                continue
            x = PAGE_MARGIN + FIN_HALF_LEN + i * column_pitch
            fins.append(fin(tilt, height, f"{layer + 1}-{ring}", x, foot_y))
            n_drawn += 1
        print(f"Ring {ring:2d}: tilt {math.degrees(tilt):.1f} deg, {n_drawn} of {n_fins} fins drawn")
        row_top = foot_y + RING_T + FIN_GAP

    width = 2 * PAGE_MARGIN + n_fins * column_pitch - FIN_GAP
    height = row_top - FIN_GAP + PAGE_MARGIN
    if width > page_w or height > page_h:
        raise ValueError(f"The fins need a {width:.1f} x {height:.1f} mm page, "
                         f"but it is {page_w:g} x {page_h:g} mm")
    return fins


def top_edge_height(dr, tilt, height):
    """
    Height above the ring of the fin's top edge, at a distance dr outside the module centre.
    The edge touches the module's lower surface, which is half a module below its centre.
    """
    return height + (dr * math.cos(tilt) - MODULE_T / 2) / math.sin(tilt)


def module_hits_ring(tilt, height):
    """Whether the lowest edge of a module, its inner one, would be below the ring's face."""
    drop = PS_LONG / 2 * math.cos(tilt) + MODULE_T / 2 * math.sin(tilt)
    return drop > height


def fin(tilt, height, label, x, y):
    """One fin with its text. (x, y) is the centre of its foot, and its outer side is right."""
    piece = draw.Group(transform=f"translate({x:g}, {y:.3f})")
    piece.append(fin_text(label, TEXT_MARGIN))
    piece.append(fin_text(f"{math.degrees(tilt):.1f}°", TEXT_MARGIN + TEXT_LINE_PITCH))
    piece.append(fin_outline(tilt, height))      # last, so that the text is engraved first
    return piece


def fin_text(text, bottom):
    """One engraved line of text, at the fin's outer side, where short fins have the most room."""
    return draw.Text(text, TEXT_SIZE, FIN_HALF_LEN - TEXT_MARGIN, -bottom, text_anchor="end",
                     font_family="Arial", fill=PS_ENGRAVE_COLOR)


def fin_outline(tilt, height):
    """Outline of one fin, to be cut. The tab is as long as the ring is thick."""
    inner_top = top_edge_height(-FIN_HALF_LEN, tilt, height)
    outer_top = top_edge_height(FIN_HALF_LEN, tilt, height)
    # svg y points down, so heights above the foot are negative
    return draw.Lines(-FIN_HALF_LEN, 0,
                      -TAB_HALF_LEN, 0, -TAB_HALF_LEN, RING_T,
                      TAB_HALF_LEN, RING_T, TAB_HALF_LEN, 0,
                      FIN_HALF_LEN, 0, FIN_HALF_LEN, -outer_top,
                      -FIN_HALF_LEN, -inner_top,
                      close=True, fill="none", stroke=CUT_COLOR, stroke_width=CUT_LINE_W)


if __name__ == "__main__":
    main()
