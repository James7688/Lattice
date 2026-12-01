# Changelog

## 0.3.0 — 2026-12-01 (prepared update)

- Add `count_ellipse(a, b)` with dependency-free exact arithmetic.
- Extend the explicit certified disk backend to radius 100 million; retain the existing fixed-width limits.
- Add ellipse and large-disk correctness tests.
- Include revision 1.7 research code, data, figures and replication instructions.
- Add citation metadata and developer architecture notes.
- Native C++ and CUDA research programs remain standalone; no new native Python bindings are claimed.

## 0.2.0 — 2026-12-01

- Add the `count` API, command-line interface and JSON output.
- Make CPU-only installation independent of third-party packages.
- Keep NumPy and CUDA-enabled PyTorch as optional backends.
- Include the certified-block research method as an experimental backend.
- Add independent correctness tests, CLI tests, documentation and a cross-platform CI configuration.
- Package as a portable pure-Python wheel. Native research executables are not part of this release.
