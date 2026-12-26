"""The owner's gate: no full set until someone has held a sample and signed off."""

import ezdxf
import pytest

from tile.cad.model.fab import write_fab
from tile.sim.config import load_design


def test_fab_refuses_without_signoff(tmp_path):
    """Arrange: signoff null. Act / Assert: refused, nothing written."""
    # Arrange
    unsigned = load_design().model_copy(update={"prototype_signoff": None})

    # Act / Assert
    with pytest.raises(PermissionError, match="prototype_signoff"):
        write_fab(unsigned, tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_fab_writes_21_faces_after_signoff(tmp_path):
    """Arrange: signed off. Act: fab. Assert: one sheet, 21 cut lines."""
    # Arrange
    signed = load_design().model_copy(update={"prototype_signoff": "2026-12-26 test"})

    # Act
    write_fab(signed, tmp_path)
    (path,) = tmp_path.iterdir()

    # Assert
    cuts = ezdxf.readfile(path).modelspace().query('LWPOLYLINE[layer=="CUT"]')
    assert len(cuts) == 21
