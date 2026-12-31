"""
Prototype of one tilted TBPS half-ring, with laser-cut fins holding the modules.

The ring is the outermost-z tilted ring of TBPS layer 1, the one with the
steepest tilt (9 modules at half phi). All modules sit on the ring face that
looks toward the interaction point (FACE = -1), so a particle from the IP
reaches the module before the support. Neighbouring modules overlap in phi, so
fins alternate between a short and a tall height: neighbours sit at different
distances from the ring and clear each other. A fin is only one sheet thick in
phi, so the fins themselves never collide.

Each fin is a flat laser-cut piece lying in the r-z plane. Its bottom tab drops
into a slot in the ring, and its top edge is cut at the module's tilt angle.

Shown: all 9 slots, fins and modules, plus a short test section of the rolled
shell. All sizes are MODEL mm (half scale).

Run:     python scripts/build_tilted_ring.py   (from the repo root)
Outputs: output/tbps_prototype.step, output/tbps_prototype.stl
"""
import math
from build123d import (Box, Cylinder, Polygon, Plane, Pos, Rot, Compound, Color,
                       extrude, export_step, export_stl)

from outer_tracker_model.parameters import (
    S, SIDE,
    TBPS_R, TBPS_RODS_FULL_PHI, TBPS_TILT_ZMAX,
    PS_PHI, PS_LONG, SHEET_T,
    RING_T, RING_HALF_WIDTH, SHELL_T, SHELL_GAP,
)

# Ring geometry (model mm)
R_MOD = S(TBPS_R[0])          # module-centre radius, TBPS layer 1
Z_RING = S(TBPS_TILT_ZMAX)    # z of the outermost tilted ring
N_MODULES = TBPS_RODS_FULL_PHI[0] // 2           # half phi
TILT = math.degrees(math.atan2(Z_RING, R_MOD))   # PLACEHOLDER: module faces the IP

RING_RIN = R_MOD - SHELL_GAP  # sits on the shell
RING_ROUT = R_MOD + RING_HALF_WIDTH
SHELL_LEN = 60.0

FIN_T = 3.0                   # fin sheet thickness
FIN_HALF_LEN = 8.0            # fin half-length in r
FACE = -1                     # -1: modules on the IP-facing (-z) face of the ring
FIN_HEIGHTS = (6.0, 16.0)     # alternating ring-face-to-module-centre distances
TAB_HALF_LEN = 3.0            # tab half-length in r (slot is this plus clearance)
SLOT_CLEAR = 0.15             # laser kerf / fit clearance per side

FINS_INSTALLED = list(range(N_MODULES))      # edit to show a subset
MODULES_INSTALLED = list(range(N_MODULES))


def phi_of(i):
    start = -90.0 if SIDE > 0 else 90.0
    return start + (i + 0.5) * 180.0 / N_MODULES


def half_annulus(rin, rout, length, zc):
    ring = Cylinder(rout, length) - Cylinder(rin, length)
    keep = Pos(SIDE * (rout + 1) / 2, 0, 0) * Box(rout + 1, 2 * rout + 2, length + 2)
    return Pos(0, 0, zc) * (ring & keep)


# Module plane in the (r, z) half-plane: normal n = (cos a, sin a), pointing away from the IP
a = math.radians(TILT)
n_r, n_z = math.cos(a), math.sin(a)


def module_center(i):
    h = FIN_HEIGHTS[i % 2]
    return FACE, Z_RING + FACE * (RING_T / 2 + h)


def module(i):
    _, z_c = module_center(i)
    layers = []
    for k, off in enumerate((-SHEET_T / 2, SHEET_T / 2)):     # two glued sheets
        sheet = Pos(off, 0, 0) * Box(SHEET_T, PS_PHI, PS_LONG)
        sheet = Rot(0, 0, phi_of(i)) * Pos(R_MOD, 0, z_c) * Rot(0, -TILT, 0) * sheet
        sheet.color = Color(0.25, 0.45, 0.95) if k == 0 else Color(0.55, 0.70, 1.00)
        layers.append(sheet)
    return Compound(children=layers, label=f"module {i}")


def fin(i):
    s, z_c = module_center(i)
    base = Z_RING + s * RING_T / 2           # ring face the fin stands on
    surf = -s * 2 * SHEET_T / 2              # module surface that faces the ring

    def top(u):                              # z of that surface at radius u
        return z_c + (surf - n_r * (u - R_MOD)) / n_z

    u1, u2 = R_MOD - FIN_HALF_LEN, R_MOD + FIN_HALF_LEN
    t1, t2 = R_MOD - TAB_HALF_LEN, R_MOD + TAB_HALF_LEN
    tab_end = base - s * RING_T              # tab goes through the ring
    pts = [(u1, base), (t1, base), (t1, tab_end), (t2, tab_end), (t2, base),
           (u2, base), (u2, top(u2)), (u1, top(u1))]
    profile = Plane.XZ * Polygon(*pts, align=None)
    solid = extrude(profile, amount=FIN_T / 2, both=True)
    solid = Rot(0, 0, phi_of(i)) * solid
    solid.color = Color(0.80, 0.70, 0.50)
    solid.label = f"fin {i}"
    return solid


def slot(i):
    box = Box(2 * (TAB_HALF_LEN + SLOT_CLEAR), FIN_T + 2 * SLOT_CLEAR, RING_T + 2)
    return Rot(0, 0, phi_of(i)) * Pos(R_MOD, 0, Z_RING) * box


ring = half_annulus(RING_RIN, RING_ROUT, RING_T, Z_RING)
for i in range(N_MODULES):
    ring = ring - slot(i)
ring.color, ring.label = Color(0.80, 0.70, 0.50), "half-ring"

shell = half_annulus(RING_RIN - SHELL_T, RING_RIN, SHELL_LEN, Z_RING)
shell.color, shell.label = Color(0.80, 0.90, 1.00, 0.3), "shell section"

fins = [fin(i) for i in FINS_INSTALLED]
modules = [module(i) for i in MODULES_INSTALLED]

# Clearance check over all 9 positions: neighbouring modules, and fins vs modules
all_mods = [module(i) for i in range(N_MODULES)]
all_fins = [fin(i) for i in range(N_MODULES)]
clash = 0.0
for i in range(N_MODULES):
    for j in range(i + 1, N_MODULES):
        clash += (all_mods[i] & all_mods[j]).volume
    for j in range(N_MODULES):
        if abs(i - j) == 1:
            clash += (all_fins[i] & all_mods[j]).volume
print(f"Tilt {TILT:.1f} deg, phi pitch {180 / N_MODULES:.1f} deg, "
      f"arc per module {math.pi * R_MOD / N_MODULES:.1f} mm vs width {PS_PHI:.0f} mm")
print(f"Clash volume over all 9 positions: {clash:.3f} mm^3 (should be 0)")

model = Compound(children=[ring, shell, *fins, *modules], label="TBPS tilted ring prototype")
export_step(model, "output/tbps_prototype.step")
export_stl(model, "output/tbps_prototype.stl")
print("Wrote output/tbps_prototype.step and output/tbps_prototype.stl")

try:
    from ocp_viewer import show          # standalone viewer: python -m ocp_viewer
except ImportError:
    try:
        from ocp_vscode import show      # VS Code OCP CAD Viewer
    except ImportError:
        show = None
if show is not None:
    try:
        show(model)
    except Exception as err:
        print(f"(Viewer not reachable, skipped: {err.__class__.__name__}. "
              "Start it first with `python -m ocp_viewer`.)")
