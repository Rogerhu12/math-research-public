"""Exact optical majorants for the moving angular cap with an actual four-row cut."""
import argparse
import bisect
import decimal
import functools
import gzip
import io
import json
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

import numpy as np


D=decimal.Decimal
decimal.getcontext().prec=55
loc=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-char-gates.py')))
old=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-third-local-gates.py')))
sha,ends,sqrtlo,sqrthi=(loc[k] for k in ('sha','ends','sqrtlo','sqrthi'))
S=10**34;GRID=1<<15
L,R=F('.9'),F(25,8)
X,Z=F('5.6e-7'),F('6.667889e-9')

def up(x):return int(-((-x*S)//1))
def dn(x):return int((x*S)//1)
def mul(x,y):return (x*y+S-1)//S
def div(x,y):return (x*S+y-1)//y

def jets(directory):
    ind=(directory/'original-row-parts-index.json').read_bytes()
    assert sha(ind)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    out=[]
    for z in json.loads(ind)['parts']:
        if z['indices'][1]<=5000:continue
        raw=(directory/z['file']).read_bytes()
        assert sha(raw)==z['sha256'] and len(raw)==z['bytes']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if r<=L or l>=R:continue
            w,m=row['intrinsic_whole_third_jets'],row['intrinsic_midpoint_jets']
            def ti(k,der):
                kl,kh=ends(w[k]);a,b=ends(m[k])
                slope=max(map(abs,ends(w[der]))) if der else max(map(abs,(kl,kh)))*max(map(abs,ends(w['beta'])))
                return max(kl,a-slope*(r-l)/2), min(kh,b+slope*(r-l)/2)
            out.append((l,r,sum((ti(k,dy) for k,dy in [('K','K1'),('K1','K2'),('gamma','gamma1'),('beta','beta1'),('s','s1'),('a',None)]),())))
    return out

def cubics(path):
    raw=old['pinned'](path,'314a6846ef2b5a257ddf20068332d105a7707b5aef27026f30477a47984eec4c')
    arcs=np.load(io.BytesIO(gzip.decompress(raw)),allow_pickle=False)
    nodes=list(map(F,arcs['radial_nodes']));cc=arcs['piece_coefficients'];assert cc.shape==(4,760,65)
    out=[]
    for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
        if r<=L:continue
        h=r-l;ds=[]
        for j in range(65):
            c3,c2,c1,c0=map(lambda t:abs(F(t)),cc[:,i,j])
            ds.append(old['ALPHA']*(c0+h*(c1+h*(c2+h*c3))))
        u=sum(ds[:32])+F('5e-18');v=sum(ds[32:])+F('5e-18')
        gauss=max(2*u,u*u+F('1.334')*v+F('.231')*v*v)
        out.append((l,r,(u+F('1.9e-9'),v+F('1.9e-9'),gauss)))
    return out

def left(raw,source,cubic):
    native=json.loads(gzip.decompress(old['pinned'](raw,'ad6efc2a226131245ff4197a0b5da2843578224368a340f7a50d383c03a1819b')))
    rates=[(*map(F,z['interval']),old['native_lower'](z,'D_rate')) for z in native['reference_rows']]
    assert len(rates)==949
    table=(rates,source,cubic)
    marks=sorted({L,R,*[v for tab in table for row in tab for v in row[:2] if L<v<R]})
    ks=[[z[0] for z in tab] for tab in table]
    real=[F(v)*F('1e-12') for v in ('532.652','28.202','11.633','9.927')]
    snd=[0]*4
    for l,r in reversed(list(zip(marks,marks[1:]))):
        vals=[]
        for tab,t in zip(table,ks):
            a,b,v=tab[bisect.bisect_right(t,l)-1];assert a<=l<r<=b
            vals.append(v)
        pace,(gg,_,_),(_,_,q)=vals
        f=q*F('2e-7')+F('6.001')*F('2.022')*(F('2e-7')**2+F('2e-9')**2)
        for j in range(4):
            m=4*(j+1)
            er,df=old['exp_pair'](m*pace*(r-l))
            env=old['upper'](F('1.431')*f+F('.365')*gg/(m*pace))
            snd[j]=old['mul'](er,snd[j])+old['mul'](df,env)
    H=[]
    for j,(d,Y) in enumerate(zip(snd,real),1):
        m=4*j
        Dcut=F('5.5e-12')+F(d,old['UNIT'])/sqrtlo(F(2))+F('1.39')*Y
        ph=F('.003334');dp=F('1.9e-8')
        ua=F('3.3')*(Dcut+m*ph*F('2e-7')+m*F('.0068')*dp)+Z*F('.0068')
        va=F('3.3')*(F('3.3')*Y+Z*F('.0043')+m*m*(ph*dp+dp**2/2))+Z*F('.013336')
        H.append(ua+F('.41')*va)
    return H

@functools.lru_cache(maxsize=None)
def shells(n):
    # At t=n/GRID, bound the exponential and the entropy S(t) in exact outward boxes.
    if not n:
        return dn(F(D(2).ln().next_minus()/2)),up(F(D(2).ln().next_plus()/2)),S,None
    y=(-D(2)*D(n)/D(GRID)).exp();low,high=y.next_minus(),y.next_plus()
    def ent(z):
        # Decimal exp and ln are correctly rounded. A 1e-50 absolute allowance
        # covers these two logs and the remaining additions and products at precision 55.
        return ((1+z)*(1+z).ln()+(1-z)*(1-z).ln())/4
    a,b=ent(low),ent(high)
    assert low>=0 and high<1
    K=high/2*((1+high).ln()-(1-high).ln())
    return max(0,dn(F(a)-F('1e-50'))),up(F(b)+F('1e-50')),up(F(high*high)+F('1e-50')),up(F(K)+F('1e-50'))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for nm in ('original_parts','primitive','rates','part004'):ap.add_argument(nm,type=Path)
    p=ap.parse_args()
    loc['sources'].__globals__.update(L=L,R=R)
    src=loc['sources'](p.primitive)
    C=cubics(p.part004);t=(jets(p.original_parts),src,C)
    H=left(p.rates,src,C)
    for tab in t:
        assert tab[0][0]<=L and tab[-1][1]>=R and all(a[1]==b[0] for a,b in zip(tab,tab[1:]))
    labels=[L]+[F(n,256) for n in range(231,801)]
    assert labels[-1]==R
    marks=sorted({*labels,*[v for tab in t for row in tab for v in row[:2] if L<v<R]})
    starts=[[row[0] for row in tab] for tab in t]
    cells=[]
    for l,r in zip(marks,marks[1:]):
        v=[]
        for tab,ks in zip(t,starts):
            ll,rr,value=tab[bisect.bisect_right(ks,l)-1];assert ll<=l<r<=rr
            v.append(value)
        (kl,kh,kpl,kph,gl,gh,bl,bh,sl,sh,al,ah),(g0,A,dd),(u,vv,_)=v
        assert 0<kl<=kh<1 and sl<=sh<0 and al>0 and gl>0
        ml,mh=sqrtlo(kl),sqrthi(kh)
        sig=gl*(-sh-vv-Z)*ml;assert sig>0
        hlow=al**2/(sl**2*sqrthi(mh));hhigh=ah**2/(sh**2*sqrtlo(ml))
        ell0,ell1=kl*sh**2,kh*sl**2
        be=max(abs(bl),abs(bh));ep=u+mh*vv+X;br=mh*(-sl)
        G=max(abs(beta*(1-ell)+kp/(4*k)) for beta in (bl,bh) for ell in (ell0,ell1)
              for kp in (kpl,kph) for k in (kl,kh))
        G+=be*(6*br*ep+3*ep**2)+(1+F(22,7))*2*be*(2*br*ep+ep**2)
        G+=F('.454')*be*dd*(2*br+2*ep)
        known=g0+gh*mh*dd*Z
        row=[dn(sig),dn(hlow),up(hhigh),up(G),up(known),dn(ml),up(mh)]
        if l in labels:cells.append(row)
        else:
            cells[-1]=[(min if j in (0,1,5) else max)(a,b) for j,(a,b) in enumerate(zip(row,cells[-1]))]
    n=len(cells);assert n==len(labels)-1
    # Optical prefix lower in exact fixed-point. Each near/far index is rounded
    # in the safe direction before the decreasing Hardy kernel is evaluated.
    ro=[0]
    for j,c in enumerate(cells):ro.append(ro[-1]+int(c[0]*(labels[j+1]-labels[j])//1))
    h0,hR=cells[0][2],cells[-1][2]
    B=[up(X) if l<F(55,32) else up(F('4.78e-7')) for l in labels[:-1]]
    bounds=[];mat=[]
    for i in range(n):
        si,hmin,_,_,_,_,mu=cells[i]
        leftidx=ro[i]*GRID//S;rightidx=(ro[-1]-ro[i+1])*GRID//S
        if not leftidx or not rightidx:bd=up(X)
        else:
            _,_,e,K=shells(leftidx)
            e4=e;low=0
            for v in H:low+=mul(up(v),e4);e4=mul(e4,e)
            tail=mul(up(X),mul(K,mul(mul(e,e),mul(e,e))))
            K2=shells(rightidx)[3]
            bd=div(mul(h0,low+tail)+mul(hR,mul(K2,up(X))),hmin)+mul(mu,up(Z))
        bounds.append(bd)
        row=[]
        for j,c in enumerate(cells):
            ds=max(0,ro[i]-ro[j+1],ro[j]-ro[i+1])
            near=ds*GRID//S
            hq=-(-c[0]*(labels[j+1]-labels[j])*GRID//S)
            # Enlarge the width of this cell at its own denominator, leaving ds fixed.
            upper=max(0,shells(near)[1]-shells(near+int(hq))[0])
            q=div(div(mul(c[2],upper*(2 if i==j else 1)),c[0]),hmin)
            row.append(q)
        mat.append(row)
    for _ in range(16):
        srcv=[mul(c[3],x)+c[4] for c,x in zip(cells,B)]
        B=[min(x,bd+sum(mul(a,y) for a,y in zip(row,srcv))) for x,bd,row in zip(B,bounds,mat)]
    start=F(67,64);rr=F(55,32)
    peak=max(mul(v,S+div(S,c[5])) for l,v,c in zip(labels,B,cells) if start<=l<rr)
    print('full optical cells',n,'lower endpoint',start,'left positive coefficients',[float(t) for t in H],
          'bulk pointwise',float(F(peak,S)),'exterior including outer proof',float(max(F(peak,S),F('4.78e-7'))))
    assert F(peak,S)<X

if __name__=='__main__':main()
