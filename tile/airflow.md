# Can the front be 21 solid tiles? 🌬️

**Not proven, so don't ship it.** Slot the top 4 rows (12 tiles) and test. Solid tiles are lowest risk in the bottom 3 rows (9 tiles). Nobody we found has measured solid against slotted.

```
 front, 3 x 7            side view
 [S][S][S]  chassis      left panel grille ─► CPU fan ─► heatsink ─┬─► rear
 [S][S][S]  grille,                                               └─► front grille ─► tiles
 [S][S][S]  80 mm fan    PSU: own side duct ─► PSU ─► rear
 [S][S][S]  spot
 [ ][ ][ ]
 [ ][ ][ ]               S = slotted
 [ ][ ][ ]  small vent behind the bottom row
```

## What we know

| Fact | Source | Weight |
|---|---|---|
| Air enters through the side grille and leaves through the front and back. "Reserve most of the slatted tiles for the top of the front panel to avoid blocking the airflow" | [PCWorld review](https://www.pcworld.com/article/2866400/framework-desktop-review.html) | strong, not measured |
| The chassis has a big grille behind about the top 3 to 4 rows, and a small one at the bottom | photos in [Framework's fan guide](https://guides.frame.work/Guide/How+to+Install+an+80mm+Fan+in+your+Framework+Desktop/548), rows are our reading | strong |
| An 80 mm front fan is optional and blows in. Framework's simulations saw no significant difference with it. Says nothing about a blocked front | same guide | strong |
| Tiles are bought separately, 21 recommended. The "most popular" layout is 3 slotted black packs: 0 solid | [Framework's configurator](https://frame.work/products/desktop-diy-amd-aimax300/body/new) | strong |
| Framework's own photos show 0 to 2 solid tiles out of 21 | [tile packs](https://frame.work/products/desktop-tile-pack), fan guide | strong, only the photos we saw |
| Tiles are "mainly decorative" and not needed to run | [tile guide](https://guides.frame.work/Guide/Front+Panel+Tiles/505) | strong: no tiles is fine, solid tiles isn't covered |
| PSU breathes through its own duct on the left side and blows out the back | [owners](https://community.frame.work/t/noisy-psu-fan/74751), and Framework publishes the duct | medium |

## Measurements

- **Closest one:** [an owner's test](https://community.frame.work/t/framework-desktop-front-fan-tested/85632), CPU and GPU stress, one run each, no room temperature. Peak chip temperature: slotted front with 2 solid tiles 84.0 °C, open grille with a fan blowing in 72.9 °C, same grille with the fan blowing out 87.3 °C. It changes two things at once, so it doesn't answer ours.
- **Owners disagree:** with only slotted tiles and the fan at 100%, [one hears a difference](https://community.frame.work/t/noisy-psu-fan/74751/451) when the front comes off, another doesn't.
- **Long load:** ServeTheHome ran about 140 W for a day and a half without trouble, 39 to 41 dBA ([review](https://www.servethehome.com/framework-desktop-review-a-solid-amd-strix-halo/5/)). It doesn't say which tiles.

## Does air get around the tiles?

Barely, by the CAD. A solid tile covers its opening and leaves a 0.10 mm gap to the next one. The frame sits flat on magnets; the leak around its edge is unknown. The rear exit stays open.

## How open is each front?

Per tile, out of 818 mm² (28.6 x 28.6). **Est.** = read off Framework's photos, they publish no CAD of the slotted tile.

| Front | Opening in the walnut | Opening behind it | Tiles |
|---|---|---|---|
| Framework slotted, bare | none on top | 32 to 49 mm² straight through, est. | 21 |
| Solid | 0 | 0 | 21 |
| Slotted on Framework's tile | 171 mm² | 32 to 49 mm² est. | top 12 |
| Slotted on our own base | 171 mm² | 114 mm² | top 12 |
| Floating on Framework's tile | 114 mm², out the sides | 32 to 49 mm² est. | 21 |

The tile behind is the tight spot, not the walnut. So a floating front should breathe about like Framework's own slotted one, with a bend in the way. Not measured.

## Test on the real machine

Same room, within 1 °C. Side panel on, 50 cm of free space in front. Power mode as we ship it.

1. Run our language model without a pause for 30 minutes per front. Cool down 20 minutes between runs.
2. Fronts, in this order: **A** 21 Framework slotted, **B** 12 slotted on top and 9 solid, **C** 21 solid, **D** 21 floating, then **A** again. Tape over the slots from behind works as "solid".
3. Do it with the normal fan curve. Repeat A and C with the fan fixed at 50%: that shows heat without the fan hiding it.
4. Log every second: chip temperature and power, tokens per second, fan speed, SSD temperature, room temperature. Sound meter at 1 m. Note when the PSU fan starts.

B, C or D passes if all of these hold, against the average of the two A runs, over the last 10 minutes:

| | Pass |
|---|---|
| Tokens per second | within 3% |
| Chip temperature | at most 3 °C higher, never above 95 °C |
| SSD temperature | at most 5 °C higher |
| Noise at 1 m | at most 1 dBA louder |
| PSU fan | starts no more often |

The limits are ours. If the two A runs differ by more than 2 °C, the test is too noisy: do it again.
