"""Face drawing: the dimensions a shop needs to quote it, measured from the design."""

import pytest

from tile.cad.drawing.drawing import build_drawing
from tile.sim.config import load_design


def test_drawing_dimensions_measure_the_face():
    """Arrange: cfg.yml. Act: build drawing. Assert: side twice, thickness, pad centre from the centerline, pad side."""
    # Arrange
    expected = [26.0, 26.0, 2.0, 9.0, 4.0]

    # Act
    dims = (
        build_drawing(load_design().tile.floating_face).modelspace().query("DIMENSION")
    )

    # Assert
    assert sorted(d.get_measurement() for d in dims) == pytest.approx(
        sorted(expected), abs=0.01
    )
