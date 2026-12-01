"""Native radial enclosures for the genuine positive root receivers."""
import bisect
import gzip
import io
import json
import runpy
from fractions import Fraction as F
from pathlib import Path
import numpy as np

B=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-wide-valley-gates.py')))
C0=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-grushin-root-gates.py')))
loc=B['loc'];slo,shi,sha=B['slo'],B['shi'],B['sha']
root0,root1,cut=C0['amin'],C0['amax'],C0['cut']
W,Z=F('1e-5'),F('6.667889e-9')
T=F('1e-8');first=root1+T;glue=F(5,16);end=F('.367')
fix=10**28
def rd(x):return F((fix*x)//1,fix)
def ru(x):return -rd(-x)

def prepare(args):
    loc['sources'].__globals__.update(L=root0,R=end)
    prim=loc['sources'](args.primitive)
    loc['grams'].__globals__.update(L=cut,R=end)
    gr=[(root0,cut,(F('.83'),F(1)))]+loc['grams'](args.grams,args.mask)
    # Use both raw parts: the coupled receiver needs the individual sine and
    # cosine derivatives as well as the signed scalar correction in s.
    A0=F(6890507429876859,9007199254740992)
    ar=[]
    for n,dig in ((1,'3aeb38bf0577207cafcad3a59e43ed5a04a4c9cf9a703c4c3c4088c963a09106'),(2,'a317c6f491295d8e46aa5d4b3da84c1f26bd16d5fb65260f3d3459e1f9c6210e')):
        path,=args.original_parts.rglob('moving-m32*part%03d.npz.gz'%n);raw=path.read_bytes();assert sha(raw)==dig
        with np.load(io.BytesIO(gzip.decompress(raw)),allow_pickle=False) as z:
            nodes=list(map(F,z['radial_nodes']));cc=z['piece_coefficients']
            assert cc.shape==(4,len(nodes)-1,65)
            for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
                if r<=root0 or l>=end:continue
                hh=r-l;v=[]
                for j in range(65):
                    c3,c2,c1,c0=map(lambda q:abs(F(q)),cc[:,i,j])
                    v.append(A0*(c0+hh*(c1+hh*(c2+hh*c3))))
                du=sum(4*j*x for j,x in enumerate(v[:32],1))+F('8.31e-9')
                dv=sum(4*j*x for j,x in enumerate(v[33:],1))+F('8.31e-9')
                ar.append((l,r,(sum(v[:32])+F('1.91e-9'),sum(v[33:])+F('1.91e-9'),v[32]+F('1.91e-9'),du,dv)))
    B['original_jets'].__globals__.update(L=root0,R=end)
    jets=B['original_jets'](args.original_parts)
    tables=(jets,prim,gr,ar)
    for t in tables:assert t[0][0]<=root0 and t[-1][1]>=end and all(v[1]==q[0] for v,q in zip(t,t[1:]))
    labels={root0,first,end,glue,cut}
    # Resolve both the root optical scale and the near-diagonal radial convolution.
    step=first-root0
    while root0+step<end:
        labels.add(root0+step)
        step+=min(F(1,2000),F(1,30000) if step<F('.016') else F(1,8000),ru(step/42))
    labs=sorted(labels)
    marks=sorted({*labs,*[v for tb in tables for rw in tb for v in rw[:2] if root0<v<end]})
    ks=[[rr[0] for rr in tb] for tb in tables]
    kl0=kh0=F(0);xl=xh=F(0);blocks=[]
    for l,r in zip(marks,marks[1:]):
        vs=[]
        for tb,z in zip(tables,ks):
            ll,rr,v=tb[bisect.bisect_right(z,l)-1];assert ll<=l<r<=rr;vs.append(v)
        (kl,kh,pl,ph,gl,gh,bl,bh,sl,sh,_,_),(g0,_,_),(wc,H),(U0,V0,md,du,dv)=vs
        beta=max(abs(bl),abs(bh));m=-sl+md+Z;s0=gl*(-sh-md-Z);s1=gh*m
        assert 0<s0<=s1
        if l<root0+13*T:
            # Covers the analytic first slab, including cells cut by its final edge.
            assert pl>=59 and ph<=61 and 1<s0<s1<2
            k=61*14*T;U=U0+W;P=V0+2*W;V=m+P;S=U**2+k*V**2
            D=beta*(U**2+k*(2*m*P+P**2))
            assert D<F('.1') and g0+gh*max(k*dv,du)*Z<F('2e-7')
            for ar1,ar2 in ((1,0),(0,1)):
                overlap=2*(ar1*U+ar2*k*V)
                assert beta*((1+S)*ar1+(U+F('.393')*du)*overlap)<3
                assert beta*((1+S)*ar2+(V+F('.393')*dv)*overlap)<3
        if l<root0+F('.00002'):
            k=F('.002');assert 1<s0<s1<2 and pl>=59 and ph<=61 and gh<2
            assert m+gh*(beta*(1+(U0+W)**2+k*(m+V0+2*W)**2)*m+g0)<50
        if r<=first:
            assert r<=root1+T and pl>=59 and ph<=61 and 1<s0<s1<2 and beta<1 and gh<2 and g0<F('1e-7') and du+dv<6
            if r==first:
                kl0=59*(r-root1);kh0=61*(r-root0)
                xl=rd(F(2,3)*slo(kl0)*(r-root1));xh=ru(F(4,3)*shi(kh0)*(r-root0))
                blocks.append((root0,first,{}))
            continue
        dt=r-l
        km=max(kl,kl0+min(0,dt*pl));kM=min(kh,kh0+max(0,dt*ph));assert 0<km<=kM
        ml,mh=slo(km),shi(kM);ss0=s0*ml;ss1=s1*mh
        xx0=xl;xx1=ru(xh+ss1*dt)
        dm=max(abs(pk/(2*mv)-kv*sv/(3*xv)) for pk in (pl,ph) for mv in (ml,mh) for kv in (km,kM) for sv in (s0,s1) for xv in (xx0,xx1))
        if r<root0+F('.00002'):
            assert pl>=59 and ph<=61
            dm=min(dm,F(21050)*(r-root0)/(2*ml))
        U=U0+W;vperp=V0+2*W;V=m+vperp
        S=U**2+kM*V**2;dd=beta*(U**2+kM*(2*m*vperp+vperp**2))
        # Raw per-component Lipschitz row. P is an angular supremum; the
        # primitive has infinity norm <= pi/8. For the true L2 receiver use 1/4.
        b0=beta*(1+S)
        u1=beta*(U+F('.393')*du)*2*U+b0
        v1=beta*(U+F('.393')*du)*2*kM*V
        u2=beta*(V+F('.393')*dv)*2*U
        v2=beta*(V+F('.393')*dv)*2*kM*V+b0
        gc1=b0+beta*2*shi(U*U+(kM*V)**2)*(U+du/4)
        gc2=b0+beta*2*shi(U*U+(kM*V)**2)*(V+dv/4)
        values=dict(xlo=rd(xl),xhi=ru(xx1),mlo=rd(ml),mhi=ru(mh),speed=rd(ss0),
                    dm=ru(dm),mp=ru(max(abs(pl),abs(ph))/(2*ml)),D=ru(dd),u1=ru(u1),v1=ru(v1),
                    u2=ru(u2),v2=ru(v2),g1=ru(g0+gh*kM*dv*Z),g2=ru(g0+gh*du*Z),
                    gc1=ru(gc1),gc2=ru(gc2),wc=rd(wc),rest=ru(H*(Z+F('3.84e-10'))+F('2.32e-9')))
        if l in labels:blocks.append((l,r,values))
        else:
            ll,_,prior=blocks[-1]
            blocks[-1]=(ll,r,{k:(min if k in ('xlo','mlo','speed','wc') else max)(v,prior[k]) for k,v in values.items()})
        kl0=rd(max(kl,kl0+dt*pl));kh0=ru(min(kh,kh0+dt*ph))
        xl=rd(xl+ss0*dt);xh=xx1
    assert len(blocks)==len(labs)-1 and all(a==l and b==r for (a,b,_),l,r in zip(blocks,labs,labs[1:]))
    return blocks
