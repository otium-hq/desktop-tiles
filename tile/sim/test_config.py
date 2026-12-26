"""Config gate: nothing gets built on a value nobody chose."""

from pathlib import Path

import pydantic
import pytest

from tile.sim.config import load_design
from tile.sim.constants import ureg


def test_quantity_strings_parse_to_mm():
    """Arrange: cfg.yml. Act: load. Assert: a string became a pint length."""
    # Act
    design = load_design()

    # Assert
    assert design.tile.flush_face.side.to(ureg.mm).magnitude == pytest.approx(27.8)


def test_null_standoff_is_refused(tmp_path: Path):
    """Arrange: standoff null. Act / Assert: validation error, not a default."""
    # Arrange
    cfg = tmp_path / "cfg.yml"
    cfg.write_text(Path("tile/cfg.yml").read_text().replace('"2.2 mm"', "null"))

    # Act / Assert
    with pytest.raises(pydantic.ValidationError):
        load_design(cfg)
