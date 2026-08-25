# Issues

These are unresolved identification questions. They are not GitHub tickets: this Origin environment does not expose a second issue tracker, and inventing issue numbers would be fake activity.

## Packaging (blocks recruiter-facing isolation)

The protocol asked for two repositories. This clone has one remote (`tmp-003f74d86dd2afc8`). Microstructure is `main`. This DeFi tree is orphan branch `cursor/defi-market-microstructure-mechanism-stress-lab-f77e`. Until that branch is pushed to a new remote named `defi-market-microstructure-mechanism-stress-lab`, a recruiter still sees one project. See [PACKAGING.md](PACKAGING.md).

## Mixing weight on a mix we did not plant

`estimate_weight` recovers a planted `w` because ε_mech and ε_ext are constructed in the same function. A cascade path where those two moves are collinear, or a mainnet dump mixed with other flow, is not identified.

## LVR: two numbers, neither the integral

`lvr_proxy` is rebalancer minus LP on a discrete arb path. `continuous_lvr_v0_approx` is n·σ²/8·V0. The Milionis-style integral along V_t is not computed. Fee income is visible as k-growth, not as a closed-form offset to LVR.

## Concentrated liquidity stops at the band edge

An in-range fee-free swap that would leave (pa, pb) is refused. There is no tick crossing, no fee growth inside L, no NFT.

## Queue / message tape

Not this repository. The execution-stress lab’s FIFO queue is a different tree. Do not import it.

## Sequencer, OEV, bad-debt haircut

Ordering is a two-sequence diagram. Oracle-extractable value is named in an assessment distractor, not simulated. Insolvency socialisation is absent.
