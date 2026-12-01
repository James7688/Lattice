"""Exact integer lattice point counting inside closed disks."""
from .api import count, count_cpu, count_gpu, count_reference, count_scalar
from .certified import count_certified

__all__ = [
    "count", "count_cpu", "count_gpu", "count_reference", "count_scalar",
    "count_certified",
]
__version__ = "0.2.0"
