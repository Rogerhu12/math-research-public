"""Enclose the analytic Smyth rim, its angular 2-jet, and the exact Hermite repair.

The disk is the decimal analytic datum in the early R350 note. Independent
radial interval Taylor integration plus a strip estimate compares its exact
jets with the published numerical rim evaluator. No collar generation needed.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from fractions import Fraction as Q
from pathlib import Path

for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"

import mpmath as mp
import numpy as np


iv=mp.iv
iv.dps=50
ETA=iv.mpf("-1.86");XI=iv.mpf(".0645");R=iv.mpf("1.994");H=iv.mpf("1.86")
J=14; NS=256; NA=256; MM=80; NC=48


def exact(x):
    return iv.mpf(x.numerator)/x.denominator if isinstance(x,Q) else iv.mpf(x)


def span(x):
    return np.nextafter(float(x.a),-np.inf),np.nextafter(float(x.b),np.inf)


def upper(x):return max(abs(x.a),abs(x.b))


def expcoeff(c):
    out=[iv.exp(c[0])]
    for n in range(1,len(c)):
        out.append(sum(j*c[j]*out[n-j] for j in range(1,n+1))/n)
    return out


def make_origin():
    eta=Q("-1.86");xi=Q(".0645")
    lam=[Q(0)];pos=[Q(1)];neg=[Q(1)]
    for j in range(1,NC+1):
        v=(-eta*eta*pos[j-1]+(4*xi*xi*neg[j-2] if j>=2 else 0))/(4*j*j)
        lam.append(v)
        pos.append(sum(2*k*lam[k]*pos[j-k] for k in range(1,j+1))/j)
        neg.append(sum(-2*k*lam[k]*neg[j-k] for k in range(1,j+1))/j)
    return [exact(q) for q in lam]


def origin_jet(t,order,coeff):
    # On |v|<=1/16, the zero-centered radial integral has norm <=
    # (1/16)(eta^2+4xi^2/16)e^.2/4 < .1 and Lipschitz constant < .14.
    # Thus |[v^n]lambda|<=.1*16^n. On |t|<=5/32 the truncated
    # tail is <=.1 (25/64)^(NC+1)/(1-25/64). On real [0,1/8],
    # a complex t-circle of radius 1/32 stays in that disk.
    ratio=exact(Q(25,64))
    tail=exact(Q(1,10))*ratio**(NC+1)/(1-ratio)
    powers=[iv.mpf(1)]
    for _ in range(2*NC):powers.append(powers[-1]*t)
    return [sum(math.comb(2*n,k)*powers[2*n-k]*coeff[n]
                for n in range((k+1)//2,NC+1))+iv.mpf([-1,1])*tail*32**k
            for k in range(order+1)]


def scalar_jet(t,v,p,order):
    lam=[v];slope=[p];e2=[iv.exp(2*v)];em=[iv.exp(-2*v)]
    inv=[1/t]
    for k in range(order):
        if k:
            e2.append(sum(2*j*lam[j]*e2[k-j] for j in range(1,k+1))/k)
            em.append(sum(-2*j*lam[j]*em[k-j] for j in range(1,k+1))/k)
            inv.append(-inv[-1]/t)
        rhs=-sum(inv[j]*slope[k-j] for j in range(k+1))-ETA*ETA*e2[k]
        rhs+=4*XI*XI*(t*t*em[k]+(2*t*em[k-1] if k else 0)+(em[k-2] if k>=2 else 0))
        lam.append(slope[k]/(k+1));slope.append(rhs/(k+1))
    return lam,slope


def horner(a,h):
    s=a[-1]
    for v in reversed(a[:-1]):s=v+h*s
    return s


def speeds(lam,t):
    a=expcoeff(lam)
    b=expcoeff([-v for v in lam])
    return a,[2*XI*(t*v+(b[k-1] if k else 0)) for k,v in enumerate(b)]


def neg(a):return -a[1],-a[0]


def add(a,b):
    return np.nextafter(a[0]+b[0],-np.inf),np.nextafter(a[1]+b[1],np.inf)


def mul(a,b):
    lo,hi=a;l,r=b
    x,y,z,w=lo*l,lo*r,hi*l,hi*r
    return (np.nextafter(np.minimum(np.minimum(x,y),np.minimum(z,w)),-np.inf),
            np.nextafter(np.maximum(np.maximum(x,y),np.maximum(z,w)),np.inf))


def sqsum(items):
    it=iter(items)
    out=next(it)
    for x in it:out=add(out,x)
    return out


def frame_step(start,ai,bi,aa,bb,c,s,h):
    av=[span(x) for x in ai]
    ell=[add(span(ETA*x),mul(span(y),c)) for x,y in zip(ai,bi)]
    m=[neg(mul(span(y),s)) for y in bi]
    co=[[f] for f in start]
    for n in range(J):
        x,v,u,normal=co
        cx=sqsum(mul(av[j],v[n-j]) for j in range(n+1))
        cv=sqsum(mul(ell[j],normal[n-j]) for j in range(n+1))
        cu=sqsum(mul(m[j],normal[n-j]) for j in range(n+1))
        cn=neg(sqsum(add(mul(ell[j],v[n-j]),mul(m[j],u[n-j])) for j in range(n+1)))
        inv=span(iv.mpf(1)/(n+1))
        for seq,k in zip(co,(cx,cv,cu,cn)):seq.append(mul(k,inv))
    # The real SO(3) frame has components <=1 on every cell. Its
    # normalized position has norm <= exp(.007)<2. This positive
    # scalar convolution bounds the frame derivatives anywhere there.
    maj=[iv.mpf(2)]
    speed=[(1+upper(ETA))*upper(x)+2*upper(y) for x,y in zip(aa,bb)]
    for n in range(J+1):maj.append(sum(speed[j]*maj[n-j] for j in range(n+1))/(n+1))
    hf=span(h);rem=float(span(maj[-1]*h**(J+1))[1])
    out=[]
    for part in co:
        val=part[-1]
        for k in reversed(part[:-1]):val=add(k,mul(hf,val))
        out.append(add(val,(-rem,rem)))
    return out


def trig():
    # Exact quadrantal entries and outward enclosures of all remaining nodes.
    table=[]
    for i in range(2*NA):
        if i in (0,NA//2,NA,3*NA//2):
            c=(1,0,-1,0)[i//(NA//2)];s=(0,1,0,-1)[i//(NA//2)]
            table.append(((float(c),float(c)),(float(s),float(s))))
        else:
            x=iv.pi*i/NA
            table.append((span(iv.cos(x)),span(iv.sin(x))))
    return np.asarray(table)


def sheet():
    h=iv.mpf(1)/NS
    coeff=make_origin()
    tab=trig()
    c=tuple(tab[:NA+1,0,j,None] for j in (0,1))
    s=tuple(tab[:NA+1,1,j,None] for j in (0,1))
    start=np.broadcast_to(np.vstack((np.zeros(3),np.eye(3)))[:,None,:],(4,NA+1,3)).copy()
    frame=[(x.copy(),x.copy()) for x in start]
    lam=p=None
    for tick in range(NS):
        t=iv.mpf(tick)/NS
        cell=iv.mpf([tick,tick+1])/NS
        if tick<NS//8:
            at=origin_jet(t,J,coeff);allv=origin_jet(cell,J,coeff)
        else:
            if lam is None:lam,p=origin_jet(t,1,coeff)
            at,pt=scalar_jet(t,lam,p,J)
            # The scalar equation gives |lambda'|<=1.84 t and |lambda''|<6
            # from the global comparison in whole_disk_bounds().
            allv,allp=scalar_jet(cell,lam+iv.mpf([-2,2])*h,p+iv.mpf([-6,6])*h,J+1)
            lam=horner(at,h)+allv[J+1]*h**(J+1)
            p=horner(pt,h)+allp[J+1]*h**(J+1)
        a,b=speeds(at,t);aa,bb=speeds(allv[:J+1],cell)
        frame=frame_step(frame,a,b,aa,bb,c,s,h)
    x,v,u,n=frame
    pos=mul(span(R),x)
    pos=add(pos,(np.array([0.,0.,span(H)[0]]),np.array([0.,0.,span(H)[1]])))
    ell=add(span(ETA/R),mul(span(2*XI*iv.exp(-2*lam)/R),c))
    return [pos,v,mul(n,ell)],tab,span(lam)


def cert(expected=None):
    spec=importlib.util.spec_from_file_location("sm",Path(__file__).with_name("3f95_strong_smyth_donor.py"))
    sm=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sm)
    sm.whole_disk_bounds()
    numeric=sm.disk()
    coeff=numeric.coeff
    ident=hashlib.sha256(np.ascontiguousarray(coeff).view(np.uint8)).hexdigest()
    if expected and ident!=expected:raise ValueError("Numerical reference mouth identity differs")
    # Uniform complex angular strip bounds used for DCT aliases and high modes.
    D=1+iv.mpf("1.88")**2/4
    expd=iv.exp(iv.mpf(".007"));ch=iv.cosh(1) if hasattr(iv,"cosh") else (iv.exp(1)+iv.exp(-1))/2
    norm=iv.exp(iv.mpf("1.88")*expd+2*iv.mpf(".07")*D*expd*ch)
    if not (norm<11 and iv.mpf("2.02")*expd*norm+iv.mpf("1.865")<40
            and (iv.mpf("1.88")+2*iv.mpf(".07")*D**2*expd**2*ch)*norm/iv.mpf("1.97")<40):
        raise ArithmeticError("Strip bound failed")
    exactjets,tab,lam=sheet()
    # |O|_2<=exp(1.88 e^.007+2(.07)D e^.007 cosh(1))<11 on
    # |Im u|<=1/3, and |X|,|V|,|A|<40 there. Exact physical
    # cylindrical modes and all signed aliases are bounded by 80 exp(-m).
    # For m<=80 the first alias lies at m>=2*256-80, geometric tail <1e-160.
    q=Q(3,8)
    ali=4*80*q**(2*NA-MM)/(1-q**(2*NA))
    # This is looser than the actual exp(-432) sum and valid throughout.
    tail=[3*80*(3*(MM+1)+1)**b*q**(MM+1)/(1-Q(2,5)) for b in range(3)]
    err=[[tail[b] for b in range(3)] for d in range(3)]
    idx=np.arange(NA+1)
    for channel,(a,k) in enumerate(numeric.modes):
        m=k//3
        w=tab[(m*idx)%(2*NA),int(a==1)].copy()
        w[[0,-1]]*=.5
        for d,vec in enumerate(exactjets):
            v=mul((vec[0][:,a],vec[1][:,a]),(w[:,0],w[:,1]))
            # Directed, pairwise summation, including each multiplication.
            pairs=list(zip(v[0],v[1]))
            while len(pairs)>1:
                nxt=[add(pairs[i],pairs[i+1]) for i in range(0,len(pairs)-1,2)]
                if len(pairs)%2:nxt.append(pairs[-1])
                pairs=nxt
            w0=mul(pairs[0],((2 if m else 1)/NA,)*2)
            v0=Q(float(coeff[d,channel]))
            delta=max(abs(Q(float(w0[0]))-v0),abs(Q(float(w0[1]))-v0))+ali
            for b in range(3):err[d][b]+=(k+1)**b*delta
    # Exact right Hermite 2-jet correction acts independently on each
    # angular derivative. Both bounding factors are literal rational numbers.
    basis=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,Q(1,2),-1,Q(1,2)]]
    L=Q(float(sm.LENGTH))
    repair=[]
    for a in range(3):
        repair.append([sum(sum(abs(c) for c in h)*L**(d-a)*err[d][b] for d,h in enumerate(basis))
                       for b in range(3-a)])
        basis=[[i*c for i,c in enumerate(h) if i] for h in basis]
    out=lambda v:float(np.nextafter(float(v),np.inf))
    if any(not (x>=0 and x<Q(".001")) for row in repair for x in row):
        raise ArithmeticError("Exact Hermite discrepancy exceeds a usable C2 enclosure")
    print(json.dumps(dict(stage="exact-Smyth-rim-and-Hermite-repair",radialCells=NS,
                          order=J,halfSector=NA,harmonics=MM,lambdaAtOne=lam,
                          physicalMouthSHA=ident,
                          rim=[[out(x) for x in row] for row in err],
                          lift=[[out(x) for x in row] for row in repair])),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--expect-pva-sha",help="Bind the numerical right endpoint to a recorded pilot")
    cert(ap.parse_args().expect_pva_sha)
