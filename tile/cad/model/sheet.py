"""Ponoko's cut file: walnut faces on one sheet, drawn bigger by the kerf so they're cut to size.

Blue CUT lines cut, red ENGRAVE lines are the grain arrow. The arrow sits outside the faces.
"""

import math
from pathlib import Path
from typing import Final

import ezdxf
from ezdxf import units
from ezdxf.math import Matrix44

from tile.sim.config import Face
from tile.sim.constants import ureg
from tile.sim.materials import LASER_KERF

# Reason: a 28.0 mm square on its corner is 39.6 mm wide, plus room to handle the sheet
CELL_MM: Final = 44.0
PER_ROW: Final = 7
ACI_BLUE: Final = 5
ACI_RED: Final = 1


def write_sheet(face: Face, grain_deg: list[int], path: Path) -> None:
    """Write one sheet, mm. The sheet's grain runs along x.

    Args:
        face: Which face to cut.
        grain_deg: One entry per face, left to right, top row first: 0 or 45 to the face's side.
        path: Destination .dxf file.
    """
    doc = ezdxf.new("R2010", units=units.MM)
    doc.layers.add("CUT", color=ACI_BLUE)
    doc.layers.add("ENGRAVE", color=ACI_RED)
    msp = doc.modelspace()
    half = ((face.side + LASER_KERF) / 2).to(ureg.mm).magnitude
    corners = [(-half, -half), (half, -half), (half, half), (-half, half)]
    for i, angle in enumerate(grain_deg):
        x, y = (i % PER_ROW) * CELL_MM, -(i // PER_ROW) * CELL_MM
        turn = Matrix44.z_rotate(math.radians(angle))
        square = msp.add_lwpolyline(corners, close=True, dxfattribs={"layer": "CUT"})
        square.transform(turn @ Matrix44.translate(x, y, 0))
    y = CELL_MM * 0.7
    red = {"layer": "ENGRAVE"}
    msp.add_line((0, y), (60, y), dxfattribs=red)
    msp.add_lwpolyline([(54, y - 4), (60, y), (54, y + 4)], dxfattribs=red)
    doc.saveas(path)
