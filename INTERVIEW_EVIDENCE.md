# Interview evidence

Independent research implementation by Pavanam Thomas. Synthetic. Seed 7.

## TOP RESEARCH QUESTION

When does a mechanism meant to stabilize a market amplify the shock instead?

## TOP SURPRISING RESULT

A delayed oracle liquidated *less* on a brief dip because it was stale — the same latency that can be late on a persistent crash. “Safer oracle” is a shock-process ranking.

## HARDEST HONEST FAILURE

Redesign table: every lever reported n_liq_events=5 on this shock. Ranking had to move to p_end / extra_dump. We did not retune the shock to un-tie counts.

## WHAT IS IDENTIFIED

xy=k at f=0; k growth at f>0; IL vs hold vs V0; HF vs equity; cascade extra dump when seized X hits this pool; planted mix w; in-range virtual-reserve swap refused at the band edge.

## WHAT IS NOT

Uniswap production, Aave, mainnet mix, MEV extraction, a live fee-tier.

## 15 / 30 / 60 seconds

See [INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md).
