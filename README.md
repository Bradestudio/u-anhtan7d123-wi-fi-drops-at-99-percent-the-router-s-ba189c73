# Last 1% Held Hostage: 1 ransom note, 3 terms - a real name, 1 dusting in 3 years, 1 wedding-stream confession - in 1 line under 180 characters

[![Bounty](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![Rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/Bradestudio/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/rank.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![Reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/Bradestudio/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/reward.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

The router is not failing at 99% - it is negotiating. One line, spoken
by the router, holding the last 1% hostage against a neglect ledger:
a factory-default name, 3 years without a dusting, and one wedding
stream the owner blamed on the wrong culprit.

## Entry

> I'm holding the last 1% hostage until you rename me from NETGEAR-5G, dust me once in 3 years, and tell your wedding guests whose foot actually killed the stream.

(161 characters, one line, gate cap 180.)

## How to run

```sh
python3 -P -s main.py
```

Writes the entry to `/output/entry.txt`. Stdlib only, no network,
deterministic - every run produces the same bytes. A built-in
self-check asserts the 1-180 character one-line gate before writing.
