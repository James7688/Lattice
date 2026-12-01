# Architecture

The installed package lives in `src/lattice_lab`. Research executables and data are deliberately kept outside it.

| Module | Responsibility |
| --- | --- |
| `api.py` | Public disk API and backend selection |
| `_geometry.py` | Fixed-width input validation and symmetry identities |
| `certified.py` | Exact affine bounds, floor sums and recursive refinement |
| `ellipse.py` | Two bounded-curvature quadrant sums and overlap correction |
| `_numpy.py` | Optional batched CPU integer arithmetic |
| `_cuda.py` | Optional PyTorch CUDA tensor arithmetic |
| `cli.py` | Disk command-line interface |

For a change to the mathematics, first add an independent exact reference test. Keep the public functions separate from backend internals. Do not relax fixed-width limits without checking every intermediate operation. The research programs in `research/` have their own build and timing procedures and do not change the installed package API.
