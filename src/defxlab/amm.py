"""Constant-product AMM. Spot is not a finite-trade price.

Invariant (fee-free swap step): x y = k.
Spot: p = y/x  (Y per X). This is a *derivative*, not an executable quote
for size Δx > 0.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Pool:
    x: float
    y: float
    fee: float = 0.0

    def __post_init__(self) -> None:
        if self.x <= 0 or self.y <= 0:
            raise ValueError("reserves must be positive")
        if not 0 <= self.fee < 1:
            raise ValueError("fee must be in [0, 1)")

    @property
    def k(self) -> float:
        return self.x * self.y

    @property
    def spot(self) -> float:
        """Marginal Y per X."""
        return self.y / self.x

    def copy(self) -> "Pool":
        return Pool(self.x, self.y, self.fee)

    def sell_x(self, dx: float) -> dict:
        """Trader sells dx of X, buys Y. dx > 0."""
        if dx <= 0:
            raise ValueError("dx must be positive")
        x0, y0, f = self.x, self.y, self.fee
        dx_eff = dx * (1.0 - f)
        x1 = x0 + dx_eff
        y1 = (x0 * y0) / x1
        dy = y0 - y1
        if dy <= 0:
            raise RuntimeError("non-positive output")
        # fee stays in the pool as extra X (v2-style k growth)
        self.x = x0 + dx
        self.y = y1
        avg = dy / dx
        return {
            "dx": dx,
            "dy": dy,
            "spot_before": y0 / x0,
            "spot_after": self.y / self.x,
            "average": avg,
            "slippage": (y0 / x0) - avg,
            "k_before": x0 * y0,
            "k_after": self.x * self.y,
        }

    def sell_y(self, dy: float) -> dict:
        if dy <= 0:
            raise ValueError("dy must be positive")
        x0, y0, f = self.x, self.y, self.fee
        dy_eff = dy * (1.0 - f)
        y1 = y0 + dy_eff
        x1 = (x0 * y0) / y1
        dx = x0 - x1
        self.y = y0 + dy
        self.x = x1
        spot = y0 / x0
        avg = dy / dx  # Y paid per X received
        return {
            "dy": dy,
            "dx": dx,
            "spot_before": spot,
            "spot_after": self.y / self.x,
            "average": avg,
            "k_before": x0 * y0,
            "k_after": self.x * self.y,
        }


def naive_spot_value(pool: Pool, dx: float) -> float:
    """Wrong method: value the whole sale at the initial spot."""
    return pool.spot * dx


def finite_vs_spot(pool: Pool, sizes: tuple[float, ...]) -> list[dict]:
    rows = []
    for dx in sizes:
        p = pool.copy()
        spot0 = p.spot
        naive = naive_spot_value(p, dx)
        out = p.sell_x(dx)
        rows.append(
            {
                "dx": dx,
                "spot0": spot0,
                "naive_dy": naive,
                "true_dy": out["dy"],
                "average": out["average"],
                "rel_error": (naive - out["dy"]) / out["dy"],
                "spot_after": out["spot_after"],
            }
        )
    return rows
