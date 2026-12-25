"""poe build: the order's files in tile/, and prototype STLs in output/prototype/."""

from pathlib import Path
from typing import Final

from cad.model.exports import write_solid
from cad.model.sheet import Part, write_sheet
from cad.model.tile import build_base
from sim.config import load_design

TILE_DIR: Final = Path("tile")
PROTOTYPE_DIR: Final = Path("output/prototype")
# Reason: a square turns by hand, so straight and across are one cut. Only diagonal needs its own.
STRAIGHT: Final = Part(slotted=False, grain_deg=0)
DIAGONAL: Final = Part(slotted=False, grain_deg=45)
SLOTTED: Final = Part(slotted=True, grain_deg=0)
VENEER_TRIAL: Final = [STRAIGHT] * 4 + [DIAGONAL] * 2 + [SLOTTED] * 3
HARDWOOD_TRIAL: Final = [STRAIGHT] * 2 + [DIAGONAL] * 2


def main() -> None:
    """Build everything the trial order needs from cfg.yml."""
    tile = load_design().tile
    PROTOTYPE_DIR.mkdir(parents=True, exist_ok=True)
    for name, slotted in (("base_solid", False), ("base_slotted", True)):
        base = build_base(tile, slotted)
        write_solid(base, TILE_DIR / f"{name}.step")
        write_solid(base, PROTOTYPE_DIR / f"{name}.stl")
    write_sheet(
        tile, tile.flush_face, VENEER_TRIAL, TILE_DIR / "ponoko_veneer_trial.dxf"
    )
    write_sheet(
        tile, tile.floating_face, HARDWOOD_TRIAL, TILE_DIR / "ponoko_hardwood_trial.dxf"
    )
    print(f"wrote bases and Ponoko sheets to {TILE_DIR}, STLs to {PROTOTYPE_DIR}")


if __name__ == "__main__":
    main()
