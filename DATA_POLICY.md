# Data policy

Flagship numbers in `reports/` (finite trade, IL, LVR grid, cascade, mix,
concentrated band-edge refusal) are **STRUCTURAL_SYNTHETIC**. Seed 7.

An optional empirical layer lives in `src/defxlab/empirics.py`. It is not the
flagship and it is not a 30% “real data” mix of the original protocol. Kinds
are never mixed silently.

| Object | Kind | What it is not |
| --- | --- | --- |
| `Pool`, cascade, planted `estimate_weight` | STRUCTURAL_SYNTHETIC | A Uniswap/Aave deployment |
| Tick walk in `ticks.py` / `bitmap.py` | STRUCTURAL_SYNTHETIC | A v3 NFT, factory, or mainnet feeGrowthGlobal |
| `extractable_end_spot_gap` / `paper_arb_pnl_usdc` | STRUCTURAL_SYNTHETIC / HYBRID | A sandwich, mempool bot, or signed tx |
| CoinGecko ETH/USD chart | REAL_DERIVED | Uniswap v3 pool reserves or Aave HF |
| `eth_call` USDC/WETH 0.05% `0x88e6…5640` | REAL | TVL, tick map as a whole, or a swap we sent |
| LVR on that snapshot + CEX path | HYBRID | A Uniswap fee-tier backtest |
| LVR/cascade on CoinGecko only | HYBRID | A mainnet pool we observed |
| `tests` supplied path | STRUCTURAL_SYNTHETIC | Graph empirics |

## What this environment could not reach (not faked)

- The Graph hosted Uniswap v3 / Aave subgraphs: hosted service unreachable
- Origin rename of `tmp-003f74d86dd2afc8`: **no Origin REST route**. `PATCH /v1/origin/repos/...` returns 404. A token cannot rename it. Dashboard only. Do not paste tokens into chat.. Public names are the two GitHub remotes.

## Observed mainnet pool

`observed.fetch_usdc_weth_005` is a read-only `eth_call` (slot0, liquidity, fee, spacing, one tickBitmap word) against public RPCs. `fetch_nearby_liquidity_nets` reads `ticks()` for initialized ticks at or below the current tick. `swap_on_observed_book` sells token0 through that `liquidityNet`. That is their nearby book, not a CPMM we planted. It is still not a signed swap or the full factory map.

## Mix / LVR / cascade on a path we did not plant

`ols_two_instruments` has no `planted_w`. A CoinGecko series alone is
**unidentified**. `lvr_on_external_path` arbs a *synthetic* `Pool` onto that
series. `lvr_on_observed_pool` starts from the USDC/WETH virtual-reserve
snapshot. `cascade_marks_on_external_path` marks a *synthetic* `Position`.

## FI-2010

Not this tree. The sister execution-stress lab has an optional CC BY 4.0
loader (zip not vendored; no order ids). See
https://github.com/pavanamthomas/market-microstructure-execution-stress-lab

You cannot infer from this repository that a named protocol’s liquidations
are inefficient, that an oracle is unsafe, or that an arb bot was profitable.

Papers in `REFERENCES.bib` are citations, not data.
