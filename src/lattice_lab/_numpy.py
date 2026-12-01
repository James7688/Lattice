"""Chunked NumPy implementation of the octant identity."""
from ._geometry import octant_end, reconstruct, validate_radius

# Small temporary arrays keep memory usage bounded on modest machines.
CHUNK_SIZE = 16_384


def count_numpy(radius: int) -> int:
    validate_radius(radius)
    try:
        import numpy as np
    except ImportError as exc:
        raise RuntimeError("NumPy backend requires: pip install lattice-lab[numpy]") from exc

    diagonal = octant_end(radius)
    squared = radius * radius
    total = 0
    for start in range(1, diagonal + 1, CHUNK_SIZE):
        stop = min(start + CHUNK_SIZE, diagonal + 1)
        columns = np.arange(start, stop, dtype=np.int64)
        remaining = squared - columns * columns
        heights = np.sqrt(remaining.astype(np.float64)).astype(np.int64)
        # Floating-point square roots are estimates. Verify the exact floor.
        heights -= heights * heights > remaining
        heights += (heights + 1) * (heights + 1) <= remaining
        valid = (heights * heights <= remaining) & (
            (heights + 1) * (heights + 1) > remaining
        )
        if not np.all(valid):
            raise ArithmeticError("integer square-root invariant failed")
        total += int(np.sum(heights - columns, dtype=np.int64))
    return reconstruct(radius, diagonal, total)
