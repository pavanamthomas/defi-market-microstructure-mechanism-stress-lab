# Roadmap

Closed items stay in git. Open items are identification problems, not a backlog.

## Closed in this tree

- Planted mixing-weight OLS in `mix.py` recovers `w` on synthetic instruments (`hat_w` within 0.08 of 0.4 on seed 7, n=80).
- Pre-specified `(σ, f)` LVR grid in `lvr.PRE_SPECIFIED_LVR_GRID`. Discrete proxy, n·σ²/8·V0, and Σ(σ²/8)V_t are reported. Cells were not added after seeing signs.
- Tick walk that skips uninitialized ticks, pip fee on input, Uniswap word/bit bitmap (`bitmap.py`). Band-edge refusal in `swap_in_range_fee_free` is unchanged. Still not an NFT/factory.
- Academic end-spot gap and paper arb PnL (`extractor=False`, no signed tx).
- Optional CoinGecko path plus read-only `eth_call` of USDC/WETH 0.05% (`0x88e6…5640`). Mix unidentified without a dump instrument.

## Open

### Mixing weight on an unsynthesized mix

**Question:** On a mainnet (or even a combined DGP that is not planted), how much of Δp after a liquidation is mechanical dump vs leftover external flow?

**Why unresolved:** `estimate_weight` uses instruments we wrote. `ols_two_instruments` does not plant `w` but still needs two columns we did not invent. CoinGecko is one column.

**Success:** A licensed public mix, or a combined DGP whose weight is *not* the regression design, plus a method that recovers it. Still not a protocol-employment claim.

### Continuous LVR along V_t

**Closed as a Riemann sum on this path.** Open as the Milionis stochastic integral / fee-adjusted LVR on the *tick map* of a live pool. `lvr_on_observed_pool` uses virtual reserves from in-range L, not that map.

### Production concentrated liquidity

**Partially closed as a tick walk with bitmap word/bit math and pip fees.** Open as NFT, factory, protocol-fee split, and the live tick map as a swap engine.

**Success:** Still labelled not-Uniswap if it ships.

### Sequencer / MEV extraction

**Closed as a labelled permutation of the toy block.** Open as anything that reads a mempool or signs a transaction — that will not ship here.

### Second repository URL

**Closed on GitHub.** This tree: https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab  
Sister lab: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab  

Origin is still `tmp-003f74d86dd2afc8` with this DeFi history on orphan `cursor/defi-market-microstructure-mechanism-stress-lab-f77e`. Do not merge into microstructure `main`. Rename is host UI.
