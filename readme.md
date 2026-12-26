# hardware 🪑

![](https://img.shields.io/gitlab/pipeline-status/otium-hq/hardware?branch=main&logo=gitlab)

> Everything OTIUM makes or finishes itself: tiles, cases and stands. One repo, because the server and the TV streamer share a tile, and all of them share the same tools. See the [system](../otium/readme.md).

## Products

| Folder | What | Sets |
|---|---|---|
| [`tile/`](tile/readme.md) | solid walnut face floating on Framework's slotted tile, for the server's front (21) and the streamer's (3) | walnut. Black and white use Framework's own black and gray tiles |
| [`server_case/`](server_case/readme.md) | Framework's own case, painted satin silver | white, walnut |
| `tv_case/` | our case for the TV streamer, three tiles across the front | all |
| `speaker_base/` | makes the Edifier D32 and the puck one unit | all |
| `phone_case/` | the phone's case | all |

A folder appears when its work starts. Everything about a product is in its folder, so any of them can go without breaking the rest. One link is wanted: `tv_case/` takes its size from `tile/`.

```
<product>/
├── readme.md   what it is, how it's built, commands
├── cfg.yml     sizes, materials, the owner's sign-off
├── cad/        shape, drawings, pictures
├── sim/        calculations, shop rules, tests
├── vendor/     other makers' files, with credit
└── order/      order.md and what the shops get
```

> a product without code, like `server_case/`, only has what it needs

```
              tile ──────────┬──────────────┐
                             ▼              ▼
 Framework's case ─► server front    streamer board ─► tv_case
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

## Commands

```bash
uv sync
uv run poe checks   # format and lint, all products
uv run poe sim      # tests, all products
```

A product's own commands start with its name, like `poe tile-build`, and are in its readme.
