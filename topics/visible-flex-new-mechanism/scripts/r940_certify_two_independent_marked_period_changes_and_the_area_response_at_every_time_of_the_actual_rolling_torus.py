"""Directed non-isothermic patches and the three global normal responses on every time slice of a true physical torus."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import hashlib,json
import numpy as np
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from corrected_crossover_window import AUDIT,AUDIT_RUN,AUDIT_ZIP
from attained_conformal_window import PARTIAL,PARENT,ARCHIVE
OUT='directed_local_isothermic_defect_and_three_independent_global_loads_on_each_true_time_of_the_rolling_torus.json'
SITES=((9,13),(33,21),(72,69),(3,70),(55,89),(79,38),(14,80),(53,51),(29,64),(68,8),(82,56),(38,33))
class Iv:
    __slots__=('a','b')
    def __init__(self,a,b=None):self.a=int(a);self.b=int(a if b is None else b)
    def __add__(x,y):
        if isinstance(y,Iv):return Iv(x.a+y.a,x.b+y.b)
        return Iv(x.a+y,x.b+y)
    __radd__=__add__
    def __neg__(x):return Iv(-x.b,-x.a)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if isinstance(y,Iv):
            c=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b);return Iv(min(c),max(c))
        return Iv(min(x.a*y,x.b*y),max(x.a*y,x.b*y))
    __rmul__=__mul__
    def away_from_zero(x):return x.a>0 or x.b<0

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def mul(a,b):
    v,x,y,xx,xy,yy=a;w,p,q,pp,pq,qq=b
    return (v*w,x*w+v*p,y*w+v*q,xx*w+2*x*p+v*pp,
            xy*w+x*q+y*p+v*pq,yy*w+2*y*q+v*qq)
def dx(a):return (a[1],a[3],a[4],0,0,0)
def dy(a):return (a[2],a[4],a[5],0,0,0)
def dot(a,b):return plus(plus(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
DIFF=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
PAIRS=tuple((a,b) for a in range(5) for b in range(5-a))
def invariant(G):
    def vector(a,b):return [tuple(G[a+i,b+j][c] for i,j in DIFF) for c in range(3)]
    X,Y=vector(1,0),vector(0,1)
    n=[minus(mul(X[(i+1)%3],Y[(i+2)%3]),mul(X[(i+2)%3],Y[(i+1)%3])) for i in range(3)]
    A,B,C=dot(X,X),dot(X,Y),dot(Y,Y)
    D=minus(mul(A,C),mul(B,B))
    L,M,N=dot(n,vector(2,0)),dot(n,vector(1,1)),dot(n,vector(0,2))
    h=minus(plus(mul(A,N),mul(C,L)),scale(mul(B,M),2))
    qa=minus(scale(mul(D,L),2),mul(h,A));qb=minus(scale(mul(D,M),2),mul(h,B));qc=minus(scale(mul(D,N),2),mul(h,C))
    V=scale(mul(D,minus(mul(qa,qc),mul(qb,qb))),2)
    U=[]
    for deriv in (dx,dy):U.append(minus(scale(mul(D,deriv(h)),2),scale(mul(h,deriv(D)),3)))
    t=minus(mul(qc,U[0]),mul(qb,U[1]))
    s=minus(mul(qa,U[1]),mul(qb,U[0]))
    w=plus(mul(A,t),mul(B,s));z=plus(mul(B,t),mul(C,s))
    return V[0]*(z[1]-w[2])-z[0]*V[1]+w[0]*V[2],V[0]

def weights(n):
    # 3840 times a directional cardinal derivative at coordinate 1/2.
    return [3840//(2**(5-n)*factorial(5-n))*sum((-1)**j*comb(6,j)*(1+2*(3-a-j))**(5-n)
            for j in range(7) if 1+2*(3-a-j)>0) for a in range(-2,4)]
def jets(K,site):
    i,j=site;n,m=K.shape[1:3]
    local=np.array([K[:,(i+a)%n,(j+b)%m] for a in range(-2,4) for b in range(-2,4)],dtype=object)
    W=np.array([[x*y for x in weights(a) for y in weights(b)] for a,b in PAIRS],dtype=object)
    return (W@local.reshape(36,-1)).reshape(15,len(K),3).transpose(1,0,2)
def domain(a,b,l,u,den):
    out={}
    for j,k in enumerate(PAIRS):
        aa=[int(x)*den+(int(y)-int(x))*l for x,y in zip(a[j],b[j])]
        bb=[int(x)*den+(int(y)-int(x))*u for x,y in zip(a[j],b[j])]
        out[k]=[Iv(min(x,y),max(x,y)) for x,y in zip(aa,bb)]
    return out
def check(K):
    if sum(weights(0))!=3840 or any(sum(weights(j)) for j in range(1,5)):raise ArithmeticError('wrong cardinal derivative convention')
    bank=[jets(K,s) for s in SITES]
    out=[];remaining=[];used=np.zeros(len(bank),dtype=int)
    for k in range(len(K)-1):
        found=[]
        def scan(a,b,d,priority):
            order=[priority]+[j for j in range(len(bank)) if j!=priority]
            for j in order:
                data=bank[j];numerator,denominator=invariant(domain(data[k],data[k+1],a,b,d))
                if numerator.away_from_zero() and denominator.away_from_zero():
                    bound=F(min(abs(numerator.a),abs(numerator.b)),max(abs(denominator.a),abs(denominator.b))**2)
                    found.append([a,b,d,j,str(bound)]);used[j]+=1;return j
            if d>=64:
                remaining.append([k,a,b,d]);return priority
            l=scan(2*a,a+b,2*d,priority);return scan(a+b,2*b,2*d,l)
        scan(0,1,1,int(used.argmax()));out.append(found)
        if k%25==0:print('physical time interval with independent marked period and area responses',k,len(found),len(remaining),flush=True)
    return out,remaining

def check_model():
    # Rational graph jets, including the exact cylindrical-patch zero.
    g={(a,b):[0,0,0] for a,b in PAIRS};g[1,0]=[1,0,0];g[0,1]=[0,1,0];g[2,0]=[0,0,2]
    j,v=invariant(g)
    if j or not v:raise ArithmeticError('a nonumbilic cylinder patch should be isothermic')
    g[1,3]=[0,0,6]
    j,v=invariant(g)
    if (j,v)!=(-384,-8):raise ArithmeticError(('wrong exact polynomial graph curvature differential',j,v))
    return int(j),int(v)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);proof=json.loads((p/AUDIT).read_text());raw=json.loads((p/REPORT).read_text())
    ref=json.loads((p/PARTIAL).read_text())
    if (ref['source'],ref['zip'],ref['selected'])!=(RUN,HASH,raw['selected']) or (proof['source'],proof['archive'],proof['choice'])!=(PARENT,ARCHIVE,raw['selected']) or not proof['finished'] or proof['remaining'] or proof['total_positive']!=271127410 or proof['tolerance']!=[345,1024]:raise ValueError('incorrect parent metric cover')
    row=raw['trials'][raw['selected']]
    if not raw['finished'] or raw['selected']<0 or not row['ep']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('incomplete physical parent')
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if K.shape!=(436,97,101,3) or int(z['choice'])!=raw['selected'] or sha!=str(z['world_sha256'].item()):raise ValueError('different physical controls')
    model=check_model();mat,res=check(K)
    counts=sum(map(len,mat));out=dict(finished=True,source=RUN,archive=HASH,full_metric_source=AUDIT_RUN,full_metric_archive=AUDIT_ZIP,world_sha256=sha,model=model,material_tiles=SITES,time=mat,residual=res,covered_slabs=sum(bool(v) and sum(F(b-a,d) for a,b,d,_,_ in v)==1 for v in mat),positive_windows=counts)
    (o/OUT).write_text(json.dumps(out));print('whole time periods and area shape rank',out['covered_slabs'],counts,len(res),model,sha,flush=True)
if __name__=='__main__':main()
