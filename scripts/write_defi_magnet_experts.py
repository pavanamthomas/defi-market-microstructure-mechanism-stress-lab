#!/usr/bin/env python3
"""Second Expert / missing Hard on DeFi restatement magnets. Not imported."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1] / "assessment_forge"


def dump(folder: str, it: dict) -> None:
    base = dict(
        repository="defi-market-microstructure-mechanism-stress-lab",
        domain="Tokenomics & Decentralized Finance",
        revision_notes="magnet coverage: 1 Medium + 1 Hard + ≥2 Expert",
    )
    path = ROOT / folder / f"{it['id']}.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({**base, **it}, sort_keys=False, allow_unicode=True, width=88))
    print(path)


dump(
    "expert",
    dict(
        id="DF-A4",
        difficulty="Expert",
        subdomain="AMM execution",
        learning_objective="Marginal spot and finite-trade average converge only in the infinitesimal limit.",
        stem=(
            "Fee-free pool x=y=10,000, p=y/x=1. Finite sale Δx of X pays "
            "Δy = y Δx/(x+Δx). Average execution is Δy/Δx. Marginal spot "
            "stays 1 at the start. A student says the two prices are the "
            "same object because both equal 1 at Δx=0 in the derivative. "
            "Which is licensed?\n"
        ),
        options={
            "A": "Spot and average execution are the same at every Δx.",
            "B": "They coincide in the Δx→0 limit. At Δx=2,000 the invariant pays 1,666.67 Y, 20% below naive pΔx. The derivative is not the trade.",
            "C": "The 20% is a fee; set f=0.20.",
            "D": "xy=k forbids Δy < Δx.",
            "E": "Use TWAP as spot and the finite sale becomes exact.",
            "F": "Kyle λ* is 0.20.",
            "G": "Import mmxlab IS as Δy.",
            "H": "4-decimal p=1.0000 licenses Δy=2,000.",
            "I": "HF<1 cancelled Y.",
            "J": "IL equals the 20%.",
        },
        correct_option="B",
        solution_summary="Limit identity ≠ finite trade. DF-A2 is the 4-decimal tiny-trade defect; this stem keys the 2,000-share gap.",
        derivation="Δy=10000*2000/12000=1666.67. Naive 2000. reports/finite_trade.json.",
        assumptions=["f=0", "xy=k", "X is input"],
        distractor_rationales={
            "A": "Only the derivative limit.",
            "C": "Fee-free pool.",
            "D": "k conserved; Y out is not Δx.",
            "E": "Wrong module.",
            "F": "Wrong lab.",
            "G": "Do not import mmxlab.",
            "H": "Rounding slogan / DF-A2.",
            "I": "Wrong module.",
            "J": "IL is a hold gap, not this slippage.",
        },
        misconception_tags={
            "A": "MARGINAL_VS_AVERAGE",
            "C": "WRONG_BENCHMARK",
            "D": "VIOLATED_ASSUMPTION",
            "E": "SPOT_VS_TWAP",
            "F": "CATEGORY_ERROR",
            "G": "CATEGORY_ERROR",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "CATEGORY_ERROR",
            "J": "IL_VS_ABSOLUTE_LOSS",
        },
        difficulty_rationale="Second Expert on magnet A.",
        uniqueness_audit="DF-A2 keys tiny-trade rounding. This stem keys Δx=2000. If Δx=0.01, restem.",
        references=["Angeris and Chitra, Improved price oracles, 2020 (CPMM identities, not this pool).", "reports/finite_trade.json"],
        verification={
            "primary": "reports/finite_trade.json",
            "invariant": "tests/test_amm.py",
            "independent": "1666.67 vs 2000",
        },
        option_flip_map={"current": "B", "if_dx_0.01": "that is DF-A2"},
    ),
)

dump(
    "expert",
    dict(
        id="DF-B4",
        difficulty="Expert",
        subdomain="impermanent loss",
        learning_objective="IL can be negative while LP Y-value exceeds V0.",
        stem=(
            "Fee-free CPMM, p0=1, V0=200, r=2. IL versus the static hold is "
            "about −5.72%. V_lp is about 283, which is above V0=200 and below "
            "the hold at 300. A student says IL<0 means the LP lost money. "
            "Which is licensed?\n"
        ),
        options={
            "A": "IL<0 is an absolute cash loss of 5.72% of V0.",
            "B": "IL is a gap versus hold, not versus V0. V_lp can exceed V0 while still losing to the hold. Rejected V3 is the cash-loss stem.",
            "C": "V_lp>V0 proves IL=0.",
            "D": "Switch numeraire and IL becomes a fee.",
            "E": "LVR proxy is this −5.72%.",
            "F": "HF<1 is the same statement.",
            "G": "Import Kyle product 1/2.",
            "H": "4-decimal −0.0572 licenses a live LP P&L.",
            "I": "Fees are already in this IL formula.",
            "J": "Always average IL and V_lp−V0.",
        },
        correct_option="B",
        solution_summary="Relative vs absolute. V_lp>V0 does not cancel IL vs hold.",
        derivation="il.py r=2; reports. rejected_assessment_items/V3_il_as_cash_loss.md.",
        assumptions=["Y numeraire", "f=0", "static hold of initial x,y"],
        distractor_rationales={
            "A": "Rejected V3.",
            "C": "Different benchmarks.",
            "D": "Restem if numeraire changes.",
            "E": "LVR is rebalancer vs LP.",
            "F": "Wrong module.",
            "G": "Wrong lab.",
            "H": "Rounding slogan.",
            "I": "Fee-free formula.",
            "J": "Averaging hides the split.",
        },
        misconception_tags={
            "A": "IL_VS_ABSOLUTE_LOSS",
            "C": "WRONG_BENCHMARK",
            "D": "WRONG_DENOMINATOR",
            "E": "IL_VS_LVR",
            "F": "LIQUIDITY_VS_SOLVENCY",
            "G": "CATEGORY_ERROR",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "VIOLATED_ASSUMPTION",
            "J": "WRONG_BENCHMARK",
        },
        difficulty_rationale="Second Expert on magnet B.",
        uniqueness_audit="DF-B3 keys IL(r)=IL(1/r). This stem keys V_lp vs V0 vs hold. If r=1, IL=0 and restem.",
        references=["Uniswap v2 docs on IL as a hold gap (citation, not a live position).", "reports/"],
        verification={
            "primary": "tests/test_il.py",
            "invariant": "IL(r=1)=0",
            "independent": "V_lp>V0 and IL<0 at r=2",
        },
        option_flip_map={"current": "B", "if_r_1": "IL=0; restem"},
    ),
)

dump(
    "expert",
    dict(
        id="DF-C5",
        difficulty="Expert",
        subdomain="liquidation vs solvency",
        learning_objective="Positive equity plus HF<1 is the solvent-liquidatable split, not a bug in k.",
        stem=(
            "Collateral 120 X, debt 100 Y, threshold 0.8, p=1. Equity=20, "
            "HF=0.96. A reviewer says xy=k on the pool is violated because "
            "a solvent account cannot be liquidatable, so the engine must "
            "be wrong. Which is licensed?\n"
        ),
        options={
            "A": "Reject the engine: solvent accounts cannot be liquidatable.",
            "B": "Protocol eligibility is HF<1. Economic solvency is equity>0. Threshold 0.8 splits them. k is a pool identity, not a lending identity.",
            "C": "Set threshold=1 and keep this stem’s key.",
            "D": "Equity 20 is already the close factor.",
            "E": "This is Uniswap v3 range exit.",
            "F": "Import mmxlab dealer I as HF.",
            "G": "TWAP=1 flips insolvency.",
            "H": "4-decimal 0.9600 licenses Aave deployment.",
            "I": "IL<0 is the same split.",
            "J": "Always liquidate when equity>0.",
        },
        correct_option="B",
        solution_summary="Two predicates. DF-C1 is Medium facts; this stem keys the false ‘k is broken’ review.",
        derivation="HF=(120*1*0.8)/100=0.96. equity=20. examples/solvent_liquidatable.py.",
        assumptions=["threshold 0.8", "p=1", "no bad-debt haircut"],
        distractor_rationales={
            "A": "The split the magnet exists to show.",
            "C": "DF-C3: threshold 1 removes the split; restem.",
            "D": "Close factor is a different lever.",
            "E": "Wrong module.",
            "F": "Do not import mmxlab.",
            "G": "Spot is 1; TWAP not required.",
            "H": "Not a deployment.",
            "I": "Wrong object.",
            "J": "Opposite of the protocol rule.",
        },
        misconception_tags={
            "A": "LIQUIDATION_VS_INSOLVENCY",
            "C": "VIOLATED_ASSUMPTION",
            "D": "WRONG_DENOMINATOR",
            "E": "CATEGORY_ERROR",
            "F": "CATEGORY_ERROR",
            "G": "SPOT_VS_TWAP",
            "H": "VIOLATED_ASSUMPTION",
            "I": "IL_VS_ABSOLUTE_LOSS",
            "J": "VIOLATED_ASSUMPTION",
        },
        difficulty_rationale="Second Expert on solvent-but-liquidatable.",
        uniqueness_audit="DF-C3 keys threshold=1. This stem keeps 0.8 and attacks k. If threshold=1, restem.",
        references=["examples/solvent_liquidatable.py", "MODEL_ASSUMPTIONS.md"],
        verification={
            "primary": "examples/solvent_liquidatable.py",
            "invariant": "tests/test_il_lvr_lending.py",
            "independent": "HF 0.96, equity 20",
        },
        option_flip_map={"current": "B", "if_threshold_1": "that is DF-C3"},
    ),
)

dump(
    "hard",
    dict(
        id="DF-E3",
        difficulty="Hard",
        subdomain="liquidation feedback",
        learning_objective="Selling seized X into the same pool can push p below the external arb mark.",
        stem=(
            "Spot cascade: arb to p_ext=0.55, then liquidations sell seized X "
            "into this pool. p_end ≈ 0.527. Which is licensed?\n"
        ),
        options={
            "A": "p_end cannot be below p_ext because arb already pinned the curve.",
            "B": "The extra dump is the endogenous sale into xy=k after the arb. p_end can sit below the arb mark.",
            "C": "k broke.",
            "D": "0.527 is a second oracle print.",
            "E": "This is a live sandwich recipe.",
            "F": "TWAP must equal 0.527.",
            "G": "Import mmxlab walk as the dump.",
            "H": "4-decimal 0.5500 licenses p_end=0.55.",
            "I": "IL equals 0.023.",
            "J": "n_liq_events must be 0 if p_end<0.55.",
        },
        correct_option="B",
        solution_summary="Feedback is the extra dump into this AMM. Hard companion to DF-C4.",
        derivation="FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md; reports from cases.",
        assumptions=["spot oracle", "seize sold into this pool", "one collateral"],
        distractor_rationales={
            "A": "Arb pins then the sale moves p again.",
            "C": "Each swap conserves k at f=0.",
            "D": "DF-C4: hold rerun falsifies that.",
            "E": "Lab disclaimer.",
            "F": "Spot cascade, not TWAP.",
            "G": "Do not import mmxlab.",
            "H": "Rounding slogan.",
            "I": "Wrong object.",
            "J": "Counts vs price path.",
        },
        misconception_tags={
            "A": "WRONG_INFORMATION_SET",
            "C": "VIOLATED_ASSUMPTION",
            "D": "WRONG_INFORMATION_SET",
            "E": "VIOLATED_ASSUMPTION",
            "F": "SPOT_VS_TWAP",
            "G": "CATEGORY_ERROR",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "IL_VS_LVR",
            "J": "WRONG_BENCHMARK",
        },
        difficulty_rationale="Hard cascade facts. Expert uniqueness is DF-C4/E4.",
        uniqueness_audit="DF-C4 keys the hold falsifier. This stem keys p_end < p_ext. Do not dual-key D.",
        references=["FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md"],
        verification={
            "primary": "tests/test_cascade.py",
            "invariant": "k conserved per swap",
            "independent": "p_end < 0.55 on the flagship cascade",
        },
        option_flip_map={"current": "B", "if_seize_held": "p_end stays at arb; restem"},
    ),
)

dump(
    "expert",
    dict(
        id="DF-E4",
        difficulty="Expert",
        subdomain="liquidation feedback",
        learning_objective="n_liq_events can tie across levers; rank extra_dump / p_end instead of retuning the shock.",
        stem=(
            "redesign_table on this shock reports n_liq_events=5 for every "
            "lever. extra_dump and p_end still move. A reviewer wants to "
            "steepen the shock until the event counts separate so the table "
            "‘looks like a cascade ranking.’ Which is licensed?\n"
        ),
        options={
            "A": "Retune the shock until n_liq_events disagrees.",
            "B": "Leave the shock. Rank p_end and extra_dump = p_after_shock − p_end. Tied counts are a result, not a defect to be edited away.",
            "C": "Tied counts prove there is no feedback.",
            "D": "Average the levers into one safety score.",
            "E": "This licenses a live close-factor recommendation.",
            "F": "Import Kyle λ as the rank.",
            "G": "TWAP window is the only lever that can be ranked.",
            "H": "4-decimal n_liq=5.000 licenses discarding p_end.",
            "I": "HF<1 is undefined if counts tie.",
            "J": "Always add a tenth lever after seeing the ties.",
        },
        correct_option="B",
        solution_summary="Do not retune the DGP to un-tie counts. DF-H1 is the ranking object.",
        derivation="redesign_table; FLAGSHIP §13. FAILURES_AND_CORRECTIONS.md.",
        assumptions=["this shock frozen", "not a production optimizer"],
        distractor_rationales={
            "A": "Specification fishing.",
            "C": "Price path still moves.",
            "D": "Same error as MM-B3 averaging.",
            "E": "MODEL-IMPLIED only.",
            "F": "Wrong lab.",
            "G": "Oracle is one lever, not the only rank.",
            "H": "Rounding slogan.",
            "I": "HF still defined.",
            "J": "Selection after seeing ties.",
        },
        misconception_tags={
            "A": "VIOLATED_ASSUMPTION",
            "C": "WRONG_INFORMATION_SET",
            "D": "WRONG_BENCHMARK",
            "E": "VIOLATED_ASSUMPTION",
            "F": "CATEGORY_ERROR",
            "G": "SPOT_VS_TWAP",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "LIQUIDATION_VS_INSOLVENCY",
            "J": "VIOLATED_ASSUMPTION",
        },
        difficulty_rationale="Second Expert on cascade / redesign.",
        uniqueness_audit="DF-C4 keys hold-vs-sale. DF-H1 is Hard ranking. This stem keys shock-retuning. If a different shock already splits counts, restem rather than dual-key A.",
        references=["FLAGSHIP_LIQUIDATION_FEEDBACK_CASE.md", "FAILURES_AND_CORRECTIONS.md"],
        verification={
            "primary": "tests/test_cascade.py",
            "invariant": "do not retune shock in cases.py",
            "independent": "n_liq_events can all be 5",
        },
        option_flip_map={"current": "B", "if_shock_chosen_to_split_counts": "reject the design; do not key A"},
    ),
)

dump(
    "medium",
    dict(
        id="DF-F3",
        difficulty="Medium",
        subdomain="arbitrage",
        learning_objective="Arb can pin the spot to p_ext while transferring from LPs.",
        stem=(
            "External price jumps. Fee-free pool is stale. Arb trades until "
            "p=p_ext. Post-arb, the spot matches the external price and the "
            "LP is off the hold path. Which is licensed?\n"
        ),
        options={
            "A": "Price discovery and LP payoff must move together.",
            "B": "Arb can improve spot alignment and still impose LP adverse-selection cost versus hold. Do not equate welfare with one participant.",
            "C": "If spot matches p_ext, LVR is zero.",
            "D": "This is a sandwich tutorial.",
            "E": "k must break for arb to exist.",
            "F": "HF<1 is the arb.",
            "G": "Import mmxlab OFI as the arb.",
            "H": "4-decimal p=p_ext licenses IL=0.",
            "I": "TWAP forbids arb.",
            "J": "Always set f so arb cannot occur.",
        },
        correct_option="B",
        solution_summary="Efficiency vs LP transfer. Magnet 3 at Medium.",
        derivation="lvr path with arb pin; docs on arb vs LP.",
        assumptions=["f=0", "arb to p_ext", "not live MEV"],
        distractor_rationales={
            "A": "The magnet.",
            "C": "Pinning is when LVR is realized on the discrete path.",
            "D": "Disclaimer.",
            "E": "Each swap conserves k.",
            "F": "Wrong module.",
            "G": "Do not import mmxlab.",
            "H": "Spot match is not IL=0.",
            "I": "Oracle ≠ pool swap.",
            "J": "Policy slogan.",
        },
        misconception_tags={
            "A": "PARTIAL_VS_GENERAL_EQUILIBRIUM",
            "C": "IL_VS_LVR",
            "D": "VIOLATED_ASSUMPTION",
            "E": "VIOLATED_ASSUMPTION",
            "F": "CATEGORY_ERROR",
            "G": "CATEGORY_ERROR",
            "H": "APPROXIMATION_OUTSIDE_RANGE",
            "I": "SPOT_VS_TWAP",
            "J": "VIOLATED_ASSUMPTION",
        },
        difficulty_rationale="Medium arb/LP split. Expert uniqueness lives on LVR grid DF-D3.",
        uniqueness_audit="If f>0 and arb does not pin, restem.",
        references=["Milionis et al. on LVR (citation, not this backtest).", "docs/LOB_VS_AMM_LIQUIDITY_SUPPLY.md"],
        verification={
            "primary": "tests/test_il_lvr_lending.py",
            "invariant": "k conserved on fee-free arb swap",
            "independent": "spot equals p_ext after arb in the discrete path",
        },
        option_flip_map={"current": "B", "if_no_arb": "stale curve remains; restem"},
    ),
)
