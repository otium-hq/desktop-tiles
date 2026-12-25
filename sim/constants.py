"""Unit registry and Framework's tile numbers, read off their CAD."""

from typing import Final

import pint

ureg = pint.UnitRegistry()

# Reason: from FRAMEWORK_DESKTOP_BLANK_TILE.stp and fw_desktop_front_cover.stl, commit 75ee2c43.
TILE_SIDE: Final = 28.50 * ureg.mm
TILE_HEIGHT: Final = 4.40 * ureg.mm  # over the hooks
TILE_PITCH: Final = 28.60 * ureg.mm  # slot to slot in the cover
