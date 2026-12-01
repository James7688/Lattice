# Contributing

Keep the implementations specific to integer disk geometry. Prefer names that describe mathematical quantities and short functions with clear invariants. Explain why an integer correction or bound is needed, rather than restating the next line of code.

Before opening a change, run the standard-library tests and repeat them with NumPy installed. If changing the CUDA backend, run the tensor tests on a real CUDA device as well. A skipped GPU test is not evidence of GPU correctness.

Include a failing test when fixing a numerical bug. For performance changes, compare exact results and keep raw timings. Please avoid comparing unlike workloads or claiming a world record without an independent comparison.
