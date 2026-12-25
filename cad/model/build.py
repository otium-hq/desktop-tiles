"""poe build: the trial order's sheets and the assembled tile, all in tile/."""

from pathlib import Path
from typing import Final

import cadquery as cq

from cad.model.sheet import write_sheet
from cad.model.tile import build_face, build_pads, load_blank
from sim.config import FloatingFace, load_design

TILE_DIR: Final = Path("tile")
# Grain to the face's side. A square turns by hand, so straight and across are one cut.
VENEER_TRIAL: Final = [0] * 4 + [45] * 2
SOLID_TRIAL: Final = [0] * 2 + [45] * 2


def write_assembly(face: FloatingFace, path: Path) -> None:
    """Write tile, pads and face as one STEP with named, colored parts."""
    assembly = (
        cq.Assembly(name="walnut_tile")
        .add(load_blank(), name="framework_tile", color=cq.Color(0.1, 0.1, 0.1))
        .add(build_pads(face), name="foam_pads", color=cq.Color(0.2, 0.2, 0.2))
        .add(build_face(face), name="walnut_face", color=cq.Color(0.36, 0.2, 0.1))
    )
    assembly.export(str(path))


def main() -> None:
    """Build everything from cfg.yml."""
    tile = load_design().tile
    write_assembly(tile.floating_face, TILE_DIR / "walnut_tile.step")
    write_sheet(tile.flush_face, VENEER_TRIAL, TILE_DIR / "ponoko_veneer_trial.dxf")
    write_sheet(tile.floating_face, SOLID_TRIAL, TILE_DIR / "ponoko_solid_trial.dxf")
    print(f"wrote walnut_tile.step and the Ponoko sheets to {TILE_DIR}")


if __name__ == "__main__":
    main()
