"""The walnut tile: Framework's blank made thinner, and the walnut face that goes on it.

Back of the hooks sits on z = 0, centred on the origin, slots run along x.
"""

from pathlib import Path
from typing import Final

import cadquery as cq

from sim.config import Face, Tile
from sim.constants import SKIN_BACK, TILE_HEIGHT, ureg
from sim.materials import SHEETS

BLANK_PATH: Final = Path("tile/framework_blank_tile.stp")


def load_blank() -> cq.Workplane:
    """Framework's own tile, moved to the origin."""
    solid = cq.importers.importStep(str(BLANK_PATH))
    box = solid.val().BoundingBox()
    return solid.translate((-box.center.x, -box.center.y, -box.zmin))


def slot_rows(tile: Tile) -> list[float]:
    """y of each slot's centre line, mm."""
    pitch = tile.slots.pitch.to(ureg.mm).magnitude
    return [(i - (tile.slots.count - 1) / 2) * pitch for i in range(tile.slots.count)]


def build_base(tile: Tile, slotted: bool) -> cq.Workplane:
    """Framework's blank with the face's thickness taken off the front.

    Args:
        tile: Shapes from cfg.yml.
        slotted: Cut the air slots through the skin.

    Returns:
        Workplane holding one solid. Hooks and tabs untouched.
    """
    thickness = SHEETS[tile.flush_face.material].thickness
    top = (TILE_HEIGHT - thickness).to(ureg.mm).magnitude
    front = cq.Workplane("XY", origin=(0, 0, top)).rect(40, 40).extrude(10)
    base = load_blank().cut(front)
    if not slotted:
        return base
    width, length, bar = (
        q.to(ureg.mm).magnitude
        for q in (tile.slots.width, tile.slots.length, tile.slots.crossbar)
    )
    opening = (length - bar) / 2
    centres = [
        (side * (bar + opening) / 2, y) for y in slot_rows(tile) for side in (-1, 1)
    ]
    back = SKIN_BACK.to(ureg.mm).magnitude
    cutter = (
        cq.Workplane("XY", origin=(0, 0, back))
        .pushPoints(centres)
        .slot2D(opening, width)
        .extrude(10)
    )
    return base.cut(cutter)


def build_face(tile: Tile, face: Face, slotted: bool) -> cq.Workplane:
    """The walnut face at its finished size, back on z = 0."""
    side = face.side.to(ureg.mm).magnitude
    solid = (
        cq.Workplane("XY")
        .rect(side, side)
        .extrude(SHEETS[face.material].thickness.to(ureg.mm).magnitude)
    )
    if not slotted:
        return solid
    margin = 2 * tile.slots.face_margin
    cutter = (
        cq.Workplane("XY")
        .pushPoints([(0, y) for y in slot_rows(tile)])
        .slot2D(
            (tile.slots.length + margin).to(ureg.mm).magnitude,
            (tile.slots.width + margin).to(ureg.mm).magnitude,
        )
        .extrude(10)
    )
    return solid.cut(cutter)
