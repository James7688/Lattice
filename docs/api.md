# API reference

All public counting functions return Python `int` values. The radius is an ordinary Python integer, not a float, string or Boolean. Standard backends accept 0 through 30,000,000; the explicit `certified` backend accepts 0 through 100,000,000.

### `count(radius, *, backend="auto") -> int`

The main entry point. The default chooses NumPy when it can be imported, otherwise scalar Python. Other valid selections are `scalar`, `numpy`, `cuda` and `certified`. Explicit optional backends raise a descriptive error when unavailable.

### `count_cpu(radius) -> int`

Compatibility entry point for CPU counting, with the same selection as `auto`.

### `count_scalar(radius) -> int`

Dependency-free exact quadrant summation. Useful as an independent reference for the octant implementations.

### `count_certified(radius) -> int`

Experimental rational-bound method. It can certify a block without evaluating every height. It does not promise lower wall-clock time than NumPy.

### `count_ellipse(a, b) -> int`

Counts integer points satisfying `b*b*x*x + a*a*y*y <= a*a*b*b`, including the boundary. `a` and `b` are positive integer semiaxes in the range 1 through 5,000,000. The ellipse is centered at the origin and is not rotated. Uses exact Python arithmetic and may take time at large sizes. No optional dependencies or GPU required.

```python
from lattice_lab import count_ellipse
assert count_ellipse(3, 2) == 19
```

### `count_gpu(radius) -> int`

Explicit CUDA tensor backend. Requires a CUDA-enabled PyTorch installation and an accessible NVIDIA device. It never silently falls back to CPU.

### `count_reference(radius) -> int`

Direct, independent point classification for testing. Limited to radius 256 because the cost grows quadratically.

### Errors

`ValueError` indicates an invalid radius or unknown backend. `RuntimeError` indicates an unavailable optional backend. `ArithmeticError` indicates failure of a numerical invariant.

### Command line

`python -m lattice_lab RADIUS [--backend NAME] [--json]`

JSON output includes the radius, requested backend, exact count and elapsed seconds. The elapsed time includes cold imports; use the dedicated benchmark for warmed measurements.
