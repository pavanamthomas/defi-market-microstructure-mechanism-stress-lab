# Data policy

Flagship numbers in `reports/` (finite trade, IL, LVR grid, cascade, mix,
concentrated band-edge refusal) are **STRUCTURAL_SYNTHETIC**. Seed 7.

An optional empirical layer lives in `src/defxlab/empirics.py`. It is not the
flagship and it is not a 30% “real data” mix of the original protocol. Kinds
are never mixed silently.

| Object | Kind | What it is not |
| --- | --- | --- |
| `Pool`, cascade, planted `estimate_weight` | STRUCTURAL_SYNTHETIC | A Uniswap/Aave deployment |
| Tick walk in `ticks.py` | STRUCTURAL_SYNTHETIC | A v3 NFT, bitmap, factory, or fee growth |
| `extractable_end_spot_gap` | STRUCTURAL_SYNTHETIC | MEV extraction, a sandwich, a mempool bot |
| CoinGecko ETH/USD chart | REAL_DERIVED | Uniswap v3 pool reserves or Aave HF |
| LVR/cascade on that chart | HYBRID | A mainnet pool we observed |
| `tests` supplied path | STRUCTURAL_SYNTHETIC | Graph empirics |

## What this environment could not reach (not faked)

- The Graph hosted Uniswap v3 / Aave subgraphs: HTTP 301 to `error.thegraph.com`
- A live pool’s ticks, fees, or liquidations
- Origin rename of `tmp-003f74d86dd2afc8`: host UI, not git

## Mix / LVR / cascade on a path we did not plant

`ols_two_instruments` has no `planted_w`. A CoinGecko series alone is
**unidentified**. `lvr_on_external_path` arbs a *synthetic* `Pool` onto that
series. `cascade_marks_on_external_path` marks a *synthetic* `Position`.
That is hybrid accounting on a public path, not a pool we scraped.

## FI-2010

Not this tree. The sister execution-stress lab has an optional CC BY 4.0
loader (zip not vendored; no order ids). See
https://github.com/pavanamthomas/market-microstructure-execution-stress-lab

You cannot infer from this repository that a named protocol’s liquidations
are inefficient, that an oracle is unsafe, or that an arb bot was profitable.

Papers in `REFERENCES.bib` are citations, not data.
