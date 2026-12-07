"""Directed radial evolution and actual marked boundary points of a nonreal Hopf disk."""
import hashlib
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import acb, arb, ctx

from r940_transport_the_large_mixed_type_disk_into_directed_world_coordinate_balls import frame, qmul, rounded, up

ctx.prec=144
Q=Fraction
kappa=acb(arb(1)/10,arb(1)/25)
one=arb(1)
zero=arb(0)


def hull(a,b):
    return arb(a).union(arb(b))


def chull(z,pad):
    q=hull(-pad,pad)
    return z+acb(q,q)


def subset(x,y):
    return bool(x.lower()>=y.lower() and x.upper()<=y.upper())


def csub(x,y):
    return subset(x.real,y.real) and subset(x.imag,y.imag)


def radial(P,Z,b):
    w=1/(1-kappa*P*P).sqrt()
    v=1/Z.sqrt(); wp=kappa*P*w**3
    rr=w.real*w.real/abs(w)**2
    rrp=2*w.real*wp.real/abs(w)**2-2*w.real**2*(w.conjugate()*wp).real/abs(w)**4
    zn=abs(b)**2
    Zp=2*P*zn*rr
    bp=2*b*(w*v-1)/P
    Zpp=2*zn*rr+2*P*(2*(b.conjugate()*bp).real*rr+zn*rrp)
    bpp=2*bp*(w*v-1)/P+2*b*(wp*v-w*Zp*v**3/2)/P-bp/P
    K=-zn*rr; H=abs(b)*abs(w-1/w)/2
    B=H+(H*H-K).sqrt()
    return Zp,bp,Zpp,bpp,v,b*w*v,b*v,B,K


def cells(count,group,out):
    first=count//100
    p0=arb(first)/count;t0=p0*p0
    t=hull(0,t0);z=hull(arb(999)/1000,arb(1001)/1000)
    bx=acb(hull(arb(9999)/10000,arb(10001)/10000),hull(-arb(1)/10000,arb(1)/10000))
    g=(1-kappa*t).sqrt();w=1/g
    dz=abs(bx)**2*w.real**2/abs(w)**2
    az=((1-kappa*t)*(1+t*z)).sqrt()
    db=bx*(kappa-z+kappa*t*z)/(az*(1+az))
    if not subset(dz,z) or not csub(acb(1)+t*db,bx):
        raise ArithmeticError(("regular polar integral",str(dz),str(db),str(bx)))
    Z=1+t0*dz;b=acb(1)+t0*db
    H=abs(bx)*abs(w-1/w)/2
    B=(H+(H*H+dz).sqrt()).upper()
    step=one/count;span=hull(0,step);pieces=[]
    def data(v):
        return [v[0],v[1].real,v[1].imag,v[2].real,v[2].imag]
    vals=data((1/(1+t*z).sqrt(),bx*w/(1+t*z).sqrt(),bx/(1+t*z).sqrt()))
    pieces.append((0,first,vals))
    batch=[];start=first; kmax=zero
    for i in range(first,4*count):
        p=arb(i)/count;P=hull(p,arb(i+1)/count);r0=radial(p,Z,b)
        for pad in (2,4,8,16,32,64,128,256):
            zb=Z+hull(-pad*step,pad*step);bb=chull(b,pad*step)
            if not zb>0:continue
            rr=radial(P,zb,bb)
            if subset(Z+span*rr[0],zb) and csub(b+span*rr[1],bb):break
        else:raise ArithmeticError(("radial Picard",i,str(Z),str(b)))
        for _ in range(2):
            zb=Z+span*rr[0];bb=b+span*rr[1];rr=radial(P,zb,bb)
        B=B.max(rr[7].upper());kmax=kmax.min(rr[8].lower())
        batch.append(data((rr[4],rr[5],rr[6])))
        if len(batch)==group or i+1==4*count:
            vals=batch[0][:]
            for row in batch[1:]:vals=[a.union(y) for a,y in zip(vals,row)]
            pieces.append((start,i+1,vals));batch=[];start=i+1
        Z+=step*r0[0]+step**2*rr[2]/2
        b+=step*r0[1]+step**2*rr[3]/2
    if not B<arb(101)/100:raise ArithmeticError(("curvature",str(B)))
    report=dict(steps=4*count-first,K_lower=str(kmax),B_upper=str(B),P_s=str(Z.sqrt()),b=str(b))
    (out/"validated-nonreal-radial.json").write_text(json.dumps(report))
    print("NONREAL_RADIAL_ENCLOSURE",json.dumps(report),flush=True)
    return pieces


def transport(pieces,count,idx):
    angle=arb(idx)*arb.pi()/32
    co=(2*angle).cos();si=(2*angle).sin()
    cs=angle.cos();sn=angle.sin()
    q=(zero,zero,zero,one);x=(zero,zero,zero);xe=zero;ne=zero
    for i,j,vec in pieces:
        v,wr,wi,br,bi=vec
        gx=br*si+bi*co
        gy=wr*co-wi*si
        mx=gx.mid();my=gy.mid();vm=v.mid()
        delta=(abs(gx-mx)+abs(gy-my)).upper()
        om=(mx*mx+my*my).sqrt()
        dp=arb(j-i)/count
        T,N=frame(q)
        sx=dp*mx/4;sy=dp*my/4;t=sx*sx+sy*sy
        dq=(2*sx/(1+t),2*sy/(1+t),zero,(1-t)/(1+t))
        x=tuple(xx+dp*vm*tt for xx,tt in zip(x,T))
        xe+=dp*(abs(v-vm)+v.upper()*(ne+dp*(om+delta))).upper()
        ne+=(dp*delta+(dp*om)**3/48).upper()
        q=qmul(q,dq)
    T,N=frame(q)
    world=lambda a:(cs*a[0]-sn*a[1],sn*a[0]+cs*a[1],a[2])
    return [rounded(t) for t in world(x)],[rounded(t) for t in world(N)],up(xe)+2,up(ne)+2


def rot(x,j):
    xx,yy,zz=map(int,x)
    return ((xx,yy,zz),(-yy,xx,-zz),(-xx,-yy,zz),(yy,-xx,-zz))[j]


def det(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
           -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
           +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def strict_macro(x,err):
    scale=10**8;n=len(x)
    mean=[Q(sum(p[j] for p in x),n*scale) for j in range(3)]
    t=[[Q(p[j],scale)-mean[j] for j in range(3)] for p in x]
    c=[[sum(p[i]*t[(j+8)%n][k] for j,p in enumerate(t))/n for k in range(3)] for i in range(3)]
    vv=sum(sum(v*v for v in p) for p in t)/n
    ca=np.array(c,dtype=float);sing,vec=np.linalg.eigh(ca@ca.T)
    sm=(vec*np.sqrt(np.maximum(0,sing)))@vec.T+1e-8*np.eye(3);sd=10**11
    s=[[Q(round(float((sm[i,j]+sm[j,i])/2)*sd),sd) for j in range(3)] for i in range(3)]
    de=det(s)
    if not(s[0][0]>0 and s[0][0]*s[1][1]>s[1][0]**2 and de>0):raise ArithmeticError("positive dual matrix")
    inv=[]
    for i in range(3):
        row=[]
        for j in range(3):
            aa=[k for k in range(3) if k!=j];bb=[k for k in range(3) if k!=i]
            row.append((-1)**(i+j)*(s[aa[0]][bb[0]]*s[aa[1]][bb[1]]-s[aa[0]][bb[1]]*s[aa[1]][bb[0]])/de)
        inv.append(row)
    cost=sum(s[i][i] for i in range(3))+sum(c[i][l]*inv[i][j]*c[j][l] for i in range(3) for j in range(3) for l in range(3))
    low=2*vv-cost;e=Q(max(err),scale)
    bound=Q(math.isqrt(low.numerator*10**20//low.denominator),10**10)-2*e
    if not bound>Q(243,100):raise ArithmeticError(("marked lower",str(bound),str(e)))
    return dict(dual_s=[[str(v) for v in row] for row in s],nominal_squared_lower=str(low),
                position_error=str(e),true_RMS_lower=str(bound),true_RMS_lower_decimal=float(bound))


if __name__=="__main__":
    start=time.perf_counter();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3])
    p=cells(cfg["count"],cfg["group"],out)
    rows=[transport(p,cfg["count"],i) for i in range(16)]
    x=[rot(a[0],j) for j in range(4) for a in rows]
    # det J=-1, so the normal acquires an additional minus sign on every odd quarter-turn.
    N=[tuple((-1)**j*v for v in rot(a[1],j)) for j in range(4) for a in rows]
    e=[a[2] for j in range(4) for a in rows];en=[a[3] for j in range(4) for a in rows]
    result=strict_macro(x,e)
    result.update(seconds=time.perf_counter()-start,points=64,quarter_rays=16,maximum_normal_error=max(en)/10**8)
    np.savez_compressed(out/"enclosed-64-actual-physical-marks.npz",X=x,N=N,eX=e,eN=en,scale=10**8,theta_den=32)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("DIRECTED_TWISTED_HARD_MACRO",json.dumps(result),flush=True)
