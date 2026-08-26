# Roadmap

Closed items stay in git. Open items are identification problems, not a backlog.

## Closed in this tree

- Planted mixing-weight OLS in `mix.py` recovers `w` on synthetic instruments (`hat_w` within 0.08 of 0.4 on seed 7, n=80).
- Pre-specified `(σ, f)` LVR grid in `lvr.PRE_SPECIFIED_LVR_GRID`. Discrete proxy, n·σ²/8·V0, and Σ(σ²/8)V_t are reported. Cells were not added after seeing signs.
- Fee-free tick walk in `ticks.py` (still labelled not-Uniswap). Band-edge refusal in `swap_in_range_fee_free` is unchanged.
- Academic end-spot gap in `mev.extractable_end_spot_gap` (`extractor=False`).
- Optional CoinGecko path: hybrid LVR/cascade on a synthetic pool/position; mix unidentified without a dump instrument.

## Open

### Mixing weight on an unsynthesized mix

**Question:** On a mainnet (or even a combined DGP that is not planted), how much of Δp after a liquidation is mechanical dump vs leftover external flow?

**Why unresolved:** `estimate_weight` uses instruments we wrote. `ols_two_instruments` does not plant `w` but still needs two columns we did not invent. CoinGecko is one column.

**Success:** A licensed public mix, or a combined DGP whose weight is *not* the regression design, plus a method that recovers it. Still not a protocol-employment claim.

### Continuous LVR along V_t

**Closed as a Riemann sum on this path.** Open as the Milionis stochastic integral / fee-adjusted LVR on a *live* pool. `lvr_on_external_path` arbs a synthetic `Pool` onto public prices. It is not a Uniswap backtest.

### Production concentrated liquidity

**Partially closed as a fee-free tick walk.** Open as NFT, bitmap, fee growth inside L, factory.

**Success:** Still labelled not-Uniswap if it ships.

### Sequencer / MEV extraction

**Closed as a labelled permutation of the toy block.** Open as anything that reads a mempool or signs a transaction — that will not ship here.

### Second repository URL

**Closed on GitHub.** This tree: https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab  
Sister lab: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab  

Origin is still `tmp-003f74d86dd2afc8` with this DeFi history on orphan `cursor/defi-market-microstructure-mechanism-stress-lab-f77e`. Do not merge into microstructure `main`. Rename is host UI.
