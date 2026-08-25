"""Simplified concentrated liquidity. Not Uniswap v3 production.

In range [pa, pb], liquidity L, price p (Y per X):

    x = L (1/√p − 1/√pb)
    y = L (√p − √pa)

Below pa the position is all X; above pb, all Y. Capital in-range is
lower than a full-range CPMM for the same L, so a given trade moves p more
once you are the only active liquidity. That is the inventory/efficiency
trade-off, not a live v3 NFT.
"""

from __future__ import annotations

import math


def amounts(L: float, p: float, pa: float, pb: float) -> tuple[float, float]:
    if L <= 0 or pa <= 0 or pb <= pa:
        raise ValueError("need L>0 and 0 < pa < pb")
    if p <= 0:
        raise ValueError("p>0")
    if p <= pa:
        x = L * (1.0 / math.sqrt(pa) - 1.0 / math.sqrt(pb))
        return x, 0.0
    if p >= pb:
        y = L * (math.sqrt(pb) - math.sqrt(pa))
        return 0.0, y
    x = L * (1.0 / math.sqrt(p) - 1.0 / math.sqrt(pb))
    y = L * (math.sqrt(p) - math.sqrt(pa))
    return x, y


def in_range(p: float, pa: float, pb: float) -> bool:
    return pa < p < pb


def capital_efficiency(L: float, p: float, pa: float, pb: float, full_range_pa: float = 1e-12, full_range_pb: float = 1e12) -> dict:
    x, y = amounts(L, p, pa, pb)
    xf, yf = amounts(L, p, full_range_pa, full_range_pb)
    v = x * p + y
    vf = xf * p + yf
    return {
        "in_range": in_range(p, pa, pb),
        "value": v,
        "full_range_value": vf,
        "value_ratio": v / vf if vf else float("nan"),
        "all_x": y == 0.0,
        "all_y": x == 0.0,
    }
