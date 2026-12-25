"""Shop files: what the laser cuts comes out at the size we designed."""

import ezdxf
import pytest
from ezdxf import bbox

from cad.model.sheet import Part, write_sheet
from sim.config import load_design


def test_face_is_drawn_bigger_by_the_kerf(tmp_path):
    """Arrange: one 27.8 mm face, 0.2 mm kerf. Act: write the sheet. Assert: drawn 28.0, so it's cut at 27.8."""
    # Arrange
    tile = load_design().tile
    path = tmp_path / "sheet.dxf"

    # Act
    write_sheet(tile, tile.flush_face, [Part(slotted=False, grain_deg=0)], path)
    cuts = ezdxf.readfile(path).modelspace().query('*[layer=="CUT"]')

    # Assert
    assert bbox.extents(cuts).size.x == pytest.approx(28.0, abs=0.001)


def test_slotted_face_has_smaller_drawn_slots(tmp_path):
    """Arrange: 3.0 mm face slots. Act: write. Assert: outline plus 3 slots, each drawn 2.8 wide."""
    # Arrange
    tile = load_design().tile
    path = tmp_path / "sheet.dxf"

    # Act
    write_sheet(tile, tile.flush_face, [Part(slotted=True, grain_deg=0)], path)
    cuts = list(ezdxf.readfile(path).modelspace().query('LWPOLYLINE[layer=="CUT"]'))
    heights = sorted(bbox.extents([c]).size.y for c in cuts)
    centres = sorted(bbox.extents([c]).center.y for c in cuts)

    # Assert
    assert heights == pytest.approx([2.8, 2.8, 2.8, 28.0], abs=0.001)
    assert centres == pytest.approx([-4.6, 0, 0, 4.6], abs=0.001)
