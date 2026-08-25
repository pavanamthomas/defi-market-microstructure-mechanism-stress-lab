"""Planted mixing weight: extra decline = mechanical dump vs leftover external.

After an external arb to p_shock we apply two additive log-moves:

    Δ log p = (1 − w) ε_ext + w ε_mech

ε_mech is the log-move from selling seized X into the pool.
ε_ext is an extra external jump of known size (planted).

OLS of observed Δ log p on (ε_mech, ε_ext) should recover (w, 1−w)
when the two instruments are not collinear. Calling the same cascade
twice is not this estimator.
"""

from __future__ import annotations

import math

import numpy as np

from defxlab.amm import Pool
from defxlab.lvr import _arb_to


def mechanical_log_move(pool: Pool, sell_x: float) -> float:
    p0 = pool.spot
    if sell_x <= 0:
        return 0.0
    pool.sell_x(sell_x)
    return math.log(pool.spot) - math.log(p0)


def estimate_weight(*, planted_w: float = 0.4, n: int = 80, seed: int = 7) -> dict:
    if not 0 < planted_w < 1:
        raise ValueError("planted_w in (0,1)")
    rng = np.random.default_rng(seed)
    y = []
    mcol = []
    ecol = []
    for _ in range(n):
        pool = Pool(5_000.0, 5_000.0, fee=0.0)
        sell = float(rng.uniform(20.0, 200.0))
        extra = float(rng.normal(0.0, 0.02))
        # mechanical on a copy
        probe = pool.copy()
        eps_m = mechanical_log_move(probe, sell)
        # apply planted mix to the live pool
        _arb_to(pool, pool.spot * math.exp(planted_w * eps_m + (1.0 - planted_w) * extra))
        dlog = math.log(pool.spot) - math.log(5_000.0 / 5_000.0)
        y.append(dlog)
        mcol.append(eps_m)
        ecol.append(extra)
    Y = np.array(y)
    X = np.column_stack([np.array(mcol), np.array(ecol)])
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    return {
        "planted_w": planted_w,
        "hat_w_mech": float(coef[0]),
        "hat_w_ext": float(coef[1]),
        "n": n,
        "recovered": abs(float(coef[0]) - planted_w) < 0.08,
        "note": "Synthetic instruments. Not an estimator on a mainnet mix.",
    }
