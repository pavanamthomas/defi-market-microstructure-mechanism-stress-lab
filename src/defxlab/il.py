"""Impermanent loss vs a static hold. IL is not 'the LP lost money'.

Numeraire is Y. Initial reserves (x0, y0), p0 = y0/x0.
After the pool is arbitraged to p1, with k = x0 y0 (fee-free),

    x1 = sqrt(k / p1),  y1 = sqrt(k p1)
    V_lp  = x1 p1 + y1 = 2 sqrt(k p1)
    V_hold = x0 p1 + y0
    IL    = V_lp / V_hold - 1 = 2 sqrt(r) / (1+r) - 1,  r = p1/p0

V_lp compared with V0 = 2 sqrt(k p0) can be *higher* (the basket got more
expensive in Y) while IL is still negative (you underperformed the hold).
"""

from __future__ import annotations

import math


def r_from_prices(p0: float, p1: float) -> float:
    if p0 <= 0 or p1 <= 0:
        raise ValueError("prices must be positive")
    return p1 / p0


def il_relative(r: float) -> float:
    if r <= 0:
        raise ValueError("r must be positive")
    return 2.0 * math.sqrt(r) / (1.0 + r) - 1.0


def values(x0: float, y0: float, p1: float) -> dict:
    p0 = y0 / x0
    k = x0 * y0
    r = p1 / p0
    x1 = math.sqrt(k / p1)
    y1 = math.sqrt(k * p1)
    v_lp = x1 * p1 + y1
    v_hold = x0 * p1 + y0
    v0 = x0 * p0 + y0
    return {
        "p0": p0,
        "p1": p1,
        "r": r,
        "x1": x1,
        "y1": y1,
        "v0": v0,
        "v_lp": v_lp,
        "v_hold": v_hold,
        "il": v_lp / v_hold - 1.0,
        "il_formula": il_relative(r),
        "absolute_gain": v_lp - v0,
        "underperformed_hold": v_lp < v_hold,
    }


def il_symmetric(r: float) -> bool:
    """IL(r) = IL(1/r) under this convention."""
    return abs(il_relative(r) - il_relative(1.0 / r)) < 1e-12
