# Lattice Lab

Lattice Lab counts integer grid points inside circles and axis-aligned ellipses, including points on their boundaries. It returns an exact integer, rather than an estimate based on the area of the circle.

The project grew out of experiments with symmetry, integer arithmetic and GPU computing. The aim is to make that research easy to reproduce and useful in geometry, procedural generation and numerical experiments.

## Get started

Python 3.10 or newer is required. The basic installation has no runtime dependencies.

Download and extract the release archive, open a terminal in the extracted directory, and run:

```sh
python -m pip install .
```

On Windows, use `py -3.12` in place of `python` if your default Python command is not configured. On macOS or Linux, `python3` may be the correct command. A pure-Python wheel can also be built or installed separately; see [installation](docs/installation.md) for exact commands.

```python
from lattice_lab import count

print(count(10))       # 317
print(count(1000))     # 3141549
```

The equivalent terminal command is:

```sh
python -m lattice_lab 1000
```

### Choose a backend

| Backend | Requirement | Purpose |
| --- | --- | --- |
| `auto` | Python; NumPy optional | Default CPU selection |
| `scalar` | Python | Exact integer reference |
| `numpy` | NumPy | Batched CPU arithmetic |
| `certified` | Python | Experimental affine-bound counting |
| `cuda` | CUDA-enabled PyTorch and NVIDIA GPU | Optional GPU tensor arithmetic |

```python
from lattice_lab import count

points = count(100_000, backend="certified")
```

Install the optional CPU acceleration with `python -m pip install ".[numpy]"`. For CUDA setup, follow [the installation guide](docs/installation.md). CUDA is not a requirement and is not selected automatically.

## What does it count?

For an integer radius `r`, the result counts every integer pair `(x, y)` satisfying `x*x + y*y <= r*r`. The center is fixed at `(0, 0)`. The standard backends support integer radii from 0 through 30,000,000 inclusive; the explicit `certified` backend supports up to 100,000,000. A radius of zero returns one point.

The scalar implementation sums exact integer square roots. The NumPy and CUDA backends exploit octant symmetry and verify square-root estimates using integer arithmetic. The certified backend uses rational bounds to count columns in groups when their integer sums agree.

This is a geometry library, not a generic exhaustive-search or password-verification engine. Its acceleration relies on the structure of a circle.

### Ellipse counting

```python
from lattice_lab import count_ellipse

print(count_ellipse(3, 2))  # 19
```

The ellipse is centered at the origin with integer semiaxes along the coordinate axes. Both semiaxes must be between 1 and 5,000,000 inclusive. This backend uses exact Python integers and needs no dependencies. Very large inputs can take time; there is no GPU ellipse backend in this release.

## Research and performance

The [research companion](research/README.md) contains the revision 1.7 native C++ comparisons, Python ellipse experiments, retained CUDA code and raw measurements. Two native implementations agreed on the count at radius 10 billion. This is a research result, not a supported Python API limit. Har-Peled's adapted algorithm remains faster in equal-thread native comparisons.

The earlier native research implementation achieved substantial improvements for disk counting on an Intel Core i5-12450H and an RTX 3050 Laptop GPU. Those standalone native kernels are **not** the Python tensor backend shipped here. Their reported timings should not be treated as package benchmarks.

To measure this package on your machine:

```sh
python examples/benchmark_disk.py
```

The benchmark checks exact results, warms up each backend and reports median latency and raw samples. See [research notes](docs/research.md) for the distinction between counting points and evaluating them individually. No world-record or original-mathematics claim is made.

## Documentation

- [Installation and troubleshooting](docs/installation.md)
- [API reference](docs/api.md)
- [Mathematical methods](docs/methods.md)
- [Architecture](docs/architecture.md)
- [Research and reproducibility](docs/research.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Development

```sh
python -m pip install -e .
python -m unittest discover -s tests -v
```

Optional backend tests skip when their dependencies or devices are unavailable. See [contributing](CONTRIBUTING.md) for the test matrix.

## License

MIT for the software. See [LICENSE](LICENSE). The research manuscript is distributed separately under its own terms.
