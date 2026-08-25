from defxlab.amm import Pool, finite_vs_spot, naive_spot_value


def test_k_preserved_fee_free() -> None:
    p = Pool(100.0, 100.0, fee=0.0)
    k0 = p.k
    p.sell_x(5.0)
    assert abs(p.k - k0) < 1e-9


def test_k_rises_with_fee() -> None:
    p = Pool(100.0, 100.0, fee=0.003)
    k0 = p.k
    p.sell_x(5.0)
    assert p.k > k0


def test_buy_cannot_improve_on_spot_when_selling_x() -> None:
    p = Pool(10_000.0, 10_000.0, fee=0.0)
    spot = p.spot
    out = p.sell_x(50.0)
    assert out["average"] < spot
    assert out["dy"] < naive_spot_value(Pool(10_000.0, 10_000.0), 50.0)


def test_tiny_error_smaller_than_large() -> None:
    rows = finite_vs_spot(Pool(10_000.0, 10_000.0, fee=0.0), (1.0, 2_000.0))
    assert rows[0]["rel_error"] < rows[-1]["rel_error"]


def test_limit_dx_zero_average_to_spot() -> None:
    p = Pool(10_000.0, 10_000.0, fee=0.0)
    out = p.copy().sell_x(1e-4)
    assert out["average"] < p.spot
    assert abs(out["average"] - p.spot) / p.spot < 1e-7
