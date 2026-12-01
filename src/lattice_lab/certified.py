"""Experimental exact counting with rational affine bounds on circle arcs."""
from math import isqrt

from ._geometry import octant_end, reconstruct

MAX_CERTIFIED_RADIUS = 100_000_000


def _floor_sum(length: int, modulus: int, slope: int, intercept: int) -> int:
    """Sum floors of (slope*i + intercept)/modulus for i in [0, length)."""
    total = 0
    while True:
        quotient, slope = divmod(slope, modulus)
        total += quotient * length * (length - 1) // 2
        quotient, intercept = divmod(intercept, modulus)
        total += quotient * length
        endpoint = slope * length + intercept
        if endpoint < modulus:
            return total
        length, intercept = divmod(endpoint, modulus)
        modulus, slope = slope, modulus


def _block_sum(radius: int, start: int, stop: int) -> int:
    """Return the sum of integer heights on a closed interval in the octant."""
    squared = radius * radius
    span = stop - start
    if span == 0:
        return isqrt(squared - start*start)

    # Round both endpoint heights down on a grid with spacing 1/radius.
    left = isqrt((squared - start*start) * squared)
    right = isqrt((squared - stop*stop) * squared)
    denominator = radius * span
    slope = right - left
    lower = _floor_sum(span + 1, denominator, slope, left * span)
    # Concavity puts the arc above its chord. Its curvature is bounded in
    # the first octant, so this rational upward shift bounds the arc above.
    upper = _floor_sum(
        span + 1, denominator, slope, (left + 1 + span*span) * span
    )
    if lower == upper:
        return lower
    midpoint = (start + stop) // 2
    return _block_sum(radius, start, midpoint) + _block_sum(radius, midpoint + 1, stop)


def _cube_root(value: int) -> int:
    estimate = max(1, int(value ** (1/3)))
    while (estimate + 1) ** 3 <= value:
        estimate += 1
    while estimate ** 3 > value:
        estimate -= 1
    return estimate


def count_certified(radius: int) -> int:
    """Exact research backend; fewer arc samples, but not always faster in Python."""
    if type(radius) is not int or not 0 <= radius <= MAX_CERTIFIED_RADIUS:
        raise ValueError(f"certified radius must be an integer from 0 to {MAX_CERTIFIED_RADIUS:,}")
    if radius == 0:
        return 1
    diagonal = octant_end(radius)
    block_size = _cube_root(radius)
    heights = sum(
        _block_sum(radius, start, min(start + block_size - 1, diagonal))
        for start in range(1, diagonal + 1, block_size)
    )
    strict_octant = heights - diagonal * (diagonal + 1) // 2
    return reconstruct(radius, diagonal, strict_octant)
