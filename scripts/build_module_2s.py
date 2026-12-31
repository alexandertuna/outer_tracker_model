"""
3D model of one half-scale 2S module: two strip sensors glued together.

Each sensor is a sheet of two-tone engraving acrylic: a thin coloured cap over a
white core. Laser engraving removes the cap, so the engraved pattern shows up
white. Each sheet is engraved on its outward face, so the pattern is visible
from both sides of the module.

The real 2S sensor has two rows of ~5 cm strips at 90 um pitch. Here the pitch
is exaggerated (1 mm by default) so the strips are visible at hallway distance.

Run:     python scripts/build_module_2s.py   (from the repo root)
Outputs: output/module2S.step, output/module2S.stl
All sizes are MODEL mm (half scale).
"""
from build123d import Box, Pos, Compound, Color, export_step, export_stl

# ---- Module and sheet ------------------------------------------------------
MODULE_W = 50.0        # across the strips (the precise, r-phi direction)
MODULE_L = 50.0        # along the strips
SHEET_T = 0.8          # one sensor sheet (1/32" LaserMax-style two-tone acrylic)
CAP_T = 0.08           # coloured cap layer = engraving depth
EDGE_MARGIN = 1.0      # border with no pattern (like the sensor's inactive edge)

# ---- Strip pattern ---------------------------------------------------------
STRIP_PITCH = 1.0      # real: 0.09 mm
N_STRIP_ROWS = 2       # the real sensor is split into two rows along the strips
ROW_GAP = 1.0          # width of the break between rows
LINE_W = 0.2           # width of an engraved line (when ENGRAVE = "gaps")
ENGRAVE = "gaps"       # "gaps":   engrave thin lines between strips (white lines)
                       # "strips": engrave the strips themselves (white strips)

CAP_COLOR = Color(0.85, 0.20, 0.20)    # red for 2S
CORE_COLOR = Color(0.95, 0.95, 0.95)


def strip_cuts():
    """Boxes to remove from the cap, centred on the sheet; x = across strips."""
    w = MODULE_W - 2 * EDGE_MARGIN
    l = MODULE_L - 2 * EDGE_MARGIN
    n = int(w // STRIP_PITCH)
    x0 = -n * STRIP_PITCH / 2
    row_l = (l - (N_STRIP_ROWS - 1) * ROW_GAP) / N_STRIP_ROWS
    cuts = []
    for r in range(N_STRIP_ROWS):
        yc = -l / 2 + row_l / 2 + r * (row_l + ROW_GAP)
        if ENGRAVE == "gaps":
            for k in range(n + 1):
                cuts.append(Pos(x0 + k * STRIP_PITCH, yc, 0) * Box(LINE_W, row_l, 1))
            if r > 0:                      # break between rows
                cuts.append(Pos(0, yc - row_l / 2 - ROW_GAP / 2, 0) * Box(n * STRIP_PITCH, ROW_GAP, 1))
        else:
            for k in range(n):
                xc = x0 + (k + 0.5) * STRIP_PITCH
                cuts.append(Pos(xc, yc, 0) * Box(STRIP_PITCH - LINE_W, row_l, 1))
    return cuts, n


def sensor(z_center, cap_on_top, label):
    """One sheet: white core plus coloured cap on its outward face, engraved."""
    s = 1 if cap_on_top else -1
    core = Pos(0, 0, z_center - s * CAP_T / 2) * Box(MODULE_W, MODULE_L, SHEET_T - CAP_T)
    z_cap = z_center + s * (SHEET_T - CAP_T) / 2
    cap = Pos(0, 0, z_cap) * Box(MODULE_W, MODULE_L, CAP_T)
    cuts, n = strip_cuts()
    cap = cap.cut(*[Pos(0, 0, z_cap) * c for c in cuts])
    core.color, cap.color = CORE_COLOR, CAP_COLOR
    return Compound(children=[core, cap], label=label), n


top, n = sensor(+SHEET_T / 2, True, "top strip sensor")
bottom, _ = sensor(-SHEET_T / 2, False, "bottom strip sensor")
module = Compound(children=[top, bottom], label="2S module")

print(f"2S module {MODULE_W:.0f} x {MODULE_L:.0f} x {2 * SHEET_T:.1f} mm")
print(f"Per sensor: {N_STRIP_ROWS} rows x {n} strips = {N_STRIP_ROWS * n} strips "
      f"({STRIP_PITCH} mm pitch, engraving '{ENGRAVE}')")

export_step(module, "output/module2S.step")
export_stl(module, "output/module2S.stl")
print("Wrote output/module2S.step and output/module2S.stl")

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
