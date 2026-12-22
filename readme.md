# desktop-tiles 🪑

![](https://img.shields.io/gitlab/pipeline-status/otium-hq/desktop-tiles?branch=main&logo=gitlab)

> Walnut tiles for the Framework Desktop that ships with OTIUM. One parametric model, with material and size as settings. See the [system](../otium/readme.md).

## Part

| Part | Material | Made from |
|---|---|---|
| Framework Desktop tile | walnut | Framework's CC BY 4.0 tile file, `Tiles/FRAMEWORK_DESKTOP_BLANK_TILE.stp` in [Framework-Desktop](https://github.com/FrameworkComputer/Framework-Desktop) |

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
