"""Design gates: the shops can make it, and it survives being clipped in."""

from sim.config import load_design
from sim.constants import ureg
from sim.gates import run_gates


def test_cfg_design_passes_every_gate():
    """Arrange: cfg.yml. Act: gates. Assert: all pass."""
    # Act
    results = run_gates(load_design().tile)

    # Assert
    assert all(r.passed for r in results), results


def test_strips_too_thin_to_laser_fail():
    """Arrange: slots 3.6 mm apart, so veneer strips of 0.6 mm. Assert: the strip gate fails."""
    # Arrange
    tile = load_design().tile
    tight = tile.slots.model_copy(update={"pitch": 3.6 * ureg.mm})

    # Act
    results = {r.name: r for r in run_gates(tile.model_copy(update={"slots": tight}))}

    # Assert
    assert not results["veneer_strip"].passed


def test_slots_reaching_a_hook_fail():
    """Arrange: slots 7.0 mm apart, so the outer ones run into the hooks. Assert: the hook gate fails."""
    # Arrange
    tile = load_design().tile
    wide = tile.slots.model_copy(update={"pitch": 7.0 * ureg.mm})

    # Act
    results = {r.name: r for r in run_gates(tile.model_copy(update={"slots": wide}))}

    # Assert
    assert not results["slot_to_hook"].passed
