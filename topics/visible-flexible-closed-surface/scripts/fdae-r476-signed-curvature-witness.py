"""Directed Gaussian-curvature tests on exact rational material latitudes with the actual frozen marking."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
import hashlib
import importlib
import json
from pathlib import Path
import sys

import numpy as np


def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def spline(knots,ctrl,x):
    n=len(ctrl);m=5;k=min(n-1,bisect_right(knots,x)-1)
    d=[ctrl[i] for i in range(k-m,k+1)]
    for lev in range(1,m+1):
        for j in range(m,lev-1,-1):
            i=k-m+j;den=knots[i+m+1-lev]-knots[i]
            v=(x-knots[i])/den
            d[j]=(1-v)*d[j-1]+v*d[j]
    return d[-1]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','field','certificate','warp','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--arc',type=int,default=5120);ap.add_argument('--angles',type=int,default=762)
    ap.add_argument('--test',nargs=3,action='append',required=True,metavar=('CHART','OUTWARD_V','U_OVER_2PI'))
    a=ap.parse_args();sys.path.insert(0,str(a.scripts))
    J=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof')
    F,R,T,C,S,I=J.F,J.R,J.T,J.C,J.S,J.I
    cert=json.loads(a.certificate.read_text());timed='temporal' in cert
    if timed:raise ValueError('this witness consumer currently takes stationary body coefficients')
    if cert['archive']!=digest(a.field) or cert['overlay']!=digest(a.overlay) or cert['source']!='3f7b75372635c50a3b91efcfdc44b74f704b65982f4958dc89313d787e282b29':raise ValueError('foreign C3 certificate')
    with np.load(a.warp) as z:
        wc=z['coeff'];ns=int(z['spans']);wid=hashlib.sha256(wc.tobytes()).hexdigest()
        if wid!=cert['warp'] or tuple(z['chart_numbers'])!=(4,1,5,0):raise ValueError('material registration')
    knots=list(map(lambda x:Q(float(x)),np.r_[np.zeros(5),np.linspace(0,1,ns+1),np.ones(5)]))
    ar=T.Arc(a.arc);saved=T.Coeff
    try:
        T.Coeff=lambda path,n:J.Local(path,ar)
        f=F.Family(a.native,a.reference,a.overlay,a.arc)
    finally:T.Coeff=saved
    d3=R.threefold
    try:
        R.threefold=lambda path:None if Path(path).resolve()==a.field.resolve() else d3(path)
        extra=J.Local(a.field,ar)
    finally:R.threefold=d3
    if extra.sha!=cert['release'] or f.ref.sha!=cert['reference']:raise ValueError('field/metric')
    n=a.angles
    if n%6 or n<=2*max(len(f.orig.ks),len(f.ref.ks),len(f.corr.ks),len(extra.ks)):raise ValueError('aliased angular mean')
    def trig(k,cos):
        j=np.arange(n//3+1,dtype=np.int64)
        h=(4*j*int(k)+(n if cos else 0))%(4*n);p=h%(2*n);p=np.minimum(p,2*n-p)
        return (S.D.small_trig(I(p)*S.D.PI/(2*n))*I(np.where(h<=2*n,1.,-1.)))[None,:]
    def tab(ks):
        ys=[(trig(k,True)[0],trig(k,False)[0]) for k in ks];layers=[]
        for d in range(3):
            left=[];right=[]
            for k,(u,v) in zip(ks,ys,strict=True):
                aa,bb=((u,v),(-v,u),(-u,-v))[d];left.append(aa*int(k)**d);right.append(bb*int(k)**d)
            layers.append(T.stack([I(np.full(n//3+1,int(d==0)))]+left+right))
        return trig(1,True),trig(1,False),layers
    cn,sn=trig(3,True),trig(3,False);tb,tc,te,tr=[tab(x.ks) for x in (f.orig,f.corr,extra,f.ref)]
    def mean(x):return F.vdot_sum(x[:,:-1])*C.rat(Q(3,n))
    def mean_K(jets,diagonal=False):
        V,U,A,M,H=jets
        E=mean(S.dot(V,V));G=mean(S.dot(U,U));cross=I(0) if diagonal else mean(S.dot(V,U))
        ep=2*mean(S.dot(V,A));gp=2*mean(S.dot(U,M));gpp=2*mean(S.dot(M,M)-S.dot(A,H))
        fp=I(0) if diagonal else mean(S.dot(A,U)+S.dot(V,M))
        eo=E-cross.square()/G;eop=ep-2*cross*fp/G+cross.square()*gp/G.square()
        return (eop*gp/eo+gp.square()/G-2*gpp)/(4*eo*G)
    root=S.F.Bound();record=[]
    for cj,v0,u0 in a.test:
        j=int(cj);v,theta=Q(v0),Q(u0);upper=j in (0,1);flat=j in (1,4);idx=(4,1,5,0).index(j)
        if not (0<v<1 and 0<=theta<=Q(1,3) and (theta*n).denominator==1):raise ValueError('material witness coordinates')
        ctrl=[Q(0)]*3+[Q(float(q)) for q in wc[idx]]+[Q(0)]*3
        if flat:
            w=v if v<=f.v else v+(1-f.v)*spline(knots,ctrl,(v-f.v)/(1-f.v))
        else:w=v+(v-Q(1,40))*spline(knots,ctrl,v)
        sub=[(v,v)];ps=[(w,w)]
        ph=C.parts(root if not flat else None,sub,upper,flat,v<S.d)
        rr=T.jets(f.ref.params(sub,ph,upper,flat),tr)
        target=mean_K(J.jets(ph,rr,cn,sn),True)
        pp=C.parts(root if not flat else None,ps,upper,flat,w<S.d)
        ad=T.jets(extra.params(ps,pp,upper,flat),te)
        if flat and w<=f.v:
            _,gg,pol,_=F.D.flat(f.ref,upper);x=C.rat(w)
            g=F.D.value(gg,x);g1=F.D.value(F.D.diff(gg),x);g2=F.D.value(F.D.diff(F.D.diff(gg)),x)
            ff=g.sqrt();vp=g1/(2*ff);ap=g2/(2*ff)-vp.square()/ff
            pp0=F.D.value(pol,x);p1=F.D.value(F.D.diff(pol),x);rad=(pp0/g).sqrt();sg=1 if upper else -1
            zz=sg*x.square()*rad;za=sg*(2*x*rad+x.square()*(p1-pp0*g1/g)/(2*g*rad))
            bare=((vp,0,zz),(0,ff,0),(ap,0,za),(0,vp,0),(-ff,0,0))
            jets=[tuple(h+y for h,y in zip(r,ss,strict=True)) for r,ss in zip(bare,ad[1:],strict=True)]
        else:
            base=f.jet(ps,pp,upper,flat,tb,tc)
            cor=[tuple(e+h for e,h in zip(r,ss,strict=True)) for r,ss in zip(base,ad,strict=True)]
            jets=J.jets(pp,cor,cn,sn)
        new=mean_K(jets)
        U0,V0,AA,MM,HH=jets
        NN=S.cross(U0,V0);ls,ms,hs=[S.dot(NN,z) for z in (AA,MM,HH)];det=ls*hs-ms.square()
        kg=det/S.norm2(NN).square();ii=int(theta*n)
        b=J.P.bound
        row=dict(chart=j,material_v=str(v),physical_v=str(w),physical_v_approx=float(w),u_over_2pi=str(theta),
                 fixed_target_K=b(target),full_mean_target_K=b(new),physical_K=b(kg[0,ii]),det=b(det[0,ii]),
                 L=b(ls[0,ii]),H=b(hs[0,ii]))
        record.append(row);print(json.dumps(row),flush=True)
    out=dict(source=digest(Path(__file__)),field=extra.sha,archive=digest(a.field),reference=f.ref.sha,warp=wid,
             arc=a.arc,full_angles=n,records=record);a.out.write_text(json.dumps(out)+'\n')


if __name__=='__main__':main()
