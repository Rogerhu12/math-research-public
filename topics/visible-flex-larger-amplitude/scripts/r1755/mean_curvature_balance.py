"""Resolve the total mean curvature variation on physical two/eight mode spheres."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
from scipy.stats import qmc
import deformed_two_eight_geometry as mother
from deformed_two_eight_geometry import radial,posjet,invariants,screen


old=mother.quantities


def quantities(y, settings):
    word,control=settings[:5],settings[5:]
    D,B,fields=old(y,word)
    s=word[0]
    c,w,ctype=control
    k=np.sqrt(s); t=np.tanh(k*y); tp=k*(1-t*t); tpp=-2*k*t*tp
    pp=16/s+3
    P=1-pp*t*t
    Pp=-2*pp*t*tp
    Ppp=-2*pp*(tp*tp+t*tpp)
    U=P*P/(1+P*P)
    U1=2*P/(1+P*P)**2
    U2=2*(1-3*P*P)/(1+P*P)**3
    x=y/w
    g=np.exp(-x*x)
    if ctype==1:
        b=x*x*g
        bp=2*x*(1-x*x)*g/w
        bpp=(2-10*x*x+4*x**4)*g/w**2
        b0=0
    else:
        b=g
        bp=-2*x*g/w
        bpp=(4*x*x-2)*g/w**2
        b0=1
    psi=c*(U*b-.5*b0)
    psi1P=c*(2*Pp*b/(1+P*P)**2+P*bp/(1+P*P))
    psi1=P*psi1P
    psi2=c*((U2*Pp**2+U1*Ppp)*b+2*U1*Pp*bp+U*bpp)
    delta=psi2-16*t/k*psi1+2*Pp*psi1P+psi1**2
    m,f,h=fields[1]
    ep=np.exp(psi)
    return D-delta/15,B-delta/60,[fields[0],(m,ep*f,ep*(h+psi1*f))]


def invariant(data,L,e,b,q):
    y,raw=data
    _,X,Y2=posjet(raw,q,L,e,0)
    _,_,V=posjet(raw,q,L,0,1)
    base=X+Y2
    def kernel(c):
        F=base+c*V
        H,K,cv,N=invariants(F)
        area=np.cross(F[2],F[1])
        v=(V[0]*area).sum(axis=-1)
        return float(-4*np.pi*simpson((K*v).mean(axis=1),x=y))
    nodes,weights=np.polynomial.legendre.leggauss(3)
    return .5*sum(w*kernel(b*n) for n,w in zip(nodes,weights))


def main():
    wordname=os.environ['I_BALANCE']
    s=.12 if wordname=='narrow' else .32
    # qmc grid is only radial control selection; both originals are retained.
    w0=[s,.6773437499999999,.69234375,-.62734375,2.5965625]
    mother.quantities=quantities
    eps=.000035
    records=[];roots=[]
    fine=[]
    for e in (.323,.330):
        for n,q in [(129,96),(257,192),(513,384)]:
            data=radial(w0+[0.,1.,0],n)
            val=invariant(data,.78,e,eps,q)
            fine.append(dict(e=e,n=n,q=q,normalized_I=val,delta_I=2*eps*val))
    for typ in (0,1):
        for w in (.23,.40,.67,1.05,1.65):
            previous=None
            for c in (-6.,-3.5,-2.,-1.2,-.6,0.,.6,1.2,2.,3.5,6.):
                setting=w0+[c,w,typ]
                try:
                    data=radial(setting,91)
                except ValueError as exc:
                    records.append(dict(control=[c,w,typ],stop=str(exc)))
                    previous=None
                    continue
                val=invariant(data,.78,.323,eps,64)
                geom=screen(data[1],64,.78,.323,eps)
                records.append(dict(control=[c,w,typ],normalized_I=val,geom=geom))
                if previous is not None and val*previous[1]<0:
                    lo=previous[0];hi=c
                    def calc(a,n,q):
                        ds=radial(w0+[a,w,typ],n)
                        return invariant(ds,.78,.323,eps,q)
                    try:
                        f1=calc(lo,193,128);f2=calc(hi,193,128)
                        if f1*f2>=0:raise ValueError('fine signs did not enclose a root')
                        cc=brentq(lambda a:calc(a,193,128),lo,hi,xtol=2e-10)
                        dd=radial(w0+[cc,w,typ],385)
                        ff=invariant(dd,.78,.323,eps,256)
                        rr=dict(interval=[lo,hi],interval_values=[f1,f2],
                                control=[cc,w,typ],fine=ff,delta_I=2*eps*ff,
                                geom=screen(dd[1],192,.78,.323,eps))
                        roots.append(rr)
                    except ValueError as exc:
                        roots.append(dict(interval=[lo,hi],w=w,typ=typ,stop=str(exc)))
                previous=(c,val)
    out=dict(original=fine,trials=records,brackets=roots)
    print('BALANCE_ORIGINAL',json.dumps(fine,allow_nan=False),flush=True)
    print('BALANCE_ROOTS',json.dumps(roots,allow_nan=False),flush=True)
    print('BALANCE_COUNTS',len(records),sum('stop' in r for r in records),flush=True)
    Path('mean_curvature_balance.json').write_text(json.dumps(out,allow_nan=False)+'\n')

if __name__=='__main__':main()
