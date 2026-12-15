#!/usr/bin/env python3
"""Fast prime factorization for integers up to 2^62 - 1.

Pipeline: strip small prime factors, deterministic Miller-Rabin for
64-bit integers, then Pollard's rho with Brent cycle detection and
batched gcd for the hard composite remainder.
"""
import os
import sys
from math import gcd, isqrt


def _small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


SMALL = _small_primes()

# Deterministic Miller-Rabin bases, valid for all n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic primality test for n < 2^64 (n odd, no small factor)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n via Brent's rho variant."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = c + 1
        r = 1
        q = 1
        g = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                take = r - k
                if take > 128:
                    take = 128
                for _ in range(take):
                    y = (y * y + c) % n
                    diff = x - y
                    if diff < 0:
                        diff = -diff
                    q = (q * diff) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            # Batch overshot: replay the last block one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                diff = x - ys
                if diff < 0:
                    diff = -diff
                g = gcd(diff, n)
        if g != n:
            return g
        c += 1  # unlucky polynomial: restart with the next constant


def _split(n, out):
    """Append prime factors of n (no small factors) to out, unsorted."""
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    root = isqrt(n)
    if root * root == n:
        _split(root, out)
        _split(root, out)
        return
    d = pollard_brent(n)
    _split(d, out)
    _split(n // d, out)


def _primorial():
    product = 1
    for p in SMALL:
        product *= p
    return product


# One C-level gcd against the primorial replaces up to 168 Python-level
# trial divisions: for a hard semiprime it proves "no small factor" in a
# single call, and when it does hit, only primes dividing the (much
# smaller) gcd result need individual checks.
PRIMORIAL = _primorial()

_cache = {}


def factorize(x):
    """Return the sorted prime factorization of x, with multiplicity."""
    hit = _cache.get(x)
    if hit is not None:
        return hit
    out = []
    n = x
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL:
            if p * p > g:
                break
            if g % p == 0:
                # Primorial is squarefree, so g holds p once even when n
                # holds a higher power: drain the full power from n.
                while n % p == 0:
                    out.append(p)
                    n //= p
                g //= p
                if g == 1:
                    break
        if g > 1:
            # g is itself prime (its square exceeds what is left of it).
            while n % g == 0:
                out.append(g)
                n //= g
    if n > 1:
        if n == x and _is_small_prime(n):
            out.append(n)
        else:
            _split(n, out)
    out.sort()
    _cache[x] = out
    return out


def _is_small_prime(n):
    return n < 1000 and n in _SMALL_SET


_SMALL_SET = frozenset(SMALL)


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    count = nums[0]
    lines = []
    append = lines.append
    for x in nums[1:1 + count]:
        append(" ".join(map(str, factorize(x))))
    return ("\n".join(lines) + "\n").encode()


def main():
    try:
        names = [name for name in os.listdir("/input") if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        stem = names[0][:-3]
        with open("/input/" + names[0], "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + stem + ".out", "wb") as fh:
            fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
