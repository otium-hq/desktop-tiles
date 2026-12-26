"""Airflow network: does it keep its air and heat, does it match the one measurement, does the design rule hold?"""

import numpy as np
import pytest

from tile.sim.airflow_inputs import DUCT_TEST_DB, RANGES
from tile.sim.airflow_network import (
    Draws,
    check_conservation,
    draw,
    duct_test,
    front_area,
    hotter,
    slotted_front,
    solve,
)


@pytest.fixture(scope="module")
def draws() -> Draws:
    """Every tolerance at one of its ends."""
    return draw(corners=True)


def test_air_and_heat_are_conserved(draws):
    """Arrange: stacked tolerances. Act: solve the solid front. Assert: in = out within 1%."""
    # Arrange
    front = front_area(draws, 0 * draws["slots"], 0 * draws["slots"])

    # Act
    air = solve(draws, front)

    # Assert
    check_conservation(draws, air)


def test_model_can_reproduce_noctuas_duct_test():
    """Arrange: plain ranges. Act: predict the duct's gain. Assert: the measured band is inside the prediction."""
    # Arrange
    d = draw(corners=False)

    # Act
    low, high = np.percentile(duct_test(d).m_as(""), [10, 90])

    # Assert
    assert low < DUCT_TEST_DB[0] and high > DUCT_TEST_DB[1]


def test_as_open_as_a_slotted_tile_is_never_hotter(draws):
    """Arrange: the biggest slot area per tile on every tile. Act: compare. Assert: no draw runs hotter."""
    # Arrange
    per_tile = RANGES["slots"][1] + 0 * draws["slots"]
    base = solve(draws, slotted_front(draws))

    # Act
    walnut = solve(draws, front_area(draws, per_tile, per_tile))

    # Assert
    assert hotter(draws, base, walnut).m.max() < 1e-9
