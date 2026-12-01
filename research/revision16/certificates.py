"""Exact affine certificates for centered disks and axis-aligned ellipses."""
from math import isqrt


def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m) over 0 <= i < n."""
    total = 0
    while True:
        q, a = divmod(a, m)
        total += q*n*(n-1)//2
        q, b = divmod(b, m)
        total += q*n
        endpoint = a*n+b
        if endpoint < m:
            return total
        n, b = divmod(endpoint, m)
        m, a = a, m


def cube_root(n):
    k = max(1, int(n**(1/3)))
    while (k+1)**3 <= n:
        k += 1
    while k**3 > n:
        k -= 1
    return max(1, k)


def prefix_heights(a, b, disk_precision=False):
    """Sum floor(b*sqrt(1-(x/a)^2)) up to floor(a/sqrt(2))."""
    d = isqrt(a*a//2)
    scale = a if disk_precision else a*a
    visits = accepted = leaves = 0
    def scaled(x):
        if disk_precision:
            return isqrt((a*a-x*x)*a*a)
        return isqrt(b*b*(a*a-x*x)*a*a)
    def block(left, right):
        nonlocal visits, accepted, leaves
        visits += 1
        span = right-left
        if not span:
            leaves += 1
            return isqrt(b*b*(a*a-left*left)//(a*a))
        low, high = scaled(left), scaled(right)
        m = scale*span
        slope = high-low
        lower = floor_sum(span+1,m,slope,low*span)
        # |f''| <= 3*b/a^2; add a quantization unit and a safe chord-error bound.
        pad = 1 + (scale*b*span*span+a*a-1)//(a*a)
        upper = floor_sum(span+1,m,slope,(low+pad)*span)
        if lower == upper:
            accepted += 1
            return lower
        mid = (left+right)//2
        return block(left,mid)+block(mid+1,right)
    width = cube_root(a)
    total = sum(block(start,min(start+width-1,d)) for start in range(1,d+1,width))
    return total,d,(visits,accepted,leaves)


def disk_certified(r):
    if not r:
        return 1,(0,0,0)
    s,d,stats = prefix_heights(r,r,True)
    return 1+4*r+4*d+8*(s-d*(d+1)//2),stats


def ellipse_certified(a,b):
    if min(a,b)<=0:
        raise ValueError('positive integer semiaxes required')
    sx,dx,cx=prefix_heights(a,b)
    sy,dy,cy=prefix_heights(b,a)
    return 1+2*a+2*b+4*(sx+sy-dx*dy),tuple(x+y for x,y in zip(cx,cy))


def ellipse_reference(a,b):
    return 1+2*a+2*b+4*sum(isqrt(b*b*(a*a-x*x)//(a*a)) for x in range(1,a+1))


def disk_reference(r):
    return 1+4*r+4*sum(isqrt(r*r-x*x) for x in range(1,r+1))
