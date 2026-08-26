import json
from pathlib import Path

import pytest

from defxlab.empirics import lvr_on_observed_pool, swap_on_observed_book
from defxlab.mev import paper_arb_pnl_usdc
from defxlab.observed import TOKEN0_USDC, TOKEN1_WETH, parse_pool_calls, usdc_per_eth_from_sqrt_price_x96

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "univ3_usdc_weth_005_eth_call.json"


def _snap() -> dict:
    raw = json.loads(FIXTURE.read_text())
    return parse_pool_calls(
        slot0_hex=raw["slot0_hex"],
        liquidity_hex=raw["liquidity_hex"],
        fee_hex=raw["fee_hex"],
        spacing_hex=raw["spacing_hex"],
        token0_hex=raw["token0_hex"],
        token1_hex=raw["token1_hex"],
        block=raw["block"],
        rpc=raw["rpc"],
        bitmap_word=raw["bitmap_word"],
        bitmap_hex=raw["bitmap_hex"],
        pool=raw["pool"],
    )


def test_captured_slot0_is_the_usdc_weth_pool() -> None:
    s = _snap()
    assert s["kind"] == "REAL"
    assert s["planted"] is False
    assert s["token0"] == TOKEN0_USDC
    assert s["token1"] == TOKEN1_WETH
    assert s["fee_pips"] == 500
    assert s["tick_spacing"] == 10
    assert s["p_usdc_per_eth"] > 100.0
    assert s["x_eth"] > 0
    assert s["y_usdc"] > 0
    assert s["bitmap_bits_set"] > 0
    # decoder matches the raw sqrtPrice
    raw = json.loads(FIXTURE.read_text())
    from defxlab.observed import decode_slot0

    slot = decode_slot0(raw["slot0_hex"])
    assert usdc_per_eth_from_sqrt_price_x96(slot["sqrt_price_x96"]) == pytest.approx(
        s["p_usdc_per_eth"], rel=1e-12
    )


def test_lvr_on_captured_pool_is_observed_not_planted() -> None:
    s = _snap()
    p0 = s["p_usdc_per_eth"]
    path = [p0, p0 * 0.99, p0 * 1.01, p0 * 0.98]
    out = lvr_on_observed_pool(path, s)
    assert out["pool_kind"] == "REAL_VIRTUAL_RESERVE_SNAPSHOT"
    assert out["planted_w"] is False
    assert out["pool"] == s["pool"].lower()
    assert out["lp_end"] != out["rebalancer_end"]


def test_paper_arb_is_not_an_extractor() -> None:
    s = _snap()
    same = paper_arb_pnl_usdc(s["x_eth"], s["y_usdc"], s["p_usdc_per_eth"])
    assert same["extractor"] is False
    assert same["live_mempool"] is False
    assert same["signed_tx"] is False
    assert abs(same["paper_pnl_usdc"]) < 1e-4
    moved = paper_arb_pnl_usdc(s["x_eth"], s["y_usdc"], s["p_usdc_per_eth"] * 0.99)
    assert moved["paper_pnl_usdc"] >= -1e-6
    assert moved["rel_spot_gap"] > 0


def test_observed_book_swap_crosses_captured_tick() -> None:
    s = _snap()
    spacing = s["tick_spacing"]
    t0 = (s["tick"] // spacing) * spacing
    nets = {t0: -1e15, t0 - spacing: 5e14}
    out = swap_on_observed_book(s, nets, fee_pips=0)
    assert out["pool_kind"] == "REAL_NEARBY_TICK_MAP"
    assert out["planted"] is False
    assert t0 in out["crossed"]
    assert out["L1"] != out["L0"]
