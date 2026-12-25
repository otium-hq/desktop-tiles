"""3D file writers: STEP for the shop and for FreeCAD, STL for a prototype print."""

from pathlib import Path

import cadquery as cq


def write_solid(solid: cq.Workplane, path: Path) -> None:
    """Write the solid in mm. The file ending picks the format, .step or .stl."""
    solid.export(str(path))
