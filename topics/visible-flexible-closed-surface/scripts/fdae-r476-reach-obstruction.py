"""Directed Gaussian-curvature tests on exact rational material latitudes with the actual frozen marking."""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
import tempfile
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
    for k in ('scripts','native','reference','overlay','field','warp','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--arc',type=int,default=5120);ap.add_argument('--angles',type=int,default=762)
    ap.add_argument('--chord-v',type=Q,default=Q(7,10));ap.add_argument('--allow-field',required=True);ap.add_argument('--whole-circle',action='store_true')
    ap.add_argument('--test',nargs=3,action='append',required=True,metavar=('CHART','OUTWARD_V','U_OVER_2PI'))
    a=ap.parse_args();sys.path.insert(0,str(a.scripts))
    J=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof')
    F,R,T,C,S,I=J.F,J.R,J.T,J.C,J.S,J.I
    with np.load(a.field,allow_pickle=False) as z:
        raw=z['temporal'];m=len(z['ks']);ns0=int(z['spans']);mu=int(z['equator_multiplicity'])
        cert=dict(release=hashlib.sha256(raw.tobytes()).hexdigest(),reference=str(z['metric']),warp=str(z['warp']))
        if cert['release']!=a.allow_field or not np.isfinite(raw).all() or not np.array_equal(z['ks'],np.arange(1,m+1)) or not bool(z['cyclic_threefold']):
            raise ValueError('wrong temporal archive or cyclic geometry')
        if str(z['time_coordinate'])!='Bernstein-i_d(t), h=pi*t/3 on [0,1]':raise ValueError('foreign time law')
        original={k:z[k] for k in z.files if k not in ('temporal','time_coordinate')}
    data=raw.reshape(len(raw),ns0+mu-2,2*m+1,3)
    for block in data:
        ck=np.zeros_like(block);ck[:,0,2]=block[:,0,2]
        for k in range(1,m+1):
            if k%3==0:ck[:,k,2]=block[:,k,2];ck[:,m+k,2]=block[:,m+k,2]
            else:
                sg=1 if k%3==1 else -1;ck[:,k,:2]=block[:,k,:2]
                ck[:,m+k,1]=sg*block[:,k,0];ck[:,m+k,0]=-sg*block[:,k,1]
        if not np.array_equal(ck,block):raise ValueError('non-cyclic control')
    lo=np.pad(data.min(axis=0),((3,3),(0,0),(0,0)));hi=np.pad(data.max(axis=0),((3,3),(0,0),(0,0)))
    class Temporal(J.Local):
        @lru_cache(maxsize=16)
        def __getitem__(self,j):
            if j<0:j+=self.n
            W=T.six_weights(j,self.inv,self.n,self.mult);q=j+(self.mult-1 if 2*j>=self.n else 0)
            vals=[I(x,y) for x,y in zip(lo[q:q+6],hi[q:q+6],strict=True)]
            b=T.stack([sum(T.rat(w)*v for w,v in zip(row,vals,strict=True)) for row in W]);d=(b[1:]-b[:-1])*(5*self.n)
            e=(d[1:]-d[:-1])*(4*self.n);f=(e[1:]-e[:-1])*(3*self.n)
            return [b,d,e],[T.floorv(d),T.floorv(e),T.floorv(f)]
    with np.load(a.warp) as z:
        wc=z['coeff'];ns=int(z['spans']);wid=hashlib.sha256(wc.tobytes()).hexdigest()
        if wid!=cert['warp'] or tuple(z['chart_numbers'])!=(4,1,5,0):raise ValueError('material registration')
    knots=list(map(lambda x:Q(float(x)),np.r_[np.zeros(5),np.linspace(0,1,ns+1),np.ones(5)]))
    ar=T.Arc(a.arc);saved=T.Coeff
    try:
        T.Coeff=lambda path,n:J.Local(path,ar)
        f=F.Family(a.native,a.reference,a.overlay,a.arc)
    finally:T.Coeff=saved
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
    if str(original['overlay'])!=ax.CurvedFamily(a.native,a.reference,a.overlay).field_id or cert['reference']!=f.ref.sha:raise ValueError('physical parent mismatch')
    with tempfile.TemporaryDirectory() as temp:
        # This first control supplies only shape/knots to the ordinary loader.
        # Actual interval jets are always evaluated by the complete temporal hull.
        first=Path(temp)/'control.npz';original['c']=raw[0];np.savez(first,**original)
        d3=R.threefold
        try:
            R.threefold=lambda path:None if Path(path)==first else d3(path)
            extra=Temporal(first,ar)
        finally:R.threefold=d3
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
    root=S.F.Bound();record=[];chord=None;largest=0.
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
                 fixed_target_K=b(target),instantaneous_mean_K=b(new),physical_K=b(kg[0,ii]),det=b(det[0,ii]),
                 L=b(ls[0,ii]),H=b(hs[0,ii]))
        # For a unit radial or angular normal section the absolute normal
        # curvature is a rigorous lower bound on the maximum principal modulus.
        norms=[S.norm2(U0),S.norm2(V0)];nn=S.norm2(NN).sqrt()
        bounds=[]
        for h,x in zip((ls,hs),norms,strict=True):
            raw=h[0,ii]/(nn[0,ii]*x[0,ii]);cur_lo,cur_hi=b(raw)
            bounds.append(max(0.,cur_lo,-cur_hi))
        row['radial_and_angular_normal_curvature_lower']=bounds;largest=max(largest,*bounds)
        if j==5 and v==a.chord_v:
            # Every co-rotating 2pi/3 repeat has the same radial component.
            # At body longitude pi the x projection is its negative, and the
            # cylindrical tangential component has zero x projection at 0,pi.
            radial=pp[0]-3*C.rat(S.eps)*pp[6]*cn+cor[0][0]
            chord=b(radial[0,0]+radial[0,n//6])[0]
            row['two_body_longitude_chord_lower']=chord
        if a.whole_circle:
            sg=1 if upper else -1;mdeg=max(4,len(f.orig.ks),len(f.corr.ks),len(extra.ks))
            row['oriented_L']=J.P.angular_range(sg*ls,3*mdeg,n);row['oriented_H']=J.P.angular_range(sg*hs,3*mdeg,n)
            row['all_det']=J.P.angular_range(det,6*mdeg,n)
        record.append(row);print(json.dumps(row),flush=True)
    out=dict(source=digest(Path(__file__)),temporal=cert['release'],archive=digest(a.field),reference=f.ref.sha,warp=wid,
             arc=a.arc,full_angles=n,records=record,angular_or_meridian_normal_curvature_lower=largest,diameter_lower=chord);
    if chord and largest>0:
        out['reach_over_D_upper']=float(np.nextafter(1./np.nextafter(largest*chord,-np.inf),np.inf))
    tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(out)+'\n');tmp.replace(a.out)


if __name__=='__main__':main()
