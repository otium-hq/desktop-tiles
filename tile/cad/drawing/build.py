"""poe tile-drawing: the wood shop's PDF, and pictures of the Ponoko sheets for the order note."""

from pathlib import Path
from typing import Final

import ezdxf

from tile.cad.drawing.drawing import build_drawing, write_page
from tile.sim.config import load_design

PDF_PATH: Final = Path("tile/order/walnut_face_drawing.pdf")
PICTURES_DIR: Final = Path("tile/pictures")
SHEETS: Final = ("ponoko_veneer_trial", "ponoko_solid_trial")


def main() -> None:
    """Draw from cfg.yml and from the sheets poe tile-build wrote."""
    PICTURES_DIR.mkdir(parents=True, exist_ok=True)
    write_page(build_drawing(load_design().tile.floating_face), PDF_PATH)
    for name in SHEETS:
        write_page(
            ezdxf.readfile(f"tile/order/{name}.dxf"), PICTURES_DIR / f"{name}.png"
        )
    print(f"wrote {PDF_PATH} and sheet pictures to {PICTURES_DIR}")


if __name__ == "__main__":
    main()
