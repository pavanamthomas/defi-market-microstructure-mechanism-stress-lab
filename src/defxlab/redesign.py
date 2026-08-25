"""Interventions on the cascade. None is optimal for every shock.

Each lever: deeper pool, smaller close factor, longer TWAP, higher
threshold buffer (lower LTV), extra fee.
"""

from __future__ import annotations

from defxlab.amm import Pool
from defxlab.cascade import Borrower, World, shock_price
from defxlab.lending import Position, close_factor_repay
from defxlab.oracle import Oracle


def _run(*, x: float, fee: float, window: int, close_factor: float, threshold: float, shock: float) -> dict:
    pool = Pool(x, x, fee=fee)
    borrowers = [
        Borrower("tight", Position(120.0, 100.0, threshold)),
        Borrower("mid", Position(150.0, 100.0, threshold)),
    ]
    o = Oracle(window=window)
    w = World(pool, borrowers, o)
    for _ in range(6):
        w.mark("warmup")
    shock_price(pool, pool.spot * shock)
    w.mark("shock")
    p_after_shock = pool.spot
    n = 0
    for _ in range(5):
        p = o.twap() if window > 1 else o.spot()
        moved = False
        for b in borrowers:
            if b.position.debt <= 1e-8:
                continue
            if not b.position.liquidatable(p):
                continue
            snap = close_factor_repay(b.position, p, close_factor=close_factor)
            if 0 < snap["seize"] < pool.x:
                pool.sell_x(snap["seize"])
            b.position = snap["position"]
            n += 1
            w.mark("liq")
            moved = True
            break
        if not moved:
            break
    extra_dump = p_after_shock - pool.spot
    return {
        "n_liq_events": n,
        "p_end": pool.spot,
        "p_after_shock": p_after_shock,
        "extra_dump": extra_dump,
        "amplification": pool.spot / p_after_shock if p_after_shock else float("nan"),
    }


def redesign_table() -> dict:
    base = dict(x=10_000.0, fee=0.003, window=1, close_factor=0.5, threshold=0.8, shock=0.5)
    variants = {
        "baseline": {},
        "deeper_pool": {"x": 50_000.0},
        "smaller_chunks": {"close_factor": 0.2},
        "twap5": {"window": 5},
        "safer_threshold": {"threshold": 0.7},
        "higher_fee": {"fee": 0.01},
    }
    out = {}
    for name, delta in variants.items():
        cfg = {**base, **delta}
        rec = _run(**cfg)
        rec["config"] = cfg
        out[name] = rec
    n_vals = [v["n_liq_events"] for v in out.values()]
    ranked_p = sorted(out.items(), key=lambda kv: kv[1]["p_end"])
    ranked_dump = sorted(out.items(), key=lambda kv: kv[1]["extra_dump"], reverse=True)
    return {
        "variants": out,
        "n_liq_events_values": n_vals,
        "n_liq_events_all_equal": len(set(n_vals)) == 1,
        "ranked_by_p_end_ascending": [
            {"name": k, "p_end": v["p_end"], "extra_dump": v["extra_dump"], "n_liq_events": v["n_liq_events"]}
            for k, v in ranked_p
        ],
        "ranked_by_extra_dump_descending": [
            {"name": k, "p_end": v["p_end"], "extra_dump": v["extra_dump"], "n_liq_events": v["n_liq_events"]}
            for k, v in ranked_dump
        ],
        "ranking_rule": (
            "Do not rank on n_liq_events. They can tie while p still moves. "
            "Rank p_end (lower = more price damage) and extra_dump = "
            "p_after_shock − p_end. Do not retune the shock to un-tie counts."
        ),
        "note": "Deeper pool cuts extra dump here. Longer TWAP is a shock-clock ranking — compare with cascade.compare_oracles.",
    }
