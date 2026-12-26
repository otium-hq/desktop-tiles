"""Design inputs loaded from cfg.yml.

No defaults on purpose: a null shape raises a validation error, so nothing
gets built on a value nobody chose. Only the owner's sign-off may be null.
"""

from pathlib import Path
from typing import Final

import pint
import yaml
from pydantic import BaseModel, ConfigDict, field_validator

from tile.sim.constants import ureg

CFG_PATH: Final = Path("tile/cfg.yml")


class Lengths(BaseModel):
    """Parses strings like '26.0 mm' into pint lengths."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    @field_validator("*", mode="before")
    @classmethod
    def _parse_quantity_string(cls, value: object) -> object:
        """Other values pass to the type check."""
        if isinstance(value, str) and value.split()[-1] == "mm":
            return ureg.Quantity(value)
        return value


class Face(Lengths):
    """A square of walnut."""

    material: str  # key into sim/materials.py SHEETS
    side: pint.Quantity


class FloatingFace(Face):
    """A face held off the tile by foam pads."""

    standoff: pint.Quantity
    pad_side: pint.Quantity
    pad_inset: pint.Quantity


class Tile(BaseModel):
    """The walnut tile's two kinds of face."""

    model_config = ConfigDict(frozen=True)

    floating_face: FloatingFace
    flush_face: Face


class Design(BaseModel):
    """Everything cfg.yml holds. prototype_signoff stays None until the owner signs off."""

    model_config = ConfigDict(frozen=True)

    tile: Tile
    prototype_signoff: str | None


def load_design(path: Path = CFG_PATH) -> Design:
    """Read cfg.yml.

    Args:
        path: YAML file with a `tile:` mapping and a `prototype_signoff:` entry.

    Returns:
        Validated Design.

    Raises:
        pydantic.ValidationError: if any shape field is null or missing.
    """
    return Design(**yaml.safe_load(path.read_text()))
