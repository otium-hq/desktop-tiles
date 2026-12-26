"""Shop files: what the laser cuts comes out at the size we designed."""

import ezdxf
import pytest
from ezdxf import bbox

from tile.cad.model.sheet import write_sheet
from tile.sim.config import load_design


def test_faces_are_drawn_bigger_by_the_kerf(tmp_path):
    """Arrange: 26 mm face, 0.2 mm kerf, one straight and one diagonal. Act: write.

    Assert: drawn 26.2, so it's cut at 26.0. The diagonal is that square on its corner: 26.2 x 1.4142.
    """
    # Arrange
    path = tmp_path / "sheet.dxf"

    # Act
    write_sheet(load_design().tile.floating_face, [0, 45], path)
    cuts = list(ezdxf.readfile(path).modelspace().query('LWPOLYLINE[layer=="CUT"]'))
    boxes = [bbox.extents([c]) for c in cuts]

    # Assert
    assert [b.size.x for b in boxes] == pytest.approx([26.2, 37.05], abs=0.01)
    assert [b.center.x for b in boxes] == pytest.approx([0, 44], abs=0.001)
