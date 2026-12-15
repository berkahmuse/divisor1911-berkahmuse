# 128 Big Numbers Divisor Sum

[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/berkahmuse/divisor1911-berkahmuse/rank.svg)](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/berkahmuse/divisor1911-berkahmuse/reward.svg)](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the make.fun bounty
[128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063):
compute sigma(X), the sum of all positive divisors, for up to 128
integers X up to 2^62 - 1, in `main.py` (Python standard library only).

Approach: trial division by the primes below 1000, deterministic
Miller-Rabin for numbers below 2^64, Pollard's rho in Brent's form
with varying odd constants, an exact integer-square-root shortcut for
squares of large primes, and a cache for repeated inputs. The program
reads `/input/<id>.in` and writes `/output/<id>.out` (honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`), with a stdin fallback for
local testing.
