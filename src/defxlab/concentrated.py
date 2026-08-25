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


def virtual_reserves(L: float, p: float) -> tuple[float, float]:
    """x_virt = L/√p, y_virt = L√p. Product L². Not a live v3 tick bitmap."""
    if L <= 0 or p <= 0:
        raise ValueError("L>0 and p>0")
    sp = math.sqrt(p)
    return L / sp, L * sp


def swap_in_range_fee_free(
    L: float,
    p: float,
    pa: float,
    pb: float,
    dx: float,
) -> dict:
    """Fee-free sale of real Δx while price stays strictly inside (pa, pb).

    Real reserves differ from virtual by the range offsets
    L/√pb and L√pa, so Δx_real = Δx_virt and Δy_real = Δy_virt *inside the
    band*. Pricing is still xy = L² on the virtual pair. If p' would leave
    (pa, pb), the swap is not executed: this function does not split across
    ticks. That is why it is not a production Uniswap swap.
    """
    if not in_range(p, pa, pb):
        raise ValueError("start price must be strictly in range")
    if dx <= 0:
        raise ValueError("dx must be positive")
    xv, yv = virtual_reserves(L, p)
    xv1 = xv + dx
    yv1 = (L * L) / xv1
    p1 = yv1 / xv1
    dy = yv - yv1
    still = in_range(p1, pa, pb)
    x0, y0 = amounts(L, p, pa, pb)
    out = {
        "dx": dx,
        "dy": dy,
        "p0": p,
        "p1": p1,
        "still_in_range": still,
        "x0": x0,
        "y0": y0,
        "virtual_k": L * L,
        "virtual_k_after": xv1 * yv1,
        "note": "Virtual-reserve algebra inside one band. Not a production Uniswap v3 swap.",
    }
    if still:
        x1, y1 = amounts(L, p1, pa, pb)
        out["x1"] = x1
        out["y1"] = y1
        out["real_dx"] = x1 - x0
        out["real_dy"] = y0 - y1
    else:
        out["x1"] = None
        out["y1"] = None
        out["real_dx"] = None
        out["real_dy"] = None
        out["would_exit_range"] = True
    return out
