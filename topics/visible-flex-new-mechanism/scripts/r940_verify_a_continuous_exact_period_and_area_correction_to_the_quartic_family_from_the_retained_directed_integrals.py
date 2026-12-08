"""Derive exact contraction radii and all-time period solutions from complete outward interval integrals."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from quarticproof import inverse
from math import comb
import json
class B:
    def __init__(self,lo,hi=None):
        self.lo=F(lo);self.hi=self.lo if hi is None else F(hi)
        assert self.lo<=self.hi
    def __add__(x,y):
        if not isinstance(y,B):y=B(y)
        return B(x.lo+y.lo,x.hi+y.hi)
    __radd__=__add__
    def __neg__(x):return B(-x.hi,-x.lo)
    def __sub__(x,y):return x+-y
    def __mul__(x,y):
        if not isinstance(y,B):y=B(y)
        w=[a*b for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
        return B(min(w),max(w))
    __rmul__=__mul__
    def maxabs(x):return max(-x.lo,x.hi)
    def minabs(x):return max(x.lo,-x.hi,F(0))
def plusroot(q):
    q=F(q);assert q>=0
    return F(isqrt((q.numerator<<144)//q.denominator)+1,1<<72) if q else F(0)
def band(v,e):return v+B(-e,e)
def split(x):
    a=x[:];l=[];r=[]
    while a:
        l.append(a[0]);r.append(a[-1]);a=[(b+c)*F(1,2) for b,c in zip(a,a[1:])]
    return l,r[::-1]
def trial(m):
    e=[max(F(0),v.hi) for v in m[9:11]]
    V=[m[0].hi,m[2].hi]
    assert min(V)>0
    # H=V-E where E is the nonnegative corrector energy matrix.
    h=[B(m[0].lo-e[0],m[0].hi),band(m[1],plusroot(e[0]*e[1]))]
    J=[[band(m[3+3*k+i],2*(plusroot(e[0]*V[i])+plusroot(V[0]*e[i])+plusroot(e[0]*e[i]))) for k in range(2)] for i in range(2)]
    return h,J,V
def price(m,h0):
    h,J,V=trial(m)
    det=(J[0][0]*J[1][1]-J[0][1]*J[1][0]).minabs()
    if not det:return None
    nu=plusroot(sum(v.maxabs()**2 for row in J for v in row))/det
    eta=plusroot(sum((a-b).maxabs()**2 for a,b in zip(h,h0)))
    R=2*nu*eta;a=plusroot(5)*R
    if a>=1:return None
    L=65*(1+a)/(1-a)**3*plusroot(V[0]**2+V[0]*V[1]);q=nu*L*R
    return nu,eta,R,q
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);table={}
    for f in p.glob('quartic-period-integrals-*.txt'):
        for line in f.read_text().splitlines():
            z=line.split();j=int(z[0]);assert j not in table and len(z)==136
            vals=[B(F(float(z[k])),F(float(z[k+1]))) for k in range(4,len(z),2)]
            table[j]=[vals[i*11:i*11+11] for i in range(6)]
    assert sorted(table)==list(range(75));h0=trial(table[0][0])[0]
    bs=inverse([[comb(4,k)*F(u,4)**k*(1-F(u,4))**(4-k) for k in range(5)] for u in range(5)])
    ok=[];pending=[]
    for j,val in sorted(table.items()):
        coeff=[[sum((r[k]*val[k][i] for k in range(5)),B(0)) for r in bs] for i in range(11)]
        def check(C,u,dep):
            m=[band(B(min(b.lo for b in a),max(b.hi for b in a)),val[5][i].maxabs()) for i,a in enumerate(C)]
            q=price(m,h0)
            if q is not None and q[-1]<1:ok.append([j,u,dep,*map(float,q)]);return
            if dep==5:pending.append([j,u,dep,*map(float,q or ())]);return
            z=list(map(split,C));check([x[0] for x in z],2*u,dep+1);check([x[1] for x in z],2*u+1,dep+1)
        check(coeff,0,0)
    report=dict(slabs=len(table),accepted=len(ok),unresolved=len(pending),distinct_pending_slabs=len(set(row[0] for row in pending)),
                maximum_accepted_radius=max((r[-2] for r in ok),default=None),maximum_accepted_contraction=max((r[-1] for r in ok),default=None),
                maximum_trial_energy_time_remainder=max(float(tab[5][k].hi) for tab in table.values() for k in (0,1,2)),
                maximum_flux_gap_time_remainder=max(float(tab[5][k].hi) for tab in table.values() for k in (9,10)))
    print('actual uniform affine Newton correction for all marked harmonic periods',report,flush=True)
    (o/'every-physical-time-period-newton-ball-and-remaining-addresses.json').write_text(json.dumps([report,ok,pending]))
if __name__=='__main__':main()
