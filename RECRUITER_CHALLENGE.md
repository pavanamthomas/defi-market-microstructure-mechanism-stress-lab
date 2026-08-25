# Recruiter challenge

1. Derive p=y/x from the invariant. (`amm.py`)
2. Why finite execution ≠ spot. DF-A1.
3. Limit in which they coincide. Δx→0.
4. IL benchmark. Static hold, Y numeraire.
5. Why IL ≠ absolute loss. reports/il.json.
6. LVR vs IL. reports/lvr.json.
7. Arb efficiency vs LP transfer. DF-B2.
8. Fees vs that transfer. fee>0, k rises.
9. When TWAP helps. Brief noise.
10. When TWAP/delay hurts. Persistent crash / staleness. DF-C2.
11. Liquidation ≠ insolvency. DF-C1.
12. Individually rational liquidation, system dump. cascade.
13. Endogenous feedback. seize → sell_x.
14. CL efficiency vs one-sided. DF-F1.
15. Oracle latency vs robustness. oracles.json.
16. MEV vs ordinary arb. ordering — both valid sequences.
17. OEV as stale oracle value. labelling, not a bot.
18. Same current price, different risk. spot vs TWAP paths.
19. Which assumption drives the cascade? liq hits the AMM.
20. Protocol-specific vs mechanism. this Pool vs Uniswap.
21. Strongest limitation. one pool, no chain.
22. Tiny trade rounding. DF-A2.
23. Ordering end prices. 0.62 vs 0.70.
24. Redesign: do not rank on n_liq_events alone. FAILURES.
25. LOB analogy breaks. docs/LOB_VS_AMM.
