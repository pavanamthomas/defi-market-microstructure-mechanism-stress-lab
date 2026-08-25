# Model assumptions

Numeraire Y unless stated. Spot p=y/x is a derivative.
Finite sale of X: average = Δy/Δx < p (fee 0).
Uniswap v2-style fees: input credited in full, product step uses (1−f)dx, k rises.
IL vs static hold. Discrete LVR proxy vs 50/50 rebalancer. V0 freeze is n·σ²/8·V0. Path-integral column is Σ(σ²/8)V_t (Riemann, Δt=1), not the Milionis stochastic integral. Four different numbers.
HF = (collat × p × threshold)/debt. Liquidatable iff HF<1. Insolvency iff equity<0.
Oracles: spot, arithmetic TWAP, delayed. None is dominant for every shock.
v3 amounts and in-range swaps: virtual reserves in a band. Swap that would leave the band is refused. Not production Uniswap.
Mixing weight: planted OLS on (ε_mech, ε_ext). Not a mainnet mix.
No RPC, no wallet, no live sandwich.
Independent research implementation by Pavanam Thomas.
