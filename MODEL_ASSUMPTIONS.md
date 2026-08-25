# Model assumptions

Numeraire Y unless stated. Spot p=y/x is a derivative.
Finite sale of X: average = Δy/Δx < p (fee 0).
Uniswap v2-style fees: input credited in full, product step uses (1−f)dx, k rises.
IL vs static hold. LVR proxy vs 50/50 rebalancer. Not the same.
HF = (collat × p × threshold)/debt. Liquidatable iff HF<1. Insolvency iff equity<0.
Oracles: spot, arithmetic TWAP, delayed. None is dominant for every shock.
v3 amounts: virtual reserves in a band. Not production Uniswap.
No RPC, no wallet, no live sandwich.
