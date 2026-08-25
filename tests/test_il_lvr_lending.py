from defxlab.lending import Position, solvent_but_liquidatable
from defxlab.lvr import path_lvr_vs_il
from defxlab.concentrated import amounts, capital_efficiency, in_range
from defxlab.il import il_symmetric


def test_solvent_and_liquidatable() -> None:
    s = solvent_but_liquidatable(1.0)
    assert s["licensed"]
    assert s["equity"] > 0
    assert s["liquidatable"]
    assert not s["insolvent"]


def test_threshold_one_ties_equity_and_hf() -> None:
    p = Position(120.0, 100.0, threshold=1.0)
    assert p.liquidatable(1.0) is (p.equity(1.0) < 0 or abs(p.health(1.0) - 1) < 1e-12 or p.health(1.0) < 1)
    # threshold 1: HF = value/debt, liquidatable iff equity < 0 (strict)
    assert p.health(1.0) == p.value(1.0) / p.debt


def test_lvr_not_equal_il() -> None:
    d = path_lvr_vs_il(n=20, seed=7)
    assert d["lvr_proxy"] != d["il"]
    assert d["lp_trails_rebalancer"] or d["fee"] > 0


def test_cl_exits_range() -> None:
    x, y = amounts(100.0, 3.0, 0.5, 2.0)
    assert x == 0.0 and y > 0
    assert not in_range(3.0, 0.5, 2.0)
    c = capital_efficiency(100.0, 1.0, 0.5, 2.0)
    assert c["in_range"]
    assert c["value_ratio"] < 1.0


def test_il_symmetric_in_r() -> None:
    assert il_symmetric(2.0)
    assert il_symmetric(0.5)
