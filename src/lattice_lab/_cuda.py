"""Optional tensor backend for exact disk counting on NVIDIA CUDA devices."""
from ._geometry import octant_end, reconstruct, validate_radius

CHUNK_SIZE = 262_144


def _count_tensor(radius: int, device: str) -> int:
    import torch

    diagonal = octant_end(radius)
    squared = radius * radius
    total = torch.zeros((), dtype=torch.int64, device=device)
    valid = torch.ones((), dtype=torch.bool, device=device)
    for start in range(1, diagonal + 1, CHUNK_SIZE):
        stop = min(start + CHUNK_SIZE, diagonal + 1)
        columns = torch.arange(start, stop, dtype=torch.int64, device=device)
        remaining = squared - columns * columns
        heights = torch.sqrt(remaining.to(torch.float64)).to(torch.int64)
        heights -= (heights * heights > remaining).to(torch.int64)
        heights += ((heights + 1) * (heights + 1) <= remaining).to(torch.int64)
        valid = valid & torch.all(
            (heights * heights <= remaining)
            & ((heights + 1) * (heights + 1) > remaining)
        )
        total += torch.sum(heights - columns)
    # Reading scalars synchronizes the device before returning the result.
    if not bool(valid.item()):
        raise ArithmeticError("integer square-root invariant failed")
    return reconstruct(radius, diagonal, int(total.item()))


def count_cuda(radius: int) -> int:
    validate_radius(radius)
    try:
        import torch
    except ImportError as exc:
        raise RuntimeError("CUDA backend requires a CUDA-enabled PyTorch installation") from exc
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable; choose the scalar or NumPy backend")
    return _count_tensor(radius, "cuda")
