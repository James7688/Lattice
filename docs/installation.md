# Installation

Use Python 3.10 or newer. The portable Python source can be installed directly on all three operating systems. If a release bundle provides a `py3-none-any` wheel, that wheel is also portable. No platform-specific executable is needed for CPU counting.

## Windows

From PowerShell in the extracted release folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .\dist\lattice_lab-0.3.0-py3-none-any.whl
.\.venv\Scripts\python.exe -m lattice_lab 10
```

Use a different installed Python 3.10+ version if necessary. You do not need to activate the environment.

## Linux and macOS

```sh
python3 -m venv .venv
.venv/bin/python -m pip install dist/lattice_lab-0.3.0-py3-none-any.whl
.venv/bin/python -m lattice_lab 10
```

The output should be `317`. Linux distributions that ship `venv` separately may require installation through their normal package manager.

For this repository update, install from the source folder: replace the wheel path with `.`. The separately supplied wheel can be installed by specifying its actual path.

## Optional NumPy backend

Using the Python interpreter in the new environment, install `numpy` with `-m pip install numpy`. The default backend will use it automatically.

## Optional CUDA backend

Install a CUDA-enabled PyTorch build appropriate for your NVIDIA GPU, driver and operating system using the official [PyTorch installation selector](https://pytorch.org/get-started/locally/). This backend is intended for Windows and Linux. macOS uses the CPU backends; Apple Metal/MPS is not implemented.

Check the installation:

```sh
python -c "import torch; print(torch.cuda.is_available())"
python -m lattice_lab 100000 --backend cuda
```

The first command must print `True`. Run both commands with the same interpreter used to install Lattice Lab and PyTorch. The release bundles do not include PyTorch, CUDA drivers or the NVIDIA toolkit.

## Troubleshooting

- `No module named lattice_lab`: install into the interpreter you're actually running.
- `CUDA is unavailable`: use `--backend auto` or install a compatible CUDA-enabled PyTorch build.
- `NumPy backend requires ...`: install NumPy or choose the scalar backend.
- `radius must be ...`: provide an integer in the documented range.

A clean CPU environment needs no third-party runtime dependencies. The wheel is portable, but this update was locally tested on Linux. Windows, macOS and physical CUDA still require package-level validation; the GitHub Actions matrix is configured but has not been run for this update.
