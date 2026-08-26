# Roadmap

Closed items stay in git. Open items are identification problems, not a backlog.

## Closed in this tree

- Planted mixing-weight OLS in `mix.py` recovers `w` on synthetic instruments (`hat_w` within 0.08 of 0.4 on seed 7, n=80).
- Pre-specified `(σ, f)` LVR grid in `lvr.PRE_SPECIFIED_LVR_GRID`. Discrete proxy, n·σ²/8·V0, and Σ(σ²/8)V_t are reported. Cells were not added after seeing signs.

## Open

### Mixing weight on an unsynthesized mix

**Question:** On a mainnet (or even a combined DGP that is not planted), how much of Δp after a liquidation is mechanical dump vs leftover external flow?

**Why unresolved:** `estimate_weight` uses instruments we wrote. Calling `run_cascade` twice is still not that estimator.

**Success:** A licensed public mix, or a combined DGP whose weight is *not* the regression design, plus a method that recovers it. Still not a protocol-employment claim.

### Continuous LVR along V_t

**Closed as a Riemann sum on this path.** Open as the Milionis stochastic integral / fee-adjusted LVR on a live pool. `continuous_lvr_path_integral` is Σ(σ²/8)V_t with Δt=1. It is not the discrete proxy and not a Uniswap backtest.

### Production concentrated liquidity

**Question:** In-range swap across ticks, including the fee growth that actually accrues to L.

**Why unresolved:** `swap_in_range_fee_free` refuses to exit the band. No tick bitmap, no NFT.

**Success:** Still labelled not-Uniswap if it ships.

### Second repository URL

**Closed on GitHub.** This tree: https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab  
Sister lab: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab  

Origin is still `tmp-003f74d86dd2afc8` with this DeFi history on orphan `cursor/defi-market-microstructure-mechanism-stress-lab-f77e`. Do not merge into microstructure `main`.
