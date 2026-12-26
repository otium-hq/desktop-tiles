"""Design gates: faces never touch, stay flat, and let the air out."""

import pytest

from tile.sim.config import FloatingFace, load_design
from tile.sim.constants import ureg
from tile.sim.gates import edge_opening, run_gates


def _gate_passes(name: str, face: FloatingFace) -> bool:
    """Swap in the face and read one gate."""
    tile = load_design().tile.model_copy(update={"floating_face": face})
    return {r.name: r.passed for r in run_gates(tile)}[name]


def test_cfg_design_passes_every_gate():
    """Arrange: cfg.yml. Act: gates. Assert: all pass."""
    # Act
    results = run_gates(load_design().tile)

    # Assert
    assert all(r.passed for r in results), results


def test_big_pads_choke_the_edge():
    """Arrange: 10 mm pads, 4 x 6 x 2.2 x 0.85 = 45 mm2 left. Assert: the edge gate fails."""
    # Arrange
    face = load_design().tile.floating_face
    choked = face.model_copy(update={"pad_side": 10 * ureg.mm})

    # Act / Assert
    assert edge_opening(choked).magnitude == pytest.approx(44.9, abs=0.1)
    assert not _gate_passes("edge_opening", choked)


def test_wide_face_would_cup():
    """Arrange: 28 mm face, needs 2.15 mm of wood. Assert: 1.9 mm fails."""
    # Arrange
    face = load_design().tile.floating_face
    wide = face.model_copy(update={"side": 28 * ureg.mm})

    # Act / Assert
    assert not _gate_passes("thickness", wide)
