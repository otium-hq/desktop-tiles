# hardware 🪑

![](https://img.shields.io/gitlab/pipeline-status/otium-hq/hardware?branch=main&logo=gitlab)

> Everything OTIUM makes or finishes itself: tiles, cases and stands. One repo, because the server and the TV streamer share a tile, and all of them share the same tools. See the [system](../otium/readme.md).

## Products

| Folder | What | Sets |
|---|---|---|
| [`tile/`](tile/order.md) | walnut face on a clip base, for the server's front (21) and the streamer's (3) | walnut. Black and white use Framework's own black and gray tiles |
| [`server-case/`](server-case/case_finishing.md) | Framework's own case, painted satin silver | white, walnut |
| `tv-case/` | our case for the TV streamer, three tiles across the front | all |
| `speaker-base/` | makes the Edifier D32 and the puck one unit | all |
| `phone-case/` | the phone's case | all |

A folder appears when its work starts. Each one has its own sign-off and its own `order.md`.

```
              tile ──────────┬──────────────┐
                             ▼              ▼
 Framework's case ─► server front    streamer board ─► tv-case
```

> the streamer's board comes first: its size, ports and heat decide the case <br>
> the case's front is a whole number of tiles, so a new tile is tested in both

## From file to part

```
 tag tile-v1 ─► checks ─► release: files + order.md
                                   │
                        owner uploads, checks the price, pays
                                   │
                        samples arrive ─► what we found goes into order.md
                                   │
              good ─► owner signs off ─► tag the full set
              bad ──► fix ─► next tag
```

> `order.md`: the shop, which file goes there, material, quantity, highest price, and what the sample has to answer <br>
> a sample's tag works without the sign-off, a full set's doesn't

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
cfg.yml (shape, material) ─► CadQuery solid ─► tile/base_*.step              (inspect in FreeCAD)
                          │                 ├► output/prototype/base_*.stl  (owner prints it)
                          │                 ├► tile/base_slotted_drawing.pdf
                          │                 └► output/renders/tile.png      (Blender, for the website)
                          ├► tile/ponoko_*_trial.dxf   (walnut faces, sample order)
                          └► tile/pictures/front_*.png (the whole front, to pick a look)

            ┌─────────────────────────────────────────────────────────────┐
            │  OWNER: hold a sample, pick tile.front, sign off in cfg.yml │
            └─────────────────────────────────────────────────────────────┘

poe fab ─► gates pass? signed off? ─► output/fab/: laser DXF for 21 faces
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
uv run poe fronts
uv run poe fab
```

## Credits

Tiles derive from Framework Desktop © 2025 by Framework Computer Inc, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
