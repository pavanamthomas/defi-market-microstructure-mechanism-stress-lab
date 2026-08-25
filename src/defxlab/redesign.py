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
    return {"n_liq_events": n, "p_end": pool.spot, "amplification": pool.spot / (w.history[6]["spot"] if len(w.history) > 6 else pool.spot)}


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
        out[name] = {**_run(**cfg), "config": cfg}
    return {
        "variants": out,
        "note": "Deeper pool cuts amplification here. Longer TWAP can cut or raise n_liq depending on the shock clock — compare with cascade.compare_oracles.",
    }
