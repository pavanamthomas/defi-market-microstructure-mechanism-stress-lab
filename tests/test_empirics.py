import numpy as np
import pytest

from defxlab.empirics import (
    cascade_marks_on_external_path,
    lvr_on_external_path,
    mix_on_price_only,
    ols_two_instruments,
    parse_coingecko_chart,
    try_fetch_bundle,
)
from defxlab.mev import extractable_end_spot_gap


# A path we wrote down; not drawn from mix.estimate_weight and not a Graph pool.
SUPPLIED_PATH = [
    1.00,
    0.97,
    0.94,
    0.91,
    0.88,
    0.95,
    1.02,
    0.99,
    0.86,
    0.84,
]


def test_coingecko_parser() -> None:
    cg = parse_coingecko_chart({"prices": [[1, 10.0], [2, 11.0]]})
    assert cg["kind"] == "REAL_DERIVED"
    assert cg["price"] == [10.0, 11.0]


def test_lvr_on_supplied_path_is_hybrid_not_planted() -> None:
    out = lvr_on_external_path(SUPPLIED_PATH)
    assert out["kind"] == "HYBRID"
    assert out["pool_kind"] == "STRUCTURAL_SYNTHETIC"
    assert out["planted_w"] is False
    assert out["n"] == len(SUPPLIED_PATH)
    assert out["lp_end"] != out["rebalancer_end"]


def test_cascade_marks_count_hf_below_one() -> None:
    # HF = (120 * p * 0.8) / 100 = 0.96 p. Liquidatable iff p < 1/0.96 ≈ 1.0417.
    # All supplied prices are <= 1.02, so every mark is liquidatable.
    out = cascade_marks_on_external_path(SUPPLIED_PATH)
    assert out["kind"] == "HYBRID"
    assert out["n_liquidatable_marks"] == len(SUPPLIED_PATH)
    assert out["planted_w"] is False
    healthy = cascade_marks_on_external_path([2.0, 2.1, 1.9], debt=100.0)
    assert healthy["n_liquidatable_marks"] == 0


def test_price_only_path_is_unidentified() -> None:
    out = mix_on_price_only(SUPPLIED_PATH)
    assert out["unidentified"] is True
    assert out["planted"] is False


def test_ols_recovers_held_out_weights_without_planting() -> None:
    rng = np.random.default_rng(7)
    mech = rng.normal(0.0, 1.0, size=200)
    ext = rng.normal(0.0, 1.0, size=200)
    w = 0.31
    y = w * mech + (1.0 - w) * ext
    est = ols_two_instruments(y, mech, ext)
    assert est["unidentified"] is False
    assert est["planted"] is False
    assert est["hat_w_mech"] == pytest.approx(w, abs=1e-8)


def test_collinear_instruments_unidentified() -> None:
    x = np.arange(20.0)
    est = ols_two_instruments(x, x, 2 * x)
    assert est["unidentified"] is True


def test_mev_wrapper_is_not_an_extractor() -> None:
    d = extractable_end_spot_gap()
    assert d["live_mempool"] is False
    assert d["extractor"] is False
    assert d["sandwich"] is False
    assert d["end_spot_gap"] > 0
    assert d["kind"] == "STRUCTURAL_SYNTHETIC"


def test_live_bundle_does_not_crash() -> None:
    bundle = try_fetch_bundle(days=1)
    assert bundle["graph_uniswap_v3"]["kind"] in {"UNAVAILABLE", "UNEXPECTED_OK"}
    assert bundle["graph_aave"]["kind"] in {"UNAVAILABLE", "UNEXPECTED_OK"}
    if "coingecko" in bundle["ok"]:
        assert bundle["eth_usd"]["n"] > 10
        assert bundle["mix"]["unidentified"] is True
        assert bundle["lvr"]["pool_kind"] == "STRUCTURAL_SYNTHETIC"
        assert bundle["lvr"]["planted_w"] is False
    if "uniswap_v3_eth_call" in bundle["ok"]:
        snap = bundle["uniswap_v3_usdc_weth_005"]
        assert snap["kind"] == "REAL"
        assert snap["planted"] is False
        assert snap["pool"].endswith("88e6a0c2ddd26feeb64f039a2c41296fcb3f5640")
        assert bundle["paper_arb"]["extractor"] is False
        assert bundle["lvr_observed_pool"]["pool_kind"] == "REAL_VIRTUAL_RESERVE_SNAPSHOT"
        assert bundle["observed_book_swap"]["pool_kind"] == "REAL_NEARBY_TICK_MAP"
        assert bundle["observed_book_swap"]["planted"] is False
        assert bundle["uniswap_v3_nearby_ticks"]["n"] >= 1
