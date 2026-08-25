from defxlab.concentrated import swap_in_range_fee_free, virtual_reserves
from defxlab.lvr import PRE_SPECIFIED_LVR_GRID, lvr_sigma_fee_grid, path_lvr_vs_il
from defxlab.mix import estimate_weight
from defxlab.redesign import redesign_table


def test_mix_recovers_planted_weight() -> None:
    d = estimate_weight(planted_w=0.4, n=80, seed=7)
    assert d["recovered"]
    assert abs(d["hat_w_mech"] - 0.4) < 0.08
    assert abs(d["hat_w_ext"] - 0.6) < 0.08


def test_lvr_grid_is_pre_specified_not_searched() -> None:
    g = lvr_sigma_fee_grid()
    pairs = [(r["sigma"], r["fee"]) for r in g["rows"]]
    assert pairs == list(PRE_SPECIFIED_LVR_GRID)
    fee0 = next(r for r in g["rows"] if r["sigma"] == 0.08 and r["fee"] == 0.0)
    assert fee0["lvr_proxy"] != fee0["il"]
    assert fee0["continuous_lvr_v0_approx"] > 0


def test_lvr_proxy_labelled_discrete() -> None:
    d = path_lvr_vs_il()
    assert "discrete" in d["lvr_proxy_label"]
    assert d["continuous_lvr_v0_approx"] > 0
    assert d["continuous_lvr_path_integral"] > 0
    assert d["lvr_proxy"] != d["continuous_lvr_v0_approx"]
    assert d["lvr_proxy"] != d["continuous_lvr_path_integral"]
    assert d["continuous_lvr_path_integral"] != d["continuous_lvr_v0_approx"]


def test_in_range_swap_matches_real_reserves() -> None:
    s = swap_in_range_fee_free(10_000.0, 1.0, 0.5, 2.0, 50.0)
    assert s["still_in_range"]
    assert abs(s["real_dx"] - 50.0) < 1e-9
    assert abs(s["real_dy"] - s["dy"]) < 1e-9
    xv, yv = virtual_reserves(10_000.0, 1.0)
    assert abs(xv * yv - 10_000.0**2) < 1e-6
    assert abs(s["virtual_k_after"] - s["virtual_k"]) < 1e-6


def test_large_in_range_swap_would_exit() -> None:
    s = swap_in_range_fee_free(10_000.0, 1.0, 0.5, 2.0, 8_000.0)
    assert not s["still_in_range"]
    assert s["real_dx"] is None


def test_redesign_ranks_price_not_event_count() -> None:
    t = redesign_table()
    assert "ranked_by_p_end_ascending" in t
    assert "ranked_by_extra_dump_descending" in t
    names_p = [r["name"] for r in t["ranked_by_p_end_ascending"]]
    assert names_p[0] != "deeper_pool" or t["variants"]["deeper_pool"]["p_end"] <= t["variants"]["baseline"]["p_end"]
    # event counts may tie; extra dump should still split baseline vs deeper
    assert t["variants"]["deeper_pool"]["extra_dump"] < t["variants"]["baseline"]["extra_dump"]
    p_ends = [r["p_end"] for r in t["ranked_by_p_end_ascending"]]
    assert p_ends == sorted(p_ends)
