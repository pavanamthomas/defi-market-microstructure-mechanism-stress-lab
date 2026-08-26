# Packaging: two isolated repositories

Recruiter-facing GitHub (public, separate remotes):

| Lab | URL |
| --- | --- |
| `market-microstructure-execution-stress-lab` | https://github.com/pavanamthomas/market-microstructure-execution-stress-lab |
| `defi-market-microstructure-mechanism-stress-lab` | https://github.com/pavanamthomas/defi-market-microstructure-mechanism-stress-lab |

This Origin clone is still `origin.cursor.com/git/pavanam-thomas/tmp-003f74d86dd2afc8.git`. Microstructure is `main`. This DeFi tree is orphan branch `cursor/defi-market-microstructure-mechanism-stress-lab-f77e`. Do **not** merge this orphan into `main`. The trees must not share source files. `defxlab` must not import `mmxlab`.

This GitHub remote is the isolated DeFi lab. The microstructure `main` branch also carries `packaging/defi-market-microstructure-mechanism-stress-lab.bundle`, a complete clone of this tree. That file is an export artifact, not a merge.

## Author

Independent research implementation by Pavanam Thomas (`thomaspavanam@gmail.com`). Not a desk, AUM, CFA, or protocol-employment claim.
