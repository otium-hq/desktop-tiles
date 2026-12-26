"""How closed may the Framework Desktop's front be before it runs hotter or louder? Flow network, not CFD.

Side panel -> CPU fan -> heatsink -> inside the case -> three exits side by side: rear mesh, front grille,
and back out through the side panel around the fan. Part of that last stream gets sucked in again.
Unknown inputs are ranges. Only draws that reproduce Noctua's duct test are kept.
Report: sim/airflow.py
"""

from typing import Final

import numpy as np
import pint
from pydantic import BaseModel, ConfigDict

from tile.sim.airflow_inputs import (
    AIR_DENSITY,
    AIR_HEAT,
    AIR_VISCOSITY,
    CALIBRATION_POWER,
    CHIP_POWER,
    CM2,
    DUCT_TEST_DB,
    FAN_FLOW,
    FAN_PRESSURE,
    FLOATING_JOINT,
    RANGES,
    SLIT_FRICTION,
)

DRAWS: Final = 200_000
SEED: Final = 7


class Air(BaseModel):
    """One operating point per draw."""

    model_config = ConfigDict(arbitrary_types_allowed=True, frozen=True)

    flow: pint.Quantity
    front: pint.Quantity
    rear: pint.Quantity
    side: pint.Quantity
    back_in: pint.Quantity  # share of the fan's intake that is its own hot air


type Draws = dict[str, pint.Quantity]


def draw(corners: bool) -> Draws:
    """Random inputs. corners=True takes only range ends: tolerances stacked at their worst."""
    rng = np.random.default_rng(SEED)
    return {
        k: lo
        + (hi - lo) * (rng.integers(0, 2, DRAWS) if corners else rng.random(DRAWS))
        for k, (lo, hi) in RANGES.items()
    }


def series(*areas: pint.Quantity) -> pint.Quantity:
    """Openings one behind the other, as one equal opening: 1/A^2 adds up."""
    return sum(a.clip(1e-6 * CM2) ** -2 for a in areas) ** -0.5


def front_area(d: Draws, upper: pint.Quantity, lower: pint.Quantity) -> pint.Quantity:
    """Front exit: grille behind the upper tiles, beside the low vent behind the lower ones. Areas are per tile."""
    grille = series(d["grille"], upper * d["tiles_fed"] + d["leak"])
    return grille + series(d["low_vent"], lower * d["tiles_low"])


def floating_tile(d: Draws, gap: pint.Quantity) -> pint.Quantity:
    """Solid face on foam over a slotted tile, as one equal opening: slots, two turns and drag in the gap, joint.

    Reason: drag uses the slotted tile's flow, a bit more than the floating one really gets. That's 10% at most.
    """
    base = solve(d, slotted_front(d))
    gap = gap * d["foam_left"]
    reynolds = (
        2
        * base.front
        / (d["tiles_fed"] + d["tiles_low"])
        / d["open_edge"]
        / AIR_VISCOSITY
    )
    heads = d["turns"] + SLIT_FRICTION / reynolds.to("") * d["gap_path"] / (2 * gap)
    edge = d["open_edge"] * gap / (heads.to("") ** 0.5 * d["discharge"])
    return series(d["slots"], edge.to(CM2), FLOATING_JOINT + 0 * d["slots"])


def solve(d: Draws, front: pint.Quantity) -> Air:
    """Fan curve meets system curve. All losses go with flow squared, so it's one quadratic."""
    a, q0 = d["curve"], d["bench_flow"]
    inner = (1 - a * q0 - (1 - a) * q0**2) / q0**2
    exits = d["discharge"] * (front + d["rear"] + d["side"])
    case = (AIR_DENSITY / 2 * (FAN_FLOW / exits) ** 2 / FAN_PRESSURE).to("")
    k = (1 - a) + inner + case
    flow = d["speed"] * FAN_FLOW * (-a + (a**2 + 4 * k) ** 0.5) / (2 * k)
    velocity = flow / exits * d["discharge"]
    side = velocity * d["side"]
    return Air(
        flow=flow.to("m^3/hour"),
        front=(velocity * front).to("m^3/hour"),
        rear=(velocity * d["rear"]).to("m^3/hour"),
        side=side.to("m^3/hour"),
        back_in=(d["reingested"] * side / flow).to(""),
    )


def preheat(air: Air, power: pint.Quantity) -> pint.Quantity:
    """Fan intake above room temperature, from re-ingested air: Q = m cp dT."""
    warm_up = power / (AIR_DENSITY * AIR_HEAT * air.flow)
    return (warm_up * air.back_in / (1 - air.back_in)).to("delta_degC")


def chip_rise(d: Draws, base: Air, air: Air, power: pint.Quantity) -> pint.Quantity:
    """Chip above room. The heatsink is calibrated so the slotted front gives the measured rise."""
    sink = (d["rise"] - preheat(base, CALIBRATION_POWER)) / CALIBRATION_POWER
    slower = (base.flow / air.flow).to("") ** d["exponent"]
    return preheat(air, power) + power * sink * (
        d["fixed_share"] + (1 - d["fixed_share"]) * slower
    )


def hotter(d: Draws, base: Air, air: Air) -> pint.Quantity:
    """Chip temperature against the slotted front, same fan speed."""
    return chip_rise(d, base, air, CHIP_POWER) - chip_rise(d, base, base, CHIP_POWER)


def noise_change(d: Draws, base: Air, air: Air) -> pint.Quantity:
    """dB change if the fan speeds up (or slows down) until the chip is back at the slotted front's temperature."""
    target = chip_rise(d, base, base, CHIP_POWER)
    lo, hi = np.full(DRAWS, 0.2), np.full(DRAWS, 5.0)
    for _ in range(30):  # bisection on the speed ratio; flow goes with speed
        mid = (lo * hi) ** 0.5
        hot = (
            chip_rise(
                d, base, air.model_copy(update={"flow": air.flow * mid}), CHIP_POWER
            )
            > target
        )
        lo, hi = np.where(hot, mid, lo), np.where(hot, hi, mid)
    return d["noise_k"] * np.log10(hi)


def check_conservation(d: Draws, air: Air) -> None:
    """Air in = air out, heat in = heat out, within 1%. Raises if the network leaks."""
    out = air.front + air.rear + air.side
    inside = preheat(air, CHIP_POWER) + CHIP_POWER / (AIR_DENSITY * AIR_HEAT * air.flow)
    leaves = air.front + air.rear + (1 - d["reingested"]) * air.side
    heat = (AIR_DENSITY * AIR_HEAT * leaves * inside / CHIP_POWER).to("").m
    np.testing.assert_allclose(out.m, air.flow.m, rtol=0.01)
    np.testing.assert_allclose(heat, 1, rtol=0.01)


def slotted_front(d: Draws) -> pint.Quantity:
    """The baseline: 21 of Framework's slotted tiles."""
    return front_area(d, d["slots"], d["slots"])


def duct_test(d: Draws) -> pint.Quantity:
    """Predicted dB saved by Noctua's duct: nothing re-ingested, less side leak."""
    base = solve(d, slotted_front(d))
    ducted = {
        **d,
        "reingested": 0 * d["reingested"],
        "side": d["side"] * d["duct_leak"],
    }
    return -noise_change(d, base, solve(ducted, slotted_front(d)))


def matches_duct_test(d: Draws) -> np.ndarray:
    """True where a draw reproduces the published measurement and its heatsink is physical."""
    saved = duct_test(d).m_as("")
    physical = d["rise"] > preheat(solve(d, slotted_front(d)), CALIBRATION_POWER)
    return (saved > DUCT_TEST_DB[0]) & (saved < DUCT_TEST_DB[1]) & np.asarray(physical)
