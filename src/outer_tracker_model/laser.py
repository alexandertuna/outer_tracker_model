"""Helpers and settings for laser cutter svg files. All sizes are MODEL mm."""
import drawsvg as draw

# Makerspace convention (to be confirmed with staff): color = engrave, black = cut.
# Module colors follow the CMS TDR: blue for PS, red for 2S.
PS_ENGRAVE_COLOR = "#0000ff"
SS_ENGRAVE_COLOR = "#ff0000"
CUT_COLOR = "#000000"
CUT_LINE_W = 0.0254      # PLACEHOLDER: 0.001 inch "hairline"


def blank_page(width, height):
    """Empty drawing whose printed size is width x height mm."""
    drawing = draw.Drawing(width, height)
    drawing.set_render_size(f"{width}mm", f"{height}mm")
    return drawing
