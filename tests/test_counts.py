"""Cross-check independent exact implementations and optional backends."""
import importlib.util
import random
import unittest

from lattice_lab import count, count_cpu, count_gpu, count_reference, count_scalar, count_certified
from lattice_lab.certified import _floor_sum


class DiskTests(unittest.TestCase):
    def test_known_counts(self):
        for radius, expected in [(0, 1), (1, 5), (2, 13), (5, 81), (100, 31417), (1000, 3141549)]:
            for backend in ("scalar", "auto", "certified"):
                with self.subTest(radius=radius, backend=backend):
                    self.assertEqual(count(radius, backend=backend), expected)

    def test_against_definition(self):
        for radius in range(41):
            expected = count_reference(radius)
            self.assertEqual(count_scalar(radius), expected)
            self.assertEqual(count_certified(radius), expected)
            self.assertEqual(count_cpu(radius), expected)

    def test_certified_random_radii(self):
        rng = random.Random(20261201)
        for _ in range(100):
            radius = rng.randrange(0, 10_000)
            self.assertEqual(count_certified(radius), count_scalar(radius))

    def test_floor_sum(self):
        rng = random.Random(42)
        for _ in range(500):
            n, m, a, b = rng.randrange(30), rng.randrange(1, 31), rng.randrange(-40, 41), rng.randrange(-40, 41)
            self.assertEqual(_floor_sum(n, m, a, b), sum((a*i+b)//m for i in range(n)))

    def test_invalid_inputs(self):
        for radius in (-1, True, 1.0, "3", None, 100_000_001):
            for method in (count, count_cpu, count_gpu, count_scalar, count_certified, count_reference):
                with self.assertRaises(ValueError):
                    method(radius)
        with self.assertRaises(ValueError):
            count(2, backend="unknown")
        with self.assertRaises(ValueError):
            count_reference(257)

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "NumPy is optional")
    def test_numpy(self):
        for radius in (0, 1, 16_384, 100_000, 1_000_000):
            self.assertEqual(count(radius, backend="numpy"), count_scalar(radius))

    @unittest.skipUnless(importlib.util.find_spec("torch"), "PyTorch is optional")
    def test_tensor_and_cuda(self):
        import torch
        from lattice_lab._cuda import _count_tensor
        for radius in (0, 1, 99, 10_000):
            self.assertEqual(_count_tensor(radius, "cpu"), count_scalar(radius))
        if not torch.cuda.is_available():
            with self.assertRaisesRegex(RuntimeError, "CUDA is unavailable"):
                count_gpu(10)
            self.skipTest("CUDA device not available; CPU tensor path verified")
        for radius in (0, 1, 99, 10_000, 1_000_000):
            self.assertEqual(count_gpu(radius), count_scalar(radius))
