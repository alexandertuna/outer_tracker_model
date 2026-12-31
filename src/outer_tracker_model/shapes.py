"""Geometry helpers used by more than one script. All sizes are MODEL mm."""
from build123d import Box, Cylinder, Pos

from outer_tracker_model.parameters import SIDE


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
