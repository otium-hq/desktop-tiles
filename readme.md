# desktop-tiles 🪑

![](https://img.shields.io/gitlab/pipeline-status/otium-hq/desktop-tiles?branch=main&logo=gitlab)

> Front tiles for the Framework Desktop that ships with OTIUM, in black, white and walnut. One parametric model, with material and size as settings. See the [system](../otium/readme.md).

## Tiles

One shape for every color. Walnut gets a plastic base because the clip hooks are too fine to cut in wood. The front holds 21 tiles, and they snap in by hand in any orientation.

| Set | Tile material |
|---|---|
| Black | PC+ABS |
| White | PC+ABS |
| Walnut | walnut face glued to a PC+ABS clip base |

## Framework's tile

What ours has to match, from Framework's published [drawing](https://github.com/FrameworkComputer/Framework-Desktop/blob/main/Tiles/FRAMEWORK_DESKTOP_BLANK_TILE_V0.pdf):

| | |
|---|---|
| Face | 28.45 × 28.45 mm, ±0.05 |
| Thickness | 2.60 mm, ±0.05; 4.30 mm with the clips |
| Clip hooks | features of 0.40 to 1.20 mm, ±0.05 |
| Material | Covestro Bayblend FR3040 R35: PC+ABS, 35% recycled, flame rating V0 |
| Finish | black, molded in color, texture MT-11015 |

Source files, all CC BY 4.0, in [Framework-Desktop/Tiles](https://github.com/FrameworkComputer/Framework-Desktop/tree/main/Tiles):

- `FRAMEWORK_DESKTOP_BLANK_TILE.stp`: the tile solid, clips included. We start from this.
- `framework_desktop_blank_tile_v0_1.dxf` to `_3.dxf`: the drawing sheets
- `fw_desktop_front_cover.stl`: the cover the tiles snap into, for test-fitting prints

## Workflow

```
cfg.yml (shape, material) ─► CadQuery solid ─► cad/<part>.step            (inspect in FreeCAD)
                                            ├► output/prototype/<part>.stl (owner prints it)
                                            ├► drawing: DXF + SVG + PDF    (ezdxf dimensions)
                                            └► render: PNG                 (Blender, for the website)

            ┌─────────────────────────────────────────────────────────────┐
            │  OWNER: print it, hold it, write prototype_signoff in cfg   │
            └─────────────────────────────────────────────────────────────┘

poe fab ─► gates pass? signed off? ─► output/fab/: STEP, laser DXF, drawing PDF
```

## Commands

```bash
uv sync
uv run poe checks
uv run poe sim
uv run poe validate-model
uv run poe build
uv run poe drawing
uv run poe render
uv run poe fab
```

## Credits

Tiles derive from Framework Desktop © 2025 by Framework Computer Inc, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
