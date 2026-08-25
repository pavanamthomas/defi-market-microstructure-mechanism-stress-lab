"""Price sources. None is 'the' safe oracle.

spot: last AMM marginal
twap: arithmetic mean of the last W spots (Y per X)
median: median of several sources
delayed: spot from lag steps ago
"""

from __future__ import annotations

from collections import deque

import numpy as np


class Oracle:
    def __init__(self, window: int = 5, lag: int = 0) -> None:
        if window < 1:
            raise ValueError("window")
        if lag < 0:
            raise ValueError("lag")
        self.window = window
        self.lag = lag
        self._hist: deque[float] = deque()

    def push(self, spot: float) -> None:
        if spot <= 0:
            raise ValueError("spot must be positive")
        self._hist.append(spot)

    def spot(self) -> float:
        if not self._hist:
            raise RuntimeError("empty")
        return self._hist[-1]

    def twap(self) -> float:
        if not self._hist:
            raise RuntimeError("empty")
        w = list(self._hist)[-self.window :]
        return float(np.mean(w))

    def delayed(self) -> float:
        if not self._hist:
            raise RuntimeError("empty")
        idx = max(0, len(self._hist) - 1 - self.lag)
        return self._hist[idx]

    def median_of(self, extras: list[float]) -> float:
        xs = [self.spot(), *extras]
        return float(np.median(xs))


def twap_vs_spot_on_path(spots: list[float], window: int) -> dict:
    o = Oracle(window=window)
    rows = []
    for s in spots:
        o.push(s)
        rows.append({"spot": s, "twap": o.twap()})
    return {"window": window, "path": rows}
