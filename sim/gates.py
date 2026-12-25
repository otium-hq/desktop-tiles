"""Design gates: the shops' limits, and the base surviving a thumb. Each compares designed with limit."""

import pint
from pydantic import BaseModel, ConfigDict

from sim.config import Face, Tile
from sim.constants import (
    HOOK_LINE,
    HOOK_POST,
    SKIN_BACK,
    TILE_HEIGHT,
    TILE_PITCH,
    ureg,
)
from sim.materials import (
    GLUE_ACCURACY,
    LASER_ACCURACY,
    MOISTURE_SWING,
    SAFETY_FACTOR,
    SHEETS,
    SLA_MIN_HOLE,
    SLA_MIN_WALL,
    SLA_TENSILE,
    THUMB_PRESS,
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


def base_skin(tile: Tile) -> pint.Quantity:
    """Thinnest wall left behind the face in the thin base: the base is cut for the thickest veneer."""
    return TILE_HEIGHT - SKIN_BACK - SHEETS[tile.flush_face.material].thickest


def slot_to_hook(tile: Tile) -> pint.Quantity:
    """Plastic between the outer slot's round end and the hook's inner side."""
    slots = tile.slots
    end_x = (slots.count - 1) / 2 * slots.pitch
    end_y = (slots.length - slots.width) / 2
    return (HOOK_LINE - end_x - end_y) / 2**0.5 - slots.width / 2


def press_strength(tile: Tile) -> pint.Quantity:
    """Force that breaks the base's inner bars.

    Reason: worst case, the inner bars carry the whole thumb and the glued veneer helps nothing.
    Bar fixed at both ends, load in the middle: M = F L / 8, stress = M / (b h^2 / 6).
    """
    slots, skin = tile.slots, base_skin(tile)
    bars = (slots.count - 1) * (slots.pitch - slots.width)
    span = (slots.length - slots.crossbar) / 2
    return (SLA_TENSILE * bars * skin**2 / 6 * 8 / span).to(ureg.N)


def face_gap(face: Face) -> tuple[pint.Quantity, pint.Quantity]:
    """Gap between two faces, and the worst that can close it.

    Reason: both cut big, both glued towards each other, both swollen by damp air.
    """
    swell = face.side * WALNUT_SWELL * MOISTURE_SWING
    return TILE_PITCH - face.side, LASER_ACCURACY + 2 * GLUE_ACCURACY + swell


def run_gates(tile: Tile) -> list[GateResult]:
    """Run every gate against the design.

    Args:
        tile: Shapes from cfg.yml.

    Returns:
        One GateResult per gate.
    """
    slots = tile.slots
    veneer = SHEETS[tile.flush_face.material]
    strip = slots.pitch - slots.width - 2 * slots.face_margin
    return [
        # Reason: both edges of a strip can be off by the laser's accuracy
        _gate("veneer_strip", strip - 2 * LASER_ACCURACY, veneer.min_feature),
        _gate("face_margin", slots.face_margin, LASER_ACCURACY + GLUE_ACCURACY),
        _gate("flush_gap", *face_gap(tile.flush_face)),
        _gate("floating_gap", *face_gap(tile.floating_face)),
        _gate("base_bar", slots.pitch - slots.width, SLA_MIN_WALL),
        _gate("base_slot", slots.width, SLA_MIN_HOLE),
        _gate("slot_to_hook", slot_to_hook(tile), HOOK_POST),
        _gate("press_strength", press_strength(tile), SAFETY_FACTOR * THUMB_PRESS),
    ]
