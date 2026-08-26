"""Tick-crossing concentrated liquidity. Educational, not Uniswap v3 production.

Fee-free virtual product x_virt * y_virt = L² inside one tick interval.
Crossing an initialized tick changes L by that tick's liquidity_net
(the Uniswap convention: liquidity_net is the change in L when price
crosses the tick *upward*). Going down, L -= liquidity_net[tick].

Uninitialized ticks are skipped: the bound is the next initialized tick,
not every spacing step. Optional `fee_pips` charges the Uniswap pip fee
on input in each step. There is still no NFT, factory, or protocol fee split.
`swap_in_range_fee_free` still refuses to exit a single band.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

TICK_BASE = 1.0001
FEE_DENOM = 1_000_000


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
    fee_growth: float = 0.0

    @classmethod
    def from_slot0(
        cls,
        L: float,
        tick: int,
        spacing: int,
        liquidity_net: dict[int, float],
        *,
        sqrt_price_x96: int | None = None,
    ) -> "TickPool":
        """Build from an observed slot0. sqrt is Uniswap raw or 1.0001^(tick/2)."""
        if L <= 0:
            raise ValueError("L>0")
        if sqrt_price_x96 is not None:
            sqrt_p = sqrt_price_x96 / (2**96)
        else:
            sqrt_p = sqrt_price_from_tick(tick)
        return cls(
            L=float(L),
            sqrt_p=float(sqrt_p),
            spacing=int(spacing),
            current_tick=int(tick),
            liquidity_net=dict(liquidity_net),
        )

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

    def _next_initialized_le(self, tick: int) -> int | None:
        cands = [t for t in self.liquidity_net if t <= tick]
        return max(cands) if cands else None

    def sell_x(self, dx: float, *, fee_pips: int = 0) -> dict:
        """Sell X (token0). Price falls. Skips uninitialized ticks."""
        if dx <= 0:
            raise ValueError("dx must be positive")
        if not 0 <= fee_pips < FEE_DENOM:
            raise ValueError("fee_pips in [0, 1e6)")
        remaining = float(dx)
        crossed: list[int] = []
        fee_paid = 0.0
        p0 = self.p
        steps = 0
        while remaining > 1e-15 and steps < 10_000:
            steps += 1
            nxt = self._next_initialized_le(self.current_tick)
            if nxt is None:
                used_net, fee = self._take_fee(remaining, fee_pips)
                xv = self.L / self.sqrt_p
                self.sqrt_p = self.L / (xv + used_net)
                self.current_tick = tick_from_sqrt_price(self.sqrt_p, self.spacing)
                remaining = 0.0
                fee_paid += fee
                if self.L > 0 and fee:
                    self.fee_growth += fee / self.L
                break
            sqrt_target = sqrt_price_from_tick(nxt)
            if self.sqrt_p <= sqrt_target + 1e-18:
                crossed.append(nxt)
                self._cross_down(nxt)
                continue
            xv = self.L / self.sqrt_p
            xv_at = self.L / sqrt_target
            dx_net_to_bound = max(0.0, xv_at - xv)
            gross_to_bound = dx_net_to_bound / (1.0 - fee_pips / FEE_DENOM) if fee_pips else dx_net_to_bound
            if remaining <= gross_to_bound + 1e-15:
                used_net, fee = self._take_fee(remaining, fee_pips)
                self.sqrt_p = max(self.L / (xv + used_net), sqrt_target)
                self.current_tick = tick_from_sqrt_price(self.sqrt_p, self.spacing)
                remaining = 0.0
                fee_paid += fee
                if self.L > 0 and fee:
                    self.fee_growth += fee / self.L
            else:
                used_net, fee = self._take_fee(gross_to_bound, fee_pips)
                self.sqrt_p = sqrt_target
                remaining -= gross_to_bound
                fee_paid += fee
                if self.L > 0 and fee:
                    self.fee_growth += fee / self.L
                crossed.append(nxt)
                self._cross_down(nxt)
        if remaining > 1e-9:
            raise ValueError("liquidity exhausted before filling dx")
        return {
            "dx": dx,
            "p0": p0,
            "p1": self.p,
            "L": self.L,
            "current_tick": self.current_tick,
            "crossed": crossed,
            "fee_pips": fee_pips,
            "fee_paid": fee_paid,
            "fee_growth": self.fee_growth,
            "note": "Tick walk with uninitialized skip. Not a Uniswap v3 pool NFT.",
        }

    def _take_fee(self, gross: float, fee_pips: int) -> tuple[float, float]:
        fee = gross * fee_pips / FEE_DENOM
        return gross - fee, fee

    def _cross_down(self, tick: int) -> None:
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
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx_small = 0.25 * (xv_floor - xv)
    no_cross = TickPool.at_price(L, p, spacing, liquidity_net={tick: -2_000.0})
    small = no_cross.sell_x(dx_small)
    dx_cross = (xv_floor - xv) + 1.0
    crossed = pool.sell_x(dx_cross)
    skip_pool = TickPool.at_price(L, p, spacing, liquidity_net={-100: -2_000.0})
    skipped = skip_pool.sell_x((L / sqrt_price_from_tick(-100) - xv) + 1.0)
    return {
        "kind": "STRUCTURAL_SYNTHETIC",
        "spacing": spacing,
        "start_tick": tick,
        "p0": p,
        "small_swap": {k: small[k] for k in ("dx", "p0", "p1", "L", "crossed") if k in small},
        "crossing_swap": {
            k: crossed[k] for k in ("dx", "p0", "p1", "L", "current_tick", "crossed") if k in crossed
        },
        "skip_uninitialized": {
            k: skipped[k] for k in ("crossed", "L", "current_tick") if k in skipped
        },
        "not": "a Uniswap v3 NFT, factory, or feeGrowthGlobal of a mainnet pool",
    }
