# Packaging: two isolated repositories

The protocol asked for two recruiter-facing git repositories:

| Intended name | What exists here |
| --- | --- |
| `market-microstructure-execution-stress-lab` | `main` on `origin.cursor.com/git/pavanam-thomas/tmp-003f74d86dd2afc8.git` |
| `defi-market-microstructure-mechanism-stress-lab` | Orphan branch `cursor/defi-market-microstructure-mechanism-stress-lab-f77e` on the **same** remote |

This cloud environment’s `repos` list has one URL. A recruiter who opens that URL still sees one project. Do **not** merge the DeFi orphan into `main`. The trees must not share source files. `defxlab` must not import `mmxlab`.

## Export this orphan branch into a new empty repository

On a machine that can create the second remote (GitHub, Origin, or otherwise) named **exactly** `defi-market-microstructure-mechanism-stress-lab`:

```bash
# from this clone
git fetch origin cursor/defi-market-microstructure-mechanism-stress-lab-f77e
git branch defi-export origin/cursor/defi-market-microstructure-mechanism-stress-lab-f77e

# new empty repo with no shared history
mkdir -p /tmp/defi-market-microstructure-mechanism-stress-lab
cd /tmp/defi-market-microstructure-mechanism-stress-lab
git init -b main
git fetch /path/to/this/clone defi-export
git checkout -b main FETCH_HEAD

git remote add origin <NEW_REPO_URL>
git push -u origin main
```

Shorter, if the new remote already exists and is empty:

```bash
git push <NEW_REPO_URL> cursor/defi-market-microstructure-mechanism-stress-lab-f77e:main
```

The first repository can be renamed from `tmp-003f74d86dd2afc8` to `market-microstructure-execution-stress-lab` in the host UI. That rename is also outside this agent’s git URL list.

## What this agent cannot do

Create a second Origin/GitHub repository from a session that only has `tmp-003f74d86dd2afc8`. Pushing DeFi to `main` here would mix the labs and is forbidden.

**Attempted this session:** `git push` of this orphan to
`https://origin.cursor.com/git/pavanam-thomas/defi-market-microstructure-mechanism-stress-lab.git`
returned **HTTP 403**. Isolation remains a host-side action: create that empty repo, then run the export commands above.

The microstructure `main` branch also carries `packaging/defi-market-microstructure-mechanism-stress-lab.bundle`, a complete clone of this tree. That file is an export artifact, not a merge. `git clone` it, then `git push` to the new remote.

## Author

Independent research implementation by Pavanam Thomas (`thomaspavanam@gmail.com`). Not a desk, AUM, CFA, or protocol-employment claim.
