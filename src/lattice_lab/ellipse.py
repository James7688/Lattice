"""Exact lattice counts for centered, axis-aligned ellipses."""
from math import isqrt

from .certified import _cube_root, _floor_sum

MAX_SEMIAXIS = 5_000_000


def _prefix_sum(horizontal: int, vertical: int) -> tuple[int, int]:
    """Sum integer heights on the bounded-curvature part of an ellipse."""
    a_squared = horizontal * horizontal
    b_squared = vertical * vertical
    end = isqrt(a_squared // 2)
    scale = a_squared
    width = _cube_root(horizontal)

    def scaled_height(x: int) -> int:
        # The exact height is b*sqrt(a²-x²)/a. Scale by a² before rounding.
        return isqrt(b_squared * (a_squared - x*x) * a_squared)

    def block_sum(left: int, right: int) -> int:
        span = right - left
        if span == 0:
            return isqrt(b_squared * (a_squared - left*left) // a_squared)

        left_height = scaled_height(left)
        right_height = scaled_height(right)
        slope = right_height - left_height
        modulus = scale * span
        lower = _floor_sum(span + 1, modulus, slope, left_height * span)
        # Concavity and |f''| <= 3b/a² give a safe upper chord shift.
        pad = 1 + (scale * vertical * span * span + a_squared - 1) // a_squared
        upper = _floor_sum(span + 1, modulus, slope, (left_height + pad) * span)
        if lower == upper:
            return lower
        middle = (left + right) // 2
        return block_sum(left, middle) + block_sum(middle + 1, right)

    total = sum(
        block_sum(start, min(start + width - 1, end))
        for start in range(1, end + 1, width)
    )
    return total, end


def count_ellipse(a: int, b: int) -> int:
    """Count integer points in x²/a² + y²/b² <= 1, including the boundary.

    Both semiaxes must be positive Python integers, at most 5,000,000.
    Uses exact Python integers; requires no optional dependencies.
    """
    if any(type(axis) is not int or not 1 <= axis <= MAX_SEMIAXIS for axis in (a, b)):
        raise ValueError(f"semiaxes must be integers from 1 to {MAX_SEMIAXIS:,}")
    horizontal_sum, horizontal_end = _prefix_sum(a, b)
    vertical_sum, vertical_end = _prefix_sum(b, a)
    # The two quadrant regions overlap in a rectangle entirely inside the ellipse.
    quadrant = horizontal_sum + vertical_sum - horizontal_end * vertical_end
    return 1 + 2*a + 2*b + 4*quadrant
