# Same observable, different mechanism

| Observable | A | B | Split |
| --- | --- | --- | --- |
| p=1 | Deep pool | Tiny pool | finite-trade error |
| HF=0.96 | Insolvent | Solvent+liquidatable | equity |
| n_liq=3 | Spot oracle | Coincidence | delayed has n=1 |
| LP trails | IL vs hold | LVR vs rebalancer | two JSON fields |
| End p | arb first | liq first | ordering.json |

Same mechanism, different observable: xy=k at f=0 (k constant) vs f>0 (k up). Same HF formula, different threshold.
