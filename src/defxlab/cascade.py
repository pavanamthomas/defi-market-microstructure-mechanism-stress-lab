"""Liquidation that can move the oracle that triggered it.

Toy system, one pool, several borrowers, collateral = X, debt = Y.
A liquidator seizes X and sells it into the AMM for Y. That lowers p.
If the oracle reads the AMM (spot) or a lagging TWAP, the next health
check uses a different price.

This is not an exploit recipe and does not touch a chain.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from defxlab.amm import Pool
from defxlab.lending import Position, close_factor_repay
from defxlab.oracle import Oracle


@dataclass
class Borrower:
    name: str
    position: Position


@dataclass
class World:
    pool: Pool
    borrowers: list[Borrower]
    oracle: Oracle
    history: list[dict] = field(default_factory=list)

    def mark(self, kind: str, **extra) -> None:
        p_spot = self.pool.spot
        self.oracle.push(p_spot)
        p_used = extra.get("p_used")
        row = {
            "kind": kind,
            "spot": p_spot,
            "twap": self.oracle.twap(),
            **extra,
        }
        self.history.append(row)

    def healths(self, price: float) -> dict[str, float]:
        return {b.name: b.position.health(price) for b in self.borrowers}


def shock_price(pool: Pool, new_p: float) -> None:
    """Arb the pool to an external price (fee-free)."""
    from defxlab.lvr import _arb_to

    _arb_to(pool, new_p)


def run_cascade(
    *,
    oracle: str = "spot",
    window: int = 5,
    lag: int = 3,
    shock: float = 0.55,
    close_factor: float = 0.5,
    n_warmup: int = 8,
) -> dict:
    """External price drops by `shock` (multiplicative). Oracle kind: spot|twap|delayed."""
    pool = Pool(10_000.0, 10_000.0, fee=0.003)
    borrowers = [
        Borrower("tight", Position(120.0, 100.0, 0.8)),
        Borrower("mid", Position(150.0, 100.0, 0.8)),
        Borrower("wide", Position(220.0, 100.0, 0.8)),
    ]
    o = Oracle(window=window, lag=lag)
    w = World(pool, borrowers, o)
    for _ in range(n_warmup):
        w.mark("warmup")
    p0 = pool.spot
    shock_to = p0 * shock
    shock_price(pool, shock_to)
    w.mark("external_shock", shock_to=shock_to)

    liquidated: list[str] = []
    for round_i in range(6):
        p_used = {
            "spot": w.oracle.spot(),
            "twap": w.oracle.twap(),
            "delayed": w.oracle.delayed(),
        }[oracle]
        acted = False
        for b in borrowers:
            if b.name in liquidated:
                continue
            if not b.position.liquidatable(p_used):
                continue
            if b.position.debt <= 1e-8:
                continue
            snap = close_factor_repay(b.position, p_used, close_factor=close_factor)
            seized = snap["seize"]
            if seized > 0 and seized < pool.x:
                pool.sell_x(seized)  # sell collateral X into AMM
            b.position = snap["position"]
            liquidated.append(b.name)
            w.mark(
                "liquidation",
                name=b.name,
                p_used=p_used,
                oracle=oracle,
                seize=seized,
                round=round_i,
                equity_before=snap["equity_before"],
            )
            acted = True
            break
        if not acted:
            w.mark("quiet", p_used=p_used, round=round_i)
            break
        # push updated spot
        w.mark("post_liq_spot", round=round_i)

    return {
        "oracle": oracle,
        "p0": p0,
        "shock_to": shock_to,
        "p_end": pool.spot,
        "liquidated": liquidated,
        "n_liquidated": len(liquidated),
        "amplification": pool.spot / shock_to,
        "history": w.history,
        "healths_end_spot": w.healths(pool.spot),
    }


def compare_oracles(shock_brief: float = 0.55, shock_persistent: float = 0.40) -> dict:
    """Brief dip vs persistent crash. TWAP is not uniformly safer."""
    brief = {k: run_cascade(oracle=k, shock=shock_brief, n_warmup=8) for k in ("spot", "twap", "delayed")}
    persist = {k: run_cascade(oracle=k, shock=shock_persistent, n_warmup=3, window=15) for k in ("spot", "twap", "delayed")}
    return {
        "brief_dip": {k: {"n_liquidated": v["n_liquidated"], "p_end": v["p_end"], "amplification": v["amplification"]} for k, v in brief.items()},
        "persistent": {k: {"n_liquidated": v["n_liquidated"], "p_end": v["p_end"], "amplification": v["amplification"]} for k, v in persist.items()},
        "licensed_sentence": (
            "A longer TWAP can skip a brief dip and still liquidate later into a "
            "thinner book on a persistent crash. Safer against one shock process "
            "is not safer against the other."
        ),
    }
