"""Drawing of the slotted base for the print shop: front view, side view, dimensions, notes.

ezdxf draws real DIMENSION entities headless; the front view is the solid's own flat face.
"""

import subprocess
from pathlib import Path
from typing import Final

from cadquery.occ_impl.exporters.dxf import DxfDocument
from ezdxf.addons.drawing import Frontend, RenderContext, layout, svg
from ezdxf.addons.drawing.config import BackgroundPolicy, ColorPolicy, Configuration
from ezdxf.document import Drawing

from cad.model.tile import build_base, slot_rows
from sim.config import Tile
from sim.constants import ureg

DXF_VERSION: Final = "R2010"
VIEW_GAP_MM: Final = 14.0  # front view to side view
DIM_OFFSET_MM: Final = 5.0  # part edge to dimension line
TEXT_MM: Final = 1.2
# Reason: ezdxf's EZDXF styles assume 1 unit = 1 m and print cm (dimlfac 100). We draw and print mm.
DIM_STYLE: Final[dict[str, float]] = {
    "dimlfac": 1.0,
    "dimtxt": TEXT_MM,
    "dimasz": 0.8,
    "dimexo": 0.4,
    "dimexe": 0.6,
    "dimgap": 0.4,
    "dimdec": 2,
    "dimzin": 8,
}
NOTES: Final = (
    "WALNUT TILE BASE, SLOTTED. ALL SIZES IN MM. SLOTS ARE SYMMETRIC ABOUT THE CENTERLINES.",
    "BLACK ABS-LIKE RESIN, NO PAINT. FRONT FLAT AND FREE OF SUPPORT MARKS: VENEER GOES THERE.",
    "HOOKS AND TABS FOLLOW THE STEP FILE. DON'T SAND THEM. OUTER WIDTH +0.05/-0.10, REST ISO 2768-M.",
)


def build_drawing(tile: Tile) -> Drawing:
    """Build the drawing from the solid and cfg.

    Args:
        tile: Shapes from cfg.yml.

    Returns:
        ezdxf document with VIEW, CENTER, DIM and NOTE layers.
    """
    base = build_base(tile, slotted=True)
    box = base.val().BoundingBox()
    half, height = box.xlen / 2, box.zlen
    width, length, bar = (
        q.to(ureg.mm).magnitude
        for q in (tile.slots.width, tile.slots.length, tile.slots.crossbar)
    )
    top_row = slot_rows(tile)[-1]
    dxf = (
        DxfDocument(dxfversion=DXF_VERSION, setup=True)
        .add_layer("VIEW")
        .add_layer("CENTER", linetype="CENTER")
        .add_layer("DIM", color=1)
        .add_layer("NOTE")
        .add_shape(base.faces(">Z").val(), "VIEW")
    )
    msp = dxf.document.modelspace()
    y_top = -half - VIEW_GAP_MM
    y_bot = y_top - height
    corners = [(-half, y_bot), (half, y_bot), (half, y_top), (-half, y_top)]
    msp.add_lwpolyline(corners, close=True, dxfattribs={"layer": "VIEW"})
    reach = half + 2
    for start, end in (((-reach, 0), (reach, 0)), ((0, -half), (0, reach))):
        msp.add_line(start, end, dxfattribs={"layer": "CENTER", "ltscale": 0.1})

    # line position, first point, second point, angle
    edge = half + DIM_OFFSET_MM
    dims = [
        ((0, edge + 3), (-half, half), (half, half), 0),
        ((edge, y_top), (half, y_bot), (half, y_top), 90),
        ((0, edge), (-length / 2, top_row), (length / 2, top_row), 0),
        ((0, -half - 3), (-bar / 2, -top_row), (bar / 2, -top_row), 0),
        ((-edge, 0), (0, 0), (0, top_row), 90),
        ((edge, 0), (0, top_row - width / 2), (0, top_row + width / 2), 90),
    ]
    for line, p1, p2, angle in dims:
        msp.add_linear_dim(
            base=line,
            p1=p1,
            p2=p2,
            angle=angle,
            override=DIM_STYLE,
            dxfattribs={"layer": "DIM"},
        ).render()
    for i, note in enumerate(NOTES):
        msp.add_text(note, height=TEXT_MM, dxfattribs={"layer": "NOTE"}).set_placement(
            (-half - 15, y_bot - (4 + 2 * i) * TEXT_MM)
        )
    return dxf.document


def svg_string(doc: Drawing) -> str:
    """Render the drawing to SVG text, black lines on white, page sized to the content plus a margin."""
    backend = svg.SVGBackend()
    config = Configuration(
        background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.BLACK
    )
    Frontend(RenderContext(doc), backend, config=config).draw_layout(doc.modelspace())
    return backend.get_string(
        layout.Page(0, 0, layout.Units.mm, margins=layout.Margins.all(10))
    )


def write_page(doc: Drawing, path: Path) -> None:
    """Write PDF or PNG, by the file ending. rsvg-convert (librsvg) does the converting."""
    subprocess.run(
        [
            "rsvg-convert",
            "--format",
            path.suffix[1:],
            "--zoom",
            "2",
            "--output",
            str(path),
        ],
        input=svg_string(doc).encode(),
        check=True,
    )
