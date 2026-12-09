# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/thanhtaichess/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/thanhtaichess/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A Python 3.13 program (standard library only) that solves batches of
0/1 knapsack cases exactly and fast.

It runs once per test: it reads the single batch file in `/input`
(`<id>.in`) and writes one answer per case — the maximum total value
whose total weight is at most the capacity — to `/output/<id>.out`.

## Method

Every case is guaranteed to meet at least one of four bounds, so the
solver picks per case whichever method is cheap under a bound the
case meets:

- **All fit** — if the usable items' total weight is within capacity,
  the answer is their total value.
- **Capacity DP** — when `n * W` is small, dynamic programming over
  capacities using slice-wide updates.
- **Value DP** — when `n * (total value)` is small, dynamic
  programming over values tracking the minimum weight per value.
- **Meet in the middle** — for `n <= 30`, split the items, enumerate
  both halves, prune dominated pairs, and match with binary search.

Items that cannot fit or carry no value are dropped up front, and the
whole input is parsed in one pass with `map(int, data.split())`.

## Run it

```sh
python3 main.py
```

The program takes no arguments: it reads the only `.in` file in
`/input` and writes the matching `.out` file in `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
