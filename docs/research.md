# Research and reproducibility

Lattice Lab is a scientific software project for exact disk and ellipse lattice counting. The underlying problem is a classical one; symmetry and finite differences are established techniques. Our experiments compared several ways of evaluating this particular count, including adaptive affine certificates and native CPU/GPU implementations.

The earlier manuscript recorded a native geometric classification experiment and optimized native CUDA disk-counting experiments on an RTX 3050 Laptop GPU. Those measurements used different executables from this release and cannot be advertised as Python package throughput. In particular, counting a region without visiting each point does not mean that each point was evaluated.

The [research companion](../research/README.md) contains revision 1.7 source and data, including ten-trial native comparisons with equal thread counts. Har-Peled’s adapted method was faster than Lattice in those comparisons. The separate manuscript and original Windows archive require review before publication.

## Reproduce the package results

Run `python -m unittest discover -s tests -v` and `python examples/benchmark_disk.py`. The latter reports raw timing samples and verifies every result against the integer scalar method. Save its JSON output with the interpreter, dependency versions and hardware details when comparing systems.

Report exact methods, inputs, elapsed time, warm-ups and repetition counts. Prefer median and range over a single fastest trial. Compare equivalent workloads on the same hardware. Do not extrapolate geometric rates to unrelated algorithms.

## References

- Gauss circle problem: https://mathworld.wolfram.com/GausssCircleProblem.html
- Python integer square root: https://docs.python.org/3/library/math.html#math.isqrt
- NumPy: https://numpy.org/doc/
- PyTorch CUDA semantics: https://pytorch.org/docs/stable/notes/cuda.html

These background resources explain established concepts. They do not establish that the present method is novel or record-setting.
