# Synthetic verification: two oracles, two shock clocks

**Flawed stem:** “Is TWAP safer than spot?”

**Uniqueness failure:** Safer against a brief dip (staleness) is not safer against a persistent crash (lag). Two clocks, one adjective.

**Correction:** DF-C2 names both and keys the shock-dependence.

**Regression:** `compare_oracles()` brief_dip delayed n_liquidated ≠ spot n_liquidated.
