"""Compare disk and ellipse methods, recording raw timing samples."""
import json,platform,random,statistics,time
from pathlib import Path
from certificates import disk_certified,disk_reference,ellipse_certified,ellipse_reference
from hull_disk import hull_count

def main():
    rng=random.Random(20261201)
    for r in list(range(1001))+[rng.randrange(1001,100000) for _ in range(20)]:
        ref=disk_reference(r)
        assert hull_count(r)[0]==disk_certified(r)[0]==ref,r
    for a in range(1,26):
        for b in range(1,26):
            ref=ellipse_reference(a,b)
            direct=sum(b*b*x*x+a*a*y*y<=a*a*b*b for x in range(-a,a+1) for y in range(-b,b+1))
            assert ellipse_certified(a,b)[0]==ref==direct,(a,b)
    for _ in range(100):
        a,b=rng.randrange(1,10001),rng.randrange(1,10001)
        assert ellipse_certified(a,b)[0]==ellipse_reference(a,b),(a,b)
    print('1021 disk cases; 725 ellipse cases passed',flush=True)
    out={'python':platform.python_version(),'platform':platform.system(),'machine':platform.machine(),'disk_tests':1021,'ellipse_tests':725,'disk':[],'ellipse':[]}
    def save():Path(__file__).with_name('results16.json').write_text(json.dumps(out,indent=2)+'\n')
    save()
    for r in (10000,100000,1000000,10000000,30000000,100000000):
        methods={'certified':lambda:disk_certified(r),'hull':lambda:hull_count(r)}
        if r<=10000000:methods['reference']=lambda:(disk_reference(r),None)
        results={k:[] for k in methods};details={};counts={};names=list(methods)
        for t in range(3 if r<=1000000 else 1):
            for k in names[t%len(names):]+names[:t%len(names)]:
                start=time.perf_counter();result,detail=methods[k]();elapsed=time.perf_counter()-start
                results[k].append(elapsed);details[k]=detail;counts[k]=result
            assert len(set(counts.values()))==1,(r,counts)
        row=dict(radius=r,count=next(iter(counts.values())),seconds=results,median_seconds={k:statistics.median(v) for k,v in results.items()},details=details)
        out['disk'].append(row);save();print(json.dumps(row),flush=True)
    for a,b in [(10000,5000),(100000,50000),(1000000,500000),(1000000,100000),(5000000,2500000)]:
        results={'certificate':[],'reference':[]};stats=None
        for t in range(3 if a<=100000 else 1):
            order=['certificate','reference'] if t%2==0 else ['reference','certificate']
            for k in order:
                start=time.perf_counter()
                if k=='certificate':c,stats=ellipse_certified(a,b)
                else:ref=ellipse_reference(a,b)
                results[k].append(time.perf_counter()-start)
            assert c==ref
        row=dict(a=a,b=b,count=c,seconds=results,median_seconds={k:statistics.median(v) for k,v in results.items()},certificate_stats=stats)
        out['ellipse'].append(row);save();print(json.dumps(row),flush=True)
if __name__=='__main__':main()
