"""
Half-scale model of the CMS Phase-2 Outer Tracker: z > 0 only, half phi.

Coordinates follow CMS:
  z  along the beam (horizontal)
  y  up
  x  horizontal, perpendicular to the cut face
The cut plane is x = 0. With SIDE = +1 the x > 0 half is built and the viewer
stands at x < 0, so the barrel is on the viewer's left and the endcap on the
right. SIDE = -1 mirrors the model.

Detector geometry below is given in FULL-SCALE mm and multiplied by SCALE.
Hardware sizes (tiles, plates, extrusion) are given in MODEL mm.
Values marked PLACEHOLDER are rough guesses: replace them from tkLayout.

Requires:  pip install -e .
Run:       python scripts/build_detector.py   (from the repo root)
Optional:  run `python -m ocp_viewer` first for a live 3D viewer in the browser

Outputs:   output/outer_tracker_model.step  (open in FreeCAD, Fusion, Onshape, ...)
           output/outer_tracker_model.stl   (open in any mesh viewer, e.g. https://3dviewer.net)
"""
import math
from build123d import Box, Cylinder, Pos, Rot, Compound, Color, export_step, export_stl

SCALE = 0.5
SIDE = +1                # +1: build x > 0 (endcap on viewer's right); -1: mirror
INCLUDE_MODULES = True   # set False for a fast, structure-only build


def S(full_mm):
    """Full-scale mm -> model mm."""
    return full_mm * SCALE


# --------------------------------------------------------------------------
# Detector parameters (FULL-SCALE mm)
# --------------------------------------------------------------------------
BARREL_ZMAX = 1200.0                 # end of TB2S / TBPS in z

# TB2S: 3 layers of ladders, 12 modules per ladder for z > 0
TB2S_R = [687.0, 860.0, 1083.0]
TB2S_LADDERS_FULL_PHI = [48, 60, 76]
TB2S_MODS_PER_LADDER = 12

# TBPS: flat section (rods) + 12 tilted rings per layer for z > 0
TBPS_R = [249.4, 371.7, 522.7]
TBPS_RODS_FULL_PHI = [18, 26, 36]        # also modules per tilted ring
TBPS_FLAT_MODS_FULL_Z = [7, 11, 15]      # flat modules along a rod, both z sides
TBPS_FLAT_PITCH = 45.0                   # z pitch of flat modules
TBPS_N_TILTED = 12
TBPS_TILT_ZMAX = 1150.0                  # PLACEHOLDER: z of last tilted ring

# TEDD: 5 double-disks, each = 2 dees in half phi
TEDD_Z = [1311.8, 1550.0, 1853.4, 2216.19, 2650.0]
TEDD_DD_GAP = 40.0                       # PLACEHOLDER: gap between the 2 disks
TEDD_RIN = [220.0, 220.0, 360.0, 360.0, 360.0]   # PLACEHOLDER
TEDD_ROUT = 1100.0                       # PLACEHOLDER
TEDD_PS_RINGS = [10, 10, 7, 7, 7]
TEDD_2S_RINGS = 5

# --------------------------------------------------------------------------
# Hardware (MODEL mm)
# --------------------------------------------------------------------------
TILE_T = 2.0                 # module tile thickness (2 mm PVC)
PS_PHI, PS_LONG = 50.0, 25.0 # PS tile: 10 x 5 cm at full scale
SS_PHI, SS_LONG = 50.0, 50.0 # 2S tile: 10 x 10 cm at full scale
PLANK_T = 3.0                # ladder / plank thickness
RING_T = 3.0                 # tilted half-ring plate thickness
RING_HALF_WIDTH = 20.0       # radial half-width of tilted half-ring
SHELL_T = 1.0                # rolled polycarbonate shell
SHELL_GAP = 30.0             # shell radius = layer radius - this
DEE_T = 6.0                  # dee plate thickness
PROFILE = 20.0               # T-slot base size (2020 / 2040)
BEAMPIPE_R = 12.7            # 1" tube
PLINTH = 300.0               # gap between bottom beam and floor
FEET_BACK = 650.0            # how far floor rails reach behind the cut plane
FEET_FRONT = 100.0

COL_PS = Color(0.25, 0.45, 0.95)
COL_2S = Color(0.90, 0.25, 0.25)
COL_STRUCT = Color(0.80, 0.70, 0.50)     # plywood / MDF
COL_SHELL = Color(0.80, 0.90, 1.00, 0.3) # clear polycarbonate
COL_FRAME = Color(0.15, 0.15, 0.15)      # black anodized extrusion
COL_PIPE = Color(0.85, 0.85, 0.90, 0.5)


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def half_annulus(rin, rout, length, zc):
    """Half annulus (the built half, x*SIDE > 0), axis along z, centred at z = zc."""
    ring = Cylinder(rout, length) - Cylinder(rin, length)
    keep = Pos(SIDE * (rout + 1) / 2, 0, 0) * Box(rout + 1, 2 * rout + 2, length + 2)
    return Pos(0, 0, zc) * (ring & keep)


def half_phi_angles(n_full):
    """Centre angles (deg) of n_full/2 objects spread over the built half."""
    n = max(1, round(n_full / 2))
    start = -90.0 if SIDE > 0 else 90.0
    return [start + (i + 0.5) * 180.0 / n for i in range(n)]


def barrel_tile(r, phi, z, w_phi, l_z, tilt=0.0):
    """Tile whose normal points radially, tilted by `tilt` deg toward +z."""
    tile = Box(TILE_T, w_phi, l_z)
    return Rot(0, 0, phi) * Pos(r, 0, z) * Rot(0, -tilt, 0) * tile


def disk_tile(r, phi, z, w_phi, l_r):
    """Tile lying in an r-phi plane (normal along z)."""
    return Rot(0, 0, phi) * Pos(r, 0, z) * Box(l_r, w_phi, TILE_T)


def strut_xy(p1, p2, z, size=PROFILE):
    """Straight extrusion between two (x, y) points at fixed z."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = math.hypot(dx, dy)
    ang = math.degrees(math.atan2(dy, dx))
    mid = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    return Pos(mid[0], mid[1], z) * Rot(0, 0, ang) * Box(length, size, size)


def group(shapes, label, color):
    c = Compound(children=shapes, label=label)
    c.color = color
    return c


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
parts = []
counts = {"PS": 0, "2S": 0}

# ---- TB2S ----------------------------------------------------------------
tb2s_struct, tb2s_mods = [], []
r_lo, r_hi = S(TB2S_R[0]) - 30, S(TB2S_R[-1]) + 30
zlen = S(BARREL_ZMAX)
for zc in (DEE_T / 2, zlen - DEE_T / 2):                  # 2 half-wheels
    tb2s_struct.append(half_annulus(r_lo, r_hi, DEE_T, zc))
for r_full, n_lad in zip(TB2S_R, TB2S_LADDERS_FULL_PHI):
    r = S(r_full)
    pitch = zlen / TB2S_MODS_PER_LADDER
    for phi in half_phi_angles(n_lad):
        tb2s_struct.append(Rot(0, 0, phi) * Pos(r, 0, zlen / 2) * Box(PLANK_T, SS_PHI, zlen))
        if INCLUDE_MODULES:
            for j in range(TB2S_MODS_PER_LADDER):
                side = 1 if j % 2 == 0 else -1     # alternate ladder faces
                rr = r + side * (PLANK_T + TILE_T) / 2
                tb2s_mods.append(barrel_tile(rr, phi, (j + 0.5) * pitch, SS_PHI, SS_LONG))
                counts["2S"] += 1
parts += [group(tb2s_struct, "TB2S structure", COL_STRUCT)]
if tb2s_mods:
    parts.append(group(tb2s_mods, "TB2S modules", COL_2S))

# ---- TBPS ----------------------------------------------------------------
for layer, (r_full, n_rod, n_flat_full) in enumerate(
        zip(TBPS_R, TBPS_RODS_FULL_PHI, TBPS_FLAT_MODS_FULL_Z), start=1):
    r = S(r_full)
    struct, mods = [], []

    # rolled shell, z = 0 .. barrel end
    r_shell = r - SHELL_GAP
    shell = half_annulus(r_shell - SHELL_T, r_shell, zlen, zlen / 2)

    # flat section: planks + modules, then an end half-ring
    n_flat = (n_flat_full + 1) // 2                 # z = 0 module is cut in half
    z_flat_end = S((n_flat - 1) * TBPS_FLAT_PITCH) + PS_LONG / 2
    for phi in half_phi_angles(n_rod):
        struct.append(Rot(0, 0, phi) * Pos(r - (PLANK_T + TILE_T) / 2, 0, z_flat_end / 2)
                      * Box(PLANK_T, PS_PHI, z_flat_end))
        if INCLUDE_MODULES:
            for j in range(n_flat):
                z = S(j * TBPS_FLAT_PITCH)
                tile = barrel_tile(r, phi, z, PS_PHI, PS_LONG)
                if j == 0:                          # keep only the z > 0 half
                    tile = tile & Pos(0, 0, PS_LONG / 2) * Box(4000, 4000, PS_LONG)
                mods.append(tile)
                counts["PS"] += 1
    struct.append(half_annulus(r_shell, r + RING_HALF_WIDTH, RING_T, z_flat_end + RING_T / 2))

    # tilted section: 12 half-rings, modules tilted to face the IP
    z0 = S(n_flat * TBPS_FLAT_PITCH) + 15
    z1 = S(TBPS_TILT_ZMAX)
    for k in range(TBPS_N_TILTED):
        z_ring = z0 + k * (z1 - z0) / (TBPS_N_TILTED - 1)
        struct.append(half_annulus(r_shell, r + RING_HALF_WIDTH, RING_T, z_ring))
        tilt = math.degrees(math.atan2(z_ring, r))  # PLACEHOLDER: normal points at IP
        if INCLUDE_MODULES:
            for phi in half_phi_angles(n_rod):
                mods.append(barrel_tile(r, phi, z_ring + RING_T / 2 + 6, PS_PHI, PS_LONG, tilt))
                counts["PS"] += 1

    parts.append(group([shell], f"TBPS L{layer} shell", COL_SHELL))
    parts.append(group(struct, f"TBPS L{layer} rings+planks", COL_STRUCT))
    if mods:
        parts.append(group(mods, f"TBPS L{layer} modules", COL_PS))

# ---- TEDD ----------------------------------------------------------------
tedd_struct, tedd_ps, tedd_2s = [], [], []
for d, z_full in enumerate(TEDD_Z):
    rin, rout = S(TEDD_RIN[d]), S(TEDD_ROUT)
    z_dees = [S(z_full - TEDD_DD_GAP / 2), S(z_full + TEDD_DD_GAP / 2)]
    for zd in z_dees:
        tedd_struct.append(half_annulus(rin, rout, DEE_T, zd))
    if not INCLUDE_MODULES:
        continue
    n_ps, n_2s = TEDD_PS_RINGS[d], TEDD_2S_RINGS
    r_split = rin + n_ps * PS_LONG * 0.95           # PS rings inside, 2S outside
    ring_r = [rin + (i + 0.5) * (r_split - rin) / n_ps for i in range(n_ps)]
    ring_r += [r_split + (i + 0.5) * (rout - r_split) / n_2s for i in range(n_2s)]
    for i, rr in enumerate(ring_r):
        is_ps = i < n_ps
        w, l = (PS_PHI, PS_LONG) if is_ps else (SS_PHI, SS_LONG)
        # alternate rings between the 4 dee faces of the double-disk
        zd = z_dees[(i // 2) % 2]
        face = 1 if i % 2 == 0 else -1
        z = zd + face * (DEE_T + TILE_T) / 2
        n_full = math.ceil(2 * math.pi * rr / (w * 0.95) / 2) * 2
        for phi in half_phi_angles(n_full):
            (tedd_ps if is_ps else tedd_2s).append(disk_tile(rr, phi, z, w, l))
            counts["PS" if is_ps else "2S"] += 1
parts.append(group(tedd_struct, "TEDD dees", COL_STRUCT))
if tedd_ps:
    parts.append(group(tedd_ps, "TEDD PS modules", COL_PS))
    parts.append(group(tedd_2s, "TEDD 2S modules", COL_2S))

# ---- Frame -----------------------------------------------------------------
R_FRAME = S(TEDD_ROUT) + 30                  # beams at y = +/- R_FRAME
Y_FLOOR = -(R_FRAME + PLINTH)
Z_POST = [
    -PROFILE,                                            # z = 0 post (2040)
    (S(BARREL_ZMAX) + S(TEDD_Z[0] - TEDD_DD_GAP / 2) - DEE_T / 2) / 2,  # gap post (2020)
    S(TEDD_Z[-1] + TEDD_DD_GAP / 2) + DEE_T + 2 * PROFILE,  # z_max post (2040)
]
POST_DZ = [2 * PROFILE, PROFILE, 2 * PROFILE]
X_FRAME = -SIDE * PROFILE / 2                # extrusion sits just in front of x = 0

frame = []
post_top = R_FRAME + PROFILE
for zc, dz in zip(Z_POST, POST_DZ):
    h = post_top - Y_FLOOR
    frame.append(Pos(X_FRAME, Y_FLOOR + h / 2, zc) * Box(PROFILE, h, dz))
    # floor rail reaching back (anti-tip), plus a diagonal brace
    x_back, x_front = SIDE * FEET_BACK, X_FRAME - SIDE * FEET_FRONT
    frame.append(Pos((x_back + x_front) / 2, Y_FLOOR + PROFILE, zc)
                 * Box(abs(x_back - x_front), 2 * PROFILE, dz))
    frame.append(strut_xy((X_FRAME + SIDE * PROFILE, -R_FRAME * 0.3),
                          (x_back - SIDE * PROFILE, Y_FLOOR + 2 * PROFILE), zc))

z_lo, z_hi = Z_POST[0] - POST_DZ[0] / 2, Z_POST[-1] + POST_DZ[-1] / 2
for y in (R_FRAME, -R_FRAME):                # top and bottom beams (2040 on edge)
    frame.append(Pos(X_FRAME, y + math.copysign(PROFILE / 2, y), (z_lo + z_hi) / 2)
                 * Box(PROFILE, 2 * PROFILE, z_hi - z_lo))
# rear floor rail along z ties the feet into a sled
frame.append(Pos(SIDE * (FEET_BACK - PROFILE / 2), Y_FLOOR + PROFILE, (z_lo + z_hi) / 2)
             * Box(PROFILE, 2 * PROFILE, z_hi - z_lo))
parts.append(group(frame, "Frame", COL_FRAME))

pipe_len = Z_POST[-1]
parts.append(group([Pos(0, 0, pipe_len / 2) * Cylinder(BEAMPIPE_R, pipe_len)],
                   "Beam pipe", COL_PIPE))

model = Compound(children=parts, label="CMS OT half-scale model")

# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------
bb = model.bounding_box()
print(f"Modules: {counts['PS']} PS + {counts['2S']} 2S = {sum(counts.values())}")
print(f"Overall size: {bb.size.Z:.0f} mm (z) x {bb.size.Y:.0f} mm (y) x {bb.size.X:.0f} mm (x)")

export_step(model, "output/outer_tracker_model.step")
export_stl(model, "output/outer_tracker_model.stl")
print("Wrote output/outer_tracker_model.step and output/outer_tracker_model.stl")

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
              "Start it first with `python -m ocp_viewer` and open "
              "http://127.0.0.1:3939 in a browser.)")
