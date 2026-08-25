from defxlab.il import il_relative, il_symmetric, values


def test_il_zero_at_r1() -> None:
    assert abs(il_relative(1.0)) < 1e-12


def test_il_symmetric() -> None:
    assert il_symmetric(2.0)
    assert il_symmetric(0.25)


def test_absolute_up_relative_down() -> None:
    v = values(100.0, 100.0, 2.0)
    assert v["absolute_gain"] > 0
    assert v["il"] < 0
    assert v["underperformed_hold"]
    assert abs(v["il"] - v["il_formula"]) < 1e-12
