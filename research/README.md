# Research companion — manuscript revision 1.7

The package and the research experiments are separate deliverables. This directory preserves source and data for the Python and native geometric counting experiments. Revision 1.7 is the manuscript version, not the Python package version.

- `revision16/`: Python certificate and discrete-hull comparison, ellipse experiments, and raw data. Run `python bench.py` in a fresh copy of this directory.
- `revision17/`: C++17 certificate and Har-Peled adaptation, single- and four-thread comparisons, widened arithmetic, raw timing CSVs, and [reproduction instructions](revision17/REPRODUCE.md).
- `historical/`: available earlier evidence and the retained CUDA disk-counting source. See [build notes](native_build_example.txt).
- `figures/`: manuscript scaling and certificate figures.

The 10-billion-radius count was verified by two native methods; timings at that radius are single exploratory runs. The native experiments are not exposed as Python backends. The equal-thread Har-Peled adaptation was faster than Lattice on the tested C++ configurations. Mathematical priority and independent replication are unresolved.

The original Windows archive (24 files) remains on the research laptop. Review its files and metadata before adding it to the public repository. It is not included in this update. The available historical transcripts are excerpts, not all original raw logs.

The full manuscript is distributed separately; add its public DOI link here after publication. Do not assume the manuscript has the same license as the software. This update does not publish it or claim peer review. ChatGPT assisted with mathematical exploration, coding, experiments, analysis and manuscript preparation.

The native C++ source and historical CUDA kernel are preserved in their recorded form for reproducibility. Their compact style is not a template for production package code. `SHA256SUMS.txt` fingerprints the copied evidence files in this directory.
