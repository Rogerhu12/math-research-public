"""Charged angular kernel in the actual positive body, with raw cells at each pole."""
import argparse
import bisect
import gzip
import io
import json
import runpy
from fractions import Fraction as F
from pathlib import Path
import numpy as np

cap=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-periodic-cap-gates.py')))
loc=cap['loc']
up,dn,mul,div,shells,S,GRID=(cap[k] for k in ('up','dn','mul','div','shells','S','GRID'))
slo,shi,sha=loc['sqrtlo'],loc['sqrthi'],loc['sha']
L,R=F('.26'),F('1.40')
X,Z,E=F('5.6e-7'),F('6.667889e-9'),F('4.83e-9')

def cubics(dir0):
    keys=['3aeb38bf0577207cafcad3a59e43ed5a04a4c9cf9a703c4c3c4088c963a09106',
          'a317c6f491295d8e46aa5d4b3da84c1f26bd16d5fb65260f3d3459e1f9c6210e',
          '7b67e5a4b11ae45476d1507e842ae23919ca44e4ed2d64bc81bdea78e0b4007c',
          '314a6846ef2b5a257ddf20068332d105a7707b5aef27026f30477a47984eec4c']
    rows=[]
    for n in (2,3,4):
        path,=dir0.rglob('moving-m32*part%03d.npz.gz'%n)
        raw=path.read_bytes();assert sha(raw)==keys[n-1]
        with np.load(io.BytesIO(gzip.decompress(raw)),allow_pickle=False) as arc:
            ax=list(map(F,arc['radial_nodes']));c=arc['piece_coefficients']
            assert c.shape==(4,len(ax)-1,65)
            for i,(l,r) in enumerate(zip(ax,ax[1:])):
                if r<=L or l>=R:continue
                h=r-l;ds=[]
                for j in range(65):
                    c3,c2,c1,c0=map(lambda t:abs(F(t)),c[:,i,j])
                    ds.append(F(6890507429876859,9007199254740992)*(c0+h*(c1+h*(c2+h*c3))))
                eps,ep1=F('1.91e-9'),F('8.31e-9')
                du=sum(4*(j+1)*v for j,v in enumerate(ds[:32]))+ep1
                dv=sum(4*(j+1)*v for j,v in enumerate(ds[33:]))+ep1
                rows.append((l,r,(sum(ds[:32])+eps,sum(ds[33:])+eps,ds[32]+eps,du,dv)))
    return rows


def main():
    pp=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):pp.add_argument(k,type=Path)
    opt=pp.parse_args()
    # The old reader's optional whole-part filter is removed on this new interval.
    # Each opened part remains pinned by the original 40-part index.
    ind=(opt.original_parts/'original-row-parts-index.json').read_bytes()
    assert sha(ind)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    jrows=[]
    for z in json.loads(ind)['parts']:
        if z['indices'][1]<=2700:continue
        raw=(opt.original_parts/z['file']).read_bytes();assert sha(raw)==z['sha256'] and len(raw)==z['bytes']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if r<=L or l>=R:continue
            w,m=row['intrinsic_whole_third_jets'],row['intrinsic_midpoint_jets']
            def ti(k,der):
                kl,kh=loc['ends'](w[k]);a,b=loc['ends'](m[k])
                slope=max(map(abs,loc['ends'](w[der]))) if der else max(map(abs,(kl,kh)))*max(map(abs,loc['ends'](w['beta'])))
                return max(kl,a-slope*(r-l)/2),min(kh,b+slope*(r-l)/2)
            jrows.append((l,r,sum((ti(k,dy) for k,dy in [('K','K1'),('K1','K2'),('gamma','gamma1'),('beta','beta1'),('s','s1'),('a',None)]),())))
    loc['sources'].__globals__.update(L=L,R=R)
    src=loc['sources'](opt.primitive);C=cubics(opt.original_parts)
    loc['grams'].__globals__.update(L=L,R=R)
    gram=loc['grams'](opt.grams,opt.mask)
    tables=(jrows,src,C,gram)
    for t in tables:
        assert t[0][0]<=L and t[-1][1]>=R and all(a[1]==b[0] for a,b in zip(t,t[1:]))
    labels=sorted({L,R,*[F(j,256) for j in range(67,359) if L<F(j,256)<R]})
    marks=sorted({*labels,*[v for t in tables for row in t for v in row[:2] if L<v<R]})
    ks=[[v[0] for v in tab] for tab in tables]
    cells=[]
    for l,r in zip(marks,marks[1:]):
        vs=[]
        for t,k in zip(tables,ks):
            ll,rr,v=t[bisect.bisect_right(k,l)-1];assert ll<=l<r<=rr
            vs.append(v)
        (kl,kh,pl,ph,gl,gh,bl,bh,sl,sh,al,ah),(g0,_,_),(ub,vb,md,du,dv),(wc,H)=vs
        assert 0<kl<=kh and 0<-sh<=-sl and gl>0 and al>0
        ml,mh=slo(kl),shi(kh);q=max(1,mh);sig=gl*(-sh-md-Z)*ml;assert sig>0
        h0=al**2/(sl**2*shi(mh));h1=ah**2/(sh**2*slo(ml))
        ell0,ell1=kl*sh**2,kh*sl**2
        beta=max(abs(bl),abs(bh));U=ub+X;W=mh*(vb+md+X);bref=mh*(-sl)
        diag=U**2+W**2+2*bref*W
        react=diag+2*U*(bref+W)+max(2*U**2,4*bref*W+2*W**2)
        G=max(abs(B*(1-ell)+kp/(4*k)) for B in (bl,bh) for ell in (ell0,ell1)
              for kp in (pl,ph) for k in (kl,kh))
        drift=beta*(U**2+kh*(2*(-sl+md+Z)*(vb+2*X)+(vb+2*X)**2))
        der=shi(du**2+(mh*dv)**2)
        G+=beta*react+(1+F(22,7))*drift+F('.454')*beta*der*2*shi(U**2+(bref+W)**2)
        known=q*g0+gh*mh*der*Z
        row=[dn(sig),dn(h0),up(h1),up(G),up(known),dn(ml),up(mh),up(q),dn(wc),up(H)]
        if l in labels:cells.append(row)
        else:cells[-1]=[(min if j in (0,1,5,8) else max)(a,b) for j,(a,b) in enumerate(zip(row,cells[-1]))]
    n=len(cells);assert n==len(labels)-1
    ro=[0]
    for j,c in enumerate(cells):ro.append(ro[-1]+int(c[0]*(labels[j+1]-labels[j])//1))
    H1=[c[2] for c in cells];hr=[mul(c[9],up(Z+F('3.84e-10')))+up(F('2.32e-9')) for c in cells]
    ramp=[up(min(1,(r-L)/F('.06'))) for r in labels[1:]]
    ramp0=[dn(min(1,(l-L)/F('.06'))) for l in labels[:-1]]
    P=[mul(c[3],s)+(up(1/F('.06')) if l<L+F('.06') else 0) for c,s,l in zip(cells,ramp,labels)]
    g=[mul(c[4],s) for c,s in zip(cells,ramp)]
    B=[]
    for l,r,c in zip(labels[:-1],labels[1:],cells):
        A=X
        if l>=F(67,64):A=F('5.526e-7')
        if l>=F(1,3) and r<=F(3,8):A=F('4.961e-7')
        B.append(mul(c[7],up(A)))
    fees=[];raws=[];charged=[]
    taus=[F(2)**k*F('1e-9') for k in range(-12,10)]
    for i,ci in enumerate(cells):
        right=(ro[-1]-ro[i+1])*GRID//S
        endpoint=div(mul(H1[-1],mul(shells(right)[3],B[-1])),ci[1]) if right else B[i]
        fixed=endpoint+mul(ci[6],up(Z));wr=[];wa=[[] for _ in taus]
        for j,c in enumerate(cells):
            dt=labels[j+1]-labels[j]
            ds=max(0,ro[i]-ro[j+1],ro[j]-ro[i+1])
            near=ds*GRID//S;width=int(-(-c[0]*dt*GRID//S))
            mass=max(0,shells(near)[1]-shells(near+width)[0])
            k1=div(div(mul(H1[j],mass*(2 if i==j else 1)),c[0]),ci[1])
            wr.append(mul(k1,P[j]));fixed+=mul(k1,g[j])
            if near:
                q=shells(near)[2]
                den=slo(F(1)-F(q,S)**2);assert den>0
                k2=div(q,dn(den))
                Aj=div(mul(H1[j],mul(k2,mul(c[7],P[j]))),ci[1])
                v2=F(Aj,S)**2*dt/F(c[8],S)
                v1=F(Aj,S)*F(hr[j],S)*dt
                for a,tau in zip(wa,taus):a.append(up(v1+tau*v2/2))
            else:
                for a in wa:a.append(None)
        fees.append(fixed);raws.append(wr);charged.append(wa)
    charge_fee=[up(E**2/(2*tau)) for tau in taus]
    for _ in range(12):
        new=[]
        for i,(fix,row,cols) in enumerate(zip(fees,raws,charged)):
            if not ramp0[i]:new.append(B[i]);continue
            raw=[mul(a,b) for a,b in zip(row,B)];v=sum(raw)
            for d,Cc in zip(charge_fee,cols):
                ss=d+sum(A if H is None else min(A,H) for A,H in zip(raw,Cc))
                v=min(v,ss)
            new.append(min(B[i],div(fix+v,ramp0[i])))
        B=new
    for l,r in [(F(21,64),F(49,128)),(F(1,2),F(67,64))]:
        peak=max(mul(b,S+div(S,c[5])) for x,b,c in zip(labels,B,cells) if l<=x<r)
        print('true common cells',n,'interval',l,r,'full pointwise',float(F(peak,S)))
        assert F(peak,S)<X


if __name__=='__main__':main()
