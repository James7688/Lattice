"""A minimal geometry example."""
from lattice_lab import count

for radius in (0, 10, 100, 1000):
    print(f"radius {radius}: {count(radius):,} lattice points")
