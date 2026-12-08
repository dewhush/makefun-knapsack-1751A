# 0/1 Knapsack Blitz solver

Exact hybrid 0/1-knapsack solver: a nondominated Pareto frontier (with a work/length abort budget that falls back to dynamic programming or meet-in-the-middle), DP over capacity or over total value depending on which estimate is cheaper, and meet-in-the-middle for the `n <= 30` regime. It reads the single `*.in` file from `/input` and writes the matching `*.out` to `/output` (optional `argv[1]`/`argv[2]` override for local tests). Python 3.13 standard library only. Competition: <https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313>.

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dewhush/makefun-knapsack-1751A/rank.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dewhush/makefun-knapsack-1751A/reward.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
