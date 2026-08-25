# Observational equivalence

Same number, more than one mechanism.

| Observable | Mechanism A | Mechanism B | Split in this tree |
| --- | --- | --- | --- |
| 4-decimal match of naive vs invariant | Method is valid | Size is tiny | DF-A2; rel error 20% at Δx=2000 |
| V_lp > V0 | LP made money vs t=0 | IL vs hold still negative | r=2 numbers |
| Spot pinned to external p | LP is fine | LP trails rebalancer (LVR) | discrete proxy vs IL |
| HF<1 | Insolvent | Solvent and liquidatable | threshold 0.8, equity 20 |
| Fewer liquidations on delayed oracle | Oracle is safer | Oracle is stale on a brief dip | compare_oracles crash vs dip |
| n_liq_events = 5 for every lever | Levers do nothing | p_end / extra_dump still rank | redesign_table |
| Δlog p after a dump | Mechanical | Leftover external | planted mix, not cascade-twice |

Companion: [docs/SAME_OBSERVABLE_DIFFERENT_MECHANISM.md](docs/SAME_OBSERVABLE_DIFFERENT_MECHANISM.md).
