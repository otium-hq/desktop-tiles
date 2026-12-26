# Silver case: finishing guide 🎨

Framework's own case, painted satin silver, for the white and walnut sets. The black set keeps the stock black case.

![](silver_case_options.jpg)

> The top row is this guide. Illustrations, made from [Framework's published files](https://github.com/FrameworkComputer/Framework-Desktop) (CC BY 4.0).

**Status: draft, not tried on a real unit.** Nothing here has been painted yet. Steps marked 🔎 need a real Framework Desktop.

```
 test on scrap ─► owner picks paint ─► real unit arrives ─► measure (ground, Wi-Fi)
                                                                   │
 measure again ◄─ rebuild ◄─ dry ◄─ paint ◄─ mask ◄─ take apart ◄──┘
       │
       └─► same as before? done.   Worse? strip the paint at the contact points, or the front cover.
```

## What gets painted

| Part | Material | Paint it? |
|---|---|---|
| Top cover | plastic, Covestro FR3021 ([drawing](https://github.com/FrameworkComputer/Framework-Desktop/blob/main/Case/FRAMEWORK_DESKTOP_TOPCOVER_V0.pdf)) | yes |
| Front cover, around the tiles | looks like plastic 🔎 | yes, metal-free paint only: the antennas sit behind it |
| Left and right side panels | reviews disagree, metal or plastic 🔎 | yes |
| Rear plate | metal? 🔎 | yes, outside face only |
| Port plate around the board's ports | 🔎 | yes, if it comes off |
| Bottom base | already silver, probably aluminum (`BTM_BASE_AL` in Framework's CAD) | **no**: it's the color we match, and it carries the regulatory label |
| Inner frame | metal | no, except edges that still show once it's rebuilt 🔎 |
| Power supply, power inlet, power button | | no. Never open the power supply |

🔎 Material check: a magnet sticks to steel, not to aluminum or plastic. Tap it and look at an inside edge to tell those two apart.

## 1. Measure first

Do this on the untouched machine, so there's something to compare with.

**Ground.** Unplugged, power cord out, multimeter on ohms. Touch one probe to the earth pin of the power inlet and the other to bare metal on each part. Write down:

| From the earth pin to | Before | After |
|---|---|---|
| rear plate, at a power supply screw | | |
| inner frame | | |
| left panel, inside contact spot (if metal) | | |
| right panel, inside contact spot (if metal) | | |

**Wi-Fi.** Ethernet unplugged, machine and router in fixed spots, side panels and tiles on. Repeat 5 times per band, note the median:

```bash
iw dev                          # find the interface name
iw dev <interface> link         # signal in dBm, and the band in use
iperf3 -c <another-pc> -t 30    # upload; run iperf3 -s on the other pc, on ethernet
iperf3 -c <another-pc> -t 30 -R # download
```

## 2. Take it apart

Follow [iFixit's case guide](https://www.ifixit.com/Guide/Framework+Desktop+Case+Replacement/200434), made with Framework. The order:

1. Shut down, unplug, wait a minute.
2. Top cover: lift the D-rings, undo both screws, slide it toward the rear.
3. Left panel: slide up. Then the fan, its duct and the cables.
4. Right panel: slide up.
5. Top plate: 8 screws, 4.0 mm.
6. Wi-Fi module. The two antenna plugs are delicate, lift them straight up.
7. Mainboard: 4 screws, 8.2 mm. Hold the heatsink by its left and right edges only.
8. Rear plate: 3 screws of 5.9 mm hold the power supply, 6 of 4.0 mm hold the plate.
9. Power supply: 1 screw, 4.0 mm.
10. Front cover: pull it off its magnets. Take the tiles out.

Bag and label the screws by step. Leave the antennas on the frame. No electronics in the room where you spray.

## 3. Mask

Paint is an insulator. Every spot where metal must touch metal stays bare:

- [ ] Rear plate: around the **3 power supply screws**, both faces. This is part of the earth path, don't skip it
- [ ] Rear plate and top plate: around every other screw hole, and where the plates meet the frame
- [ ] The soft conductive pads (gaskets) on frame and panels, **and** the spots they press on
- [ ] Clips, latches, screw threads, magnets and their pockets
- [ ] Inside faces of all panels
- [ ] The 21 tile slots. Neighboring tiles are only 0.10-0.15 mm apart, so paint build-up can stop them fitting

Vent holes: thin coats from an angle, then hold it to a light. A clogged hole costs cooling.

## 4. Prime and paint

Work at about 20 °C, with ventilation, a respirator rated for organic vapors, gloves and eye protection.

**Every step goes on scrap first**, including one piece of the same plastic if we can get it. Strong solvents can crack PC+ABS, sometimes days later.

| Step | A. Spray cans | B. Airbrush, all water-based |
|---|---|---|
| Clean | mild soap, dry, then isopropyl alcohol. No acetone | same |
| Scuff | grey pad or 600-800 grit | 320-800 grit |
| Grip coat, plastic and aluminum | plastic: Etalon Plastic Adhesion Promoter, timing as the can says. Aluminum: a primer that lists it | Createx AutoBorne Sealer: 3 coats, each dried matte, then 30 min |
| Grip coat, steel | direct-to-metal primer | direct-to-metal primer first, then the sealer |
| Silver | thin coats until even | mixed 3:1 with 4030 Balancing Clear, thinned 5-10% |
| Satin clear | Liquitex Spray Varnish, Satin. Untested over this silver, so try it on the sample | Createx UVLS 4051 Satin |
| Before handling | as the can says, then 48 h to be safe | 48 h |

Paint all parts of one case in one session, from the same can or batch, held in the same direction. Pearl paint changes shade with angle and thickness.

Not used: powder coat. It cures near 400 °F (200 °C), too hot for the plastic parts, and mixing two finishes would show.

## 5. Rebuild and check

1. Unmask. Scrape any paint off the contact spots.
2. Rebuild in reverse. Before the power goes on, repeat the ground table. **Each reading should match the "before" column. If one is higher or open, stop:** clear the paint at that joint and measure again.
3. Repeat the Wi-Fi test with everything in the same place. Our limit: signal no more than 3 dB worse and speed no more than 10% lower. This is our own number, not a standard. If it fails, strip the front cover first and retest.
4. Run a 30 min load and compare CPU temperature with the same load before painting.

## Paint shortlist

Quantities and shops: [bill of materials](bom.md).

Most silver paint gets its shine from aluminum flake. Ruckus and Poynting both say [no](https://support.ruckuswireless.com/articles/000001582) [metallic paint](https://poynting.tech/articles/faq-does-changing-the-colour-affect-the-antennas-performance/) over antennas. These use mineral shimmer instead. Prices are from search results on 2026-12-22, before shipping.

| | Liquitex Professional Spray, Iridescent Rich Silver | Golden High Flow, Iridescent Silver (Fine) | Createx Wicked W312, Pearl Silver |
|---|---|---|---|
| What makes it silver | [PW14 + PBk7](https://www.liquitex.com/en-row/products/professional-spray-paint-iridescent-rich-silver): bismuth oxychloride and carbon black. **Seen in search results only**, their site blocks automated reads: check the page or can before buying | [coated mica](https://goldenartistcolors.com/products/high-flow-acrylic-color-iridescent-silver-fine) and black iron oxide | sold as a [pearl](https://www.dixieart.com/PDFS/TDS_Wicked-Colors-TDS.pdf), separate from their aluminum paints. **Pigment not confirmed**: ask Createx |
| Price | [$33.99, 400 ml](https://zoro.com/liquitex-liquitex-400-ml-water-based-professional-spray-paint-iridescent-rich-silver-1436666/i/G804158560) | [$20.29, 118 ml](https://www.jacksonsart.com/en-us/golden-high-flow-acrylic-paint-118ml-4oz-iridescent-silver-fine-s5) | not found |
| Needs an airbrush | no | yes | yes |
| Weak spot | plastic isn't named as a surface; grip over the primer is untested | semi-transparent, needs a grey base; no plastic claim | pigment and price open |

**Recommendation: Liquitex first**, because it's a ready-to-use can and its listed pigments contain no metal flake. Confirm the pigments first. Createx is the fallback: its maker documents the whole stack on plastic, from grip coat to satin clear.

**Ruled out: Tamiya TS-76 Mica Silver.** Despite the name, its [safety sheet](https://www.tamiya.de/tamiya_en/categories/colours-paints-airbrushes/ts-spray-colours/ts-76-mica-silver-gloss-100ml-300085076-en.html) lists exposure limits for aluminum powder.

No paint here has a published Wi-Fi measurement. Peplink even [warns about](https://forum.peplink.com/t/faq-of-painting-peplink-antennas/39768) titanium dioxide and iron oxide, which Golden contains. That's why the before-and-after test decides, not the label.

## Sample test

1. Spray each candidate on scrap plastic with the full stack: grip coat, silver, satin clear. Leave 48 h.
2. Compare them side by side in daylight and lamplight, next to a white tile and a piece of walnut.
3. Grip: score a small grid with a knife, press on strong tape, pull it off. Paint on the tape means it failed.
4. Look again after a week for fine cracks.
5. Hold the winner against the silver base. 🔎

## Open

- 🔎 Material of the front cover, side panels, rear plate and port plate
- 🔎 Which contact spots are bare from the factory
- 🔎 Color match to the base
- Does Framework's warranty survive painting? Ask them before starting
- Does the Liquitex satin varnish sit well over the silver? The sample tells
