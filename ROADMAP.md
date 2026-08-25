# Roadmap

## Combined DGP with a known mixing weight

**Question:** Estimate how much of Δp after a liquidation is mechanical dump vs the original shock.

**Why unresolved:** `run_cascade` is sequential, not a mixture estimator.

**Success:** Monte Carlo that recovers a planted weight, still labelled synthetic.

## Fee vs LVR sign table

**Question:** At what (σ, f) the LP beats the rebalancer on this discrete path.

**Why unresolved:** One seed-7 path, f=0.

**Success:** Pre-specified grid, no search after seeing the sign.

## Second repository

The execution-stress lab is a **separate git tree**. This package must not import it. The analogy file is the bridge.
