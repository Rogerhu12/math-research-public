"""Uniform full-macro-time normal balls of the literal 114 waist collars on an embedded extended cylinder."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import sys
import numpy as np
from r940_certify_positive_fixed_waist_widths_on_the_entire_macro_time_interval_of_the_actual_114_initial_metric import ONE,ZERO,f,norm1,normvec,qmax,coeff

def serve(root,out):
    file,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(file.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('initial carrier')
    raw=np.load(file)
    H,Z=raw['H'],raw['Z']
    ks=np.asarray(raw['horizontal_modes'],int)
    kz=2*np.arange(Z.shape[-1])
    n=len(raw['mass'])
    m0=sum(((-1)**j*f(v) for j,v in enumerate(raw['mass'][0])),ZERO)
    mp=2*n*sum((j*j*norm1(v) for j,v in enumerate(raw['mass'][0])),ZERO)
    h0=coeff(H,ks)
    h2=coeff(H,ks*ks)
    z0=coeff(Z,kz)
    z2=coeff(Z,kz*kz)
    if h0[1][0]!=0 or h0[2][0]!=0:raise ValueError('horizontal waist jet')
    edge=[sum((norm1(v)*abs(int(k))**j for k,v in zip(ks,H[0,0])),ZERO) for j in range(5)]
    lm,lp=ONE-edge[1],ONE+edge[1]
    acc=ONE+edge[2];jerk=ONE+edge[3];snap=ONE+edge[4]
    lb=ONE-edge[1]-edge[2]-edge[1]*edge[2]
    if min(lb,lm,m0)<=0:raise ArithmeticError('nondegenerate rim')
    bmin,bmax=lb/lp**2,acc/lm
    pr=acc/lm
    pr1=(acc**2+lp*jerk)/lm**2+2*pr**2
    bd=jerk/lm+2*pr*bmax
    bdd=(acc*jerk+lp*snap)/lm**2+2*pr*jerk/lm+2*pr1*bmax+2*pr*bd
    ldd=(2*acc**2+lp*jerk)/lm
    rmin,rmax=lm/bmax,lp/bmin
    r1=acc/bmin**2+lp*bd/bmin**3
    r2=ldd/bmin**3+3*acc*bd/bmin**4+lp*bdd/bmin**4+3*lp*bd**2/bmin**5
    R=Q(225,1000);delta=Q(1,50)
    ts=2*lp/delta
    dm=min(rmin,R)
    u0=max(rmax,R+ts)
    u1=max(r1,Q(3,2)*ts/delta**2)
    u2=max(r2,ts*(Q(15,4)/delta**4+3/delta**2))
    bt=lp/dm
    btd=acc/dm+lp**2*u1/dm**3
    amp=u0/rmin
    t1=(u1*bt+amp*r1*bmax)/rmin
    t2=(u2*bt**2+u1*btd+amp*(r2*bmax**2+r1*bd)+2*t1*r1*bmax)/rmin
    A0=max(ONE,amp)
    A1=(ONE+amp)*(bt+bmax)+t1
    A2=(ONE+amp)*((bt+bmax)**2+btd+bd)+2*t1*(bt+bmax)+t2
    # All arclength derivatives below are taken at the common true physical speed.
    # The earlier certified perimeter belongs to this very same Fourier waist.
    lamlo=Q(999999,1000000);lamhi=Q(1000001,1000000)
    if not (Q(62831849286,10**10)*lamhi>Q(2)*Q(31415927,10000000) and Q(62831856858,10**10)*lamlo<Q(2)*Q(31415926,10000000)):raise ArithmeticError('perimeter affine scale')
    rad=lamlo*dm
    original_speed=lamlo*lm
    original_speed_u=lamhi*acc
    g,=root.rglob('actual-common-rotated-two-cap-updates.npz')
    saved=np.load(g)
    nn=int(saved['bank_radial'])
    nc=int(saved['bank_angular'])
    co=saved['initial'].reshape(-1,2*nc+1,3)
    third=8*5*4*3*(nn+1)**3*qmax(normvec(row.reshape(-1)) for row in co)
    mmax=2*nc
    fspace,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    if hashlib.sha256(fspace.read_bytes()).hexdigest()!='06e122e2c7b0a7ef581395c3a0a6014d5614ca21db777bf3e3ad7e7c227ee158':raise ValueError('different actual world 114')
    space=np.load(fspace);m=int(space['m'])
    c=qmax(normvec(v) for v in space['coefficients'][0])
    l,=root.rglob('actual-local-world-fields-on-the-registered-cap-pair.npz')
    loc=np.load(l)
    e=min(Q(1,16),Q(1,len(H)-1),Q(1,nn),Q(1,n))
    while any(ONE-e**4-f(w)<=0 or sum((f(x)**2 for x in v),ZERO)>=(ONE-e**4-f(w))**2 for v,w in zip(loc['centers'],loc['radii'])):e/=2
    def Hsum(j,u):
        rows=h2 if u==2 else h0
        col=1 if u else 0
        factor=(lambda i:1) if j==0 else (lambda i:i) if j==1 else (lambda i:i*(i-1))
        return sum((factor(i)*rows[i][col]*e**(i-3) for i in range(3,6)),ZERO)
    X=lamhi*(Hsum(0,0)+e*(1+edge[0]))
    Y=lamhi*(Hsum(1,0)+3*e*(1+edge[0]+e**3*Hsum(0,0)))
    U=lamhi*(Hsum(0,1)+e*(1+edge[1]))
    YY=lamhi*(Hsum(2,0)+6*e**4*Hsum(1,0)+10*e*(1+edge[0]+e**3*Hsum(0,0)))
    YU=lamhi*(Hsum(1,1)+3*e*(1+edge[1]+e**3*Hsum(0,1)))
    UU=lamhi*(Hsum(0,2)+e*(1+edge[2]))
    def Zsum(j,u):
        rows=z2 if u==2 else z0
        col=1 if u else 0
        factor=(lambda i:1) if j==0 else (lambda i:i) if j==1 else (lambda i:i*(i-1))
        return sum((factor(i)*rows[i][col]*e**(i-j) for i in range(j,6)),ZERO)
    Z0=Zsum(0,0);ZY=Zsum(1,0)+4*e**3*Z0;ZU=Zsum(0,1)
    ZYY=Zsum(2,0)+8*e**3*Zsum(1,0)+12*e**2*Z0
    ZYU=Zsum(1,1)+4*e**3*ZU
    X+=e**4*Z0;Y+=7*e**4*Z0+e**5*ZY;U+=e**4*ZU
    YY+=42*e**4*Z0+14*e**5*ZY+e**6*ZYY
    YU+=7*e**4*ZU+e**5*ZYU;UU+=e**4*Zsum(0,2)
    X+=third/6;Y+=third/2;U+=mmax*third/6
    YY+=third;YU+=mmax*third/2;UU+=mmax**2*third/6
    sw=Q(23,100)**3
    P0=c;P1=4*m*c;P2=(16*m*m+4*m)*c
    X+=10*P0/sw;Y+=(30*P0+10*e*P1)/sw;U+=10*P1/sw
    YY+=(60*P0+60*e*P1+10*e**2*P2)/sw
    YU+=(30*P1+10*e*P2)/sw;UU+=10*P2/sw
    r=Q(208350,1000000)
    if rad<=r:raise ArithmeticError('source waist too narrow')
    def bound(a):
        y=2*a
        zprime=2*m0-2*mp*y
        if zprime<=0:return None
        pos=A0*X*y**3
        dy=A0*Y*y*y+2*pos/a
        du=(A1*X+A0*U)*y**3
        dyy=A0*YY*y+4*A0*Y*y*y/a+6*pos/a**2
        dyu=(A1*Y+A0*YU)*y*y+2*du/a
        duu=(A2*X+2*A1*U+A0*UU)*y**3
        L=dy/zprime+du/original_speed
        H=dyy/zprime**2+2*mp*dy/zprime**3+2*dyu/(zprime*original_speed)+duu/original_speed**2+original_speed_u*du/original_speed**3
        ratio=Q(8,5)
        if 1-ratio*L<=0:return None
        reach=min(rad-pos,(1-ratio*L)**2/(1/rad+ratio**2*(H+L/rad)))
        return reach,pos,L,H
    a=ONE
    while 2*a>e or bound(a) is None or bound(a)[0]<=r:a/=2
    reach,pos,L,H=bound(a)
    data=dict(waist_times=[0,1],exact_inner_y=str(a),exact_vanishing_y=str(2*a),certified_radius=str(r),
        exact_target_D_upper=2.0834905768933467,estimated_exterior_cylinder_reach_lower=float(reach),
        perturbation=[float(v) for v in (pos,L,H)],base_cylinder_rad_lower=float(rad))
    out.mkdir(exist_ok=True)
    (out/'all-macro-waist-ordinary-and-opposite-balls-on-both-true-open-collars.json').write_text(json.dumps(data))
    print('ALL MACRO WAIST COLLAR ORDINARY AND OPPOSITE BALLS',json.dumps(data),flush=True)
if __name__=='__main__':serve(Path(sys.argv[1]),Path(sys.argv[2]))
