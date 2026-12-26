"""The assembled tile: walnut face on foam pads over Framework's tile."""

import pytest

from tile.cad.model.tile import build_face, build_pads, load_blank
from tile.sim.config import load_design


def test_pads_land_in_the_corners():
    """Arrange: 26 mm face, 4 mm pads, 2 mm in. Act: build. Assert: centres 9 mm from the middle, both ways."""
    # Act
    pads = build_pads(load_design().tile.floating_face).solids().vals()
    centres = sorted((round(p.Center().x, 3), round(p.Center().y, 3)) for p in pads)

    # Assert
    assert centres == [(-9, -9), (-9, 9), (9, -9), (9, 9)]


def test_face_stands_on_the_pads_and_nothing_overlaps():
    """Arrange: blank 4.40 high, 2.2 foam, 2.0 walnut. Assert: top at 8.60, no shared volume."""
    # Arrange
    face_cfg = load_design().tile.floating_face
    blank, pads, face = load_blank(), build_pads(face_cfg), build_face(face_cfg)

    # Act
    top = face.val().BoundingBox().zmax
    shared = [
        a.intersect(b).solids().size()
        for a, b in ((blank, pads), (pads, face), (blank, face))
    ]

    # Assert
    assert top == pytest.approx(8.60, abs=0.001)
    assert shared == [0, 0, 0]
