# Lattice Lab v0.3.0

Adds exact axis-aligned ellipse counting and an extended dependency-free certified disk backend. The release also includes the research companion for manuscript revision 1.7, with native C++ comparisons, earlier CUDA research, raw measurements and reproduction instructions.

The Python API supports disk radii up to 100 million with the explicit certified backend and up to 30 million with other backends. Ellipse semiaxes may be up to 5 million. The 10-billion-radius native result is not a Python package guarantee. The native GPU kernels are standalone research programs, not the optional PyTorch backend.

Linux validation is included. Windows, macOS and physical CUDA package verification remain outstanding. Mathematical novelty and independent replication have not been established.
