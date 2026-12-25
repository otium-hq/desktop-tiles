"""Unit registry and Framework's tile numbers, read off their CAD. Shop limits live in sim/materials.py."""

from typing import Final

import pint

ureg = pint.UnitRegistry()

# Reason: all from FRAMEWORK_DESKTOP_BLANK_TILE.stp and fw_desktop_front_cover.stl, commit 75ee2c43.
TILE_SIDE: Final = 28.50 * ureg.mm
TILE_HEIGHT: Final = 4.40 * ureg.mm  # over the hooks
SKIN_BACK: Final = 2.10 * ureg.mm  # hooks and tabs end here, the flat skin starts
TILE_PITCH: Final = 28.60 * ureg.mm  # slot to slot in the cover
RIM_ABOVE_TILE: Final = 0.10 * ureg.mm  # cover's rim over the tile's face
# Reason: each hook's inner side lies on the line |x| + |y| = 17.40
HOOK_LINE: Final = 17.40 * ureg.mm
HOOK_POST: Final = 0.60 * ureg.mm
