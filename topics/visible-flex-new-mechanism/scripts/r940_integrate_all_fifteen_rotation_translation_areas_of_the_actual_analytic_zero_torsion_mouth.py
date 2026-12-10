"""Directed periodic moments of the actual constant-kg Frenet mouth at its torsion root."""
from itertools import combinations
from math import factorial
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb,acb,ctx
from r940_enclose_every_exposed_foot_and_the_complete_cusp_of_the_zero_torsion_analytic_single_seat_mouth import (
    comp,ex,hu,mag,lin,plusone,root,add,sub,mul,der,cross,summul,unit,quotient)
ctx.prec=170
pairs=list(combinations(range(6),2))
def moments(X,kg):
    D=[der(x) for x in X];D2=[der(x) for x in D];sp=root(summul(D,D));T=unit(D)
    C=cross(D,D2);B=unit(C);U=cross(B,T);kap=quotient(root(summul(C,C)),mul(sp,mul(sp,sp)))
    b=quotient([kg]+[arb(0)]*(len(kap)-1),kap);a=root(plusone(lin(mul(b,b),-1)))
    N=[sub(mul(b,y),mul(a,x)) for x,y in zip(U,B)];V=cross(N,T)
    k=mul(kap,a);m=quotient(summul([der(x) for x in N],V),sp)
    omega=[add(sub(mul(k,v),mul(m,t)),lin(n,kg)) for v,t,n in zip(V,T,N)]
    tr=[sub(t,h) for t,h in zip(T,cross(omega,X))];F=omega+tr
    return [lin(sub(mul(F[i],der(F[j])),mul(F[j],der(F[i]))),arb(1)/2) for i,j in pairs]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    q=np.load(f);kg=ex(q['geodesic_curvature']);lam=hu(arb('-1.6e-13'),arb('-1.4e-13'));N=cfg['nodes'];h=arb.pi()/N
    c=[[comp(x)+comp(y)*lam for x,y in zip(u,v)] for u,v in zip(q['base'],q['control'])]
    cs=[];L=[]
    for order in range(10):
        cc=[];rr=[]
        for axis in range(3):
            vals=[acb(0)]*N;val=arb(0)
            if order==0:vals[0]=c[0][axis];val=abs(c[0][axis])
            for j in range(1,len(c)):
                w=c[j][axis]*acb(0,j)**order*acb(0,j*h).exp();vals[j]=w;vals[-j]=w.conjugate()
                val+=2*abs(c[j][axis])*j**order
            rr.append(val.upper());cc.append([v.real*N for v in acb.dft(vals,inverse=True)])
        cs.append(cc);L.append(rr)
    mid=[arb(0) for _ in pairs];err=[arb(0) for _ in pairs]
    v=hu(-h,h);v2=hu(arb(0),h*h/2);v3=hu(-h**3/6,h**3/6)
    zmin=arb(100);zmax=arb(-100)
    for i in range(N):
        X=[];M=[]
        for axis in range(3):
            g=[cs[j][axis][i] for j in range(10)]
            X.append([(g[j]+v*g[j+1]+v2*g[j+2]+arb(0,h**3*L[j+3][axis]/6))/factorial(j) for j in range(7)])
            M.append([g[j]/factorial(j) for j in range(5)])
        zmin=min(zmin,X[2][0].lower());zmax=max(zmax,X[2][0].upper())
        mb=moments(M,kg);fb=moments(X,kg)
        for a,(s,t) in enumerate(zip(mb,fb)):
            mid[a]+=s[0];err[a]+=mag(t[2])*h*h/3
    vals={key:2*h*(m+arb(0,b.upper())) for key,m,b in zip(pairs,mid,err)}
    S=sum(vals[j,j+3] for j in range(3))/2;A=-vals[3,4]
    res=dict(scaled_by='1/J^2 with J=perimeter/(2*pi)',normalized_areas={str(k):str(e) for k,e in vals.items()},
             S=str(S),A=str(A),polar_floor=str(A/S) if S>0 else None,rim_z=[str(zmin),str(zmax)],
             upper_height_room={str(h):str(ex(h)*S-A) for h in cfg['heights']})
    (out/'analytic-mouth-rotation-and-translation-area-ranges.json').write_text(json.dumps(res));print(json.dumps(res),flush=True)
if __name__=='__main__':main()
