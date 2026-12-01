"""Command-line interface; no dependency is needed for the default command."""
import argparse
import json
from time import perf_counter

from . import __version__, count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count integer points inside a disk.")
    parser.add_argument("radius", type=int, help="nonnegative integer radius")
    parser.add_argument("--backend", default="auto", choices=("auto", "scalar", "numpy", "cuda", "certified"))
    parser.add_argument("--json", action="store_true", help="emit machine-readable output")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)
    try:
        start = perf_counter()
        result = count(args.radius, backend=args.backend)
        elapsed = perf_counter() - start
    except (ValueError, RuntimeError, ArithmeticError) as exc:
        parser.exit(2, f"lattice-lab: {exc}\n")
    if args.json:
        print(json.dumps({"radius": args.radius, "requested_backend": args.backend,
                          "count": result, "seconds": elapsed}))
    else:
        print(result)
    return 0
