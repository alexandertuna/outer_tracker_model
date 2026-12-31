"""
Draw a grid of PS macro-pixel faces as an svg for the laser cutter.

Colored filled shapes are engraved, and black outlines are cut. The engraved lines
are the gaps between macro-pixels, so the pixels keep the coloured cap.

Run:     python scripts/draw_module_face.py   (from the repo root)
Output:  output/ps_macro_pixel_face.svg
All sizes are MODEL mm (half scale), and 1 svg unit = 1 mm.
"""
import drawsvg as draw

from outer_tracker_model.parameters import (
    EDGE_MARGIN, ENGRAVE_LINE_W, PS_LONG, PS_PHI, PS_PIXEL_PITCH, PS_PIXEL_ROWS,
)

OUTPUT = "output/ps_macro_pixel_face.svg"
N_COLS, N_ROWS = 2, 2    # faces across and down the page
FACE_GAP = 2.0           # PLACEHOLDER: space between neighbouring cut outlines
PAGE_MARGIN = 2.0        # blank border, so the cut line is not on the page edge

# Makerspace convention (to be confirmed with staff): color = engrave, black = cut.
# Module colors follow the CMS TDR: blue for PS, red for 2S.
PS_ENGRAVE_COLOR = "#0000ff"
SS_ENGRAVE_COLOR = "#ff0000"             # for the 2S faces, not drawn yet
CUT_COLOR = "#000000"
CUT_LINE_W = 0.0254      # PLACEHOLDER: 0.001 inch "hairline"


def main():
    drawing = blank_page(page_size(N_COLS, PS_PHI), page_size(N_ROWS, PS_LONG))
    for row in range(N_ROWS):
        for col in range(N_COLS):
            x = PAGE_MARGIN + col * (PS_PHI + FACE_GAP)
            y = PAGE_MARGIN + row * (PS_LONG + FACE_GAP)
            drawing.append(macro_pixel_face(x, y))
    drawing.save_svg(OUTPUT)
    print(f"Wrote {OUTPUT}")


def page_size(n_faces, face_size):
    """Page width (or height) that fits n_faces side by side, with gaps and margins."""
    return n_faces * face_size + (n_faces - 1) * FACE_GAP + 2 * PAGE_MARGIN


def blank_page(width, height):
    """Empty drawing whose printed size is width x height mm."""
    drawing = draw.Drawing(width, height)
    drawing.set_render_size(f"{width}mm", f"{height}mm")
    return drawing


def macro_pixel_face(x, y):
    """One face, engraving and cut outline, with its top left corner at (x, y)."""
    face = draw.Group(transform=f"translate({x}, {y})")
    face.append(macro_pixel_grid())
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


def cut_outline(width, height):
    """Outline of one face, to be cut."""
    return draw.Rectangle(0, 0, width, height, fill="none",
                          stroke=CUT_COLOR, stroke_width=CUT_LINE_W)


if __name__ == "__main__":
    main()
