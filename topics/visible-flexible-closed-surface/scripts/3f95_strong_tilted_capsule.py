"""Fixed small polar disk driving an exactly rigid external capsule through a planar annulus."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('3f95_strong_tilted_mast_proof.py')
s=importlib.util.spec_from_file_location('mast',p);M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
I,G=M.I,M.G
qt=G.rat


def exp_pos(x):
    assert np.min(x.l)>-.001 and np.max(x.h)<1.6
    # The reference positive series remainder uses exp(1.6)<5.
    from math import factorial
    out=qt(Q(1,factorial(27)))
    for i in reversed(range(27)):out=out*x+qt(Q(1,factorial(i)))
    tail=qt(5*Q(8,5)**28/factorial(28)).h
    return out+I(-tail,tail)


def direction_width(blocks,az,lat):
    R,CY,CZ,B=[M.concatenate([z[k] for z in blocks]) for k in range(4)]
    c=G.small_trig(B,True);s=G.small_trig(B)
    theta=I(np.arange(az+1))*G.PI/az
    el=I(np.arange(lat+1))*G.PI/lat-G.PI/2
    sy=M.P.periodic(theta);ce=M.P.periodic(el,True);se=M.P.periodic(el)
    top=0.
    for j in range(lat+1):
        dy=sy*ce[j];dz=se[j]
        for k in range(0,az+1,7):
            uy=dy[k:k+7,None]
            ext=R*(1-(dz*c-uy*s).square()).sqrt()
            mid=CY*uy+CZ*dz
            val=G.up(np.max((mid+ext).h,axis=1)-np.min((mid-ext).l,axis=1))
            top=max(top,float(val.max()))
    gap=G.PI/(2*az)+G.PI/(2*lat)
    return I(top)/(1-gap.square()/2)


def audit(n=800,m=96,az=80,lat=64,a=Q(39,100),ell=Q(6,5),bend=Q(1,20),
          vertical=Q(3,2),elbow=Q(63,100),radius=Q(37,100),check=True):
    assert n%20==0
    zero=I(np.zeros(n));unit=I(np.ones(n));xnode=I(np.arange(n+1))/n
    x=I(np.arange(n),np.arange(n)+1)/n
    A,ELL,B,Z,L,reach=map(qt,(a,ell,bend,vertical,elbow,radius))
    angle=G.PI*M.trap(xnode,M.EL,2)/2
    co=G.small_trig(angle,True);si=G.small_trig(angle)
    rx=M.prefix(co,L/n,False);zx=M.prefix(si,L/n,True);R0=A*exp_pos(ELL)
    W,U=rx[-1],zx[-1];zc=-(Z/2+U)
    rg=[R0+M.cell(rx),unit*(R0+W),R0+M.cell(rx)[::-1],R0*(1-x)]
    zg=[-M.cell(zx),-U-Z*x,-Z-2*U+M.cell(zx)[::-1],-(Z+2*U)*unit]
    # Positive radial normal sin(theta), positive/negative vertical normal cos(theta).
    nr=[M.cell(si),unit,M.cell(si)[::-1],zero]
    nz=[M.cell(co),zero,-M.cell(co)[::-1],-unit]
    blocks=[];Wlo=100.
    K=float((G.PI/(2*L*(1-M.EL))).h)
    K=max(K,float((I(1)/R0).h))
    for r,z,nn,zz in zip(rg,zg,nr,nz):
        blocks.append(M.rotate_arms(r,z,B,I(0)))
        sup=r*nn+z*zz-zc*(zz*G.small_trig(B,True)-nn*G.small_trig(B))
        Wlo=min(Wlo,float(sup.l.min()))
    # Upward normal on the stationary polar cap and active initially horizontal annulus.
    R=A*x
    lowB=qt(Q(1,50));lb=lowB*(1-x.square())*(1-x.square()).square()
    lp=-6*lowB*x*(1-x.square()).square()/A
    lpp=-6*lowB*(1-x.square())*(1-5*x.square())/A.square()
    w=R*lp
    # Discard the signed v^2 term only after checking this sign; use the full symmetric bound instead.
    c,s=G.small_trig(lb,True),G.small_trig(lb)
    sup=(-zc*c-M.absbox(w)*(R+M.absbox(zc*s)))/(1+w.square()).sqrt()
    Wlo=min(Wlo,float(sup.l.min()))
    K=max(K,float((M.absbox(2*lp+R*lpp)+M.absbox(lp)*(1+w.square())).h.max()),float((2*M.absbox(lp)).h.max()))
    blocks.append((R,zero,zero,lb))
    R=A*exp_pos(ELL*x);bn=B*M.smooth2(xnode);b=M.cell(bn)
    d,dd=M.smooth_derivatives(x)
    w=B*d/ELL;bp=w/R;bpp=B*dd/(R.square()*ELL.square())-bp/R
    v=I(np.arange(m),np.arange(m)+1)*2/m-1
    for start in range(0,n,20):
        r,bb,ww,pp,pp2=[q[start:start+20,None] for q in (R,b,w,bp,bpp)]
        t=ww*v;den=(1+t.square()).sqrt()
        cb,sb=G.small_trig(bb,True),G.small_trig(bb)
        support=(-zc*cb-t*(r-zc*sb*v))/den
        Wlo=min(Wlo,float(support.l.min()))
        s11=((2*pp+r*pp2)*v+pp*t.square()*v)/(den*den.square())
        s22=pp*v/den;s12=pp*(1-v.square()).sqrt()/den.square()
        eig=(M.absbox(s11+s22)+((s11-s22).square()+4*s12.square()).sqrt())/2
        K=max(K,float(eig.h.max()))
    blocks.append((R,zero,zero,b))
    D=direction_width(blocks,az,lat)
    # Individual true witnesses include both sides of the lower elbow and its contiguous cylinder.
    witnesses=[]
    for wpar in (Q(0),Q(1,20),Q(1,10),Q(3,20),Q(1,5),Q(1,4),Q(3,10)):
        j=n-int(wpar*n)
        rw=R0+rx[j];zw=-Z-2*U+zx[j]
        for sign in (-1,1):
            yy=-zw*G.small_trig(B)+sign*rw*G.small_trig(B,True)
            zz=zw*G.small_trig(B,True)+sign*rw*G.small_trig(B)
            distance=100.
            for idx,(r,y,z,bb) in enumerate(blocks):
                if idx!=4:y=-y;bb=-bb
                dy=yy-y;dz=zz-z
                cb,sb=G.small_trig(bb,True),G.small_trig(bb)
                para=dy*cb+dz*sb;perp=-dy*sb+dz*cb
                ds=((r-M.absbox(para)).square()+perp.square()).sqrt()
                distance=min(distance,float(ds.l.min()))
            witnesses.append((distance,str(wpar),sign))
    held,param,sign=max(witnesses)
    hratio=float((I(held)/D).l);rratio=float((reach/D).l);Hratio=float((2*A/D).l)
    enough=Wlo>reach.h and (reach*I(K)).h<1 and hratio>.05 and rratio>.1 and Hratio>.2
    if check: assert enough,(Wlo,K,float(D.h),held,rratio,hratio,Hratio)
    wmax=bend/(ell*(1-Q(1,5)))
    return dict(a=str(a),ell=str(ell),tilt=str(bend),vertical=str(vertical),elbow=str(elbow),reach=str(radius),
                radial=n,angles=m,directions=[az+1,lat+1],D_upper=float(D.h),K_upper=K,support_lower=Wlo,
                held_lower=held,witness=[param,sign],held_over_D=hratio,reach_over_D=rratio,
                fixed_diameter_over_D=Hratio,whole_gram_exact=str(wmax**2/(2+wmax**2)),all=bool(enough))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k,v in [('a','39/100'),('ell','6/5'),('tilt','1/20'),('vertical','3/2'),('elbow','63/100'),('reach','37/100')]:
        ap.add_argument('--'+k,type=Q,default=Q(v))
    for k,v in [('radial',800),('angles',96),('az',80),('lat',64)]:ap.add_argument('--'+k,type=int,default=v)
    ap.add_argument('--inspect',action='store_true');o=ap.parse_args()
    d=audit(o.radial,o.angles,o.az,o.lat,o.a,o.ell,o.tilt,o.vertical,o.elbow,o.reach,not o.inspect)
    print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**d),sort_keys=True))
