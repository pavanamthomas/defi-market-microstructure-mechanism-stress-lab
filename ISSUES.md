# Open questions

Same items on GitHub:

| # | Question |
| --- | --- |
| [#1](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/1) | Mixing weight on a mix we did not plant |
| [#2](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/2) | LVR: three numbers, none a live backtest |
| [#3](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/3) | Concentrated liquidity stops at the band edge |
| [#4](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/4) | Sequencer, OEV, bad-debt haircut |

Sister lab: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab/issues

## Mixing weight on a mix we did not plant

`estimate_weight` recovers a planted `w` because ε_mech and ε_ext are constructed in the same function. `empirics.ols_two_instruments` does not plant `w`; it needs two columns. A CoinGecko path is unidentified. Hybrid LVR/cascade on that path still uses a synthetic pool and borrower.

## LVR: three numbers, none a live backtest

`lvr_proxy` is rebalancer minus LP on a discrete arb path. `continuous_lvr_v0_approx` is n·σ²/8·V0. `continuous_lvr_path_integral` is Σ(σ²/8)V_t. `lvr_on_observed_pool` starts from USDC/WETH 0.05% virtual reserves via `eth_call`, then arbs a CPMM along a CEX path. None is a Uniswap fee-tier recommendation. The Graph hosted subgraph was dead here.

## Concentrated liquidity stops at the band edge

`swap_in_range_fee_free` still refuses to leave (pa, pb). `ticks.py` skips uninitialized ticks and can charge `fee_pips`. `bitmap.py` matches the Uniswap word/bit layout. There is still no NFT, factory, or protocol-fee split.

## Sequencer, OEV, bad-debt haircut

`extractable_end_spot_gap` re-labels the two-sequence toy. `paper_arb_pnl_usdc` marks a one-jump pin to an external price. Both have `live_mempool=False` and `extractor=False`. Insolvency socialisation is absent.
