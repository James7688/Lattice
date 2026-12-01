"""Exact integer lattice point counting inside disks and axis-aligned ellipses."""
from .api import count, count_cpu, count_gpu, count_reference, count_scalar
from .certified import count_certified
from .ellipse import count_ellipse

__all__ = [
    "count", "count_cpu", "count_gpu", "count_reference", "count_scalar",
    "count_certified", "count_ellipse",
]
__version__ = "0.3.0"
