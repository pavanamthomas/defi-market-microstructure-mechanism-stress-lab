"""Protocol health versus economic equity.

HF = (collateral * price * liquidation_threshold) / debt
Liquidatable iff HF < 1.
Equity = collateral * price - debt.

If the threshold is 0.8, collateral*price=125, debt=100:
equity = 25 > 0, HF = 100/100 = 1.0 at the boundary.
A slightly lower price: collat*p=120, debt=100, equity=20, HF=0.96 < 1.
The account is solvent in mark-to-market Y and still liquidatable.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Position:
    collateral: float  # units of X
    debt: float  # units of Y
    threshold: float = 0.8

    def __post_init__(self) -> None:
        if self.collateral < 0 or self.debt <= 0:
            raise ValueError("collateral >= 0 and debt > 0")
        if not 0 < self.threshold <= 1:
            raise ValueError("threshold in (0,1]")

    def value(self, price: float) -> float:
        return self.collateral * price

    def equity(self, price: float) -> float:
        return self.value(price) - self.debt

    def health(self, price: float) -> float:
        return (self.value(price) * self.threshold) / self.debt

    def liquidatable(self, price: float) -> bool:
        return self.health(price) < 1.0

    def insolvent(self, price: float) -> bool:
        return self.equity(price) < 0


def solvent_but_liquidatable(price: float = 1.0) -> dict:
    pos = Position(collateral=120.0, debt=100.0, threshold=0.8)
    # at p=1, value=120, equity=20, HF=0.96
    return {
        "price": price,
        "value": pos.value(price),
        "equity": pos.equity(price),
        "health": pos.health(price),
        "liquidatable": pos.liquidatable(price),
        "insolvent": pos.insolvent(price),
        "licensed": pos.equity(price) > 0 and pos.liquidatable(price),
    }


def close_factor_repay(pos: Position, price: float, close_factor: float = 0.5) -> dict:
    """Repay close_factor of debt, seize collateral at price with a penalty."""
    if not pos.liquidatable(price):
        raise ValueError("not liquidatable")
    repay = pos.debt * close_factor
    penalty = 0.05
    seize = (repay * (1.0 + penalty)) / price
    if seize > pos.collateral:
        seize = pos.collateral
        repay = seize * price / (1.0 + penalty)
    new = Position(pos.collateral - seize, pos.debt - repay, pos.threshold)
    return {
        "repay": repay,
        "seize": seize,
        "penalty": penalty,
        "health_before": pos.health(price),
        "health_after": new.health(price) if new.debt > 1e-12 else float("inf"),
        "equity_before": pos.equity(price),
        "equity_after": new.equity(price) if new.debt > 1e-12 else new.collateral * price,
        "position": new,
    }
