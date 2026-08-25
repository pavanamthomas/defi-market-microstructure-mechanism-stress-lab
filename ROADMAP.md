# Roadmap

Closed items stay in git. Open items are identification problems, not a backlog.

## Closed in this tree

- Planted mixing-weight OLS in `mix.py` recovers `w` on synthetic instruments (`hat_w` within 0.08 of 0.4 on seed 7, n=80).
- Pre-specified `(σ, f)` LVR grid in `lvr.PRE_SPECIFIED_LVR_GRID`. Discrete proxy and n·σ²/8·V0 are both reported. Cells were not added after seeing signs.

## Open

### Mixing weight on an unsynthesized mix

**Question:** On a mainnet (or even a combined DGP that is not planted), how much of Δp after a liquidation is mechanical dump vs leftover external flow?

**Why unresolved:** `estimate_weight` uses instruments we wrote. Calling `run_cascade` twice is still not that estimator.

**Success:** A licensed public mix, or a combined DGP whose weight is *not* the regression design, plus a method that recovers it. Still not a protocol-employment claim.

### Continuous LVR along V_t

**Question:** Does the discrete rebalancer-minus-LP proxy track ∫(σ²/8)V_t dt on these paths?

**Why unresolved:** The continuous column freezes V at V0. Fees enter the discrete path; they do not enter the V0 formula.

**Success:** A pre-specified comparison of proxy vs path integral vs V0 freeze, no cell added because a sign was ugly.

### Production concentrated liquidity

**Question:** In-range swap across ticks, including the fee growth that actually accrues to L.

**Why unresolved:** `swap_in_range_fee_free` refuses to exit the band. No tick bitmap, no NFT.

**Success:** Still labelled not-Uniswap if it ships.

### Second repository URL

**Question:** Recruiter-visible isolated remote named `defi-market-microstructure-mechanism-stress-lab`.

**Why unresolved:** This environment has one git URL. The tree is an orphan branch. Commands are in [PACKAGING.md](PACKAGING.md).
