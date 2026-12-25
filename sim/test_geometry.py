"""The walnut base is Framework's tile with a thinner front. Its back is what clips in, so that never changes."""

import math

import cadquery as cq
import pytest

from cad.model.tile import build_base, load_blank
from sim.config import load_design

# Reason: Framework's CAD, back of the skin. Hooks and tabs are all below it.
CLIPS_TOP_MM = 2.1


def _clips_volume(solid: cq.Workplane) -> float:
    """Volume of everything behind the skin."""
    below = cq.Workplane("XY").box(40, 40, CLIPS_TOP_MM, centered=(True, True, False))
    return solid.intersect(below).val().Volume()


def test_slotted_base_keeps_frameworks_clips():
    """Arrange: Framework's blank. Act: build the slotted base. Assert: hooks and tabs lost nothing."""
    # Arrange
    expected = _clips_volume(load_blank())

    # Act
    base = build_base(load_design().tile, slotted=True)

    # Assert
    assert base.val().isValid()
    assert _clips_volume(base) == pytest.approx(expected, rel=1e-6)


def test_base_is_thinner_by_the_face():
    """Arrange: 4.40 mm blank, 0.60 mm veneer. Act: build. Assert: 3.80 mm over the hooks."""
    # Act
    height = build_base(load_design().tile, slotted=False).val().BoundingBox().zlen

    # Assert
    assert height == pytest.approx(3.80, abs=0.001)


def test_slots_remove_the_hand_calculated_volume():
    """Arrange: 3 slots 2.4 x 19 with a 2.2 bar, so 6 openings 2.4 x 8.4, round ends, through 1.70. Assert: that volume is gone."""
    # Arrange
    tile = load_design().tile
    opening = 2.4 * 8.4 - (4 - math.pi) * 1.2**2
    expected = 6 * opening * 1.70

    # Act
    removed = (
        build_base(tile, slotted=False).val().Volume()
        - build_base(tile, slotted=True).val().Volume()
    )

    # Assert: 2% slack, the middle slot swallows two small pockets Framework already has there
    assert removed == pytest.approx(expected, rel=0.02)


def test_slots_land_between_the_hooks():
    """Arrange: rows at -4.6, 0, 4.6 mm. Act: probe the skin. Assert: air in each slot, plastic between and in the crossbar."""
    # Arrange
    base = build_base(load_design().tile, slotted=True).val()
    air = [(x, y, 3.0) for x in (-5, 5) for y in (-4.6, 0, 4.6)]
    plastic = [(5, 2.3, 3.0), (5, -2.3, 3.0), (0, 4.6, 3.0), (0, 0, 3.0)]

    # Act
    inside = [base.isInside(cq.Vector(*p)) for p in air + plastic]

    # Assert
    assert inside == [False] * len(air) + [True] * len(plastic)
