"""Public counting functions and backend selection."""
from math import isqrt
from typing import Literal

from ._geometry import octant_end, reconstruct, validate_radius

Backend = Literal["auto", "scalar", "numpy", "cuda", "certified"]


def count_scalar(radius: int) -> int:
    """Count using exact integer arithmetic, with no extra dependencies."""
    validate_radius(radius)
    # An independent quadrant identity is also useful for testing the octant methods.
    squared = radius * radius
    heights = sum(isqrt(squared - x*x) for x in range(1, radius + 1))
    return 1 + 4 * radius + 4 * heights


def count_cpu(radius: int) -> int:
    """Use the NumPy backend when installed, otherwise use integer Python."""
    validate_radius(radius)
    try:
        import numpy
    except ImportError:
        return count_scalar(radius)
    from ._numpy import count_numpy
    return count_numpy(radius)


def count_gpu(radius: int) -> int:
    """Count on an NVIDIA CUDA device using the optional PyTorch backend."""
    validate_radius(radius)
    from ._cuda import count_cuda
    return count_cuda(radius)


def count_reference(radius: int) -> int:
    """Slow, independent definition for small radii, including the boundary."""
    validate_radius(radius)
    if radius > 256:
        raise ValueError("the reference method is limited to radius 256")
    squared = radius * radius
    return sum(
        x*x + y*y <= squared
        for x in range(-radius, radius + 1)
        for y in range(-radius, radius + 1)
    )


def count(radius: int, *, backend: Backend = "auto") -> int:
    """Return the exact number of integer points in a disk centered at the origin.

    ``auto`` selects NumPy if installed, otherwise the dependency-free backend.
    CUDA is opt-in; requesting an unavailable explicit backend raises an error.
    """
    validate_radius(radius)
    if backend == "auto":
        return count_cpu(radius)
    if backend == "scalar":
        return count_scalar(radius)
    if backend == "numpy":
        from ._numpy import count_numpy
        return count_numpy(radius)
    if backend == "cuda":
        return count_gpu(radius)
    if backend == "certified":
        from .certified import count_certified
        return count_certified(radius)
    raise ValueError(f"unknown backend: {backend!r}")
