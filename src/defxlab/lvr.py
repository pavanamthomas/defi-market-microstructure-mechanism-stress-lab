"""Loss versus rebalancing (LVR), not IL.

IL: LP vs static hold of the initial bag.
LVR (educational discrete): LP vs a 50/50 book that is rebalanced to the
external price each step. Arb that pins the pool to that price can make
the spot 'right' while the LP trails the rebalancer.

Fees, IL, LVR, and numeraire beta are not one number.
"""

from __future__ import annotations

import math

import numpy as np

from defxlab.amm import Pool
from defxlab.il import values


def rebalanced_value(x0: float, y0: float, prices: np.ndarray) -> np.ndarray:
    """Self-financing 50/50, marked in Y. Rebalance after each price."""
    x, y = x0, y0
    out = [x * (y0 / x0) + y]
    for p in prices:
        v_mark = x * p + y
        x = (v_mark / 2.0) / p
        y = v_mark / 2.0
        out.append(v_mark)
    return np.array(out)


def _arb_to(pool: Pool, p: float, tol: float = 1e-10) -> None:
    """Fee-free: sell X to lower spot, sell Y to raise spot, onto p = y/x."""
    if p <= 0:
        raise ValueError("p")
    if pool.fee != 0.0:
        for _ in range(60):
            s = pool.spot
            if abs(s - p) / p < 1e-8:
                return
            if s > p:
                pool.sell_x(max(0.25 * abs(pool.x - math.sqrt(pool.k / p)), 1e-12))
            else:
                pool.sell_y(max(0.25 * abs(pool.y - math.sqrt(pool.k * p)), 1e-12))
        return
    k = pool.k
    target_x = math.sqrt(k / p)
    if target_x > pool.x + tol:
        pool.sell_x(target_x - pool.x)
    elif target_x < pool.x - tol:
        target_y = math.sqrt(k * p)
        pool.sell_y(target_y - pool.y)


def path_lvr_vs_il(
    x0: float = 100.0,
    y0: float = 100.0,
    *,
    n: int = 40,
    sigma: float = 0.08,
    fee: float = 0.0,
    seed: int = 7,
) -> dict:
    rng = np.random.default_rng(seed)
    p0 = y0 / x0
    prices = np.exp(np.log(p0) + np.cumsum(rng.normal(0.0, sigma, size=n)))
    pool = Pool(x0, y0, fee=fee)
    lp_v = [x0 * p0 + y0]
    for p in prices:
        _arb_to(pool, float(p))
        lp_v.append(pool.x * float(p) + pool.y)
    reb = rebalanced_value(x0, y0, prices)
    hold = values(x0, y0, float(prices[-1]))
    return {
        "p0": p0,
        "p_end": float(prices[-1]),
        "lp_end": lp_v[-1],
        "rebalanced_end": float(reb[-1]),
        "hold_end": hold["v_hold"],
        "il": hold["il"],
        "lvr_proxy": float(reb[-1]) - lp_v[-1],
        "fee": fee,
        "lp_trails_rebalancer": lp_v[-1] < float(reb[-1]),
    }
