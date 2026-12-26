"""How closed may the Framework Desktop's front be before it runs hotter or louder? Report per layout.

Model in tile/sim/airflow_network.py, inputs and sources in tile/sim/airflow_inputs.py, answer in tile/sim/airflow.md.
Run: python -m tile.sim.airflow
"""

import logging
from typing import Final

import numpy as np
import pint

from tile.sim.airflow_inputs import (
    CM2,
    FLOATING_GAPS,
    OWN_BASE_SLOTS,
    RANGES,
    WALNUT_SLOTS,
    WINDOW,
)
from tile.sim.airflow_network import (
    Draws,
    check_conservation,
    draw,
    duct_test,
    floating_tile,
    front_area,
    hotter,
    matches_duct_test,
    noise_change,
    series,
    slotted_front,
    solve,
)

OPENINGS: Final = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.6)  # cm2 per tile to tabulate


def layouts(d: Draws) -> dict[str, pint.Quantity]:
    """Front exit area per layout. Rows count from the top; rows 2-3 sit on the grille."""
    slots = d["slots"]
    none, full = 0 * slots, 0 * slots + 1 * CM2
    out = {
        "21 slotted": slotted_front(d),
        "21 solid": front_area(d, none, none),
        "12 bare slotted on top, 9 solid": front_area(d, slots, none),
        "12 walnut slots on Framework's tile, 9 solid": front_area(
            d, series(WALNUT_SLOTS * full.m, slots), none
        ),
        "12 walnut slots on our base, 9 solid": front_area(
            d, series(WALNUT_SLOTS * full.m, OWN_BASE_SLOTS * full.m), none
        ),
        "9 slotted at the bottom, 12 solid": front_area(d, none, slots),
        "no tiles": front_area(d, WINDOW**2 * full.m, WINDOW**2 * full.m),
    }
    for gap in FLOATING_GAPS:
        tile = floating_tile(d, gap)
        out[f"21 floating, {gap}"] = front_area(d, tile, tile)
    for a in OPENINGS:
        out[f"solid faces, {a} cm2 per tile"] = front_area(d, a * full, a * full)
    return out


def main() -> None:
    """Log the check, then a row per layout: 95% band, and every tolerance stacked at its worst."""
    log = logging.getLogger("airflow")
    d, w = draw(corners=False), draw(corners=True)
    ok, ok_w = matches_duct_test(d), matches_duct_test(w)
    prior = np.percentile(duct_test(d).m_as(""), [2.5, 50, 97.5]).round(1)
    log.info(
        "duct test: model %s dB, measured 5 to 7, kept %.0f%%", prior, 100 * ok.mean()
    )
    log.info(
        "layout | flow m3/h | chip K at 120 W | dB at same temp | stacked K | stacked dB"
    )
    base, base_w = solve(d, slotted_front(d)), solve(w, slotted_front(w))
    worst = layouts(w)
    for name, area in layouts(d).items():
        air, air_w = solve(d, area), solve(w, worst[name])
        check_conservation(d, air)
        band = [
            np.percentile(x[ok], [2.5, 50, 97.5]).round(1)
            for x in (
                air.flow.m,
                hotter(d, base, air).m,
                noise_change(d, base, air).m_as(""),
            )
        ]
        top = [
            hotter(w, base_w, air_w).m[ok_w].max(),
            noise_change(w, base_w, air_w).m_as("")[ok_w].max(),
        ]
        log.info("%s | %s | %s | %s | %.1f | %.1f", name, *band, *top)
    for gap in FLOATING_GAPS:
        loss = 100 * (1 - (floating_tile(d, gap) / d["slots"]).m_as("")[ok])
        log.info(
            "floating %s: a tile lets out %s %% less",
            gap,
            np.percentile(loss, [2.5, 50, 97.5]).round(),
        )
    solid = hotter(d, base, solve(d, layouts(d)["21 solid"])).m[ok].argsort().argsort()
    rank = {k: np.corrcoef(d[k].m[ok].argsort().argsort(), solid)[0, 1] for k in RANGES}
    log.info(
        "what decides 21 solid: %s",
        sorted(((round(abs(float(v)), 2), k) for k, v in rank.items()), reverse=True)[
            :5
        ],
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()
