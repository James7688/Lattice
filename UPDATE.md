# Update an existing GitHub repository

This folder is a complete replacement snapshot of the original package plus the available research materials. It does not contain `.git` history. Clone the repository into a dedicated folder, then copy this folder's contents (including `.github` and `.gitignore`) into that clone. Do not run Git commands from your Windows user directory.

Inspect `git status --short` and `git diff` before staging. Keep your existing `.git` directory. Run the test suite using `python -m pip install .` and `python -m unittest discover -s tests -v`. Only stage intended project files. Review licensing and citation attribution before pushing. Add a Zenodo DOI when one exists; no DOI was invented here. The unpublished manuscript and the separate laptop-only archive are excluded; review and add them separately if desired.

Suggested commit: `Update Lattice Lab to v0.3.0 and add research v1.7`. Tag a release only after the desired CI checks pass.
