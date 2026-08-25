# LOB vs AMM liquidity supply

This is a written analogy. It does not import `mmxlab`. The other lab is a separate tree.

| | Stale limit order | Stale AMM curve |
| --- | --- | --- |
| Price setting | Discrete quotes | Deterministic xy=k (or a band) |
| Inventory | Chosen by the quote | Follows the curve / range |
| Adverse selection | Picked off after a jump | Arbed after a jump |
| Compensation | Spread, perhaps rebate | Swap fee |
| Latency | Cancel race | Arb race |
| Withdraw | Cancel residual | Remove liquidity (CL: may be one-sided) |
| Priority | FIFO in that engine | Anyone who swaps |
| Impact | Walk the book | Move along the invariant |
| Benchmark | Implementation shortfall | IL vs hold; LVR vs rebalancer |

**Where the analogy helps.** Both lose when they are slow relative to a public price.

**Where it breaks.** LVR is not Glosten–Milgrom μ. A CFMM has no bid-ask until you add a fee, and even then the fee is not a Ho–Stoll shade. FIFO queue position has no AMM twin. Concentrated liquidity adds a range-exit inventory state that a single limit order does not.

Do not average a Helsinki z-score with an AMM fee.
