"""poe validate-model: shop gates and solid validity. Exits non-zero on any failure."""

import sys

from cad.model.tile import build_base
from sim.config import load_design
from sim.gates import run_gates


def validate() -> bool:
    """Print every gate and check both bases are valid solids.

    Returns:
        True if everything passes.
    """
    tile = load_design().tile
    results = run_gates(tile)
    for g in results:
        print(
            f"[{g.name}] designed {g.designed:.2f~P} vs limit {g.limit:.2f~P}: {'PASS' if g.passed else 'FAIL'}"
        )
    valid = all(build_base(tile, slotted).val().isValid() for slotted in (False, True))
    print(f"[solids] valid BRep: {'PASS' if valid else 'FAIL'}")
    return valid and all(g.passed for g in results)


if __name__ == "__main__":
    sys.exit(0 if validate() else 1)
