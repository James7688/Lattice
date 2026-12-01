"""Count integer points in an axis-aligned ellipse."""
from lattice_lab import count_ellipse

if __name__ == "__main__":
    print(count_ellipse(3, 2))
    print(count_ellipse(1_000, 500))
