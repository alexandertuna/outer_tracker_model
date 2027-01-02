"""
Detector parameters, plus hardware sizes used by more than one script.

Detector geometry is in FULL-SCALE mm; convert it with S().
Hardware and module sizes are in MODEL mm.
Values marked PLACEHOLDER are rough guesses: replace them from tkLayout.
"""

SCALE = 0.5
SIDE = +1                # +1: build x > 0 (endcap on viewer's right); -1: mirror


def S(full_mm):
    """Full-scale mm -> model mm."""
    return full_mm * SCALE


# ---- Barrel (FULL-SCALE mm) --------------------------------------------------
BARREL_ZMAX = 1200.0                     # end of TB2S / TBPS in z

# TB2S: 3 layers of ladders, 12 modules per ladder for z > 0
TB2S_R = [687.0, 860.0, 1083.0]          # layer radii
TB2S_LADDERS_FULL_PHI = [48, 60, 76]
TB2S_MODS_PER_LADDER = 12

# TBPS: flat section (rods) + 12 tilted rings per layer for z > 0
TBPS_R = [249.4, 371.7, 522.7]           # layer radii
TBPS_RODS_FULL_PHI = [18, 26, 36]        # also modules per tilted ring
TBPS_FLAT_MODS_FULL_Z = [7, 11, 15]      # flat modules along a rod, both z sides
TBPS_FLAT_PITCH = 45.0                   # z pitch of flat modules
TBPS_N_TILTED = 12
TBPS_TILT_ZMAX = 1150.0                  # PLACEHOLDER: nominal z of last tilted ring

# ---- Endcap (FULL-SCALE mm) --------------------------------------------------
# TEDD: 5 double-disks, each = 2 dees in half phi
TEDD_Z = [1311.8, 1550.0, 1853.4, 2216.19, 2650.0]
TEDD_DD_GAP = 40.0                       # PLACEHOLDER: gap between the 2 disks
TEDD_RIN = [220.0, 220.0, 360.0, 360.0, 360.0]   # PLACEHOLDER
TEDD_ROUT = 1100.0                       # PLACEHOLDER
TEDD_PS_RINGS = [10, 10, 7, 7, 7]
TEDD_2S_RINGS = 5

# ---- Modules (MODEL mm) ------------------------------------------------------
PS_PHI, PS_LONG = 50.0, 25.0             # 10 x 5 cm at full scale
SS_PHI, SS_LONG = 50.0, 50.0             # 2S: 10 x 10 cm at full scale
SHEET_T = 0.6                            # one sensor sheet (two-tone acrylic)
MODULE_T = 2 * SHEET_T                   # two sheets glued together

# ---- Engraved module pattern (MODEL mm) --------------------------------------
EDGE_MARGIN = 1.0                        # unpatterned border of a module face
ENGRAVE_LINE_W = 0.2                     # PLACEHOLDER: thinnest engraved line
PS_STRIP_PITCH = 1.0                     # strip pitch along PS_PHI (real: 0.1 mm)
PS_STRIP_ROW_GAP = ENGRAVE_LINE_W        # engraved break between the two strip rows
SS_STRIP_PITCH = 1.0                     # strip pitch along SS_PHI (real: 0.09 mm)
SS_STRIP_ROW_GAP = ENGRAVE_LINE_W        # engraved break between the two strip rows
PS_PIXEL_PITCH = 1.0                     # macro-pixel size along PS_PHI (real: 0.1 mm)
PS_PIXEL_ROWS = 8                        # rows of macro-pixels along PS_LONG

# ---- TBPS half-rings, fins and shell (MODEL mm) ------------------------------
RING_T = 3.0                 # tilted half-ring plate thickness
TILTED_Z_GAP = 15.0          # PLACEHOLDER: nominal z of first tilted ring, past the flat section
RING_SETBACK = [7.0, 5.0, 5.0]   # per layer: rings sit this far behind nominal z, to fit the fins
RING_HALF_WIDTH = 20.0       # ring outer radius = layer radius + this
FIN_T = 6.0                  # PLACEHOLDER: fin sheet thickness = fin width in phi
FIN_HALF_LEN = 8.0           # fin half-length in r
# Per layer, ring face to module centre, alternating in phi: (short, tall)
FIN_HEIGHTS = [(13.0, 23.0), (11.0, 21.0), (11.0, 21.0)]
FIN_MARGIN = 0.5             # PLACEHOLDER: engraved fin mark extends this far past the fin
TAB_HALF_LEN = 3.0           # fin tab half-length in r (slot is this plus clearance)
SLOT_CLEAR = 0.15            # laser kerf / fit clearance per side of the slot
SHELL_T = 1.0                # rolled polycarbonate shell
SHELL_GAP = 30.0             # shell radius = layer radius - this
