"""poe tile-render: tile/output/renders/tile.png, one walnut tile up close."""

from pathlib import Path
from typing import Final

from tile.cad.render.scene import render_still
from tile.sim.config import load_design

RENDERS_DIR: Final = Path("tile/output/renders")
# Reason: 1600 x 1200 covers a 2x retina image at 800 px wide; 128 samples is clean for a matte scene
RESOLUTION: Final = (1600, 1200)
SAMPLES: Final = 128


def main() -> None:
    """Render the cfg.yml tile."""
    RENDERS_DIR.mkdir(parents=True, exist_ok=True)
    path = RENDERS_DIR / "tile.png"
    render_still(load_design().tile.floating_face, path, RESOLUTION, SAMPLES)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
