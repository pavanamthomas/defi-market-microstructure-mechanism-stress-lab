# When does a stabilizing mechanism amplify the shock?

A constant-product spot can be *right* as a derivative and *wrong* as a trade. A borrower can have positive equity and still be liquidatable. Liquidations that sell into the same AMM can push the price through the next health threshold.

This is a synthetic mechanism lab — an independent research implementation by Pavanam Thomas. Not an investment product, not a protocol job, not a live-chain bot, and not a sandwich tutorial.

Public GitHub: [defi-market-microstructure-mechanism-stress-lab](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab). Isolated sister lab: [market-microstructure-execution-stress-lab](https://github.com/pavanamthomas/market-microstructure-execution-stress-lab).

On a fee-free pool x=y=10,000, selling Δx=2,000 of X at the initial spot of 1 overstates Y received by **20%**. The invariant pays 1,666.67, not 2,000. At Δx=0.01 the two methods can match to four decimals. That match is not a method.

**Try to break it.** Change the oracle clock or the close factor and predict n_liquidated before running.

| If you have | Open |
| --- | --- |
| 30 seconds | [FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md](FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md) |
| the AMM derivative | `src/defxlab/amm.py` and [reports/finite_trade.json](reports/finite_trade.json) |
| a challenge | [RECRUITER_GAUNTLET.md](RECRUITER_GAUNTLET.md) |
| a notebook | [notebooks/flagship_liquidation_feedback.ipynb](notebooks/flagship_liquidation_feedback.ipynb) |

Also: [tests/](tests/) · [assessment_forge/](assessment_forge/) · [docs/LOB_VS_AMM_LIQUIDITY_SUPPLY.md](docs/LOB_VS_AMM_LIQUIDITY_SUPPLY.md) · [PRE_ANALYSIS_PREDICTIONS.md](PRE_ANALYSIS_PREDICTIONS.md) · [OBSERVATIONAL_EQUIVALENCE.md](OBSERVATIONAL_EQUIVALENCE.md) · [BASELINE_MODEL_FAILURES.md](BASELINE_MODEL_FAILURES.md) · [INTERVIEW_EVIDENCE.md](INTERVIEW_EVIDENCE.md) · [examples/](examples/)

---

## Five cases that do not collapse

1. **Correct spot, wrong finite trade.** Marginal p=y/x. Average on a sale is y/(x+Δx).
2. **IL with a higher Y-value.** r=2: IL ≈ −5.72%, V_lp 283 > V0 200, still below the hold at 300.
3. **Arb helps the quote and still trails a rebalancer.** Discrete LVR proxy +2.80 on seed-7; n·σ²/8·V0 and Σ(σ²/8)V_t are different numbers. IL is another gap (−17%).
4. **Solvent and liquidatable.** Equity 20, HF 0.96, threshold 0.8.
5. **Oracle “safety” is a shock-process ranking.** Delayed oracle: 1 liquidation on a brief dip vs 3 for spot, because it was stale — the same latency that is late on a crash.

Liquidation-into-AMM: spot cascade p_end **0.527** after a **0.55** external arb. The extra decline is the feedback.

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m defxlab cases
python -m defxlab validate-assessment
python scripts/challenge_twap.py
python examples/finite_sale.py
python -m defxlab empirics   # optional: CoinGecko + eth_call USDC/WETH 0.05%; Graph recorded unavailable
```

No keys. Seed 7 for flagship. Empirics are optional and tagged; they do not replace the flagship synthetic cases and they are not a 30% “real data” mix. `empirics` uses public HTTP/`eth_call` only.

## Limits

A swap is this `Pool`, not Uniswap. `swap_in_range_fee_free` still refuses to leave one band. `ticks.py` skips uninitialized ticks and can charge pips; `bitmap.py` matches the Uniswap word/bit layout. That is still not an NFT or factory. LVR has a discrete rebalancer-minus-LP proxy, an n·σ²/8·V0 freeze, a Σ(σ²/8)V_t Riemann sum, a hybrid on a CEX path, and a hybrid on observed USDC/WETH virtual reserves; none is a live Uniswap fee-tier backtest. The mixing-weight OLS recovers a **planted** weight on synthetic instruments; a CoinGecko series alone is unidentified. Liquidations are toy transfers. `extractable_end_spot_gap` and `paper_arb_pnl_usdc` have `extractor=False`; no mempool is read and no transaction is signed. The LOB comparison is a written analogy; this package does not import the execution-stress lab.

Public GitHub remotes exist; this Origin clone is still named `tmp-003f74d86dd2afc8` (host UI rename). See [PACKAGING.md](PACKAGING.md).
