"""Independent exact disk-count reference (Python 3.10+)."""
from math import isqrt

EXPECTED = {
    0: 1,
    1: 5,
    10: 317,
    512: 823473,
    2048: 13176729,
    4096: 52706921,
    100000: 31415925457,
    1000000: 3141592649625,
    5000000: 78539816333093,
    30000000: 2827433388217293,
}


def count_disk(radius):
    return 1 + 4 * radius + 4 * sum(
        isqrt(radius * radius - x * x)
        for x in range(1, radius + 1)
    )


if __name__ == '__main__':
    for radius, expected in EXPECTED.items():
        actual = count_disk(radius)
        if actual != expected:
            raise AssertionError((radius, actual, expected))
        print(radius, actual)
    print('All ten exact counts agree.')
