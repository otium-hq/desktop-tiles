"""Pictures: the Blender still and the whole-front SVG."""

import struct
from pathlib import Path

from tile.cad.render.fronts import FRONTS, front_svg
from tile.cad.render.scene import render_still
from tile.sim.config import load_design


def _png_size(path: Path) -> tuple[int, int]:
    """Width and height from the PNG IHDR chunk."""
    header = path.read_bytes()[:24]
    assert header[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", header[16:24])


def test_render_writes_png_at_requested_size(tmp_path):
    """Arrange: tiny size, few samples. Act: render. Assert: PNG of that size."""
    # Arrange
    path = tmp_path / "tile.png"

    # Act
    render_still(
        load_design().tile.floating_face, path, resolution=(320, 240), samples=4
    )

    # Assert
    assert _png_size(path) == (320, 240)


def test_front_picture_has_21_tiles():
    """Arrange: every front. Act: draw. Assert: 21 tiles each."""
    # Arrange
    tile = load_design().tile

    # Act
    counts = [front_svg(tile, front).count('class="tile"') for front in FRONTS]

    # Assert
    assert counts == [21] * len(FRONTS)
