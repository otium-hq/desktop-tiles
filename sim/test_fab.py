"""The owner's gate: no full set until someone has held a sample, picked a front and signed off."""

import pytest

from cad.model.fab import write_fab
from sim.config import load_design


def test_fab_refuses_without_signoff(tmp_path):
    """Arrange: front picked, signoff null. Act / Assert: refused, nothing written."""
    # Arrange
    design = load_design()
    picked = design.model_copy(
        update={
            "tile": design.tile.model_copy(update={"front": "solid"}),
            "prototype_signoff": None,
        }
    )

    # Act / Assert
    with pytest.raises(PermissionError, match="prototype_signoff"):
        write_fab(picked, tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_fab_writes_the_picked_front_after_signoff(tmp_path):
    """Arrange: floating front, signed off. Act: fab. Assert: the sheet for that front is there."""
    # Arrange
    design = load_design()
    signed = design.model_copy(
        update={
            "tile": design.tile.model_copy(update={"front": "floating"}),
            "prototype_signoff": "2026-12-26 test",
        }
    )

    # Act
    write_fab(signed, tmp_path)

    # Assert
    assert [p.name for p in tmp_path.iterdir()] == ["ponoko_floating_set.dxf"]
