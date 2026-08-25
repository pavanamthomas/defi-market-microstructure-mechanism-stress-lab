from defxlab.cascade import compare_oracles, run_cascade
from defxlab.ordering import ordering_gap
from defxlab.redesign import redesign_table


def test_cascade_spot_liquidates() -> None:
    r = run_cascade(oracle="spot", shock=0.5)
    assert r["n_liquidated"] >= 1
    assert r["amplification"] != 1.0 or r["p_end"] != r["shock_to"]


def test_oracles_not_uniformly_ranked() -> None:
    c = compare_oracles()
    brief = c["brief_dip"]
    # at least a disagreement in n_liquidated or p_end across oracles
    ns = {k: v["n_liquidated"] for k, v in brief.items()}
    ps = {k: v["p_end"] for k, v in brief.items()}
    assert len(set(ns.values())) > 1 or len({round(v, 8) for v in ps.values()}) > 1


def test_ordering_changes_end_price() -> None:
    g = ordering_gap()
    assert g["end_price_differs"]


def test_deeper_pool_in_redesign() -> None:
    t = redesign_table()
    # deeper pool should not amplify more than baseline on this shock
    assert t["variants"]["deeper_pool"]["p_end"] >= t["variants"]["baseline"]["p_end"] * 0.99
