"""Tick-crossing concentrated liquidity. Educational, not Uniswap v3 production.

Fee-free virtual product x_virt * y_virt = L² inside one tick interval.
Crossing an initialized tick changes L by that tick's liquidity_net
(the Uniswap convention: liquidity_net is the change in L when price
crosses the tick *upward*). Going down, L -= liquidity_net[tick].

There is no tick bitmap packed word, no NFT, no protocol fee, no factory.
`swap_in_range_fee_free` still refuses to exit a single band; this module
is the missing split-across-ticks step.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

TICK_BASE = 1.0001


def sqrt_price_from_tick(tick: int) -> float:
    return TICK_BASE ** (tick / 2.0)


def tick_from_sqrt_price(sqrt_p: float, spacing: int) -> int:
    if sqrt_p <= 0 or spacing <= 0:
        raise ValueError("sqrt_p>0 and spacing>0")
    raw = math.floor(2.0 * math.log(sqrt_p) / math.log(TICK_BASE))
    return (raw // spacing) * spacing


def interior_price(tick: int, spacing: int) -> float:
    """A price strictly above `tick` and strictly below `tick + spacing`."""
    lo = sqrt_price_from_tick(tick)
    hi = sqrt_price_from_tick(tick + spacing)
    mid = 0.5 * (lo + hi)
    return mid * mid


def virtual_p1_no_cross(L: float, p: float, dx: float) -> float:
    """p after selling dx of X on a constant-L virtual product. No tick."""
    if L <= 0 or p <= 0 or dx < 0:
        raise ValueError("L>0, p>0, dx>=0")
    xv = L / math.sqrt(p)
    xv2 = xv + dx
    return (L / xv2) ** 2


@dataclass
class TickPool:
    L: float
    sqrt_p: float
    spacing: int
    current_tick: int
    liquidity_net: dict[int, float] = field(default_factory=dict)

    @classmethod
    def at_price(
        cls,
        L: float,
        p: float,
        spacing: int,
        liquidity_net: dict[int, float] | None = None,
    ) -> "TickPool":
        if L <= 0 or p <= 0:
            raise ValueError("L>0 and p>0")
        sqrt_p = math.sqrt(p)
        tick = tick_from_sqrt_price(sqrt_p, spacing)
        return cls(
            L=L,
            sqrt_p=sqrt_p,
            spacing=spacing,
            current_tick=tick,
            liquidity_net=dict(liquidity_net or {}),
        )

    @property
    def p(self) -> float:
        return self.sqrt_p * self.sqrt_p

    def sell_x(self, dx: float) -> dict:
        """Sell X (token0). Price falls. May cross ticks downward."""
        if dx <= 0:
            raise ValueError("dx must be positive")
        remaining = float(dx)
        crossed: list[int] = []
        p0 = self.p
        steps = 0
        while remaining > 1e-15 and steps < 10_000:
            steps += 1
            sqrt_lower = sqrt_price_from_tick(self.current_tick)
            if self.sqrt_p <= sqrt_lower + 1e-18:
                crossed.append(self.current_tick)
                self._cross_down()
                continue
            xv = self.L / self.sqrt_p
            xv_at_lower = self.L / sqrt_lower
            dx_to_bound = max(0.0, xv_at_lower - xv)
            if remaining <= dx_to_bound + 1e-15:
                xv2 = xv + remaining
                self.sqrt_p = max(self.L / xv2, sqrt_lower)
                remaining = 0.0
            else:
                self.sqrt_p = sqrt_lower
                remaining -= dx_to_bound
                crossed.append(self.current_tick)
                self._cross_down()
        if remaining > 1e-9:
            raise ValueError("liquidity exhausted before filling dx")
        return {
            "dx": dx,
            "p0": p0,
            "p1": self.p,
            "L": self.L,
            "current_tick": self.current_tick,
            "crossed": crossed,
            "note": "Fee-free tick walk. Not a Uniswap v3 pool NFT.",
        }

    def _cross_down(self) -> None:
        tick = self.current_tick
        net = float(self.liquidity_net.get(tick, 0.0))
        self.L = self.L - net
        if self.L <= 1e-15:
            raise ValueError("L would be non-positive after crossing")
        self.current_tick = tick - self.spacing


def demo_tick_walk() -> dict:
    """Deterministic walk used in reports. Not a factory-deployed pool."""
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 10_000.0
    pool = TickPool.at_price(L, p, spacing, liquidity_net={tick: -2_000.0})
    # Negative net at the current floor tick: crossing down *adds* L
    # (upper bound of a lower-range position).
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx_small = 0.25 * (xv_floor - xv)
    no_cross = TickPool.at_price(L, p, spacing, liquidity_net={tick: -2_000.0})
    small = no_cross.sell_x(dx_small)
    dx_cross = (xv_floor - xv) + 1.0
    crossed = pool.sell_x(dx_cross)
    return {
        "kind": "STRUCTURAL_SYNTHETIC",
        "spacing": spacing,
        "start_tick": tick,
        "p0": p,
        "small_swap": {k: small[k] for k in ("dx", "p0", "p1", "L", "crossed") if k in small},
        "crossing_swap": {
            k: crossed[k] for k in ("dx", "p0", "p1", "L", "current_tick", "crossed") if k in crossed
        },
        "not": "a Uniswap v3 NFT, tick bitmap, or factory",
    }
