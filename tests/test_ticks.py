import math

import pytest

from defxlab.concentrated import swap_in_range_fee_free
from defxlab.ticks import (
    TickPool,
    demo_tick_walk,
    interior_price,
    sqrt_price_from_tick,
    virtual_p1_no_cross,
)


def test_no_cross_matches_virtual_product() -> None:
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 10_000.0
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx = 0.25 * (xv_floor - xv)
    assert dx > 0
    pool = TickPool.at_price(L, p, spacing)
    out = pool.sell_x(dx)
    assert out["crossed"] == []
    expected = virtual_p1_no_cross(L, p, dx)
    assert out["p1"] == pytest.approx(expected, rel=1e-10)
    xv = L / math.sqrt(out["p1"])
    yv = L * math.sqrt(out["p1"])
    assert xv * yv == pytest.approx(L * L, rel=1e-9)


def test_crossing_changes_L() -> None:
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 10_000.0
    # Upper bound of a lower-range position: net at the floor tick is negative,
    # so crossing down *adds* liquidity.
    extra = 2_000.0
    pool = TickPool.at_price(L, p, spacing, liquidity_net={tick: -extra})
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx = (xv_floor - xv) + 1.0
    out = pool.sell_x(dx)
    assert tick in out["crossed"]
    assert out["L"] == pytest.approx(L + extra, rel=1e-9)
    assert out["current_tick"] == tick - spacing


def test_exhausted_L_raises() -> None:
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 1_000.0
    pool = TickPool.at_price(L, p, spacing, liquidity_net={tick: L})
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx = (xv_floor - xv) + 1.0
    with pytest.raises(ValueError, match="non-positive"):
        pool.sell_x(dx)


def test_skip_uninitialized_ticks() -> None:
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 10_000.0
    lower = -100
    pool = TickPool.at_price(L, p, spacing, liquidity_net={lower: -2_000.0})
    xv = L / math.sqrt(p)
    dx = (L / sqrt_price_from_tick(lower) - xv) + 1.0
    out = pool.sell_x(dx)
    assert out["crossed"] == [lower]
    assert out["L"] == pytest.approx(L + 2_000.0, rel=1e-9)
    mids = [t for t in range(lower + spacing, tick, spacing)]
    assert not any(t in out["crossed"] for t in mids)


def test_fee_pips_charged_on_input_without_crossing() -> None:
    spacing = 10
    tick = 0
    p = interior_price(tick, spacing)
    L = 10_000.0
    xv = L / math.sqrt(p)
    xv_floor = L / sqrt_price_from_tick(tick)
    dx = 0.25 * (xv_floor - xv)
    pool = TickPool.at_price(L, p, spacing)
    out = pool.sell_x(dx, fee_pips=500)
    assert out["crossed"] == []
    assert out["fee_paid"] == pytest.approx(dx * 500 / 1_000_000, rel=1e-12)
    expected = virtual_p1_no_cross(L, p, dx * (1.0 - 500 / 1_000_000))
    assert out["p1"] == pytest.approx(expected, rel=1e-9)
    assert out["fee_growth"] > 0


def test_band_edge_refusal_still_lives_next_to_tick_walk() -> None:
    refused = swap_in_range_fee_free(10_000.0, 1.0, 0.5, 2.0, 8_000.0)
    assert not refused["still_in_range"]
    walk = demo_tick_walk()
    assert walk["kind"] == "STRUCTURAL_SYNTHETIC"
    assert walk["crossing_swap"]["crossed"]
    assert walk["skip_uninitialized"]["crossed"] == [-100]
    assert "NFT" in walk["not"]
