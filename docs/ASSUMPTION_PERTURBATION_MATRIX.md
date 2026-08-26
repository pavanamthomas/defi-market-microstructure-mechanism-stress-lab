# Assumption perturbation matrix

| Base | Change | Direction | Breaks | Test | Item |
| --- | --- | --- | --- | --- | --- |
| Δx=2000 | Δx=0.01 | error → 0 | DF-A1 size | tiny vs large | DF-A2 |
| f=0 | f=0.003 | k rises | k identity | test_k_rises | — |
| r=2 | r=1 | IL=0 | absolute/relative split | test_il_zero | DF-B1 |
| threshold 0.8 | 1.0 | HF=equity rule | solvent+liq | DF-C1 flip | DF-C1 |
| oracle spot | delayed | n_liq 3→1 on brief | “always 3” | compare_oracles | DF-C2 |
| liq sells into AMM | sells elsewhere | p_end≈shock | cascade | — | DF-C2 |
| arb then liq | liq then arb | 0.62 vs 0.70 | commuting | ordering_gap | DF-D1 |
| range [0.5,2] | full range | value_ratio→1 | CL story | capital_efficiency | DF-F1 |
| σ=0.08 f=0 | σ=0 | LVR→0 | path_lvr | — | DF-B2 |
| Y numeraire | third asset crash | absolute gain may flip | IL story | — | DF-B1 |
| planted w=0.4 | cascade twice | not the same estimator | mix.py | DF-G2 |
| in-range Δx=50 | Δx=8000 | swap refused | band edge | DF-F2 |
| rank n_liq | rank extra_dump | counts tie, p still moves | redesign_table | DF-H1 |
| V0 freeze | Σ(σ²/8)V_t | two continuous numbers | path integral | DF-D2 |
| n_liq_events | extra_dump / p_end | counts tie | do not retune shock | DF-E4 |
