# Mathematical methods

Let `r` be a nonnegative integer, and let `h(x) = floor(sqrt(r*r - x*x))`.

The scalar method uses the origin, four axes, and four open quadrants:

```
N(r) = 1 + 4*r + 4*sum(h(x) for x in 1..r)
```

The octant method further separates the diagonals. With `d = isqrt(r*r // 2)`,

```
N(r) = 1 + 4*r + 4*d + 8*sum(h(x)-x for x in 1..d)
```

These expressions include boundary points. Both compute an exact count in linear arithmetic work, rather than visiting every grid point. The vector implementations correct floating-point estimates and require `y*y <= n < (y+1)*(y+1)` for each computed height. The 30-million fixed-width backend limit ensures that squares and sums fit signed 64-bit arithmetic. The explicit certified backend uses arbitrary-precision Python integers and has a separate 100-million limit.

## Certified blocks

On the first octant, the circle height is concave. For an integer interval of span `s`, approximate both endpoints from below to precision `1/r`. The chord between the lower approximations lies below the arc. The magnitude of the second derivative is at most `2*sqrt(2)/r < 3/r` there, so the difference between the exact chord and the arc is bounded by `3*s*s/(8*r)`. Adding `(1+s*s)/r` to the lower chord safely bounds the height above, including endpoint rounding.

Both rational lines can be summed using an exact Euclidean floor-sum recurrence. When their sums agree, the original integer-height sum must agree too. Otherwise the interval is split, eventually reaching exact single columns. This gives a terminating exact algorithm, not an approximation.

The experimental block size is the integer cube root of the radius. The research manuscript develops a sharper arithmetic-operation bound using lattice points in a thin annulus. That research bound is not presented as a wall-clock guarantee or a claim of novelty here.

## Ellipses

For positive integer semiaxes `a, b`, let `d_a = isqrt(a*a // 2)` and `S(a,b)` be the sum of integer heights for columns `1..d_a`. Use the same chord bounds on this interval, where the curvature magnitude is bounded by `3*b/a**2`. Applying the method in both coordinate directions covers the positive quadrant. The overlap is the `d_a` by `d_b` rectangle. Therefore the count is `1 + 2*a + 2*b + 4*(S(a,b) + S(b,a) - d_a*d_b)`. The fixed-aspect-ratio theorem in manuscript v1.7 assumes `a=A*t`, `b=B*t` for fixed positive integers `A,B`. It is not a uniform complexity claim for arbitrary aspect ratios. See the [research companion](../research/README.md).
