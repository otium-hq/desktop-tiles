"""How each material looks in a Blender render. Choices tuned by eye, not sourced values."""

from typing import Final

from pydantic import BaseModel, ConfigDict


class Look(BaseModel):
    """Principled BSDF inputs for one material."""

    model_config = ConfigDict(frozen=True)

    base_color: tuple[float, float, float, float]
    metallic: float
    roughness: float


BLACK_PLASTIC: Final = Look(
    base_color=(0.02, 0.02, 0.02, 1.0), metallic=0.0, roughness=0.6
)
WALNUT: Final = Look(base_color=(0.13, 0.06, 0.03, 1.0), metallic=0.0, roughness=0.5)
