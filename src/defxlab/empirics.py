"""Public-path LVR / cascade / mix. External prices we did not plant.

CoinGecko ETH/USD is REAL_DERIVED. The AMM and the borrower are still
STRUCTURAL_SYNTHETIC. The Graph hosted Uniswap/Aave subgraphs are dead from
this environment (301 to error.thegraph.com). That is recorded, not faked.

A price-only series has no mechanical-dump instrument: mix is unidentified.
This is not a 30% “real data” replacement of the flagship synthetic cases.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request

import numpy as np

from defxlab.amm import Pool
from defxlab.lending import Position
from defxlab.lvr import _arb_to, rebalanced_value
from defxlab.mev import paper_arb_pnl_usdc
from defxlab.observed import fetch_nearby_liquidity_nets, fetch_usdc_weth_005
from defxlab.ticks import TickPool, sqrt_price_from_tick

COINGECKO_ETH_CHART = (
    "https://api.coingecko.com/api/v3/coins/ethereum/market_chart"
    "?vs_currency=usd&days={days}"
)
GRAPH_UNISWAP_V3 = "https://api.thegraph.com/subgraphs/name/uniswap/uniswap-v3"
GRAPH_AAVE_V3 = "https://api.thegraph.com/subgraphs/name/aave/protocol-v3"


def _get_json(url: str, timeout: float = 30.0):
    req = urllib.request.Request(url, headers={"User-Agent": "defxlab-empirics/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_coingecko_chart(payload: dict) -> dict:
    prices = [float(px) for _, px in (payload.get("prices") or [])]
    return {
        "kind": "REAL_DERIVED",
        "source": "coingecko",
        "n": len(prices),
        "price": prices,
        "not": "Uniswap v3 ticks, Aave HF, or a planted mix weight",
    }


def fetch_eth_usd(*, days: int = 1) -> dict:
    payload = _get_json(COINGECKO_ETH_CHART.format(days=int(days)))
    out = parse_coingecko_chart(payload)
    out["url"] = COINGECKO_ETH_CHART.format(days=int(days))
    return out


def probe_hosted_subgraph(url: str) -> dict:
    """Record the hosted-service failure. Do not invent pool or HF rows."""
    body = b'{"query":"{ _meta { block { number } } }"}'
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "User-Agent": "defxlab-empirics/0.1",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return {
                "kind": "UNEXPECTED_OK",
                "tried": url,
                "http": int(getattr(resp, "status", 200) or 200),
            }
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location") if e.headers else None
        return {
            "kind": "UNAVAILABLE",
            "tried": url,
            "http": int(e.code),
            "location": loc,
            "result": str(e.reason),
        }
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return {
            "kind": "UNAVAILABLE",
            "tried": url,
            "error": type(e).__name__,
            "result": "hosted service unreachable",
        }


def lvr_on_external_path(prices, *, x0: float = 10_000.0) -> dict:
    """Arb a synthetic fee-free pool onto a path we did not plant."""
    p = np.asarray(prices, dtype=float)
    if p.size < 3:
        raise ValueError("need a path")
    p0 = float(p[0])
    pool = Pool(x0, x0 * p0, fee=0.0)
    lp = [pool.x * p0 + pool.y]
    for px in p[1:]:
        _arb_to(pool, float(px))
        lp.append(pool.x * float(px) + pool.y)
    lp_a = np.array(lp)
    reb = rebalanced_value(x0, x0 * p0, p[1:])
    n = min(len(lp_a), len(reb))
    gap = float(reb[n - 1] - lp_a[n - 1])
    return {
        "kind": "HYBRID",
        "price_kind": "REAL_DERIVED_OR_SUPPLIED",
        "pool_kind": "STRUCTURAL_SYNTHETIC",
        "n": int(p.size),
        "lvr_proxy_end": gap,
        "lp_end": float(lp_a[n - 1]),
        "rebalancer_end": float(reb[n - 1]),
        "p0": p0,
        "p_end": float(p[-1]),
        "not": "Milionis integral or a Uniswap fee-tier backtest of a mainnet pool",
        "planted_w": False,
    }


def lvr_on_observed_pool(prices, snapshot: dict) -> dict:
    """Discrete LVR proxy starting from an observed virtual-reserve snapshot."""
    x0 = float(snapshot["x_eth"])
    y0 = float(snapshot["y_usdc"])
    p = np.asarray(prices, dtype=float)
    if p.size < 3:
        raise ValueError("need a path")
    pool = Pool(x0, y0, fee=0.0)
    p_amm = pool.spot
    lp = [x0 * p_amm + y0]
    for px in p:
        _arb_to(pool, float(px))
        lp.append(pool.x * float(px) + pool.y)
    lp_a = np.array(lp)
    reb = rebalanced_value(x0, y0, p)
    n = min(len(lp_a), len(reb))
    gap = float(reb[n - 1] - lp_a[n - 1])
    return {
        "kind": "HYBRID",
        "price_kind": "REAL_DERIVED_OR_SUPPLIED",
        "pool_kind": "REAL_VIRTUAL_RESERVE_SNAPSHOT",
        "pool": snapshot.get("pool"),
        "block": snapshot.get("block"),
        "n": int(p.size),
        "lvr_proxy_end": gap,
        "lp_end": float(lp_a[n - 1]),
        "rebalancer_end": float(reb[n - 1]),
        "p_amm0": p_amm,
        "p_end": float(p[-1]),
        "planted_w": False,
        "not": "a Uniswap fee-tier backtest or the pool's tick map",
    }


def swap_on_observed_book(snapshot: dict, liquidity_net: dict, *, fee_pips: int | None = None) -> dict:
    """Sell token0 through nearby on-chain liquidityNet. Not a signed swap."""
    ln = {int(k): float(v) for k, v in liquidity_net.items()}
    fee = snapshot.get("fee_pips", 0) if fee_pips is None else fee_pips
    pool = TickPool.from_slot0(
        float(snapshot["liquidity"]),
        int(snapshot["tick"]),
        int(snapshot["tick_spacing"]),
        ln,
        sqrt_price_x96=int(snapshot["sqrt_price_x96"]) if snapshot.get("sqrt_price_x96") is not None else None,
    )
    L0 = pool.L
    nxt = pool._next_initialized_le(pool.current_tick)
    if nxt is None:
        return {
            "kind": "HYBRID",
            "pool_kind": "REAL_NEARBY_TICK_MAP",
            "crossed": [],
            "reason": "no initialized tick at or below current",
            "planted": False,
        }
    sqrt_t = sqrt_price_from_tick(nxt)
    xv = pool.L / pool.sqrt_p
    if pool.sqrt_p <= sqrt_t + 1e-18:
        dx = max(abs(xv) * 1e-12, 1.0)
    else:
        dx = max(pool.L / sqrt_t - xv, 0.0) * 1.01 + 1.0
    out = pool.sell_x(dx, fee_pips=int(fee))
    return {
        "kind": "HYBRID",
        "pool_kind": "REAL_NEARBY_TICK_MAP",
        "pool": snapshot.get("pool"),
        "block": snapshot.get("block"),
        "dx_token0_raw": float(dx),
        "dx_usdc": float(dx) / 1e6,
        "L0": float(L0),
        "L1": float(out["L"]),
        "crossed": list(out["crossed"]),
        "fee_pips": int(fee),
        "fee_paid_usdc": float(out["fee_paid"]) / 1e6,
        "planted": False,
        "not": "a signed swap, sandwich, or the full factory tick map",
    }


def cascade_marks_on_external_path(
    prices, *, collateral: float = 120.0, debt: float | None = None
) -> dict:
    """HF along an external price path. No planted dump into a synthetic AMM.

    Default debt is 100·p0 so a CoinGecko ETH/USD series is marked with the
    same 120-collateral / 100-debt flagship at *unit* price, not 120 ETH
    against a 100-dollar loan.
    """
    p = np.asarray(prices, dtype=float)
    p0 = float(p[0])
    if debt is None:
        debt = 100.0 * p0
    pos = Position(collateral, debt, 0.8)
    hf = [pos.health(float(px)) for px in p]
    n_liq = int(sum(h < 1.0 for h in hf))
    return {
        "kind": "HYBRID",
        "price_kind": "REAL_DERIVED_OR_SUPPLIED",
        "position_kind": "STRUCTURAL_SYNTHETIC",
        "n": int(p.size),
        "n_liquidatable_marks": n_liq,
        "hf_start": hf[0] if hf else float("nan"),
        "hf_end": hf[-1] if hf else float("nan"),
        "equity_end": pos.equity(float(p[-1])),
        "collateral": collateral,
        "debt": debt,
        "p0": p0,
        "planted_w": False,
        "not": "an Aave subgraph reconstruction",
    }


def ols_two_instruments(y, x_mech, x_ext) -> dict:
    """Mix weight from two *supplied* instruments. Does not plant w."""
    Y = np.asarray(y, dtype=float)
    X = np.column_stack([np.asarray(x_mech, dtype=float), np.asarray(x_ext, dtype=float)])
    if Y.size < 8:
        return {"unidentified": True, "reason": "too few rows", "kind": "ESTIMATOR"}
    rank = int(np.linalg.matrix_rank(X, tol=1e-8))
    if rank < 2:
        return {
            "unidentified": True,
            "reason": "instruments collinear or missing",
            "rank": rank,
            "kind": "ESTIMATOR",
            "planted": False,
        }
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    return {
        "unidentified": False,
        "hat_w_mech": float(coef[0]),
        "hat_w_ext": float(coef[1]),
        "n": int(Y.size),
        "kind": "ESTIMATOR",
        "planted": False,
    }


def mix_on_price_only(prices) -> dict:
    p = np.asarray(prices, dtype=float)
    dlog = np.diff(np.log(np.clip(p, 1e-12, None)))
    return {
        "unidentified": True,
        "planted": False,
        "reason": "single external path; no mechanical-dump instrument we did not invent",
        "n_returns": int(dlog.size),
        "return_std": float(np.std(dlog)) if dlog.size else float("nan"),
        "kind": "ESTIMATOR",
    }


def try_fetch_bundle(*, days: int = 1) -> dict:
    out: dict = {"ok": [], "failed": []}
    path: list | None = None
    try:
        eth = fetch_eth_usd(days=days)
        step = max(1, len(eth["price"]) // 80)
        path = eth["price"][::step]
        out["eth_usd"] = {k: eth[k] for k in ("kind", "source", "n", "url", "not") if k in eth}
        out["lvr"] = lvr_on_external_path(path)
        out["cascade"] = cascade_marks_on_external_path(path)
        out["mix"] = mix_on_price_only(eth["price"])
        out["ok"].append("coingecko")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError, ValueError) as e:
        out["failed"].append({"source": "coingecko", "error": type(e).__name__})
    try:
        snap = fetch_usdc_weth_005()
        keep = (
            "kind",
            "source",
            "pool",
            "block",
            "rpc",
            "fee_pips",
            "tick_spacing",
            "tick",
            "liquidity",
            "p_usdc_per_eth",
            "x_eth",
            "y_usdc",
            "bitmap_word",
            "bitmap_bits_set",
            "not",
            "planted",
        )
        out["uniswap_v3_usdc_weth_005"] = {k: snap[k] for k in keep if k in snap}
        out["ok"].append("uniswap_v3_eth_call")
        book = fetch_nearby_liquidity_nets(snap, limit=8)
        nets = {int(k): float(v) for k, v in book["liquidity_net"].items()}
        out["uniswap_v3_nearby_ticks"] = {
            k: book[k]
            for k in ("kind", "source", "pool", "block", "n", "ticks", "planted", "not")
            if k in book
        }
        out["observed_book_swap"] = swap_on_observed_book(snap, nets)
        if path is not None:
            out["lvr_observed_pool"] = lvr_on_observed_pool(path, snap)
            out["paper_arb"] = paper_arb_pnl_usdc(snap["x_eth"], snap["y_usdc"], path[-1])
    except (urllib.error.URLError, TimeoutError, RuntimeError, json.JSONDecodeError, ValueError, KeyError) as e:
        out["failed"].append({"source": "uniswap_v3_eth_call", "error": type(e).__name__})
    out["graph_uniswap_v3"] = probe_hosted_subgraph(GRAPH_UNISWAP_V3)
    out["graph_aave"] = probe_hosted_subgraph(GRAPH_AAVE_V3)
    out["note"] = (
        "Observed pool is USDC/WETH 0.05% via eth_call (slot0, in-range L, nearby "
        "ticks()). observed_book_swap walks that liquidityNet. LVR still arbs a "
        "CPMM of virtual reserves along a CEX path. Mix stays unidentified. Graph "
        "hosted subgraphs remain UNAVAILABLE. Flagship reports/ are STRUCTURAL_SYNTHETIC. "
        "paper_arb has extractor=False; no transaction is signed."
    )
    return out
