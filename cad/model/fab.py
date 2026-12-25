"""Full-set shop file (poe fab), written only after the owner picked a front and signed off.

Reason: looks and feel are a human call. The owner holds a sample and records it in cfg.yml.
"""

import sys
from pathlib import Path
from typing import Final

from cad.model.build import DIAGONAL, SLOTTED, STRAIGHT
from cad.model.sheet import write_sheet
from sim.config import Design, load_design
from sim.gates import run_gates

FAB_DIR: Final = Path("output/fab")


def write_fab(design: Design, out_dir: Path) -> None:
    """Write the 21-face sheet for the picked front.

    Args:
        design: Everything cfg.yml holds.
        out_dir: Destination folder; must exist.

    Raises:
        PermissionError: no front picked, or prototype_signoff is null.
        ValueError: a design gate fails.
    """
    tile = design.tile
    if tile.front is None or design.prototype_signoff is None:
        raise PermissionError(
            "tile.front or prototype_signoff is null: hold a sample first"
        )
    failed = [g for g in run_gates(tile) if not g.passed]
    if failed:
        raise ValueError(f"design gates failed: {failed}")
    match tile.front:
        case "slotted":
            face, parts = tile.flush_face, [SLOTTED] * 12 + [STRAIGHT] * 9
        case "solid":
            face, parts = tile.flush_face, [STRAIGHT] * 14 + [DIAGONAL] * 7
        case "floating":
            face, parts = tile.floating_face, [STRAIGHT] * 14 + [DIAGONAL] * 7
    write_sheet(tile, face, parts, out_dir / f"ponoko_{tile.front}_set.dxf")


def main() -> int:
    """Write output/fab/ from cfg.yml. Exits non-zero, with the reason, when refused."""
    FAB_DIR.mkdir(parents=True, exist_ok=True)
    try:
        write_fab(load_design(), FAB_DIR)
    except (PermissionError, ValueError) as refused:
        print(f"fab refused: {refused}")
        return 1
    print(f"wrote {FAB_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
