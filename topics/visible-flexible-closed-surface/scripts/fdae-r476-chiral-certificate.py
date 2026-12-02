"""Certify a cyclic-threefold field on both angular sectors, four circles, two broken meridian mirrors and its global geometry."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
import math
from pathlib import Path
import sys

import numpy as np


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('scripts','native','reference','original','overlay','release','warp','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--arc',type=int,default=2560)
    ap.add_argument('--angles',type=int,default=6144)
    a=ap.parse_args()
    sys.path.insert(0,str(a.scripts))
    G=importlib.import_module('2026-12-02-2f975-fixed-r436-global-geometry-transfer')
    J=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof')
    P=J.P;R=J.R;T=J.T;C=J.C;S=J.S;I=J.I
    if sha(a.native)!='257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f' or sha(a.original)!='b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8' or sha(a.reference)!='275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5':
        raise ValueError('different R436 packet')
    if a.arc%40 or a.angles%6:raise ValueError('choose arc multiple of 40 and angles multiple of 6')
    with np.load(a.original) as z,np.load(a.overlay) as y:
        for key in ('spans','ks','eps','roots','equator_multiplicity','physical','identity','remap'):
            if not np.array_equal(z[key],y[key]):raise ValueError(('incompatible overlay',key))
        cap=Q(float.fromhex(json.loads(str(z['identity']))['cap_hex']))
    ar=T.Arc(a.arc)
    holder=T.Coeff
    try:
        T.Coeff=lambda path,ignored:J.Local(path,ar)
        f=J.F.Family(a.native,a.reference,a.overlay,a.arc)
    finally:T.Coeff=holder
    with np.load(a.release,allow_pickle=False) as packet:
        ks=packet['ks'];m=len(ks)
        if not bool(packet['cyclic_threefold']) or not np.array_equal(ks,np.arange(1,m+1)):raise ValueError('not consecutive C3 modes')
        mu=int(packet['equator_multiplicity']);nsp=int(packet['spans'])
        raw=packet['c'].reshape(nsp+mu-2,2*m+1,3)
        if not np.isfinite(raw).all():raise ValueError('nonfinite release coefficient')
        basis=np.zeros_like(raw);basis[:,0,2]=raw[:,0,2]
        odd=np.zeros((len(raw),m+1))
        for k in ks:
            if k%3==0:
                basis[:,k,2]=raw[:,k,2];odd[:,k]=basis[:,m+k,2]=raw[:,m+k,2]
            else:
                sig=1 if k%3==1 else -1
                basis[:,k,0]=raw[:,k,0];basis[:,m+k,1]=sig*raw[:,k,0]
                odd[:,k]=basis[:,k,1]=raw[:,k,1];basis[:,m+k,0]=-sig*raw[:,k,1]
        if not np.array_equal(raw,basis):raise ValueError('foreign cyclic basis')
        odd=[[Q(float(v)) for v in row] for row in np.pad(odd,((3,3),(0,0)))]
    # Only this literal, already fully verified, C3 packet uses the extended loader.
    verify_d3=R.threefold
    def cyclic_or_original(path):
        if Path(path).resolve()!=a.release.resolve():verify_d3(path)
    R.threefold=cyclic_or_original
    extra=J.Local(a.release,ar)
    with np.load(a.release) as e,np.load(a.warp) as w:
        warp=hashlib.sha256(w['coeff'].tobytes()).hexdigest()
        if warp!='53cce18eeebe74a0609b5fee7611797f3312dce5073e590ffa03a3d797b4c3de' or str(e['warp'])!=warp or str(e['metric'])!=f.ref.sha:
            raise ValueError('different registration or fixed target')
        # The physical aggregate uses the existing verified backend, not a surrogate coefficient hash.
        ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
        base=ax.CurvedFamily(a.native,a.reference,a.overlay).field_id
        if str(e['overlay'])!=base:raise ValueError('unmatched physical overlay')
    new,ok=G.controls(a.overlay);old,oldk=G.controls(a.original)
    if oldk!=ok:raise ValueError('mismatched old radial spaces')
    diff=[[x-y for x,y in zip(r,t,strict=True)] for r,t in zip(new,old,strict=True)]
    add,ak=G.controls(a.release);ref,rk=G.controls(a.reference)
    for rows,knots in ((diff,ok),(add,ak),(odd,ak)):
        if any(any(row) for i,row in enumerate(rows) if knots[i]<=Q(1,2)<=knots[i+6]):
            raise ValueError('marked material rows no longer fixed')
    heights,d1=G.bounds(diff,ok);he,d2=G.bounds(add,ak);rh,rd=G.bounds(ref,rk)
    oh,od=G.bounds(odd,ak);he=[x+y for x,y in zip(he,oh,strict=True)];d2=[x+y for x,y in zip(d2,od,strict=True)]
    L=Q(float(ar.L.l));Lt=L-2*(cap-Q('1.02'))
    eps=Q('0.000056664');mer=1-(rd[0]+rd[1])/L;az=Q('1.02')-rh[1]
    if min(mer,az)<=0 or min(L,Lt)<=1:raise ArithmeticError('invalid reference lower bounds')
    sup=sum(heights)+sum(he);sv=sum(d1)/Lt+sum(d2)/L
    su=sum(k*z for h in (heights,he) for k,z in enumerate(h))
    intrinsic=(sv/mer+su/az)/(1-eps)
    diameter=Q('3.69317385')+2*sup;mat=Q(185220032082396606602181,10**24)
    witness=Q('.16')-2*sup
    if not (2*intrinsic<1 and 2*sup<Q('.370') and witness>0 and mat/diameter>Q(1,20)):
        raise ArithmeticError(('global geometry transfer failed',float(intrinsic),float(diameter),float(mat/diameter)))
    qcap=T.rat(cap-Q('1.02'))/ar.L
    capsp=int(Q(float(qcap.h))*extra.n)
    inv=T.inv_q([[math.comb(5,i)*Q(j,5)**i*(1-Q(j,5))**(5-i) for i in range(6)] for j in range(6)])
    rings=[]
    for upper in (False,True):
        minima=[]; endpoints=[]
        for off in range(capsp+1):
            j=extra.n-1-off if upper else off
            start=j+(extra.mult-1 if 2*j>=extra.n else 0)
            raw=[row[3] for row in add[start:start+6]]
            w=T.six_weights(j,inv,extra.n,extra.mult)
            b=[sum(i*x for i,x in zip(row,raw,strict=True)) for row in w]
            if upper:b.reverse()
            if min(b)<0 or max(b)<=0 or (off and b[0]<=0) or b[-1]<=0:
                raise ArithmeticError(('released nonplanarity did not verify',upper,j,[float(v) for v in b]))
            minima.append(float(max(b)));endpoints.append(float(b[-1]))
        rings.append(dict(upper=upper,spans=capsp+1,bernstein_max_lower=min(minima),positive_end_lower=min(endpoints)))
    def trig(n,k,cos):
        if n%6:raise ValueError('full angular node count')
        jj=np.arange(n//3+1,dtype=np.int64)
        h=(4*jj*int(k)+(n if cos else 0))%(4*n)
        pp=h%(2*n);pp=np.minimum(pp,2*n-pp)
        return (S.D.small_trig(I(pp)*S.D.PI/(2*n))*I(np.where(h<=2*n,1.,-1.)))[None,:]
    # The full 120-degree sector is necessary after dropping mirror parity.
    def table(n,ks):
        trigpair=[(trig(n,k,True)[0],trig(n,k,False)[0]) for k in ks]
        layers=[]
        for order in range(3):
            cos=[];sin=[]
            for k,(aa,bb) in zip(ks,trigpair,strict=True):
                az,bz=((aa,bb),(-bb,aa),(-aa,-bb))[order];cos.append(az*int(k)**order);sin.append(bz*int(k)**order)
            layers.append(T.stack([I(np.full(n//3+1,int(order==0)))]+cos+sin))
        return trig(n,1,True),trig(n,1,False),layers
    R.trig=trig;R.table=table
    n=a.angles;v=Q(1,40);sub=[(v,v)]
    tb=R.table(n,f.orig.ks);tc=R.table(n,f.corr.ks);te=R.table(n,extra.ks)
    deg=max(4,len(f.orig.ks),len(f.corr.ks),len(extra.ks));circle=[]
    for upper in (False,True):
        ph=C.parts(S.F.Bound(),sub,upper,False,v<S.d)
        cor=f.jet(sub,ph,upper,False,tb,tc)
        ad=T.jets(extra.params(sub,ph,upper,False),te)
        cor=[tuple(i+j for i,j in zip(r,s,strict=True)) for r,s in zip(cor,ad,strict=True)]
        V,U,A,M,D=J.jets(ph,cor,R.trig(n,3,True),R.trig(n,3,False))
        nn=tuple((1 if upper else -1)*x for x in S.cross(V,U))
        ll,bb,hh=[S.dot(nn,x) for x in (A,M,D)];det=ll*hh-bb.square()
        row=dict(chart=0 if upper else 5,L=P.angular_range(ll,3*deg,n),H=P.angular_range(hh,3*deg,n),
                 det=P.angular_range(det,6*deg,n))
        if row['L'][1]>=0 or row['det'][0]<=0:raise ArithmeticError(('curved circle unresolved',row))
        circle.append(row)
    flat=[]
    v=Q(3,10);sub=[(v,v)]
    if not v<f.v:raise ValueError('flat latitude not internal to original shoulder')
    for upper in (False,True):
        ph=C.parts(None,sub,upper,True,False);ep,gg,pp,_=J.F.D.flat(f.ref,upper)
        x=C.rat(v);g0=J.F.D.value(gg,x);g1=J.F.D.value(J.F.D.diff(gg),x)
        g2=J.F.D.value(J.F.D.diff(J.F.D.diff(gg)),x)
        ff=g0.sqrt();f1=g1/(2*ff);f2=g2/(2*ff)-g1.square()/(4*S.powi(ff,3))
        pp0=J.F.D.value(pp,x);pp1=J.F.D.value(J.F.D.diff(pp),x)
        rad=(pp0/g0).sqrt();sig=1 if upper else -1
        z1=sig*x.square()*rad;z2=sig*(2*x*rad+x.square()*(pp1-pp0*g1/g0)/(2*g0*rad))
        dad=T.jets(extra.params(sub,ph,upper,True),te)[1:]
        basejets=((f1,0,z1),(0,ff,0),(f2,0,z2),(0,f1,0),(-ff,0,0))
        V,U,A,M,D=[tuple(z+y for z,y in zip(b,c,strict=True)) for b,c in zip(basejets,dad,strict=True)]
        nn=tuple((1 if upper else -1)*z for z in S.cross(V,U))
        ll,bb,hh=[S.dot(nn,z) for z in (A,M,D)];det=ll*hh-bb.square()
        # In the co-rotating cylindrical frame the scalar forms have full-circle degree <=6m.
        m=max(4,len(extra.ks))
        row=dict(chart=1 if upper else 4,L=P.angular_range(ll,3*m,n),H=P.angular_range(hh,3*m,n),
                 det=P.angular_range(det,6*m,n))
        if row['L'][0]<=0 or row['det'][0]<=0:raise ArithmeticError(('flat circle unresolved',row))
        flat.append(row)
    chirality=[]
    v=Q(7,10);sub=[(v,v)];nc=384
    # Sampling this full C3 period integrates the Fourier product exactly:
    # degree <=m+6<nc and the product's frequencies are divisible by three.
    for upper in (False,True):
        ph=C.parts(None,sub,upper,True,False)
        co=f.jet(sub,ph,upper,True,R.table(nc,f.orig.ks),R.table(nc,f.corr.ks))
        aa=T.jets(extra.params(sub,ph,upper,True),R.table(nc,extra.ks))
        # Drop the constant bare-height term analytically from every nonzero harmonic.
        zz=C.rat(S.eps)*ph[9]*R.trig(nc,3,True)+co[0][2]+aa[0][2]
        vals=[]
        for k in (3,6):
            vals.append([J.F.vdot_sum((zz*R.trig(nc,k,b))[:,:-1])*C.rat(Q(6,nc)) for b in (True,False)])
        (A,B),(C6,D6)=vals
        # Real and imaginary parts of (C6-i D6) conj(A-i B)^2.
        chiral_witness=(2*C6*A*B-D6*(A.square()-B.square()))/(A.square()+B.square())
        extent=P.bound(chiral_witness)
        if not (extent[0]>0.000004 or extent[1]<-0.000004):raise ArithmeticError(('no definite cyclic phase',upper,extent))
        chirality.append(dict(chart=1 if upper else 4,normalized_imaginary=extent,cos3=P.bound(A),sin3=P.bound(B),
                              cos6=P.bound(C6),sin6=P.bound(D6)))
    record=dict(base=base,overlay=sha(a.overlay),release=extra.sha,archive=sha(a.release),source=sha(Path(__file__)),
                warp=warp,original=sha(a.original),reference=f.ref.sha,arc=a.arc,angles=n,qcap=P.bound(qcap),
                nonplanar=rings,curved=circle,flat=flat,chirality=chirality,geometry={k:str(x) for k,x in dict(sup=sup,sv=sv,su=su,
                   intrinsic=intrinsic,diameter=diameter,material_over_D=mat/diameter,image_test=witness).items()})
    a.out.write_text(json.dumps(record)+'\n')
    print(json.dumps(dict(release=extra.sha,rings=rings,curved=circle,flat=flat,chirality=chirality,geometry={k:float(Q(x)) for k,x in record['geometry'].items()})),flush=True)


if __name__=='__main__':main()
