"""
Dimensions used by more than one script.

Detector geometry is in FULL-SCALE mm; convert it with S().
Hardware and module sizes are in MODEL mm.
Values marked PLACEHOLDER are rough guesses: replace them from tkLayout.
"""

SCALE = 0.5
SIDE = +1                # +1: build x > 0 (endcap on viewer's right); -1: mirror


def S(full_mm):
    """Full-scale mm -> model mm."""
    return full_mm * SCALE


# ---- TBPS (FULL-SCALE mm) ----------------------------------------------------
TBPS_R = [249.4, 371.7, 522.7]           # layer radii
TBPS_RODS_FULL_PHI = [18, 26, 36]        # also modules per tilted ring
TBPS_TILT_ZMAX = 1150.0                  # PLACEHOLDER: z of last tilted ring

# ---- Modules (MODEL mm) ------------------------------------------------------
PS_PHI, PS_LONG = 50.0, 25.0             # 10 x 5 cm at full scale
SS_PHI, SS_LONG = 50.0, 50.0             # 2S: 10 x 10 cm at full scale
SHEET_T = 0.6                            # one sensor sheet (two-tone acrylic)
MODULE_T = 2 * SHEET_T                   # two sheets glued together

# ---- TBPS half-rings and shell (MODEL mm) ------------------------------------
RING_T = 3.0                 # tilted half-ring plate thickness
RING_HALF_WIDTH = 20.0       # ring outer radius = layer radius + this
SHELL_T = 1.0                # rolled polycarbonate shell
SHELL_GAP = 30.0             # shell radius = layer radius - this
