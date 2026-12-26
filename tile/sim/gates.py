"""Design gates: faces never touch, stay flat, and let the air out. Each compares designed with limit."""

import pint
from pydantic import BaseModel, ConfigDict

from tile.sim.config import Face, FloatingFace, Tile
from tile.sim.constants import TILE_PITCH, ureg
from tile.sim.materials import (
    CUP_LIMIT,
    FOAM_ACCURACY,
    GLUE_ACCURACY,
    LASER_ACCURACY,
    MOISTURE_SWING,
    OPENING_LIMIT,
    SHEETS,
    WALNUT_SWELL,
)


class GateResult(BaseModel):
    """One gate: what we designed, the limit, and whether designed >= limit."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    name: str
    designed: pint.Quantity
    limit: pint.Quantity
    passed: bool


def _gate(name: str, designed: pint.Quantity, limit: pint.Quantity) -> GateResult:
    """Pass when designed >= limit."""
    return GateResult(
        name=name, designed=designed, limit=limit, passed=bool(designed >= limit)
    )


def gap_closers(face: Face) -> pint.Quantity:
    """The most that can eat into the gap between two faces.

    Reason: both cut big, both glued towards each other, both swollen by damp air.
    """
    swell = face.side * WALNUT_SWELL * MOISTURE_SWING
    return LASER_ACCURACY + 2 * GLUE_ACCURACY + swell


def flat_from(face: Face) -> pint.Quantity:
    """Thinnest solid face that cups no more than CUP_LIMIT.

    Reason: worst case, one side fully damp and the other dry. It bends to a radius of
    thickness / swell, so the middle rises side^2 / 8 / radius. Pads aren't counted on to hold it.
    """
    swell = WALNUT_SWELL * MOISTURE_SWING
    return (face.side**2 * swell / (8 * CUP_LIMIT)).to(ureg.mm)


def edge_opening(face: FloatingFace) -> pint.Quantity:
    """Air's way out under the four edges: thinnest foam, two pads in the way on each side."""
    return (
        4 * (face.side - 2 * face.pad_side) * face.standoff * (1 - FOAM_ACCURACY)
    ).to(ureg.mm**2)


def front_opening(face: Face) -> pint.Quantity:
    """Open strip around one face, seen from the front, with the gap at its smallest."""
    side = face.side + gap_closers(face)
    return (TILE_PITCH**2 - side**2).to(ureg.mm**2)


def run_gates(tile: Tile) -> list[GateResult]:
    """Run every gate against the design.

    Args:
        tile: Shapes from cfg.yml.

    Returns:
        One GateResult per gate.
    """
    flush, floating = tile.flush_face, tile.floating_face
    return [
        _gate("flush_gap", TILE_PITCH - flush.side, gap_closers(flush)),
        _gate("floating_gap", TILE_PITCH - floating.side, gap_closers(floating)),
        _gate("thickness", SHEETS[floating.material].thinnest, flat_from(floating)),
        _gate("edge_opening", edge_opening(floating), OPENING_LIMIT),
        _gate("front_opening", front_opening(floating), OPENING_LIMIT),
    ]
