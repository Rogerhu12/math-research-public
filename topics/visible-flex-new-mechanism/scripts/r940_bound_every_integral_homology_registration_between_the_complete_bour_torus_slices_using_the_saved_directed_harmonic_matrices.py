"""Use the previously enclosed full physical energy matrices to test every integral change of period basis."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,isqrt
import json
import itertools

def rational(s):
    # The original endpoints were printed with sufficient digits to recover the exact IEEE values.
    return F.from_float(float(s))

class Matrix:
    def __init__(self,line):
        f=line.split()
        self.t=int(f[1]);at=f.index('V')+1
        a=list(map(rational,f[at:at+6]))
        self.v=[a[0:2],a[2:4],a[4:6]]
        at=f.index('detV')+1;self.det=rational(f[at+1])
        self.trace=a[1]+a[5]
    def interval(self,x,y):
        a,b,c=self.v;k=2*x*y
        return (a[0]*x*x+b[int(k<0)]*k+c[0]*y*y)/self.det,a[1]*x*x+b[int(k>=0)]*k+c[1]*y*y

def compare(a,b):
    cutoff=F(11,10)
    lim=[]
    col=[]
    for i in range(2):
        h=a.v[2*i][1]*b.trace*cutoff
        n=isqrt(h.numerator//h.denominator);lim.append(n)
        # If H_b(M e_i) > cutoff H_a(e_i), the distortion bound is already exceeded.
        col.append([(x,y) for x in range(-n,n+1) for y in range(-n,n+1)
                    if gcd(abs(x),abs(y))==1 and b.interval(x,y)[0]<=cutoff*a.v[2*i][1]])
    ds=[(i,j) for i in range(0,32) for j in range(-31,32) if gcd(i,abs(j))==1 and (i or j>0)]
    vals=[a.interval(i,j) for i,j in ds];best=cutoff;who=None;admissible=0
    for (p,q),(r,s) in itertools.product(*col):
        if abs(p*s-q*r)!=1:continue
        admissible+=1;price=F(1);witness=None
        for (i,j),(al,ah) in zip(ds,vals):
            bl,bh=b.interval(p*i+r*j,q*i+s*j)
            v=max(al/bh,bl/ah)
            if v>price:price=v;witness=[i,j]
            if price>=best:break
        if price<best:best=price;who=[[p,r],[q,s],witness]
    # Distortion from a common epsilon bounds two-dimensional conductivity comparison by (1+epsilon)/(1-epsilon).
    lo=(best-1)/(best+1)
    return dict(phases=[a.t,b.t],integer_column_norm_cutoffs=lim,examined=admissible,
        minimum_ratio_fraction=str(best),epsilon_fraction=str(lo),ppm_down=int(10**9*lo)/1000,candidate=who)

def main():
    p=Path('previous/certified-full-torus-harmonic-response.txt')
    m=[Matrix(x) for x in p.read_text().splitlines() if x.startswith('slice ')]
    if sorted(x.t for x in m)!=[0,34,68]:raise ValueError([x.t for x in m])
    rows=[compare(m[i],m[j]) for i in range(3) for j in range(i+1,3)]
    print('all GL2Z comparisons from frozen whole torus spatial energies',rows,flush=True)
    o=Path('world');o.mkdir(exist_ok=True)
    (o/'all-integral-period-basis-torus-distortion.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':main()
