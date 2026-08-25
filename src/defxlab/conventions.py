"""Units and price convention. Later files do not silently override this.

Pool tokens are X and Y. Spot (marginal) price is Y per X: p = y / x.
A trader who *sells* Δx of X into the pool receives Δy of Y.
Average execution price for that trade is Δy / Δx, which is below spot
for a finite sale when fees are zero (you move down the curve).

Fees, if present, follow Uniswap v2: the incoming amount is credited in
full; the constant-product step uses amount_in * (1 − f). k rises.

Time is integer steps. There is no blockchain, no wallet, and no RPC.
A liquidation here is a toy transfer, not a mainnet call.
"""

from __future__ import annotations

DEFAULT_SEED = 7
DEFAULT_FEE = 0.003
