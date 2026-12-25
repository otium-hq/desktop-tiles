"""Base drawing: the dimensions a shop needs to quote it, measured from the design."""

import pytest

from cad.drawing.drawing import build_drawing
from sim.config import load_design


def test_drawing_dimensions_measure_the_base():
    """Arrange: cfg.yml. Act: build drawing. Assert: width, height, slot length, slot width, pitch, crossbar."""
    # Arrange
    expected = [28.4, 3.8, 19.0, 2.4, 4.6, 2.2]

    # Act
    dims = build_drawing(load_design().tile).modelspace().query("DIMENSION")

    # Assert
    assert sorted(d.get_measurement() for d in dims) == pytest.approx(
        sorted(expected), abs=0.01
    )
