# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/abdulkemal76-tech/makefun-eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/abdulkemal76-tech/makefun-eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

`main.py` (Python 3.13, standard library only) writes the single sharpest
call on ETH for the next trading day to `/output/entry.txt`: a direction,
one named dated catalyst, and one exact invalidation price.

The call is anchored to the live ETH price checked on 9 Dec 2026 (~$1,433;
Dec 8 low $1,407.00, Dec 8 high $1,467.20). Its catalyst is the US November
CPI print on Thursday 10 Dec 2026 at 8:30 ET — the morning after the Fed's
December 9 rate decision.

Run it with:

```sh
python3 -P -s main.py
cat /output/entry.txt
```
