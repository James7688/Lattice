"""Compare exact disk-counting methods on a bounded, reproducible workload."""
import argparse
import json
import platform
import statistics
import time
from lattice_lab import count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cuda", action="store_true", help="also test the optional CUDA backend")
    args = parser.parse_args()
    rows = []
    for radius in (1_000, 10_000, 100_000):
        expected = count(radius, backend="scalar")
        methods = ["scalar", "auto", "certified"] + (["cuda"] if args.cuda else [])
        for backend in methods:
            assert count(radius, backend=backend) == expected  # warm-up
            samples = []
            for _ in range(5):
                start = time.perf_counter()
                value = count(radius, backend=backend)
                samples.append(time.perf_counter() - start)
                if value != expected:
                    raise RuntimeError("backend disagrees with exact reference")
            rows.append({"radius": radius, "backend": backend, "count": expected,
                         "median_seconds": statistics.median(samples), "samples": samples})
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(), "results": rows}, indent=2))


if __name__ == "__main__":
    main()
