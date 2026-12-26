"""Full-set shop file (poe tile-fab), written only after the owner signed off.

Reason: looks and feel are a human call. The owner holds a sample and records it in cfg.yml.
"""

import sys
from pathlib import Path
from typing import Final

from tile.cad.model.sheet import write_sheet
from tile.sim.config import Design, load_design
from tile.sim.gates import run_gates

FAB_DIR: Final = Path("tile/output/fab")
# 21 faces: 15 straight or across, 6 diagonal, as in tile/pictures/front_floating.png
FULL_SET: Final = [0] * 15 + [45] * 6


def write_fab(design: Design, out_dir: Path) -> None:
    """Write the sheet for one server front.

    Args:
        design: Everything cfg.yml holds.
        out_dir: Destination folder; must exist.

    Raises:
        PermissionError: prototype_signoff is null.
        ValueError: a design gate fails.
    """
    if design.prototype_signoff is None:
        raise PermissionError("prototype_signoff is null: hold a sample first")
    failed = [g for g in run_gates(design.tile) if not g.passed]
    if failed:
        raise ValueError(f"design gates failed: {failed}")
    write_sheet(design.tile.floating_face, FULL_SET, out_dir / "walnut_set.dxf")


def main() -> int:
    """Write tile/output/fab/ from cfg.yml. Exits non-zero, with the reason, when refused."""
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
