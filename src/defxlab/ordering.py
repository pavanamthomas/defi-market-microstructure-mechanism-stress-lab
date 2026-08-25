"""Synthetic block ordering. Not MEV extraction on a live chain.

A block contains: an external price jump, an AMM arb, and a liquidation
that sells X. Order changes who captures the curve move. The constant
product after *all* trades that occur is path-dependent for intermediate
prices, not for the set of trades if they commute — they do not.

OEV here means: value that exists because an oracle is stale relative to
the AMM spot. It is a labelling of a transfer, not a bot.
"""

from __future__ import annotations

from defxlab.amm import Pool
from defxlab.lending import Position, close_factor_repay
from defxlab.lvr import _arb_to


def run_order(order: tuple[str, ...], *, p_ext: float = 0.7) -> dict:
    pool = Pool(1_000.0, 1_000.0, fee=0.0)
    pos = Position(120.0, 100.0, 0.8)
    p0 = pool.spot
    log = []
    for step in order:
        if step == "arb":
            _arb_to(pool, p_ext)
            log.append({"step": "arb", "spot": pool.spot})
        elif step == "liquidate":
            px = pool.spot
            if pos.liquidatable(px) and pos.debt > 1e-8:
                snap = close_factor_repay(pos, px, close_factor=0.5)
                if snap["seize"] > 0:
                    pool.sell_x(snap["seize"])
                pos = snap["position"]
                log.append({"step": "liquidate", "spot": pool.spot, "seize": snap["seize"]})
            else:
                log.append({"step": "liquidate_skip", "spot": pool.spot, "hf": pos.health(px)})
        else:
            raise ValueError(step)
    return {
        "order": list(order),
        "p0": p0,
        "p_end": pool.spot,
        "hf_end": pos.health(pool.spot) if pos.debt > 1e-8 else float("inf"),
        "debt_end": pos.debt,
        "log": log,
    }


def ordering_gap() -> dict:
    a = run_order(("arb", "liquidate"))
    b = run_order(("liquidate", "arb"))
    return {
        "arb_then_liq": a,
        "liq_then_arb": b,
        "end_price_differs": abs(a["p_end"] - b["p_end"]) > 1e-9,
        "licensed_sentence": (
            "Both orderings are valid in this toy sequencer. Intermediate "
            "liquidation size depends on whether arb moved the oracle-spot first. "
            "k accounting still holds per swap. This is not a sandwich on a live AMM."
        ),
    }
