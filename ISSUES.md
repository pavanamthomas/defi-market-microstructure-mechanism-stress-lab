# Issues

Unresolved identification questions. The same items are open on GitHub:

| # | Question |
| --- | --- |
| [#1](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/1) | Mixing weight on a mix we did not plant |
| [#2](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/2) | LVR: three numbers, none a live backtest |
| [#3](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/3) | Concentrated liquidity stops at the band edge |
| [#4](https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab/issues/4) | Sequencer, OEV, bad-debt haircut |

Sister lab issues: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab/issues

## Packaging

The two public GitHub remotes exist. See [PACKAGING.md](PACKAGING.md). This Origin project is still named `tmp-003f74d86dd2afc8`.

## Mixing weight on a mix we did not plant

`estimate_weight` recovers a planted `w` because ε_mech and ε_ext are constructed in the same function. A cascade path where those two moves are collinear, or a mainnet dump mixed with other flow, is not identified.

## LVR: three numbers, none a live backtest

`lvr_proxy` is rebalancer minus LP on a discrete arb path. `continuous_lvr_v0_approx` is n·σ²/8·V0. `continuous_lvr_path_integral` is Σ(σ²/8)V_t. None is a Uniswap fee-tier recommendation. Fees still enter the discrete path as k-growth, not as a closed-form offset.

## Concentrated liquidity stops at the band edge

An in-range fee-free swap that would leave (pa, pb) is refused. There is no tick crossing, no fee growth inside L, no NFT.

## Queue / message tape

Not this repository. The execution-stress lab’s FIFO queue is a different tree. Do not import it.

## Sequencer, OEV, bad-debt haircut

Ordering is a two-sequence diagram. Oracle-extractable value is named in an assessment distractor, not simulated. Insolvency socialisation is absent.
