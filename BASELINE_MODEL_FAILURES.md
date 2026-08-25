# Baseline model failures

## THE OBSERVATION THE BASELINE MODEL CANNOT EXPLAIN

**Baseline:** value a finite sale of X at the initial AMM spot p=y/x.

**Observation:** on x=y=10,000, Δx=2,000, that baseline pays 2,000 Y. The invariant pays 1,666.67. The 20% gap is not a fee. Matching to four decimals at Δx=0.01 does not license the baseline at Δx=2,000.

A second observation a “HF<1 means insolvent” baseline cannot explain: collateral 120, debt 100, threshold 0.8, p=1 → equity 20 and HF 0.96.

A third: an external arb to 0.55 followed by liquidations that sell seized X into the *same* pool ends at p≈0.527. The extra dump is not a second oracle print of a further crash.

Real failures: [FAILURES_AND_CORRECTIONS.md](FAILURES_AND_CORRECTIONS.md).
