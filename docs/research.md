# Research and reproducibility

Lattice Lab is a research prototype for exact disk lattice counting. The underlying problem is a classical one; symmetry and finite differences are established techniques. Our experiments compared several ways of evaluating this particular count, including adaptive affine certificates and native CPU/GPU implementations.

The earlier manuscript recorded a native geometric classification experiment and optimized native CUDA disk-counting experiments on an RTX 3050 Laptop GPU. Those measurements used different executables from this release and cannot be advertised as Python package throughput. In particular, counting a region without visiting each point does not mean that each point was evaluated.

The full private research manuscript and hardware logs should be reviewed for machine-specific paths and publication permissions before they are added to a public repository. They are not bundled automatically.

## Reproduce the package results

Run `python -m unittest discover -s tests -v` and `python examples/benchmark_disk.py`. The latter reports raw timing samples and verifies every result against the integer scalar method. Save its JSON output with the interpreter, dependency versions and hardware details when comparing systems.

Report exact methods, inputs, elapsed time, warm-ups and repetition counts. Prefer median and range over a single fastest trial. Compare equivalent workloads on the same hardware. Do not extrapolate geometric rates to unrelated algorithms.

## References

- Gauss circle problem: https://mathworld.wolfram.com/GausssCircleProblem.html
- Python integer square root: https://docs.python.org/3/library/math.html#math.isqrt
- NumPy: https://numpy.org/doc/
- PyTorch CUDA semantics: https://pytorch.org/docs/stable/notes/cuda.html

These background resources explain established concepts. They do not establish that the present method is novel or record-setting.
