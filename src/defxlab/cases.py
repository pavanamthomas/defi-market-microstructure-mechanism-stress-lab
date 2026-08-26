"""Deterministic reports."""

from __future__ import annotations

import json
from pathlib import Path

from defxlab.amm import Pool, finite_vs_spot
from defxlab.cascade import compare_oracles, run_cascade
from defxlab.concentrated import capital_efficiency, swap_in_range_fee_free
from defxlab.il import values
from defxlab.lending import solvent_but_liquidatable
from defxlab.lvr import lvr_sigma_fee_grid, path_lvr_vs_il
from defxlab.mev import extractable_end_spot_gap
from defxlab.mix import estimate_weight
from defxlab.ordering import ordering_gap
from defxlab.redesign import redesign_table
from defxlab.ticks import demo_tick_walk


def run_all() -> dict:
    pool = Pool(10_000.0, 10_000.0, fee=0.0)
    sizes = (0.01, 1.0, 100.0, 2_000.0)
    fin = finite_vs_spot(pool, sizes)
    tiny = fin[0]
    large = fin[-1]
    tiny_4 = abs(round(tiny["naive_dy"], 4) - round(tiny["true_dy"], 4)) < 1e-12
    il_up = values(100.0, 100.0, 2.0)
    lvr = path_lvr_vs_il()
    return {
        "finite_trade": {
            "sizes": fin,
            "tiny_rel_error": tiny["rel_error"],
            "large_rel_error": large["rel_error"],
            "tiny_rounds_equal_4dp": tiny_4,
            "licensed": "spot is right; using it for finite size is not",
        },
        "il": {
            **il_up,
            "licensed": "relative IL negative, absolute value in Y still up",
        },
        "lvr": lvr,
        "lvr_grid": lvr_sigma_fee_grid(),
        "mix": estimate_weight(),
        "solvent_liquidatable": solvent_but_liquidatable(1.0),
        "cascade_spot": {k: run_cascade(oracle="spot")[k] for k in ("n_liquidated", "p_end", "amplification", "liquidated")},
        "oracles": compare_oracles(),
        "ordering": ordering_gap(),
        "mev_accounting": extractable_end_spot_gap(),
        "ticks": demo_tick_walk(),
        "redesign": redesign_table(),
        "concentrated": {
            **capital_efficiency(10_000.0, 1.0, 0.5, 2.0),
            "in_range_swap": swap_in_range_fee_free(10_000.0, 1.0, 0.5, 2.0, 50.0),
            "swap_that_would_exit": swap_in_range_fee_free(10_000.0, 1.0, 0.5, 2.0, 8_000.0),
        },
    }


def write_reports(dest: Path) -> dict[str, str]:
    dest.mkdir(parents=True, exist_ok=True)
    payload = run_all()

    def conv(o):
        if isinstance(o, dict):
            return {k: conv(v) for k, v in o.items()}
        if isinstance(o, list):
            return [conv(v) for v in o]
        if hasattr(o, "item"):
            return o.item()
        return o

    payload = conv(payload)
    paths = {}
    (dest / "all.json").write_text(json.dumps(payload, indent=2, default=str) + "\n")
    paths["all"] = str(dest / "all.json")
    for k, v in payload.items():
        p = dest / f"{k}.json"
        p.write_text(json.dumps(v, indent=2, default=str) + "\n")
        paths[k] = str(p)
    return paths
