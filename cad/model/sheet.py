"""Ponoko's cut file: walnut faces on one sheet, drawn bigger by the kerf so they're cut to size.

Blue CUT lines cut, red ENGRAVE lines are the grain arrow. The arrow sits outside the faces.
"""

import math
from pathlib import Path
from typing import Final

import ezdxf
from ezdxf import units
from ezdxf.layouts import Modelspace
from ezdxf.math import Matrix44
from pydantic import BaseModel, ConfigDict

from cad.model.tile import slot_rows
from sim.config import Face, Tile
from sim.constants import ureg
from sim.materials import LASER_KERF

# Reason: a 28.0 mm face turned 45 degrees is 39.6 mm wide, plus room to handle the sheet
CELL_MM: Final = 44.0
PER_ROW: Final = 7
ACI_BLUE: Final = 5
ACI_RED: Final = 1
# Reason: a half circle in a polyline is a bulge of 1
HALF_CIRCLE: Final = 1.0


class Part(BaseModel):
    """One face on the sheet. grain_deg is the grain's angle to the face's side: 0 or 45."""

    model_config = ConfigDict(frozen=True)

    slotted: bool
    grain_deg: float


def _add_part(
    msp: Modelspace, tile: Tile, face: Face, part: Part, at: Matrix44
) -> None:
    """Outline and slots of one face, grown or shrunk by the kerf."""
    kerf = LASER_KERF.to(ureg.mm).magnitude
    half = (face.side.to(ureg.mm).magnitude + kerf) / 2
    cut = {"layer": "CUT"}
    corners = [(-half, -half), (half, -half), (half, half), (-half, half)]
    shapes = [msp.add_lwpolyline(corners, close=True, dxfattribs=cut)]
    if part.slotted:
        margin = 2 * tile.slots.face_margin.to(ureg.mm).magnitude
        width = tile.slots.width.to(ureg.mm).magnitude + margin - kerf
        length = tile.slots.length.to(ureg.mm).magnitude + margin - kerf
        x, r = (length - width) / 2, width / 2
        for y in slot_rows(tile):
            points = [
                (-x, y - r, 0.0),
                (x, y - r, HALF_CIRCLE),
                (x, y + r, 0.0),
                (-x, y + r, HALF_CIRCLE),
            ]
            shapes.append(
                msp.add_lwpolyline(points, format="xyb", close=True, dxfattribs=cut)
            )
    for shape in shapes:
        shape.transform(at)


def write_sheet(tile: Tile, face: Face, parts: list[Part], path: Path) -> None:
    """Write one sheet, mm. The grain runs along x.

    Args:
        tile: Shapes from cfg.yml.
        face: Which face to cut; its material is the sheet to pick at the shop.
        parts: Faces in order, left to right, top row first.
        path: Destination .dxf file.
    """
    doc = ezdxf.new("R2010", units=units.MM)
    doc.layers.add("CUT", color=ACI_BLUE)
    doc.layers.add("ENGRAVE", color=ACI_RED)
    msp = doc.modelspace()
    for i, part in enumerate(parts):
        x, y = (i % PER_ROW) * CELL_MM, -(i // PER_ROW) * CELL_MM
        turn = Matrix44.z_rotate(math.radians(part.grain_deg))
        _add_part(msp, tile, face, part, turn @ Matrix44.translate(x, y, 0))
    y = CELL_MM * 0.7
    red = {"layer": "ENGRAVE"}
    msp.add_line((0, y), (60, y), dxfattribs=red)
    msp.add_lwpolyline([(54, y - 4), (60, y), (54, y + 4)], dxfattribs=red)
    doc.saveas(path)
