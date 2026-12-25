"""poe fronts: pictures of the server's whole front, straight on and to scale, for picking a look.

Plain SVG, turned into PNG by rsvg-convert. Sizes come from cfg.yml, colors are by eye.
"""

import random
import subprocess
from pathlib import Path
from typing import Final

import pint

from cad.model.tile import slot_rows
from sim.config import Tile, load_design
from sim.constants import TILE_PITCH, TILE_SIDE, ureg

PICTURES_DIR: Final = Path("tile/pictures")
# Three walnut fronts, then Framework's own gray and black sets
FRONTS: Final = ("solid", "slotted", "floating", "gray", "black")
COLUMNS: Final = 3
ROWS: Final = 7
SLOTTED_ROWS: Final = 4
# Reason: Framework's cover CAD is 96.8 x 218.25. The foot and ports under it are by eye.
COVER_MM: Final = (96.8, 218.25)
FOOT_MM: Final = 10.0
PAD_MM: Final = 8.0
PX_PER_MM: Final = 5
# Reason: read off Framework's photos: 12 grooves 1.4 wide, 0.95 bars between
GROOVES: Final = 12
GROOVE_MM: Final = 1.4
BAR_MM: Final = 0.95
# fmt: off
# Grain per tile, row by row, mixed like the owner's rendering
ANGLES: Final = (0, 90, 0, 90, 45, 90, 0, 90, 0, 45, 135, 45, 0, 90, 0, 0, 45, 90, 135, 90, 0)
# fmt: on
BROWNS: Final = ("#6b4229", "#5d3822", "#74492e", "#523019", "#664027")
STREAKS: Final = ("#2e1a0e", "#3c2414", "#8d5f3e")
SILVER: Final = "#d9dadb"
BLACK: Final = "#1b1b1c"


def _mm(length: pint.Quantity) -> float:
    """Bare mm number, for SVG text only."""
    return length.to(ureg.mm).magnitude


def _rect(w: float, h: float, extra: str, x: float = 0, y: float = 0) -> str:
    """One SVG rect, centred on x, y."""
    return (
        f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" '
        f'width="{w:.2f}" height="{h:.2f}" {extra}/>'
    )


def _grain(seed: int) -> str:
    """Walnut: a brown square with wavy darker and lighter lines along x. Big enough to turn under a tile."""
    rng = random.Random(seed)
    size = 21.0
    lines = [_rect(2 * size, 2 * size, f'fill="{rng.choice(BROWNS)}"')]
    y = -size
    while y < size:
        y += rng.uniform(0.25, 1.1)
        bend = rng.uniform(-0.8, 0.8)
        lines.append(
            f'<path d="M{-size},{y:.2f} Q0,{y + bend:.2f} {size},{y + bend / 3:.2f}" '
            f'fill="none" stroke="{rng.choice(STREAKS)}" '
            f'stroke-width="{rng.uniform(0.08, 0.5):.2f}" '
            f'opacity="{rng.uniform(0.15, 0.6):.2f}"/>'
        )
    return "".join(lines)


def _grooved(color: str, dark: str) -> str:
    """Framework's slotted straight tile, grooves along x."""
    side = _mm(TILE_SIDE)
    first = -side / 2 + BAR_MM + GROOVE_MM / 2
    pitch = (side - BAR_MM) / GROOVES
    return _rect(side, side, f'rx="0.3" fill="{color}"') + "".join(
        _rect(27, GROOVE_MM, f'rx="0.3" fill="{dark}"', y=first + i * pitch)
        for i in range(GROOVES)
    )


def _slots(tile: Tile, index: int) -> str:
    """Slots in the veneer. Framework's grooves run across them, so every groove opens into every slot."""
    margin = 2 * _mm(tile.slots.face_margin)
    width, length = _mm(tile.slots.width) + margin, _mm(tile.slots.length) + margin
    shape = f'rx="{width / 2}"'
    holes = "".join(_rect(length, width, shape, y=y) for y in slot_rows(tile))
    below = _grooved("#262627", "#040404")
    return (
        f'<clipPath id="slot{index}">{holes}</clipPath>'
        f'<g clip-path="url(#slot{index})"><g transform="rotate(90)">{below}</g></g>'
    )


def _walnut(tile: Tile, front: str, index: int, angle: int) -> str:
    """One walnut tile. Diagonal is a straight square with its grain turned."""
    floating = front == "floating"
    face = tile.floating_face if floating else tile.flush_face
    size = _mm(face.side)
    side = _mm(TILE_SIDE)
    under = (
        _grooved("#1d1d1e", "#0c0c0d")
        + _rect(size, size, 'fill="#000" opacity="0.7" filter="url(#blur)"', 0.4, 0.8)
        if floating
        else _rect(side, side, f'fill="{BLACK}"')
    )
    slots = _slots(tile, index) if front == "slotted" and _is_slotted(index) else ""
    return (
        f'{under}<clipPath id="face{index}">{_rect(size, size, "")}</clipPath>'
        f'<g clip-path="url(#face{index})"><g transform="rotate({angle % 90})">'
        f"{_grain(index)}</g></g>{slots}"
    )


def _is_slotted(index: int) -> bool:
    """Top rows, where the case's grille is."""
    return index < SLOTTED_ROWS * COLUMNS


def _tile(tile: Tile, front: str, index: int) -> str:
    """One tile at its place in the 3 x 7 grid."""
    angle = 90 if front == "slotted" and _is_slotted(index) else ANGLES[index]
    match front:
        case "gray":
            inner = _grooved("#b9babb", "#77787a")
        case "black":
            inner = _grooved("#2c2c2d", "#101011")
        case _:
            inner = _walnut(tile, front, index, angle)
    row, column = divmod(index, COLUMNS)
    pitch = _mm(TILE_PITCH)
    x, y = (column - 1) * pitch, (row + 0.5) * pitch
    turn = angle - angle % 90
    return f'<g class="tile" transform="translate({x:.2f} {y:.2f}) rotate({turn})">{inner}</g>'


def front_svg(tile: Tile, front: str) -> str:
    """Draw one server front.

    Args:
        tile: Shapes from cfg.yml.
        front: One of FRONTS.

    Returns:
        SVG text, 1 unit = 1 mm.
    """
    cover_w, cover_h = COVER_MM
    w, h = cover_w + 2 * PAD_MM, cover_h + FOOT_MM + 2 * PAD_MM
    case = BLACK if front == "black" else SILVER
    dark = 'rx="1" fill="#0b0b0b"'
    grid_h = ROWS * _mm(TILE_PITCH)
    foot_y = cover_h + FOOT_MM / 2 - 4
    tiles = "".join(_tile(tile, front, i) for i in range(ROWS * COLUMNS))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-w / 2} {-PAD_MM} {w} {h}" '
        f'width="{w * PX_PER_MM}" height="{h * PX_PER_MM}">'
        '<defs><filter id="blur" x="-20%" y="-20%" width="140%" height="140%">'
        '<feGaussianBlur stdDeviation="0.6"/></filter></defs>'
        f"{_rect(w, h, 'fill="#f3efe6"', y=h / 2 - PAD_MM)}"
        f"{_rect(cover_w, cover_h + FOOT_MM, f'rx="2" fill="{case}"', y=(cover_h + FOOT_MM) / 2)}"
        f"{_rect(9, 3, dark, -26, foot_y + 4)}{_rect(14, 4.5, dark, 25, foot_y + 4)}"
        f'<g transform="translate(0 5.5)">{_rect(87, grid_h + 1, dark, y=grid_h / 2)}{tiles}</g></svg>'
    )


def main() -> None:
    """Write one PNG per front."""
    PICTURES_DIR.mkdir(parents=True, exist_ok=True)
    tile = load_design().tile
    for front in FRONTS:
        path = PICTURES_DIR / f"front_{front}.png"
        subprocess.run(
            ["rsvg-convert", "--output", str(path)],
            input=front_svg(tile, front).encode(),
            check=True,
        )
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
