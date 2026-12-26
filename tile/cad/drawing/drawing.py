"""Drawing of the walnut face for a wood shop: back view with the pads, side view, dimensions, notes.

ezdxf draws real DIMENSION entities headless; the outlines are the solids' own flat faces.
"""

import subprocess
from pathlib import Path
from typing import Final

from cadquery.occ_impl.exporters.dxf import DxfDocument
from ezdxf.addons.drawing import Frontend, RenderContext, layout, svg
from ezdxf.addons.drawing.config import BackgroundPolicy, ColorPolicy, Configuration
from ezdxf.document import Drawing

from tile.cad.model.tile import build_face, build_pads, pad_offset
from tile.sim.config import FloatingFace
from tile.sim.constants import ureg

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
    "WALNUT FACE, SEEN FROM THE BACK. ALL SIZES IN MM. PADS ARE SYMMETRIC ABOUT THE CENTERLINES.",
    "SOLID BLACK WALNUT, KILN DRIED, NO PLYWOOD, NO BACKING. SIDE +/-0.15, THICKNESS +/-0.10.",
    "GRAIN PARALLEL TO ONE SIDE ON 15 OF 21 FACES, AT 45 DEGREES ON 6 OF 21.",
    "FRONT SANDED TO 220, EDGES BROKEN BY HAND. CUT FIRST, THEN OIL ALL SIX SIDES THE SAME.",
    "PAD AREAS STAY FREE OF OIL. WE FIT THE PADS.",
)


def build_drawing(face: FloatingFace) -> Drawing:
    """Build the drawing from the solids and cfg.

    Args:
        face: The floating face from cfg.yml.

    Returns:
        ezdxf document with VIEW, CENTER, DIM and NOTE layers.
    """
    solid = build_face(face)
    box = solid.val().BoundingBox()
    half, thickness = box.xlen / 2, box.zlen
    pad, at = face.pad_side.to(ureg.mm).magnitude, pad_offset(face)
    dxf = (
        DxfDocument(dxfversion=DXF_VERSION, setup=True)
        .add_layer("VIEW")
        .add_layer("CENTER", linetype="CENTER")
        .add_layer("DIM", color=1)
        .add_layer("NOTE")
        .add_shape(solid.faces("<Z"), "VIEW")
        .add_shape(build_pads(face).faces(">Z"), "VIEW")
    )
    msp = dxf.document.modelspace()
    y_top = -half - VIEW_GAP_MM
    y_bot = y_top - thickness
    corners = [(-half, y_bot), (half, y_bot), (half, y_top), (-half, y_top)]
    msp.add_lwpolyline(corners, close=True, dxfattribs={"layer": "VIEW"})
    reach = half + 2
    for start, end in (((-reach, 0), (reach, 0)), ((0, -reach), (0, reach))):
        msp.add_line(start, end, dxfattribs={"layer": "CENTER", "ltscale": 0.1})

    # line position, first point, second point, angle
    edge = half + DIM_OFFSET_MM
    dims = [
        ((0, edge + 3), (-half, half), (half, half), 0),
        ((edge + 3, 0), (half, -half), (half, half), 90),
        ((edge, y_top), (half, y_bot), (half, y_top), 90),
        ((0, edge), (0, at), (at, at), 0),
        ((-edge, 0), (-at, at - pad / 2), (-at, at + pad / 2), 90),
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
