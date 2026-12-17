"""Exact lattice sieve for positive forms x*x + c*y*y on finite boxes."""

from collections.abc import Iterator
from math import isqrt


def _positive(n: int) -> None:
    if type(n) is not int or n < 1:
        raise ValueError("positive integers required")


def _primes(limit: int) -> Iterator[int]:
    marked = bytearray(limit + 1)
    for p in range(2, limit + 1):
        if marked[p]:
            continue
        yield p
        for j in range(p*p, limit + 1, p):
            marked[j] = 1


def _root(a: int, p: int) -> int | None:
    """Return one square root modulo a known prime p, or None."""
    a %= p
    if not a or p == 2:
        return a
    if pow(a, p // 2, p) != 1:
        return None
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, p // 2, p) == 1:
        z += 1
    b = pow(z, q, p)
    t = pow(a, q, p)
    r = pow(a, (q + 1) // 2, p)
    while t != 1:
        d, i = t, 0
        while d != 1:
            d = d*d % p
            i += 1
        w = pow(b, 1 << (s-i-1), p)
        r = r*w % p
        b = w*w % p
        t = t*b % p
        s = i
    return r


def prime_rows(c: int, width: int, height: int) -> Iterator[int]:
    """Yield one bit mask per y from 1 to height (inclusive).

    Bit x-1 is set iff 1 <= x <= width and x*x+c*y*y is prime.
    The generator keeps a single working row and the small-prime table.
    """
    for n in (c, width, height):
        _positive(n)
    limit = isqrt(width**2 + c*height**2)
    roots = [(p, _root(-c, p)) for p in _primes(limit)]
    for y in range(1, height + 1):
        row = bytearray([1]) * width
        constant = c*y*y
        for p, r in roots:
            if r is None:
                if y % p:
                    continue
                residues = (0,)
            else:
                z = r*y % p
                residues = (z,) if z == 0 or p == 2 else (z, p-z)
            for x0 in residues:
                for x in range(x0 or p, width + 1, p):
                    if x*x + constant != p:
                        row[x-1] = 0
        # Pack bytes in fixed-size chunks rather than shifting a large integer per x.
        packed = bytearray((width+7)//8)
        for i, flag in enumerate(row):
            if flag:
                packed[i//8] |= 1 << (i % 8)
        yield int.from_bytes(packed, "little")


def prime_points(c: int, width: int, height: int) -> Iterator[tuple[int, int]]:
    """Enumerate points in increasing y and then increasing x."""
    for y, mask in enumerate(prime_rows(c, width, height), 1):
        while mask:
            yield (mask & -mask).bit_length(), y
            mask &= mask - 1
