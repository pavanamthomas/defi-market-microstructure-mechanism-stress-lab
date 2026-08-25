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


def continuous_lvr_path_integral(values: np.ndarray, sigma_per_step: float) -> float:
    """Σ_t (σ²/8) V_t with Δt = 1.

    V_t is the LP mark at the start of each step (len n, not n+1). This is
    still a Riemann sum, not a stochastic integral, and not the discrete
    rebalancer-minus-LP proxy. Fees are in V_t only insofar as they already
    changed the mark.
    """
    v = np.asarray(values, dtype=float)
    if v.size == 0 or np.any(v <= 0):
        raise ValueError("need positive marks")
    return float((sigma_per_step**2 / 8.0) * np.sum(v))


def continuous_lvr_v0_approx(v0: float, sigma_per_step: float, n: int) -> float:
    """n · (σ²/8) · V0.

    Instantaneous 50/50 CFMM LVR *rate* is σ²/8 of pool value (Milionis et al.
    intuition). Here σ is the per-step log-vol of the discrete path and V is
    frozen at V0. This is not the integral of (σ²/8) V_t along the path, and
    it is not the discrete rebalancer-minus-LP proxy.
    """
    if v0 <= 0 or n < 0:
        raise ValueError("v0>0 and n>=0")
    return (sigma_per_step**2 / 8.0) * v0 * n


# Frozen in source before looking at signs. Do not add a cell because a sign
# was ugly. Seed and n are the same as the flagship path.
PRE_SPECIFIED_LVR_GRID: tuple[tuple[float, float], ...] = (
    (0.04, 0.0),
    (0.04, 0.003),
    (0.08, 0.0),
    (0.08, 0.003),
    (0.08, 0.01),
    (0.12, 0.003),
    (0.12, 0.01),
    (0.20, 0.003),
    (0.20, 0.01),
)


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
    v0 = x0 * p0 + y0
    prices = np.exp(np.log(p0) + np.cumsum(rng.normal(0.0, sigma, size=n)))
    pool = Pool(x0, y0, fee=fee)
    lp_v = [v0]
    k0 = pool.k
    for p in prices:
        _arb_to(pool, float(p))
        lp_v.append(pool.x * float(p) + pool.y)
    reb = rebalanced_value(x0, y0, prices)
    hold = values(x0, y0, float(prices[-1]))
    lp_v = np.array(lp_v, dtype=float)
    lvr_proxy = float(reb[-1]) - float(lp_v[-1])
    approx_v0 = continuous_lvr_v0_approx(v0, sigma, n)
    approx_path = continuous_lvr_path_integral(lp_v[:-1], sigma)
    return {
        "p0": p0,
        "p_end": float(prices[-1]),
        "lp_end": float(lp_v[-1]),
        "rebalanced_end": float(reb[-1]),
        "hold_end": hold["v_hold"],
        "il": hold["il"],
        "lvr_proxy": lvr_proxy,
        "lvr_proxy_label": "discrete: 50/50 rebalancer minus LP, not a path integral",
        "continuous_lvr_v0_approx": approx_v0,
        "continuous_lvr_path_integral": approx_path,
        "path_integral_minus_v0_freeze": approx_path - approx_v0,
        "discrete_minus_path_integral": lvr_proxy - approx_path,
        "fee": fee,
        "sigma": sigma,
        "n": n,
        "k_grew": pool.k > k0 + 1e-12,
        "lp_trails_rebalancer": float(lp_v[-1]) < float(reb[-1]),
        "lp_beats_rebalancer": float(lp_v[-1]) > float(reb[-1]),
    }


def lvr_sigma_fee_grid(
    *,
    n: int = 40,
    seed: int = 7,
    x0: float = 100.0,
    y0: float = 100.0,
) -> dict:
    rows = []
    for sigma, fee in PRE_SPECIFIED_LVR_GRID:
        d = path_lvr_vs_il(x0, y0, n=n, sigma=sigma, fee=fee, seed=seed)
        rows.append(
            {
                "sigma": sigma,
                "fee": fee,
                "lvr_proxy": d["lvr_proxy"],
                "continuous_lvr_v0_approx": d["continuous_lvr_v0_approx"],
                "continuous_lvr_path_integral": d["continuous_lvr_path_integral"],
                "discrete_minus_continuous": d["lvr_proxy"] - d["continuous_lvr_v0_approx"],
                "discrete_minus_path_integral": d["discrete_minus_path_integral"],
                "il": d["il"],
                "lp_end": d["lp_end"],
                "rebalanced_end": d["rebalanced_end"],
                "lp_beats_rebalancer": d["lp_beats_rebalancer"],
                "k_grew": d["k_grew"],
            }
        )
    return {
        "pre_specified": [{"sigma": s, "fee": f} for s, f in PRE_SPECIFIED_LVR_GRID],
        "n": n,
        "seed": seed,
        "rows": rows,
        "note": (
            "Grid frozen in PRE_SPECIFIED_LVR_GRID. Discrete column is the "
            "rebalancer−LP proxy. V0 column is n·σ²/8·V0. Path-integral column "
            "is Σ(σ²/8)V_t. Signs are not a search result."
        ),
    }
