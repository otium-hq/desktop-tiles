"""What the shops sell and what they can make. Each value names its page, read 2026-12-24."""

from typing import Final

import pint
from pydantic import BaseModel, ConfigDict

from sim.constants import ureg


class Sheet(BaseModel):
    """One Ponoko wood. Sheet size, kerf and accuracy are the same for all we use."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    name: str
    thinnest: pint.Quantity
    thickest: pint.Quantity
    min_feature: pint.Quantity

    @property
    def thickness(self) -> pint.Quantity:
        """Middle of the range the shop promises."""
        return (self.thinnest + self.thickest) / 2


SHEETS: Final[dict[str, Sheet]] = {
    # Reason: https://www.ponoko.com/materials/walnut-veneer, adhesive on the back, assumed included
    "walnut_veneer": Sheet(
        name="Walnut Adhesive-Backed Veneer",
        thinnest=0.50 * ureg.mm,
        thickest=0.70 * ureg.mm,
        min_feature=1.00 * ureg.mm,
    ),
    # Reason: https://www.ponoko.com/materials/walnut-hardwood, the 3.20 mm option
    "walnut_hardwood": Sheet(
        name="Walnut Hardwood 3.2 mm",
        thinnest=2.90 * ureg.mm,
        thickest=3.50 * ureg.mm,
        min_feature=3.00 * ureg.mm,
    ),
}
SHEET_LENGTH: Final = 599 * ureg.mm
SHEET_WIDTH: Final = 295 * ureg.mm
# Reason: help.ponoko.com 4442594: "parts will be smaller and holes larger than in the cutting file"
LASER_KERF: Final = 0.20 * ureg.mm
LASER_ACCURACY: Final = 0.13 * ureg.mm
# Reason: our guess for placing a face by hand against a corner jig
GLUE_ACCURACY: Final = 0.15 * ureg.mm

# Reason: walnut across the grain, per 1% moisture, flat sawn, the worse direction. USDA Wood Handbook, as quoted in
# thesolidwoodflooringcompany.com WoodMovement.pdf
WALNUT_SWELL: Final = 0.00274
# Reason: our assumption for a heated living room, summer to winter, in % moisture
MOISTURE_SWING: Final = 4

# Reason: https://www.protolabs.com/services/3d-printing/stereolithography/, normal resolution, ABS-Like Black
SLA_MIN_WALL: Final = 0.254 * ureg.mm
SLA_MIN_HOLE: Final = 0.635 * ureg.mm
SLA_TENSILE: Final = 48.3 * ureg.MPa
# Reason: our assumption for one thumb on the middle of the tile, and the usual margin for brittle resin
THUMB_PRESS: Final = 40 * ureg.N
SAFETY_FACTOR: Final = 2.0
