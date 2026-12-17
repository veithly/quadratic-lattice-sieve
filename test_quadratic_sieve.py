import unittest
from math import isqrt
from random import Random

from quadratic_sieve import _root, _primes, prime_rows, prime_points


def trial(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


class QuadraticSieveTests(unittest.TestCase):
    def test_primes(self):
        self.assertEqual(list(_primes(2048)), [i for i in range(2049) if trial(i)])

    def test_roots(self):
        for p in _primes(257):
            residues = {x*x % p for x in range(p)}
            for a in range(p):
                r = _root(a, p)
                self.assertEqual(r is not None, a in residues)
                if r is not None:
                    self.assertEqual(r*r % p, a)

    def test_prime_itself_survives(self):
        self.assertEqual(list(prime_points(1, 1, 1)), [(1, 1)])
        self.assertIn((1, 1), set(prime_points(4, 17, 15)))

    def test_boxes(self):
        rnd = Random(3891)
        for _ in range(140):
            c, w, h = rnd.randrange(1, 72), rnd.randrange(1, 38), rnd.randrange(1, 28)
            expected = [(x,y) for y in range(1, h+1) for x in range(1, w+1)
                        if trial(x*x + c*y*y)]
            self.assertEqual(list(prime_points(c, w, h)), expected)

    def test_rows(self):
        for c in (1, 2, 3, 4, 8, 11, 15, 30):
            for y, mask in enumerate(prime_rows(c, 75, 12), 1):
                self.assertEqual(mask, sum(1 << (x-1) for x in range(1, 76)
                                           if trial(x*x+c*y*y)))

    def test_invalid(self):
        for n in (0, -2, 2.5, False, None):
            for args in ((n,1,1), (1,n,1), (1,1,n)):
                with self.assertRaises(ValueError):
                    list(prime_rows(*args))


if __name__ == "__main__":
    unittest.main()
