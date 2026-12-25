# Can the front be 21 solid tiles? 🌬️

**Not flush ones.** Expect 0.4 to 5.5 °C more, or 1 to 5 dB more to stay as cool. Solid walnut faces **floating 2 mm** over Framework's slotted tiles do work: up to 0.6 °C and 0.6 dB. Calculated, not measured.

```
 front, 3 x 7                side view
 1 [ ][ ][ ]  a few holes    side panel ─► fan ─► heatsink ─┬─► rear mesh, 15 cm²
 2 [G][G][G]  the grille             ▲                      ├─► front grille, rows 2-3 ─► tiles
 3 [G][G][G]  the grille             └── hot air again ◄────┴─► back out of the side panel
 4 [ ][ ][ ]  a few holes
 5 [ ][ ][ ]  antennas       G = chassis grille, 64 x 64 mm, 19 cm² of holes
 6 [ ][ ][ ]  antennas
 7 [ ][ ][ ]  bottom vent, 3 cm²
```

## Result

Against 21 of Framework's slotted tiles, chip at 120 W. The band holds 95% of the draws that match the check below, middle value in brackets. **Stacked** = every unknown at its worst end at once. For a language model at about 85 to 115 W (assumed) take 0.7 to 1 times the °C.

| Front | Air, m³/h | Chip, same fan speed | Noise, same chip temperature | Stacked |
|---|---|---|---|---|
| 21 slotted | 21 to 58 (35) | 0 | 0 | 0 |
| **21 solid, flush** | 20 to 57 (34) | +0.4 to +5.5 °C (1.8) | +0.7 to +5.3 dB (2.0) | +23 °C |
| 12 slotted walnut on Framework's tile, 9 solid | 21 to 58 (35) | +0.1 to +1.4 °C (0.4) | +0.1 to +1.4 dB (0.4) | +6 °C |
| 12 slotted walnut on our own base, 9 solid | 21 to 59 (36) | -1.8 to +0.1 °C (-0.4) | -2.0 to +0.2 dB (-0.5) | +3 °C |
| **21 floating, 1.1 mm** | 21 to 58 (35) | +0.1 to +1.3 °C (0.4) | +0.1 to +1.3 dB (0.5) | +6 °C |
| 9 slotted at the bottom, 12 solid | 20 to 57 (34) | +0.3 to +4.0 °C (1.3) | +0.5 to +4.0 dB (1.6) | +17 °C |
| no tiles | 23 to 61 (38) | -5.5 to -0.7 °C (-2.2) | -6.6 to -1.0 dB (-2.8) | 0 |

Our limits are 3 °C and 1 dB. Flush solid breaks both. Floating at 1.1 mm just misses the 1 dB.

## How high should the floating face stand?

The air goes through Framework's slots, turns, squeezes past the foam, turns again and leaves between the faces. All of that adds up.

| Gap | One tile lets out | Chip | Noise | Stacked |
|---|---|---|---|---|
| 1.1 mm | 15 to 46% less | up to +1.3 °C | up to +1.3 dB | +6 °C |
| 1.5 mm | 9 to 33% less | up to +0.8 °C | up to +0.9 dB | +5 °C |
| **2.0 mm** | 6 to 24% less | up to +0.6 °C | up to +0.6 dB | +3 °C |
| 2.5 mm | 5 to 19% less | up to +0.5 °C | up to +0.5 dB | +2.5 °C |
| 3.0 mm | 4 to 16% less | up to +0.4 °C | up to +0.4 dB | +2 °C |

**2 mm is where it stops mattering.** Above it you gain little. 2.5 mm is the first that stays under 3 °C with everything stacked.

**The foam costs more than it looks.** Four 6 x 6 mm pads can block half the edge: 56 of 104 mm left. Smaller pads help as much as a bigger gap. Keep them out of the way of the slots.

## Any other shape

Open area per tile, on all 21, if the air comes straight out. Gap = joint around a flush tile, 57.2 mm of joint each. Under 1 mm it drags more than counted: add about 20%.

| Open area | Gap | Chip | Noise |
|---|---|---|---|
| 0.1 cm² | 0.2 mm | up to +4.0 °C | up to +4.0 dB |
| 0.3 cm² | 0.5 mm | up to +2.0 °C | up to +2.1 dB |
| 0.5 cm² | 0.9 mm | up to +0.7 °C | up to +0.8 dB |
| **0.7 cm²** | **1.2 mm** | never hotter | never louder |

0.5 cm² per tile is the smallest that passes. 0.7 cm² is as open as Framework's tile at most, so it holds in every draw. The whole front: 15 cm². Openings one behind the other: 1/A² = 1/A1² + 1/A2².

## Which rows

By Framework's CAD the grille sits behind rows 2 and 3. Row 1 and 4 get a little, the rest almost nothing. So slots belong on top.

## Check

[Noctua's duct](https://www.notebookcheck.com/Noctua-macht-Framework-Desktop-mit-Ryzen-Strix-Halo-durch-Seiten-Panel-aus-dem-3D-Drucker-bis-zu-7-dB-leiser.1102240.0.html) stops the fan from taking its hot air back: 5 to 7 dB quieter at the same temperature. Before filtering the model says -10 to +28 dB: the real value is inside, but the model doesn't predict it. We keep the 17% of draws that land within 4 to 8 dB. Air and heat in = out, within 1%.

Nobody has published solid against slotted, so that comparison is unchecked. [One owner](https://community.frame.work/t/noisy-psu-fan/74751/451) hears a difference without the front, another doesn't. That fits -1 to -7 dB, loosely.

## What we don't know

1. How much hot air goes back into the fan. This decides most of the band.
2. How much leaks out through the side panel. By CAD up to 59 cm² is open there, more than front and rear together.
3. How open Framework's slotted tile is. 32 to 49 mm² straight through, read off photos. We count up to 70 mm², because air may also go sideways inside the tile. A caliper settles it. At 90 to 160 mm² flush solid would cost up to 9 °C.

Left out: the power supply's own air, heat from memory and SSD, the 80 mm front fan.

## Cheap test, no machine needed

It compares fronts, so points 1 and 2 don't matter.

1. Front frame ($19), one slotted pack ($10), a cardboard box, a 120 mm fan blowing in.
2. Cut a 64 x 64 mm grille with 19 cm² of holes in the box. Mount the frame 0.5 mm in front of it, grille behind rows 2 and 3. Tape the other rows shut.
3. Slotted tiles in rows 2 and 3, fan at a fixed speed: read the pressure in the box. It's only a few Pa, so use a phone's barometer or a slanted water tube.
4. Stick the walnut faces on, same speed. **Pass: at most 10% more pressure.** Solid blanks show what "bad" looks like.

## Run it

`python -m sim.airflow`. Ranges and sources: `sim/airflow_inputs.py`.
