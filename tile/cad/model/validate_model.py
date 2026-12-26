"""poe tile-validate: every design gate, printed. Exits non-zero on any failure."""

import sys

from tile.sim.config import load_design
from tile.sim.gates import run_gates


def validate() -> bool:
    """Print every gate.

    Returns:
        True if everything passes.
    """
    results = run_gates(load_design().tile)
    for g in results:
        verdict = "PASS" if g.passed else "FAIL"
        print(
            f"[{g.name}] designed {g.designed:.2f~P} vs limit {g.limit:.2f~P}: {verdict}"
        )
    return all(g.passed for g in results)


if __name__ == "__main__":
    sys.exit(0 if validate() else 1)
