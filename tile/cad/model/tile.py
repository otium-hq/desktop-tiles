"""The walnut tile: Framework's tile, foam pads, solid walnut face.

Back of the hooks sits on z = 0, centred on the origin, grain runs along x.
"""

from pathlib import Path
from typing import Final

import cadquery as cq

from tile.sim.config import FloatingFace
from tile.sim.constants import TILE_HEIGHT, ureg
from tile.sim.materials import SHEETS

BLANK_PATH: Final = Path("tile/vendor/framework_blank_tile.stp")


def load_blank() -> cq.Workplane:
    """Framework's own tile, moved to the origin.

    Reason: stands in for their slotted tile, which has no published CAD. Same outside, same clips.
    """
    solid = cq.importers.importStep(str(BLANK_PATH))
    box = solid.val().BoundingBox()
    return solid.translate((-box.center.x, -box.center.y, -box.zmin))


def pad_offset(face: FloatingFace) -> float:
    """Middle of the face to the middle of a pad, along x and y, mm."""
    offset = face.side / 2 - face.pad_inset - face.pad_side / 2
    return offset.to(ureg.mm).magnitude


def build_pads(face: FloatingFace) -> cq.Workplane:
    """Four foam pads on the front of the tile."""
    at, side = pad_offset(face), face.pad_side.to(ureg.mm).magnitude
    return (
        cq.Workplane("XY", origin=(0, 0, TILE_HEIGHT.to(ureg.mm).magnitude))
        .pushPoints([(x, y) for x in (-at, at) for y in (-at, at)])
        .rect(side, side)
        .extrude(face.standoff.to(ureg.mm).magnitude)
    )


def build_face(face: FloatingFace) -> cq.Workplane:
    """The walnut face at its finished size, sitting on the pads."""
    side = face.side.to(ureg.mm).magnitude
    back = (TILE_HEIGHT + face.standoff).to(ureg.mm).magnitude
    return (
        cq.Workplane("XY", origin=(0, 0, back))
        .rect(side, side)
        .extrude(SHEETS[face.material].thickness.to(ureg.mm).magnitude)
    )
