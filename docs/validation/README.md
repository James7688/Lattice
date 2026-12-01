# Release validation

These files contain actual test output from the Linux release build on 1 December 2026 (Python 3.13.5). `clean-install.txt` was produced after installing the built wheel into a fresh virtual environment without runtime dependencies. `optional-backends.txt` was produced from the same package source with NumPy and CPU PyTorch available. The physical CUDA test was skipped; the CPU tensor computations and explicit unavailable-device behavior ran before that skip.

The benchmark JSON records the package's own measurements on the Linux build environment, not the earlier native laptop experiments. Results may vary. Windows and macOS package execution has not been independently verified; the checked-in CI workflow is intended to do that after publication.
