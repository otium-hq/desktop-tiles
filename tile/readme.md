# tile 🪵

> Solid walnut that floats on Framework's own slotted tile: 21 for the server's front, 3 for the TV streamer's. Why it floats: [airflow](sim/airflow.md). What to buy: [order](order/order.md).

![](pictures/front_floating.png)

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
cfg.yml (shape, material) ─► CadQuery solid ─► cad/walnut_tile.step            (inspect in FreeCAD)
                          │                 ├► order/walnut_face_drawing.pdf   (for a wood shop)
                          │                 └► output/renders/tile.png         (Blender, for the website)
                          ├► order/ponoko_*_trial.dxf (walnut faces, sample order)
                          └► pictures/front_*.png    (the whole front, to pick a look)

            ┌─────────────────────────────────────────────────────────────┐
            │  OWNER: hold a sample, write prototype_signoff in cfg.yml   │
            └─────────────────────────────────────────────────────────────┘

poe tile-fab ─► gates pass? signed off? ─► output/fab/: laser DXF for 21 faces
```

## Commands

```bash
uv run poe tile-validate   # shop rules and mass
uv run poe tile-build      # 3D model and the shops' files
uv run poe tile-drawing
uv run poe tile-fronts     # pictures of the whole front
uv run poe tile-render
uv run poe tile-fab        # the full set, only after the sign-off
```

## Credits

The tile derives from Framework Desktop © 2025 by Framework Computer Inc, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
