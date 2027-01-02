"""Geometry helpers used by more than one script. All sizes are MODEL mm."""
import math

from build123d import Box, Cylinder, Pos

from outer_tracker_model.parameters import (
    RING_SETBACK, S, SIDE, TBPS_FLAT_MODS_FULL_Z, TBPS_FLAT_PITCH, TBPS_N_TILTED, TBPS_R,
    TBPS_TILT_ZMAX, TILTED_Z_GAP,
)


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


def tilted_rings(layer):
    """
    (z, tilt in deg) of each tilted half-ring of a TBPS layer (index 0-2), nearest the IP first.
    Nominal z is evenly spaced and sets the tilt. The ring itself sits RING_SETBACK further out.
    """
    n_flat = (TBPS_FLAT_MODS_FULL_Z[layer] + 1) // 2     # the z = 0 module is shared by both sides
    z_first = S(n_flat * TBPS_FLAT_PITCH) + TILTED_Z_GAP
    step = (S(TBPS_TILT_ZMAX) - z_first) / (TBPS_N_TILTED - 1)
    rings = []
    for k in range(TBPS_N_TILTED):
        z_nominal = z_first + k * step
        tilt = math.degrees(math.atan2(z_nominal, S(TBPS_R[layer])))   # PLACEHOLDER: faces the IP
        rings.append((z_nominal + RING_SETBACK[layer], tilt))
    return rings
