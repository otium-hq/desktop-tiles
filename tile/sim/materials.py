"""Walnut, glue and what the shops can do. Each value names its source."""

from typing import Final

import pint
from pydantic import BaseModel, ConfigDict

from tile.sim.constants import ureg


class Sheet(BaseModel):
    """One kind of walnut sheet and the thickness it can come in."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    thinnest: pint.Quantity
    thickest: pint.Quantity

    @property
    def thickness(self) -> pint.Quantity:
        """Middle of the range."""
        return (self.thinnest + self.thickest) / 2


SHEETS: Final[dict[str, Sheet]] = {
    # Reason: https://www.ponoko.com/materials/walnut-veneer, glue on the back, assumed included
    "walnut_veneer": Sheet(thinnest=0.50 * ureg.mm, thickest=0.70 * ureg.mm),
    # Reason: no shop lists 2 mm. This is what we ask for: planed to 2.0 +/-0.1
    "walnut_solid": Sheet(thinnest=1.90 * ureg.mm, thickest=2.10 * ureg.mm),
}
# Reason: help.ponoko.com 4442594: "parts will be smaller and holes larger than in the cutting file"
LASER_KERF: Final = 0.20 * ureg.mm
# Reason: help.ponoko.com 9358110, laser on wood, rounded up
LASER_ACCURACY: Final = 0.13 * ureg.mm
# Reason: our guess for placing a face by hand against a corner jig
GLUE_ACCURACY: Final = 0.15 * ureg.mm
# Reason: our guess for foam tape thickness
FOAM_ACCURACY: Final = 0.15

# Reason: walnut across the grain, per 1% moisture, flat sawn, the worse direction. USDA Wood Handbook, as quoted in
# thesolidwoodflooringcompany.com WoodMovement.pdf
WALNUT_SWELL: Final = 0.00274
# Reason: our assumption for a heated living room, summer to winter, in % moisture
MOISTURE_SWING: Final = 4
# Reason: our limit, a quarter of the 2 mm gap. More looks crooked next to its neighbour
CUP_LIMIT: Final = 0.50 * ureg.mm
# Reason: tile/sim/airflow.md: this open, a front is never worse than Framework's own slotted tiles
OPENING_LIMIT: Final = 70 * ureg.mm**2
