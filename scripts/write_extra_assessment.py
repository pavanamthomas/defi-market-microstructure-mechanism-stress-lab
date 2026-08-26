#!/usr/bin/env python3
"""One-shot writer for additional assessment YAML. Not imported by the package."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1] / "assessment_forge"

BASE = dict(
    repository="defi-market-microstructure-mechanism-stress-lab",
    domain="Tokenomics & Decentralized Finance",
    revision_notes="added with the tick / empirics work",
)


def item(**kwargs):
    return {**BASE, **kwargs}


ITEMS = [
    item(
        id="DF-A3",
        difficulty="Hard",
        subdomain="AMM execution",
        learning_objective="Fee-on-input raises k; fee-free swap conserves k.",
        stem=(
            "Two otherwise identical CPMMs start at x=y=100. Pool F has fee 0.003 "
            "on input; pool Z has fee 0. A trader sells Δx=5 of X into each. "
            "After the swap, k_F > k_Z = k_start. Which is licensed?\n"
        ),
        options={
            "A": "k must fall when the trader takes Y out.",
            "B": "Fee-free conserves xy. v2-style fee credits the full input but the product step uses (1−f)dx, so k rises.",
            "C": "Both pools must conserve k because spot is a derivative.",
            "D": "k_F rose because the fee is charged on output, Uniswap v3 style.",
            "E": "The fee is slippage; set f=0 and k_F still rises.",
            "F": "This proves the invariant is broken and the pool is unsafe.",
            "G": "k_F − k_Z equals the LVR proxy.",
            "H": "HF<1 caused k to rise.",
            "I": "Rounding to 4 decimals on Δx=0.01 licenses ignoring the fee in k.",
            "J": "Kyle λ is the fee.",
        },
        correct_option="B",
        solution_summary="Fee-on-input: dx credited, invariant step (1−f)dx, k grows. Fee-free k fixed.",
        derivation="Z: x'=105, y'=100*100/105, k'=10000. F: dx_eff=5*0.997, y' from that, x'=105, k'>10000.",
        assumptions=["v2-style fee-on-input", "synthetic Pool", "not production Uniswap"],
        distractor_rationales={
            "A": "Y out with X in can keep k at f=0.",
            "C": "Spot being a derivative does not conserve k at f>0.",
            "D": "This lab credits fee on input.",
            "E": "Slippage remains at f=0; k does not then rise.",
            "F": "k growth is the fee accounting, not a break.",
            "G": "Category error.",
            "H": "No lending in this stem.",
            "I": "CORRECT_NUMBER_INVALID_REASONING.",
            "J": "Category error.",
        },
        misconception_tags={
            "A": "WRONG_DENOMINATOR",
            "C": "VIOLATED_ASSUMPTION",
            "D": "VIOLATED_ASSUMPTION",
            "E": "MARGINAL_VS_AVERAGE",
            "F": "VIOLATED_ASSUMPTION",
            "G": "IL_VS_LVR",
            "H": "LIQUIDATION_VS_INSOLVENCY",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "WRONG_DENOMINATOR",
        },
        difficulty_rationale="Fee accounting vs invariant. Advanced undergraduate.",
        uniqueness_audit="If the stem used fee-on-output, D would need a restem, not a second key. Stem pins v2-style input.",
        references=["Uniswap v2 whitepaper, fee-on-input accounting."],
        verification={
            "primary": "tests/test_amm.py::test_k_rises_with_fee",
            "invariant": "tests/test_amm.py::test_k_preserved_fee_free",
            "independent": "dx_eff=(1-f)dx, x credited in full",
        },
        option_flip_map={"current": "B", "if_fee_on_output": "restem; do not dual-key D"},
    ),
    item(
        id="DF-B3",
        difficulty="Expert",
        subdomain="impermanent loss",
        learning_objective="IL(r)=IL(1/r) under the Y-numeraire hold benchmark.",
        stem=(
            "Fee-free CPMM, p0=1. Compute IL at r=2 and at r=1/2 from "
            "IL=2√r/(1+r)−1. A student says the down-move must have a different "
            "IL because the LP is left holding more of the crashing asset. "
            "Which is licensed?\n"
        ),
        options={
            "A": "IL(2) is −5.72% and IL(1/2) is a different number because inventory is one-sided.",
            "B": "Under this hold benchmark, IL(2)=IL(1/2). Inventory composition changes; the relative gap versus hold does not.",
            "C": "IL is undefined for r<1.",
            "D": "The symmetry proves the LP cannot be all-X or all-Y.",
            "E": "Switch numeraire to X and the same sentence is automatically true without restemming.",
            "F": "IL equals LVR at r=1/2 only.",
            "G": "HF<1 is the same statement as IL<0.",
            "H": "The formula already includes fees, so f=0.003 breaks the identity.",
            "I": "Kyle λβ=1/2 is the same identity.",
            "J": "Agreement of IL(2) and IL(1/2) to 4 decimals licenses the naive spot method.",
        },
        correct_option="B",
        solution_summary="Algebraic identity for this IL definition. Inventory path is not the identity.",
        derivation="IL(2)=2√2/3−1=IL(1/2)=2√(1/2)/(1.5)−1.",
        assumptions=["fee 0", "Y numeraire", "static hold benchmark"],
        distractor_rationales={
            "A": "Inventory changes; the IL number matches.",
            "C": "Defined for r>0.",
            "D": "Full-range CPMM is never one-sided at finite p.",
            "E": "Numeraire change needs a restem.",
            "F": "Different benchmark.",
            "G": "Different module.",
            "H": "Stem is fee-free; fees would restem.",
            "I": "Category error.",
            "J": "Unrelated rounding slogan.",
        },
        misconception_tags={
            "A": "WRONG_INFORMATION_SET",
            "C": "VIOLATED_ASSUMPTION",
            "D": "VIOLATED_ASSUMPTION",
            "E": "WRONG_NUMERAIRE",
            "F": "IL_VS_LVR",
            "G": "LIQUIDATION_VS_INSOLVENCY",
            "H": "VIOLATED_ASSUMPTION",
            "I": "WRONG_DENOMINATOR",
            "J": "APPROXIMATION_OUTSIDE_RANGE",
        },
        difficulty_rationale="Identity vs inventory story. Expert because of numeraire trap.",
        uniqueness_audit="If IL were defined vs V0, B dies. Stem is vs hold. If numeraire is X, restem E rather than dual-key.",
        references=["Angeris and Chitra, CFMM analysis, 2020."],
        verification={
            "primary": "tests/test_il_lvr_lending.py::test_il_symmetric_in_r",
            "invariant": "il_relative(r)==il_relative(1/r)",
            "independent": "2*sqrt(2)/3-1",
        },
        option_flip_map={"current": "B", "if_il_vs_v0": "restem; identity is vs hold"},
    ),
    item(
        id="DF-C3",
        difficulty="Hard",
        subdomain="liquidation vs solvency",
        learning_objective="Threshold 1 almost ties HF<1 with equity<0; threshold 0.8 splits them.",
        stem=(
            "Same position: collateral 120 X, debt 100 Y, p=1. At threshold 0.8, "
            "equity=20 and HF=0.96, so solvent-and-liquidatable. Set threshold=1. "
            "Which is licensed?\n"
        ),
        options={
            "A": "Threshold 1 makes the account insolvent at p=1 even though equity is 20.",
            "B": "At threshold 1, HF=value/debt=1.20>1, so the account is not liquidatable at p=1. The solvent-and-liquidatable split in this lab needs threshold<1.",
            "C": "HF and equity are the same object at every threshold.",
            "D": "Threshold 1 is required by xy=k.",
            "E": "At threshold 1 the account is liquidatable because 20<100.",
            "F": "This is Uniswap v3 range exit.",
            "G": "LVR proxy becomes 0.20.",
            "H": "Delayed oracle forces threshold 1.",
            "I": "PIN equals 1−threshold.",
            "J": "Matching HF to 4 decimals with equity licenses treating them as identical at 0.8.",
        },
        correct_option="B",
        solution_summary="threshold=1 ⇒ HF=value/debt. At p=1, HF=1.2, equity>0, not liquidatable. Split needs threshold<1.",
        derivation="HF=(120*1*1)/100=1.2. liquidatable iff HF<1. equity=20.",
        assumptions=["one collateral X", "debt Y", "no bad-debt haircut"],
        distractor_rationales={
            "A": "Equity is still 20.",
            "C": "They coincide only in a knife-edge convention.",
            "D": "Invariant is unrelated.",
            "E": "Compares equity to debt, not HF.",
            "F": "Wrong module.",
            "G": "Wrong module.",
            "H": "Oracle is not the threshold.",
            "I": "Category error.",
            "J": "CORRECT_NUMBER_INVALID_REASONING.",
        },
        misconception_tags={
            "A": "LIQUIDATION_VS_INSOLVENCY",
            "C": "LIQUIDATION_VS_INSOLVENCY",
            "D": "VIOLATED_ASSUMPTION",
            "E": "WRONG_DENOMINATOR",
            "F": "VIOLATED_ASSUMPTION",
            "G": "IL_VS_LVR",
            "H": "SPOT_VS_TWAP",
            "I": "WRONG_DENOMINATOR",
            "J": "APPROXIMATION_OUTSIDE_RANGE",
        },
        difficulty_rationale="Convention split. Intermediate.",
        uniqueness_audit="If p fell to 80/120, threshold 1 would liquidate with equity 0. Stem is p=1. Restem rather than dual-key A.",
        references=["Typical overcollateralised lending HF definition (Aave-style threshold)."],
        verification={
            "primary": "tests/test_il_lvr_lending.py::test_threshold_one_ties_equity_and_hf",
            "invariant": "HF=value*threshold/debt",
            "independent": "120*1/100=1.2",
        },
        option_flip_map={"current": "B", "if_p_below_1": "restem DF-C1 rather than two keys"},
    ),
    item(
        id="DF-D2",
        difficulty="Medium",
        subdomain="LVR",
        learning_objective="Discrete LVR proxy is not n·σ²/8·V0 and not IL.",
        stem=(
            "On the seed-7 fee-free path (n=40, σ=0.08, V0=200) the lab reports "
            "three gaps: IL versus hold, a discrete LVR proxy (50/50 rebalancer "
            "minus LP), and n·σ²/8·V0. Arb pins the pool to the external price "
            "each step. Which is licensed?\n"
        ),
        options={
            "A": "All three numbers must match because they are 'LP loss'.",
            "B": "They are different objects. The discrete proxy is rebalancer−LP. The continuous column freezes V at V0. Neither is the Milionis integral along V_t. IL uses a static hold.",
            "C": "n·σ²/8·V0 is the executable fee APR.",
            "D": "If arb pins the spot, LVR must be zero.",
            "E": "IL is the only licensed number; discard the others.",
            "F": "The continuous column is a live Uniswap backtest.",
            "G": "HF<1 equals the discrete proxy.",
            "H": "Kyle λ equals σ²/8.",
            "I": "Matching the proxy to 2.80 licenses treating it as the integral.",
            "J": "Fees are already in the V0 freeze, so f=0 is required for the discrete proxy only.",
        },
        correct_option="B",
        solution_summary="Three labelled objects. Spot alignment does not zero LVR.",
        derivation="V0=200, n=40, σ=0.08 → nσ²/8 V0=6.4. Discrete proxy on this path is ~2.80. IL ~ −17%.",
        assumptions=["fee 0 on this stem", "synthetic GBM steps", "Y numeraire"],
        distractor_rationales={
            "A": "Benchmarks differ.",
            "C": "Not a fee.",
            "D": "Alignment is the arb; LP still trails the rebalancer.",
            "E": "Lab reports all three, labelled.",
            "F": "Synthetic.",
            "G": "Wrong module.",
            "H": "Category error.",
            "I": "CORRECT_NUMBER_INVALID_REASONING.",
            "J": "V0 freeze ignores fees; discrete path can include f.",
        },
        misconception_tags={
            "A": "IL_VS_LVR",
            "C": "WRONG_DENOMINATOR",
            "D": "WRONG_BENCHMARK",
            "E": "IL_VS_LVR",
            "F": "VIOLATED_ASSUMPTION",
            "G": "LIQUIDATION_VS_INSOLVENCY",
            "H": "WRONG_DENOMINATOR",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "VIOLATED_ASSUMPTION",
        },
        difficulty_rationale="Three named gaps. Intro given the labels.",
        uniqueness_audit="If the stem asked only IL vs hold, B still true but DF-B2 already keys that. This stem requires distinguishing the V0 freeze.",
        references=["Milionis, Wang, Zhang, Automated Market Making and Loss-Versus-Rebalancing, 2022 (intuition only)."],
        verification={
            "primary": "tests/test_mix_lvr_cl.py::test_lvr_proxy_labelled_discrete",
            "invariant": "lvr_proxy != il",
            "independent": "40*(0.08**2)/8*200=6.4",
        },
        option_flip_map={"current": "B", "if_path_integral_shipped": "restem the continuous column"},
    ),
    item(
        id="DF-D3",
        difficulty="Expert",
        subdomain="LVR",
        learning_objective="(σ, f) grid is pre-specified; do not add a cell after seeing a sign.",
        stem=(
            "PRE_SPECIFIED_LVR_GRID is frozen in source: nine (σ, f) pairs, same "
            "n and seed as the flagship path. After running, one cell with high "
            "fee shows the LP beating the rebalancer on the discrete proxy. A "
            "reviewer wants a tenth cell at an even higher fee 'to make the "
            "sign robust'. Which is licensed?\n"
        ),
        options={
            "A": "Add the cell; robustness is more cells after seeing the sign.",
            "B": "Refuse the extra cell. The grid is the design. A sign on a frozen grid is evidence; a cell added to chase a sign is selection.",
            "C": "Delete every fee>0 cell because k growth is cheating.",
            "D": "Replace the discrete proxy with IL so the sign cannot flip.",
            "E": "The tenth cell is required by xy=k.",
            "F": "Report only n_liq_events from the redesign table.",
            "G": "Import Kyle λ from the other lab and average it in.",
            "H": "The LP-beats-rebalancer cell licenses a live fee-tier recommendation.",
            "I": "4-decimal agreement of proxy and V0 freeze licenses adding cells.",
            "J": "Always set f=0 after seeing a positive proxy.",
        },
        correct_option="B",
        solution_summary="Pre-specification is the identification choice. Do not search the grid.",
        derivation="Grid listed in lvr.PRE_SPECIFIED_LVR_GRID. Tests assert row pairs equal that tuple.",
        assumptions=["synthetic paths", "discrete proxy", "same seed/n"],
        distractor_rationales={
            "A": "That is post-hoc search.",
            "C": "Fee cells are in the frozen design.",
            "D": "Different benchmark.",
            "E": "Invariant does not choose cells.",
            "F": "Wrong ranking object.",
            "G": "Must not import mmxlab.",
            "H": "Synthetic, not a product.",
            "I": "Rounding slogan.",
            "J": "Search in the other direction.",
        },
        misconception_tags={
            "A": "SELECTION_ON_SIGN",
            "C": "VIOLATED_ASSUMPTION",
            "D": "IL_VS_LVR",
            "E": "VIOLATED_ASSUMPTION",
            "F": "WRONG_BENCHMARK",
            "G": "CATEGORY_ERROR",
            "H": "VIOLATED_ASSUMPTION",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "SELECTION_ON_SIGN",
        },
        difficulty_rationale="Research-design discipline. Expert.",
        uniqueness_audit="If the tenth cell had been in the original tuple, B would be a different claim. Stem is post-hoc add.",
        references=["Milionis et al. LVR (benchmark). Pre-specification as identification, not a citation of a fee-tier paper."],
        verification={
            "primary": "tests/test_mix_lvr_cl.py::test_lvr_grid_is_pre_specified_not_searched",
            "invariant": "pairs == list(PRE_SPECIFIED_LVR_GRID)",
            "independent": "nine frozen pairs in source",
        },
        option_flip_map={"current": "B", "if_cell_was_prelisted": "restem; B would not apply"},
    ),
    item(
        id="DF-E2",
        difficulty="Medium",
        subdomain="oracles",
        learning_objective="TWAP is a window statistic, not a safer spot.",
        stem=(
            "Oracle.twap() is the arithmetic mean of the last W AMM spots. "
            "Window 1 is spot. A student says any W>1 is uniformly safer for "
            "liquidations because it is slower. Which is licensed?\n"
        ),
        options={
            "A": "W>1 is uniformly safer for every shock process.",
            "B": "TWAP is a window mean of this pool’s spots. Whether it fires fewer liquidations depends on the shock clock, not on 'slower' as a virtue.",
            "C": "TWAP equals the delayed oracle at the same lag.",
            "D": "TWAP conserves xy=k.",
            "E": "Geometric TWAP is required or the mean is invalid.",
            "F": "W=5 is the Aave deployment.",
            "G": "IL is the TWAP window.",
            "H": "A window of 1 licenses the naive finite-trade method.",
            "I": "PIN is 1/W.",
            "J": "Matching two windows to 4 decimals licenses W=15 for crashes.",
        },
        correct_option="B",
        solution_summary="TWAP is an average of recorded spots. Safety is shock-dependent.",
        derivation="twap = mean(hist[-W:]). compare_oracles() brief-dip vs crash.",
        assumptions=["arithmetic mean", "same pool spots", "toy sequencer"],
        distractor_rationales={
            "A": "DF-C2 already kills uniform safety.",
            "C": "Lag is a different operator.",
            "D": "Oracle is not the invariant.",
            "E": "This lab is arithmetic; geometric would restem.",
            "F": "Synthetic.",
            "G": "Wrong module.",
            "H": "Spot vs trade is DF-A1.",
            "I": "Category error.",
            "J": "Rounding slogan.",
        },
        misconception_tags={
            "A": "SPOT_VS_TWAP",
            "C": "WRONG_TIMING",
            "D": "VIOLATED_ASSUMPTION",
            "E": "VIOLATED_ASSUMPTION",
            "F": "VIOLATED_ASSUMPTION",
            "G": "IL_VS_LVR",
            "H": "MARGINAL_VS_AVERAGE",
            "I": "WRONG_DENOMINATOR",
            "J": "APPROXIMATION_OUTSIDE_RANGE",
        },
        difficulty_rationale="Definition plus the uniform-safety trap.",
        uniqueness_audit="If the stem compared only delayed vs spot on a brief dip, DF-C2 keys that. This stem is the TWAP operator itself.",
        references=["Angeris and Chitra, Improved Price Oracles, 2020."],
        verification={
            "primary": "src/defxlab/oracle.py twap()",
            "invariant": "window 1 == spot",
            "independent": "mean of last W spots",
        },
        option_flip_map={"current": "B", "if_geometric_twap": "restem E"},
    ),
    item(
        id="DF-F2",
        difficulty="Expert",
        subdomain="concentrated liquidity",
        learning_objective="In-range swap is virtual-reserve algebra; exit is refused.",
        stem=(
            "L=10,000, p=1, range (0.5, 2). A fee-free in-range sale of Δx=50 "
            "moves virtual reserves with xy=L², and real Δx equals virtual Δx "
            "while p stays in the band. A sale of Δx=8,000 would send p below "
            "0.5; the function does not execute it. Which is licensed?\n"
        ),
        options={
            "A": "This is a production Uniswap v3 swap including tick crossing.",
            "B": "Inside the band the swap is CPMM on virtual reserves. Crossing the band is not implemented, so a would-exit trade is refused rather than split across ticks.",
            "C": "Real Δx cannot equal virtual Δx because of fees.",
            "D": "Refusing the 8,000 sale conserves HF.",
            "E": "The 50-unit sale having tiny slippage licenses the naive spot method at 8,000.",
            "F": "L² is Kyle λ.",
            "G": "Outside the band the LP is still 50/50 virtual.",
            "H": "You must import the LOB lab to price the swap.",
            "I": "TWAP is required for v3 amounts.",
            "J": "Because k=L², IL is zero.",
        },
        correct_option="B",
        solution_summary="Virtual product L² in-range; no tick split. Not production v3.",
        derivation="xv=L/√p. xv+=50. p'=L²/xv². For 8000, p'<0.5 → refused.",
        assumptions=["fee 0", "one band", "no NFT"],
        distractor_rationales={
            "A": "Explicitly not.",
            "C": "Stem is fee-free; offsets cancel in the band.",
            "D": "No lending.",
            "E": "Rounding/size slogan.",
            "F": "Category error.",
            "G": "amounts() is one-sided outside.",
            "H": "Must not import mmxlab.",
            "I": "Amounts are static algebra.",
            "J": "IL is a hold gap, not k.",
        },
        misconception_tags={
            "A": "VIOLATED_ASSUMPTION",
            "C": "VIOLATED_ASSUMPTION",
            "D": "LIQUIDATION_VS_INSOLVENCY",
            "E": "APPROXIMATION_OUTSIDE_RANGE",
            "F": "WRONG_DENOMINATOR",
            "G": "WRONG_INFORMATION_SET",
            "H": "CATEGORY_ERROR",
            "I": "SPOT_VS_TWAP",
            "J": "IL_VS_LVR",
        },
        difficulty_rationale="Virtual vs real vs tick crossing.",
        uniqueness_audit="If tick crossing shipped, A would need a restem of 'production'. Stem refuses exit.",
        references=["Uniswap v3 whitepaper, virtual reserves (Adams et al.)."],
        verification={
            "primary": "tests/test_mix_lvr_cl.py::test_in_range_swap_matches_real_reserves",
            "invariant": "tests/test_mix_lvr_cl.py::test_large_in_range_swap_would_exit",
            "independent": "xv=L/sqrt(p); xy=L^2",
        },
        option_flip_map={"current": "B", "if_tick_crossing_added": "restem A; do not claim production"},
    ),
    item(
        id="DF-G1",
        difficulty="Medium",
        subdomain="mixing weight",
        learning_objective="Planted OLS recovers w on synthetic instruments.",
        stem=(
            "After constructing ε_mech (log-move from selling seized X) and "
            "ε_ext (a planted extra jump), the lab sets "
            "Δlog p = w ε_mech + (1−w) ε_ext with w=0.4, n=80, seed 7, and "
            "OLS-recovers coefficients on (ε_mech, ε_ext). Which is licensed?\n"
        ),
        options={
            "A": "The recovered weights are a mainnet dump-share.",
            "B": "On these planted instruments OLS recovers w. That is a Monte Carlo check of the algebra, not an estimator on a mix we did not write.",
            "C": "Calling run_cascade twice and subtracting is the same estimator.",
            "D": "w must be 1/2 because the pool is 50/50.",
            "E": "If hat_w is within 0.08, the method is licensed on any cascade.",
            "F": "ε_mech is Kyle λ.",
            "G": "HF is the mixing weight.",
            "H": "The intercept is LVR.",
            "I": "4-decimal agreement of hat_w and 0.4 licenses live-chain use.",
            "J": "You should search w after seeing hat_w.",
        },
        correct_option="B",
        solution_summary="Recovery on planted design. Not a mainnet mix. Not cascade-twice.",
        derivation="Y = X β, X=[ε_mech, ε_ext], β=[w,1−w]. test recovered.",
        assumptions=["synthetic instruments", "not collinear by construction", "no intercept needed"],
        distractor_rationales={
            "A": "DATA_POLICY: synthetic.",
            "C": "Explicitly rejected in mix.py docstring.",
            "D": "50/50 pool is not w.",
            "E": "Transport slogan.",
            "F": "Category error.",
            "G": "Wrong module.",
            "H": "No intercept in the design.",
            "I": "Rounding slogan.",
            "J": "w is planted, not searched.",
        },
        misconception_tags={
            "A": "VIOLATED_ASSUMPTION",
            "C": "WRONG_ESTIMATOR",
            "D": "WRONG_DENOMINATOR",
            "E": "APPROXIMATION_OUTSIDE_RANGE",
            "F": "CATEGORY_ERROR",
            "G": "LIQUIDATION_VS_INSOLVENCY",
            "H": "IL_VS_LVR",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "SELECTION_ON_SIGN",
        },
        difficulty_rationale="What an MC recovery licenses.",
        uniqueness_audit="If instruments came from a combined DGP not used in X, B's 'planted' clause is the point of DF-G2.",
        references=["Standard OLS identification on a designed mix (lab construction)."],
        verification={
            "primary": "tests/test_mix_lvr_cl.py::test_mix_recovers_planted_weight",
            "invariant": "hat_w within 0.08 of 0.4",
            "independent": "Y=w*em+(1-w)*ex by construction",
        },
        option_flip_map={"current": "B", "if_mainnet_file": "restem; do not key A"},
    ),
    item(
        id="DF-G2",
        difficulty="Hard",
        subdomain="mixing weight",
        learning_objective="Two cascade runs are not a mixing-weight estimator.",
        stem=(
            "A colleague runs the spot cascade, then reruns with liquidations "
            "disabled, and calls (p_end_liq − p_end_noliq) / (p_shock − p0) "
            "the mechanical weight w. Which is licensed?\n"
        ),
        options={
            "A": "That ratio is the same object as estimate_weight’s OLS on planted (ε_mech, ε_ext).",
            "B": "It is a two-run path comparison. It does not separately observe ε_mech and ε_ext inside one mix, so it is not the planted OLS estimator.",
            "C": "The ratio equals HF.",
            "D": "Disable liquidations and k must break.",
            "E": "The ratio is PIN.",
            "F": "Because both runs use seed 7, the ratio is identified on mainnet.",
            "G": "This is the correct method once n_liq_events ties.",
            "H": "Import mmxlab four_paths and average.",
            "I": "4-decimal agreement of the ratio with 0.4 licenses OLS.",
            "J": "Always 1 because extra dump exists.",
        },
        correct_option="B",
        solution_summary="Counterfactual pair ≠ designed instruments. mix.py says so.",
        derivation="One path with two additive log-moves vs two complete worlds.",
        assumptions=["toy cascade", "synthetic"],
        distractor_rationales={
            "A": "Different statistical object.",
            "C": "Wrong module.",
            "D": "k still holds per swap.",
            "E": "Category error.",
            "F": "Seed does not create public data.",
            "G": "Redesign ranking is p_end.",
            "H": "Do not import mmxlab.",
            "I": "Rounding slogan.",
            "J": "Existence of dump is not w=1.",
        },
        misconception_tags={
            "A": "WRONG_ESTIMATOR",
            "C": "LIQUIDATION_VS_INSOLVENCY",
            "D": "VIOLATED_ASSUMPTION",
            "E": "CATEGORY_ERROR",
            "F": "VIOLATED_ASSUMPTION",
            "G": "WRONG_BENCHMARK",
            "H": "CATEGORY_ERROR",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "WRONG_DENOMINATOR",
        },
        difficulty_rationale="Estimator identity. Hard.",
        uniqueness_audit="If the colleague used the planted instruments, DF-G1 keys. Stem is two cascade worlds.",
        references=["Lab mix.py docstring: calling the cascade twice is not this estimator."],
        verification={
            "primary": "src/defxlab/mix.py module docstring",
            "invariant": "tests/test_mix_lvr_cl.py::test_mix_recovers_planted_weight",
            "independent": "two worlds vs one designed mix",
        },
        option_flip_map={"current": "B", "if_same_instruments": "that would be DF-G1; restem"},
    ),
    item(
        id="DF-H1",
        difficulty="Hard",
        subdomain="redesign ranking",
        learning_objective="Rank p_end and extra dump; do not rank tied event counts.",
        stem=(
            "redesign_table() shocks the same borrowers. On this calibration "
            "every variant can report the same n_liq_events while p_end and "
            "extra_dump = p_after_shock − p_end still move. A student ranks "
            "levers by event count and calls deeper pool 'no improvement'. "
            "Which is licensed?\n"
        ),
        options={
            "A": "Equal n_liq_events means equal damage; discard p_end.",
            "B": "Event count can tie. Rank p_end (lower = more price damage) and extra_dump. Do not retune the shock to un-tie counts.",
            "C": "Add a larger shock until counts split, then publish that table.",
            "D": "Rank by IL.",
            "E": "Deeper pool cannot change p_end if counts tie.",
            "F": "n_liq_events is TWAP.",
            "G": "Import the other lab’s IS ranking.",
            "H": "Tied counts license the naive spot method.",
            "I": "extra_dump is insolvency.",
            "J": "Always rank by fee APR.",
        },
        correct_option="B",
        solution_summary="Counts can tie; price path still ranks. Do not search the shock.",
        derivation="deeper_pool extra_dump < baseline extra_dump on this shock; counts may match.",
        assumptions=["same shock 0.5", "two borrowers", "close-factor events"],
        distractor_rationales={
            "A": "The failure this item exists to catch.",
            "C": "Selection on the ranking.",
            "D": "Wrong benchmark.",
            "E": "False; tests check extra_dump split.",
            "F": "Category error.",
            "G": "Do not import mmxlab.",
            "H": "Rounding/method slogan.",
            "I": "Dump is a price move.",
            "J": "Not a fee study.",
        },
        misconception_tags={
            "A": "WRONG_BENCHMARK",
            "C": "SELECTION_ON_SIGN",
            "D": "IL_VS_LVR",
            "E": "WRONG_INFORMATION_SET",
            "F": "SPOT_VS_TWAP",
            "G": "CATEGORY_ERROR",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "LIQUIDATION_VS_INSOLVENCY",
            "J": "WRONG_DENOMINATOR",
        },
        difficulty_rationale="Metric choice. Hard because the table looks empty on counts.",
        uniqueness_audit="If counts already split, A is still false but less tempting. Stem states the tie.",
        references=["Flagship write-up: rank p_end / extra dump, not event counts."],
        verification={
            "primary": "tests/test_mix_lvr_cl.py::test_redesign_ranks_price_not_event_count",
            "invariant": "ranked_by_p_end_ascending is sorted",
            "independent": "extra_dump = p_after_shock - p_end",
        },
        option_flip_map={"current": "B", "if_shock_retuned_to_split": "that is option C; reject"},
    ),
    item(
        id="DF-I1",
        difficulty="Expert",
        subdomain="liquidation feedback",
        learning_objective="Extra dump is seized X sold into xy=k, not a second external shock.",
        stem=(
            "Spot cascade: external arb to 0.55, then liquidations that sell "
            "seized X into the same pool, p_end≈0.527. A write-up calls 0.527 "
            "a second oracle print of a further external crash. Which is licensed?\n"
        ),
        options={
            "A": "p_end below the arb mark must be a second external jump.",
            "B": "The extra decline is mechanical: seize X, sell into xy=k. Stop that sale and the identification of feedback dies.",
            "C": "0.527 is TWAP.",
            "D": "The gap 0.55−0.527 is IL.",
            "E": "HF<1 created a new external price feed.",
            "F": "This is instructions to sandwich a live pool.",
            "G": "The extra dump is Kyle λ times 0.55.",
            "H": "Delayed oracle proves there was no dump because brief-dip n_liq can be 1.",
            "I": "4-decimal p_end licenses treating it as the external price.",
            "J": "k broke, so the dump is an accounting error.",
        },
        correct_option="B",
        solution_summary="Feedback is the endogenous sale. Falsify by not selling into this AMM.",
        derivation="shock_to=0.55; sell_x(seize) lowers spot. FLAGSHIP.",
        assumptions=["same pool", "toy liquidator", "fee 0.003"],
        distractor_rationales={
            "A": "Confuses mechanism with a second shock.",
            "C": "Spot oracle path.",
            "D": "Wrong benchmark.",
            "E": "HF is a trigger, not a feed.",
            "F": "Lab, not an exploit guide.",
            "G": "Category error.",
            "H": "Different shock clock; does not rewrite the spot path.",
            "I": "Rounding slogan.",
            "J": "k holds per swap; fee may raise k.",
        },
        misconception_tags={
            "A": "CORRELATION_VS_CAUSATION",
            "C": "SPOT_VS_TWAP",
            "D": "IL_VS_LVR",
            "E": "WRONG_INFORMATION_SET",
            "F": "VIOLATED_ASSUMPTION",
            "G": "CATEGORY_ERROR",
            "H": "WRONG_TIMING",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "VIOLATED_ASSUMPTION",
        },
        difficulty_rationale="Endogenous vs exogenous price. Expert.",
        uniqueness_audit="If seized X were sold on a different venue, B's falsifier is the restem, not a new key for A.",
        references=["FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md"],
        verification={
            "primary": "reports/cascade_spot.json p_end vs shock",
            "invariant": "tests/test_cascade.py::test_cascade_spot_liquidates",
            "independent": "sell_x lowers p at f>=0",
        },
        option_flip_map={"current": "B", "if_sale_on_other_pool": "restem; feedback not identified"},
    ),
    item(
        id="DF-J1",
        difficulty="Medium",
        subdomain="transaction ordering",
        learning_objective="Valid orderings can change p without breaking per-swap k.",
        stem=(
            "Fee-free pool. Sequence A arbs then liquidates; sequence B "
            "liquidates then arbs to the same external price. End spots "
            "differ. A student discards B as 'an invalid block' because k "
            "over the whole block is not unique. Which is licensed?\n"
        ),
        options={
            "A": "Only one ordering can be valid because k is a block-level invariant.",
            "B": "Both are valid in this sequencer. k is per swap. Intermediate liquidation uses a different p, so the path of p is not an invariant of order.",
            "C": "Differing end spots mean one sequence broke xy=k.",
            "D": "This is a live MEV extraction recipe.",
            "E": "End spots must match because TWAP is path-independent.",
            "F": "The gap is IL.",
            "G": "HF is conserved along both sequences.",
            "H": "Pro-rata matching from the other lab decides the order.",
            "I": "4-decimal equality of k after sequence A licenses B having the same p_end.",
            "J": "Always liquidate first so p cannot move.",
        },
        correct_option="B",
        solution_summary="Per-swap k vs path-dependent liquidation size. DF-D1 sibling at medium with explicit invalid-block trap.",
        derivation="ordering_gap() end_price_differs True. Each sell_x conserves k at f=0.",
        assumptions=["fee 0", "toy sequencer", "not an exploit tutorial"],
        distractor_rationales={
            "A": "k is not a block-level uniqueness theorem.",
            "C": "Path differs; local k holds.",
            "D": "Diagram, not extraction.",
            "E": "TWAP is not used here.",
            "F": "Wrong benchmark.",
            "G": "HF uses p; p moves.",
            "H": "Do not import mmxlab.",
            "I": "Rounding slogan.",
            "J": "B still arbs after.",
        },
        misconception_tags={
            "A": "VIOLATED_ASSUMPTION",
            "C": "VIOLATED_ASSUMPTION",
            "D": "VIOLATED_ASSUMPTION",
            "E": "SPOT_VS_TWAP",
            "F": "IL_VS_LVR",
            "G": "LIQUIDATION_VS_INSOLVENCY",
            "H": "CATEGORY_ERROR",
            "I": "APPROXIMATION_OUTSIDE_RANGE",
            "J": "WRONG_TIMING",
        },
        difficulty_rationale="Medium companion to DF-D1, keyed on invalid-block language.",
        uniqueness_audit="DF-D1 already keys path-dependence at Hard. This stem’s distinctive distractor is 'invalid block because block-level k'.",
        references=["ordering.py toy sequencer (lab)."],
        verification={
            "primary": "tests/test_cascade.py::test_ordering_changes_end_price",
            "invariant": "k preserved fee-free per swap",
            "independent": "two sequences, one p_ext",
        },
        option_flip_map={"current": "B", "if_protocol_forbids_B": "restem; then A could be a rule, not this lab"},
    ),
]


def dump():
    for it in ITEMS:
        diff = it["difficulty"].lower()
        path = ROOT / diff / f"{it['id']}.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        text = yaml.safe_dump(it, sort_keys=False, allow_unicode=True, width=88)
        path.write_text(text)
        print(path)


if __name__ == "__main__":
    dump()
