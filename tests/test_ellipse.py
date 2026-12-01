"""Verify the ellipse API against an independent integer definition."""
import random
import unittest
from math import isqrt

from lattice_lab import count, count_certified, count_ellipse


def reference(a: int, b: int) -> int:
    return 1 + 2*a + 2*b + 4*sum(
        isqrt(b*b*(a*a-x*x)//(a*a)) for x in range(1, a+1)
    )


class EllipseTests(unittest.TestCase):
    def test_definition(self):
        for a in range(1, 21):
            for b in range(1, 21):
                expected = sum(
                    b*b*x*x + a*a*y*y <= a*a*b*b
                    for x in range(-a, a+1) for y in range(-b, b+1)
                )
                self.assertEqual(count_ellipse(a, b), expected)

    def test_random_and_swapped_axes(self):
        rng = random.Random(20261201)
        for _ in range(100):
            a, b = rng.randint(1, 2000), rng.randint(1, 2000)
            expected = reference(a, b)
            self.assertEqual(count_ellipse(a, b), expected)
            self.assertEqual(count_ellipse(b, a), expected)

    def test_circle_identity(self):
        for r in (1, 2, 10, 101, 1000, 10000):
            self.assertEqual(count_ellipse(r, r), count_certified(r))

    def test_limits(self):
        for value in (0, -1, True, 1.5, '2', None, 5_000_001):
            with self.assertRaises(ValueError):
                count_ellipse(value, 2)
            with self.assertRaises(ValueError):
                count_ellipse(2, value)
        with self.assertRaises(ValueError):
            count(30_000_001)
        with self.assertRaises(ValueError):
            count_certified(100_000_001)

    def test_large_certified_disk(self):
        self.assertEqual(count(100_000_000, backend='certified'), 31_415_926_535_867_961)
