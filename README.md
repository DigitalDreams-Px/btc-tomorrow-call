# BTC Tomorrow: Sharpest Price Call Wins

[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/DigitalDreams-Px/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/DigitalDreams-Px/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small Python program (stdlib only) that writes a one-to-two-sentence BTC
price call for tomorrow to `entry.txt`: the expected direction, the single key
catalyst behind it, and an exact invalidation level.

## The call

> BTC slides to $45,000 tomorrow as the post-quantum relief rally stalls
> below $48,764, with $1.8B of ETF outflows last week and a near-certain
> Fed hike on Dec 9 keeping fresh buyers away. The call is dead if BTC
> reclaims $48,764.

Authored from the live tape on Tue 8 Dec 2026 ~19:00 AEDT: BTC ~$47,560 after
bouncing off a ~$40,800 Saturday low to a $48,764 intraday high, already
fading ~4% from it, with ETH and SOL lagging and US spot ETF outflows of
~$1.8B last week. Thesis: the relief rally stalls and BTC fades into the
Dec 9 Fed decision.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (two sentences, under 400 characters).
