"""Compare identifiable circle-center distances at phases zero and pi in ideal poses with stored binary coefficients."""
from fractions import Fraction as Q
from math import factorial
from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r912_displaced_circular_meridian_and_folded_sheet import TOP


def point(x):
    t=Q(float(x));return t,t
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def minus(a,b):return plus(a,neg(b))
def mul(a,b):
    c=[s*t for s in a for t in b];return min(c),max(c)
def square(a):return ((0 if a[0]*a[1]<=0 else min(t*t for t in a)),max(t*t for t in a))
def sc(a):
    def component(j):
        v=(Q(0),Q(0));p=(Q(1),Q(1))
        for k in range(31):
            if k%2==j:
                f=Q((-1)**((k-j)//2),factorial(k));v=plus(v,mul(p,(f,f)))
            p=mul(p,a)
        r=max(abs(a[0]),abs(a[1]))**31/factorial(31)
        return v[0]-r,v[1]+r
    return component(0),component(1)
def turn(v,n,a):
    c,s=sc(a);i=(n+1)%3;j=(n+2)%3;w=list(v)
    w[i]=minus(mul(c,v[i]),mul(s,v[j]));w[j]=plus(mul(s,v[i]),mul(c,v[j]));return w
def total(x,rounded):
    v=sum((Q(float(z)) for z in x),Q(0));r=Q(float(rounded));return min(v,r),max(v,r)


def mark_certificate(S):
    poses=[[] for _ in range(4)]
    for side,(hand,par,q) in enumerate(zip((1,-1),S.parent.sides,S.q,strict=True)):
        A=q[:S.basis.npose].reshape(-1,5);end=[total(col,col.sum()) for col in A.T]
        ang=total(par.q[:par.basis.n],par.angle_end)
        lift=total(par.q[par.basis.n:],par.lift_end)
        z=mul(point(hand),plus(point(TOP),lift))
        for x,y,index in MARKS:
            if (index==4)!=(side==1):continue
            base=turn([point(x),point(y),z],2,ang)
            for phase in (0,1):
                v=base if not phase else [neg(base[0]),neg(base[1]),base[2]]
                v=turn(turn(v,0,end[0]),1,end[1])
                poses[index-1].append([plus(u,t) for u,t in zip(v,end[2:],strict=True)])
    evidence=[]
    for j in range(3):
        def distance2(b):
            v=[square(minus(x,y)) for x,y in zip(poses[j][b],poses[3][b],strict=True)]
            return sum(t[0] for t in v),sum(t[1] for t in v)
        d=minus(distance2(1),distance2(0));scale=2**80
        brackets=[Q((d[0]*scale).__floor__(),scale),Q((d[1]*scale).__ceil__(),scale)]
        evidence.append(dict(upper=j+1,lower=4,squared_difference=list(map(str,brackets)),
                             nonzero=brackets[0]>0 or brackets[1]<0))
    return dict(records=evidence,ideal_mark_distances_differ=any(c['nonzero'] for c in evidence),
                implies_positive_delta_E_if_embedded_and_other_joins_piecewise_C21=True,
                quantitative_Hausdorff_lower=None,absolute_Hausdorff_upper='5/4096 + 3e-15')
