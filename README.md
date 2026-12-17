# Quadratic lattice sieve

A pure Python 3.10+ generator of exact prime-value points on a finite
integer rectangle for the polynomial `x² + c y²`. It also returns packed
bit rows for downstream counting and visualization. No dependencies.

```python
>>> from quadratic_sieve import prime_points, prime_rows
>>> list(prime_points(1, 4, 2))
[(1, 1), (2, 1), (4, 1), (1, 2), (3, 2)]
>>> list(prime_rows(1, 4, 2))
[11, 5]

```

All three arguments are positive integers, and the rectangle is inclusive
from (1,1) to (width,height). The first yielded mask is for y=1; bit zero
corresponds to x=1. Validation occurs when iteration begins.

For each prime through the square root of the largest value, solve
`r² = -c (mod p)` once by Tonelli-Shanks. If a root exists, strike
`x = ±r y (mod p)`; if not, strike only when both coordinates vanish
modulo p. Never strike the prime itself. Every composite positive value
in this box has a tested divisor. The implementation stores one working
row and the small-prime table rather than a table of all polynomial values.
The work per row includes a pass over the full prime table: this targets
moderate boxes, not very large coefficients or tall narrow rectangles.

Run `python -m unittest -v` and `python -m doctest README.md` in this
directory. Tests include trial division on 140 reproducible random boxes,
all residues modulo primes up to 257, packed masks and input checks.
Licensed under MIT.
