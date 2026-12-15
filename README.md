# Crack 128 Big Numbers: Fastest Python

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/konzlodon74-dot/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rank.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/konzlodon74-dot/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/reward.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Bounty: https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb

Fast prime factorization in pure Python 3.13 (stdlib only) for up to 128
integers below 2^62. Small factors are stripped with a single batch gcd
against the primorial of the primes up to 1000, primality is decided by
deterministic Miller-Rabin for 64-bit integers, and hard composites are
split with Pollard's rho using Brent cycle detection and batched gcd.
Duplicate inputs are served from a cache. Reads the single `.in` file in
`/input` and writes `/output/<id>.out`; falls back to stdin/stdout when
no input file is present.
