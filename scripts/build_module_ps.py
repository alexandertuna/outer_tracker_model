"""
3D model of one half-scale PS module: a strip sensor and a macro-pixel sensor
glued together.

Each sensor is a sheet of two-tone engraving acrylic: a thin coloured cap over a
white core. Laser engraving removes the cap, so the engraved pattern shows up
white. Each sheet is engraved on its outward face, so the strips are visible
from one side of the module and the macro-pixels from the other.

Real PS sensors: strips ~2.4 cm x 100 um (two rows); macro-pixels ~1.5 mm x
100 um. Both are exaggerated here so they're visible at hallway distance.

Run:     python scripts/build_module_ps.py   (from the repo root)
Outputs: output/modulePS.step, output/modulePS.stl
All sizes are MODEL mm (half scale).
"""
from build123d import Box, Pos, Compound, Color, export_step, export_stl

# ---- Module and sheet ------------------------------------------------------
MODULE_W = 50.0        # across the strips / pixel columns (the precise direction)
MODULE_L = 25.0        # along the strips / pixel rows
SHEET_T = 0.8          # one sensor sheet (1/32" LaserMax-style two-tone acrylic)
CAP_T = 0.08           # coloured cap layer = engraving depth
EDGE_MARGIN = 1.0      # border with no pattern
LINE_W = 0.2           # width of an engraved line (when ENGRAVE = "gaps")
ENGRAVE = "gaps"       # "gaps":   engrave thin lines between elements (white lines)
                       # "strips": engrave the elements themselves (white elements)

# ---- Strip sensor (PS-s) ---------------------------------------------------
STRIP_PITCH = 1.0      # real: 0.1 mm
N_STRIP_ROWS = 2
ROW_GAP = 1.0          # break between the two strip rows

# ---- Macro-pixel sensor (PS-p) ---------------------------------------------
PIXEL_PITCH_W = 1.0    # precise direction (real: 0.1 mm)
N_PIXEL_ROWS = 8       # coarse direction; pixel length = active length / rows

STRIPS_ON_TOP = True   # which sheet is on top; flip to swap the two sensors

CAP_COLOR = Color(0.20, 0.40, 0.90)    # blue for PS
CORE_COLOR = Color(0.95, 0.95, 0.95)

ACTIVE_W = MODULE_W - 2 * EDGE_MARGIN
ACTIVE_L = MODULE_L - 2 * EDGE_MARGIN


def grid_cuts(pitch_w, n_rows, row_gap):
    """
    Boxes to remove from the cap for a grid of n_rows x n_cols elements.
    x = precise direction, y = coarse direction. Strips are a grid with few
    long rows and a gap between rows; pixels are a grid with many short rows.
    """
    n_cols = int(ACTIVE_W // pitch_w)
    x0 = -n_cols * pitch_w / 2
    width = n_cols * pitch_w
    row_l = (ACTIVE_L - (n_rows - 1) * row_gap) / n_rows
    cuts = []
    if ENGRAVE == "gaps":
        for r in range(n_rows):
            yc = -ACTIVE_L / 2 + row_l / 2 + r * (row_l + row_gap)
            for k in range(n_cols + 1):              # lines between columns
                cuts.append(Pos(x0 + k * pitch_w, yc, 0) * Box(LINE_W, row_l, 1))
        # lines (or gaps) between rows, plus the outer edges
        for r in range(n_rows + 1):
            y_edge = -ACTIVE_L / 2 + r * (row_l + row_gap) - (row_gap / 2 if 0 < r < n_rows else 0)
            if r == n_rows:
                y_edge = ACTIVE_L / 2
            h = row_gap if 0 < r < n_rows and row_gap > 0 else LINE_W
            cuts.append(Pos(0, y_edge, 0) * Box(width + LINE_W, h, 1))
    else:
        for r in range(n_rows):
            yc = -ACTIVE_L / 2 + row_l / 2 + r * (row_l + row_gap)
            for k in range(n_cols):
                xc = x0 + (k + 0.5) * pitch_w
                cuts.append(Pos(xc, yc, 0) * Box(pitch_w - LINE_W, row_l - LINE_W, 1))
    return cuts, n_cols, row_l


def sensor(z_center, cap_on_top, cuts, label):
    """One sheet: white core plus coloured cap on its outward face, engraved."""
    s = 1 if cap_on_top else -1
    core = Pos(0, 0, z_center - s * CAP_T / 2) * Box(MODULE_W, MODULE_L, SHEET_T - CAP_T)
    z_cap = z_center + s * (SHEET_T - CAP_T) / 2
    cap = Pos(0, 0, z_cap) * Box(MODULE_W, MODULE_L, CAP_T)
    cap = cap.cut(*[Pos(0, 0, z_cap) * c for c in cuts])
    core.color, cap.color = CORE_COLOR, CAP_COLOR
    return Compound(children=[core, cap], label=label)


strip_cut, n_strips, strip_l = grid_cuts(STRIP_PITCH, N_STRIP_ROWS, ROW_GAP)
pixel_cut, n_pix_cols, pix_l = grid_cuts(PIXEL_PITCH_W, N_PIXEL_ROWS, 0.0)

z_strip = SHEET_T / 2 if STRIPS_ON_TOP else -SHEET_T / 2
strips = sensor(z_strip, STRIPS_ON_TOP, strip_cut, "strip sensor (PS-s)")
pixels = sensor(-z_strip, not STRIPS_ON_TOP, pixel_cut, "macro-pixel sensor (PS-p)")
module = Compound(children=[strips, pixels], label="PS module")

print(f"PS module {MODULE_W:.0f} x {MODULE_L:.0f} x {2 * SHEET_T:.1f} mm, engraving '{ENGRAVE}'")
print(f"Strip sensor: {N_STRIP_ROWS} rows x {n_strips} strips, "
      f"{STRIP_PITCH} x {strip_l:.2f} mm")
print(f"Pixel sensor: {N_PIXEL_ROWS} rows x {n_pix_cols} = {N_PIXEL_ROWS * n_pix_cols} pixels, "
      f"{PIXEL_PITCH_W} x {pix_l:.2f} mm")

export_step(module, "output/modulePS.step")
export_stl(module, "output/modulePS.stl")
print("Wrote output/modulePS.step and output/modulePS.stl")

try:
    from ocp_viewer import show          # standalone viewer: python -m ocp_viewer
except ImportError:
    try:
        from ocp_vscode import show      # VS Code OCP CAD Viewer
    except ImportError:
        show = None
if show is not None:
    try:
        show(module)
    except Exception as err:
        print(f"(Viewer not reachable, skipped: {err.__class__.__name__}. "
              "Start it first with `python -m ocp_viewer`.)")
