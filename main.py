"""Sum of divisors sigma(X) for up to 128 integers X <= 2^62 - 1.

Method: strip prime factors below 1000 by trial division, decide
primality of what remains with the deterministic Miller-Rabin base set
for numbers below 2^64, split composites with Pollard's rho in Brent's
form (odd constants 3, 5, 7, ... so a cycle that closes for one
constant is retried with the next), and use an exact integer square
root check so squares of large primes never reach rho.  Everything is
deterministic: the same input always produces the same output bytes.
"""

import os
import sys
from math import gcd, isqrt


def small_primes(limit=1000):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, ok in enumerate(sieve) if ok]


SMALL = small_primes()
# Deterministic for every n < 2^64 (well-known seven-base set).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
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
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Return a nontrivial factor of composite n (Brent's variant)."""
    if n % 2 == 0:
        return 2
    attempt = 0
    while True:
        # Odd constants starting at 3; the start point also moves with
        # each attempt, so a failed cycle never repeats itself.
        c = 3 + 2 * attempt
        y = 2 + attempt
        g = r = q = 1
        x = ys = 0
        while g == 1 and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                block = r - k
                if block > 128:
                    block = 128
                for _ in range(block):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # batch overshot: replay it one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        attempt += 1


def collect(n, factors):
    """Add the prime factorisation of n (>1, no factor below 1000)."""
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            factors[m] = factors.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        d = rho(m)
        stack.append(d)
        stack.append(m // d)


def sigma(x):
    factors = {}
    n = x
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
    if n > 1:
        collect(n, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(text):
    values = [int(tok) for tok in text.split()]
    if not values:
        return ""
    numbers = values[1 : 1 + values[0]]
    cache = {}
    lines = []
    for x in numbers:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(name for name in os.listdir(in_dir)
                       if name.endswith(".in"))
    if names:
        for name in names:
            with open(os.path.join(in_dir, name)) as handle:
                answer = solve(handle.read())
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as handle:
                handle.write(answer)
    else:  # local testing fallback
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
