# Interview evidence

Independent research implementation by Pavanam Thomas. Synthetic. Seed 7.

## TOP RESEARCH QUESTION

When does a mechanism meant to stabilize a market amplify the shock instead?

## TOP SURPRISING RESULT

A delayed oracle liquidated *less* on a brief dip because it was stale — the same latency that can be late on a persistent crash. “Safer oracle” is a shock-process ranking.

## REAL-DATA RESULT

Optional, not flagship. CoinGecko ETH/USD is REAL_DERIVED. USDC/WETH 0.05% `eth_call` (slot0, in-range L, nearby `ticks()`) is REAL. `observed_book_swap` walks that `liquidityNet`. Mix on a CEX series is unidentified. Graph hosted Uniswap/Aave subgraphs are UNAVAILABLE (not faked). `paper_arb_pnl_usdc` has `extractor=False`. See [DATA_POLICY.md](DATA_POLICY.md).

## SYNTHETIC IDENTIFICATION

xy=k at f=0; k growth at f>0; IL vs hold vs V0; HF vs equity; cascade extra dump when seized X hits this pool; planted mix w; in-range virtual-reserve swap refused at the band edge; tick walk with uninitialized skip and pip fees; end-spot gap / paper arb with `extractor=False`.

## OBSERVATIONAL EQUIVALENCE

[OBSERVATIONAL_EQUIVALENCE.md](OBSERVATIONAL_EQUIVALENCE.md). Spot vs executable depth; HF vs insolvency; IL vs absolute loss.

## FALSIFICATION

Stop selling seized X into this AMM: extra dump dies. [docs/WHAT_WOULD_FALSIFY_THIS.md](docs/WHAT_WOULD_FALSIFY_THIS.md).

## COUNTERFACTUAL

Oracle window / close factor / depth in `redesign_table()`, labelled MODEL-IMPLIED. Rank extra_dump and p_end, not retuned n_liq_events.

## EXPERT MCQ

DF-A2 / DF-A4, DF-B3 / DF-B4, DF-C2 / DF-C4 / DF-C5, DF-E4, DF-D3.

## VERIFICATION FAILURE

Redesign table: every lever reported n_liq_events=5 on this shock. Ranking moved to p_end / extra_dump. We did not retune the shock.

## HARDEST HONEST FAILURE

That tied-count table.

## WHAT IS IDENTIFIED

The objects named under synthetic identification.

## WHAT IS NOT

Uniswap production, Aave, mainnet mix, MEV extraction, a live fee-tier.

## FIVE HARDEST DEFENDABLE QUESTIONS

1. When do spot and finite-trade average diverge? Δx=2000 vs 0.01
2. Can IL be negative while V_lp > V0?
3. Can a delayed oracle fire fewer liquidations on a brief dip?
4. Can equity>0 and HF<1 coexist?
5. Can n_liq_events tie while p_end still ranks levers?

## FIVE ASSUMPTION FLIPS

1. Δx: 2000 → 0.01 — naive method matches to 4 d.p.
2. threshold: 0.8 → 1.0 — solvent-liquidatable split dies at p=1
3. oracle: spot → delayed — brief-dip n_liq 3→1
4. seize sold into pool → seize held — extra dump unidentified
5. r: 2 → 1 — IL=0

## 15 / 30 / 60 / 90 seconds

See [INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md). Bank ≥30. Gauntlet 15. Challenge ≥20.

## LIMITATION

One pool, one collateral, no live liquidator competition. Public GitHub: https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab
