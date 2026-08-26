# Notes

Seed 7. Synthetic. I am not recommending a fee tier.

The question: when does a mechanism meant to stabilize a market amplify the shock instead?

The result that still surprises me: a delayed oracle liquidated *less* on a brief dip because it was stale. The same latency can be late on a persistent crash. “Safer oracle” is a ranking over shock processes, not a property of the oracle.

Optional empirics, not the flagship: CoinGecko ETH/USD is a public price path. USDC/WETH 0.05% via read-only `eth_call` (slot0, in-range L, nearby `ticks()`) is a real pool snapshot. Mix on a CEX series is unidentified. Graph hosted Uniswap/Aave subgraphs were unreachable here; that is recorded, not invented. `paper_arb_pnl_usdc` has `extractor=False`. [DATA_POLICY.md](DATA_POLICY.md).

Identified here: xy = k at f = 0; k growth at f > 0; IL vs hold vs V0; HF vs equity; extra dump when seized X hits this pool; planted mix w; in-range swap refused at the band edge; tick walk that skips uninitialized ticks; end-spot gap with `extractor=False`.

Not identified: Uniswap as a product, Aave, a mainnet mix, MEV extraction, a live fee-tier.

The failure that forced a rewrite: every redesign lever reported n_liq_events = 5 on this shock. Ranking moved to p_end / extra_dump. I did not retune the shock to make the counts split. [FAILURES_AND_CORRECTIONS.md](FAILURES_AND_CORRECTIONS.md).

See [ISSUES.md](ISSUES.md) and [questions.md](questions.md).
