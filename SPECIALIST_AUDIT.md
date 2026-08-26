# Specialist audit

Identified: finite vs spot on xy=k; IL vs hold vs V0; HF vs equity; extra dump when liq sells into the pool; ordering path-dependence; planted mixing-weight OLS on designed instruments; in-range virtual-reserve swap (refused at the band edge); tick walk with uninitialized skip and pip fees; Uniswap word/bit bitmap; read-only USDC/WETH 0.05% `eth_call`; academic end-spot gap and paper arb (`extractor=False`); redesign ranked by p_end / extra_dump, not event count.

Still thinner than a production protocol: no NFT/factory; LVR on the observed pool is virtual-reserve CPMM along a CEX path, not the live tick map; mix recovery is planted, not a mainnet mix.

No live chain writes. No import of the LOB lab. No MEV extractor.

No live chain. No import of the LOB lab.

Public GitHub: https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab  
Sister lab: https://github.com/pavanamthomas/market-microstructure-execution-stress-lab  

Author: independent research implementation by Pavanam Thomas.
