"""Disk-specialized continued-fraction hull tracing, after Har-Peled (1998), §3.2.
Uses exact integer quadratic intersections instead of a real-arithmetic oracle.
"""
from math import isqrt, gcd


def edge(p, r):
    """Clockwise-most feasible primitive direction (right/down quadrant)."""
    px, py = p
    def inside(v):
        x,y=v
        return (px+x)**2+(py-y)**2<=r*r
    def ray(u,v):
        x,y=px+u[0],py-u[1]
        dx,dy=v[0],-v[1]
        a=dx*dx+dy*dy
        b=x*dx+y*dy
        c=x*x+y*y-r*r
        disc=b*b-a*c
        if disc<0:return None
        root=isqrt(disc)
        upper=(-b+root)//a
        # If upper < 0, even continuous intersection is behind ray origin.
        if upper<0:return None
        lower=(-b-root-(root*root!=disc))//a
        return max(0,lower),upper
    def add(u,v,k):return u[0]+k*v[0],u[1]+k*v[1]
    u,v=(1,0),(0,1)
    if inside(u):return u
    best=None
    for i in range(128):
        hit=ray(u,v)
        if hit is None:break
        lo,hi=hit
        k=hi if i%2 else lo
        if i%2:
            if k==0:break
            candidate=add(u,v,k)
        else:
            candidate=add(u,v,k+1)
            if k>0 and inside(add(u,v,k)): candidate=add(u,v,k)
        if inside(candidate) and (best is None or candidate[1]*best[0]<best[1]*candidate[0]):best=candidate
        if k==0 and i>0:break
        u,v=v,add(u,v,k)
    if best is None:raise ArithmeticError(f'no edge at {p}, r={r}')
    return best


def hull_count(r):
    if r==0:return 1,0
    p=(0,r); area2=boundary=edges=0
    while p!=(r,0):
        dx,dy=edge(p,r)
        a=dx*dx+dy*dy;b=p[0]*dx-p[1]*dy;c=p[0]**2+p[1]**2-r*r
        k=(-b+isqrt(b*b-a*c))//a
        if k<1:raise ArithmeticError('nonpositive edge length')
        q=(p[0]+k*dx,p[1]-k*dy)
        if q[0]>r or q[1]<0:raise ArithmeticError(f'escaped quadrant {p} {q}')
        area2+=p[1]*q[0]-p[0]*q[1]
        boundary+=gcd(q[0]-p[0],p[1]-q[1]);edges+=1;p=q
    # Four reflected quadrants, Pick's theorem: count = area + B/2 + 1.
    return 2*area2+2*boundary+1,4*edges

if __name__=='__main__':
    for r in range(1001):
        got=hull_count(r)[0]
        want=1+4*r+4*sum(isqrt(r*r-x*x) for x in range(1,r+1))
        assert got==want,(r,got,want)
    print('1001 radii passed')
