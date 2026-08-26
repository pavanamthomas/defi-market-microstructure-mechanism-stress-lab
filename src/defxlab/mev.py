"""Academic ordering accounting. Not MEV extraction.

`extractable_end_spot_gap` re-labels the existing toy sequencer: the same
external jump, AMM arb, and liquidation, two legal orders, two end spots.
The gap is a transfer that exists because the sequencer is a permutation,
not because a bot watched a mempool.

Flags are hard-wired false so a grep for extractor / live_mempool cannot
accidentally look like a live-chain result.
"""

from __future__ import annotations

from defxlab.ordering import ordering_gap


def extractable_end_spot_gap() -> dict:
    g = ordering_gap()
    a = g["arb_then_liq"]["p_end"]
    b = g["liq_then_arb"]["p_end"]
    return {
        "end_spot_gap": abs(float(a) - float(b)),
        "arb_then_liq_p_end": float(a),
        "liq_then_arb_p_end": float(b),
        "end_price_differs": bool(g["end_price_differs"]),
        "live_mempool": False,
        "extractor": False,
        "sandwich": False,
        "kind": "STRUCTURAL_SYNTHETIC",
        "licensed_sentence": g["licensed_sentence"],
        "not": (
            "a sandwich, backrun, private-relay searcher, or live-wallet "
            "interaction. No mempool is read. No transaction is signed."
        ),
    }
