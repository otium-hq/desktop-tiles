"""Inputs for sim/airflow.py: Framework's CAD, the fan's data and the ranges for what we don't know."""

from typing import Final

import pint

from tile.sim.constants import ureg

# Seen in Framework's CAD, github.com/FrameworkComputer/Framework-Desktop, Case/*_V0.stp. x is measured from the top.
WINDOW: Final = (
    20.9 * ureg.mm
)  # front cover: one square window behind each of the 21 tiles

# Seen on the maker's or shop's page
FAN_FLOW: Final = (
    117.6 * ureg.m**3 / ureg.hour
)  # NF-A12x25 HS-PWM, frame.work/products/desktop-noctua-cpu-fan
# Reason: HS pressure isn't on the page. 2.34 mmH2O at 2000 rpm (noctua.at NF-A12x25 PWM), fan law to 2400 rpm.
FAN_PRESSURE: Final = 2.34 * 9.80665 * (2400 / 2000) ** 2 * ureg.Pa
CHIP_POWER: Final = 120 * ureg.W  # sustained, frame.work/desktop specs
CALIBRATION_POWER: Final = (
    140 * ureg.W
)  # boost limit, same page; what a stress test runs at

# Air at about 40 C, 1 atm: textbook ideal-gas values
AIR_DENSITY: Final = 1.13 * ureg.kg / ureg.m**3
AIR_HEAT: Final = 1007 * ureg.J / ureg.kg / ureg.K
AIR_VISCOSITY: Final = 1.7e-5 * ureg.m**2 / ureg.s  # kinematic
SLIT_FRICTION: Final = (
    96 * ureg.dimensionless
)  # f = 96 / Re, laminar flow between plates, textbook

# Designer's numbers, tile/sim/airflow.md and cfg.yml
WALNUT_SLOTS: Final = 1.71 * ureg.cm**2  # per tile, in the walnut
OWN_BASE_SLOTS: Final = 1.14 * ureg.cm**2  # per tile, in our own base
FLOATING_JOINT: Final = (
    28.6**2 * ureg.mm**2 - 26.0**2 * ureg.mm**2
)  # between 26 mm faces at 28.6 mm pitch
FLOATING_GAPS: Final = (1.1, 1.5, 2.0, 2.5, 3.0) * ureg.mm

# Noctua's duct + side panel, same chip temperature: "up to 7 dB" near 50% fan speed, "up to 5" higher up
# (notebookcheck.com 1102240, noctua.at). Band is that, 1 dB wider each way.
DUCT_TEST_DB: Final = (4.0, 8.0)

CM2: Final = ureg.cm**2
# (low, high). Everything here is a guess unless it says seen.
RANGES: Final[dict[str, tuple[pint.Quantity, pint.Quantity]]] = {
    # Rear: 22 holes x 1.54 cm2 behind a 44% mesh = 15 cm2, seen in CAD; low end = part hidden by the heatsink
    "rear": (10 * CM2, 17 * CM2),
    # Side panel outside the fan: about 142 cm2 at 41% open = 59 cm2, seen in CAD; low end = blocked inside
    "side": (10 * CM2, 59 * CM2),
    # Chassis grille (133 hexes, 19.0 cm2). 9.9 line up with cover windows of rows 2-3, seen; the rest must
    # squeeze through a 0.5 mm gap behind the cover
    "grille": (9.9 * CM2, 16 * CM2),
    # Openings behind rows 5-7: bottom vent and antenna bays, 3.4 cm2 of holes seen, unclear if CPU air gets there
    "low_vent": (0 * CM2, 3 * CM2),
    # Framework's slotted tile, per tile: 0.32-0.49 straight through, read off photos. High end is wider because a
    # photo can't show air going sideways where the grooves and the slots behind them meet
    "slots": (0.32 * CM2, 0.70 * CM2),
    # Tiles the grille really feeds: the 6 of rows 2-3, up to 3 more next to it
    "tiles_fed": (6 * ureg.dimensionless, 9 * ureg.dimensionless),
    # Tiles of rows 5-7 the low vent feeds
    "tiles_low": (1 * ureg.dimensionless, 7 * ureg.dimensionless),
    # Leak past solid tiles through 0.10 mm joints
    "leak": (0 * CM2, 0.5 * CM2),
    # Discharge coefficient: sharp hole 0.6, thick or rounded edges up to 0.75 (Idelchik, thin and thick grids)
    "discharge": (0.55 * ureg.dimensionless, 0.75 * ureg.dimensionless),
    # Fan curve p = 1 - a q - (1 - a) q^2 and its flow with panel and heatsink only
    "curve": (0.3 * ureg.dimensionless, 1.0 * ureg.dimensionless),
    "bench_flow": (0.35 * ureg.dimensionless, 0.75 * ureg.dimensionless),
    "speed": (0.5 * ureg.dimensionless, 1.0 * ureg.dimensionless),
    # Share of the air leaving through the side panel that the fan takes in again
    "reingested": (0.1 * ureg.dimensionless, 0.9 * ureg.dimensionless),
    # Chip above room at 140 W: owners saw 80 to 84 C (community.frame.work 85632, 82090), room not stated
    "rise": (45 * ureg.delta_degC, 65 * ureg.delta_degC),
    # Part of the heatsink's resistance that air speed doesn't change, and the exponent of the rest
    "fixed_share": (0.3 * ureg.dimensionless, 0.7 * ureg.dimensionless),
    "exponent": (0.5 * ureg.dimensionless, 0.9 * ureg.dimensionless),
    # dB = k log10(speed ratio): rule of thumb 50; Noctua's own 2000 -> 1700 rpm, 22.6 -> 18.8 dB gives 54
    "noise_k": (50 * ureg.dimensionless, 60 * ureg.dimensionless),
    # Side leak left once Noctua's duct is in
    "duct_leak": (0 * ureg.dimensionless, 1 * ureg.dimensionless),
    # Floating face: edge left open by 4 foam pads of 6 x 6 mm, 2 mm in from the corners. 104 mm all round,
    # 56 mm if the pads block everything behind them
    "open_edge": (56 * ureg.mm, 88 * ureg.mm),
    # From the slots (middle 11 mm of the tile) to the face's edge
    "gap_path": (4 * ureg.mm, 10 * ureg.mm),
    # Two sharp 90 degree turns, about 1.1 each (Idelchik, sharp elbows), in dynamic heads of the gap
    "turns": (1.5 * ureg.dimensionless, 3.0 * ureg.dimensionless),
    # Foam squeezed or thin: share of the nominal gap that's left
    "foam_left": (0.9 * ureg.dimensionless, 1.0 * ureg.dimensionless),
}
