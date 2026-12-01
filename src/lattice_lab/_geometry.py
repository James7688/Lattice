"""Shared validation and exact geometric identities."""
from math import isqrt

MAX_RADIUS = 30_000_000


def validate_radius(radius: int) -> None:
    """Use a conservative common range for the fixed-width backends."""
    if type(radius) is not int or not 0 <= radius <= MAX_RADIUS:
        raise ValueError(f"radius must be an integer from 0 to {MAX_RADIUS:,}")


def octant_end(radius: int) -> int:
    """Return the last column on or above the diagonal."""
    return isqrt(radius * radius // 2)


def reconstruct(radius: int, diagonal: int, strict_octant: int) -> int:
    """Count the origin, axes, diagonals, and eight open octants."""
    return 1 + 4 * radius + 4 * diagonal + 8 * strict_octant
