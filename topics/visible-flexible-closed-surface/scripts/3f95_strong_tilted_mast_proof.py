"""All-phase enclosure of the high rigid dome, short planar actuator and stationary lower body."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('3f95_strong_tilted_centers_proof.py')
sp=importlib.util.spec_from_file_location('centers',p)
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
G,I,QI=P.G,P.I,P.G.rat

L=QI(Q(63,100));Y=QI(Q(1,10));Z=QI(Q(73,50));B=QI(Q(1,20))
ELL=QI(Q(1,2));E=QI(Q(1,5));D=QI(Q(1,20));EL=QI(Q(9,200));SHIFT=QI(Q(53,100))


def pos(x):return I(np.maximum(0,x.l),np.maximum(0,x.h))
def absbox(x):return P.absolute(x)
def hull(a,b):return I(np.minimum(a.l,b.l),np.maximum(a.h,b.h))
def minimum(x,y):
    a,b=I.co(x),I.co(y)
    return I(np.minimum(a.l,b.l),np.minimum(a.h,b.h))
def power(x,k):
    p=x.square()
    return p if k==2 else p*x if k==3 else x

def trap(x,e,order):
    v=power(pos(x),order)-power(pos(x-e),order)-power(pos(x-(1-e)),order)+power(pos(x-1),order)
    return v/(math.factorial(order)*e*(1-e))

def smooth2(x):
    y=minimum(x,1-x)
    k=minimum(y/E,1)
    left=E*trap(k,D,3)
    left=left+pos(y-E)
    lo=left/(1-E)
    a=I(np.where(x.h<=.5,lo.l,np.where(x.l>=.5,(1-lo).l,np.minimum(lo.l,(1-lo).l))),
        np.where(x.h<=.5,lo.h,np.where(x.l>=.5,(1-lo).h,np.maximum(lo.h,(1-lo).h))))
    # Full interval derivatives use monotonic clipped-ramp endpoints below.
    return a

def smooth_derivatives(x):
    y=minimum(x,1-x)
    k=minimum(y/E,1)
    s=I(trap(I(k.l),D,2).l,trap(I(k.h),D,2).h)/(1-E)
    v=minimum(minimum(k,1-k)/D,1)
    mag=v/(E*(1-E)*(1-D))
    mag=I(np.maximum(mag.l,0.),np.maximum(mag.h,0.))
    side=I(np.where(x.h<.5,1.,np.where(x.l>.5,-1.,-1.)),np.where(x.h<.5,1.,np.where(x.l>.5,-1.,1.)))
    return s,mag*side

def exponential(x):
    assert np.min(x.l)>-.1 and np.max(x.h)<.6
    val=QI(Q(1,math.factorial(19)))
    for k in range(18,-1,-1):val=val*x+QI(Q(1,math.factorial(k)))
    radius=QI(2*Q(3,5)**20/math.factorial(20))
    return val+I(-radius.h,radius.h)

def prefix(g,step,inc):
    n=len(g.l)-1
    lo=np.zeros(n+1);hi=np.zeros(n+1)
    v=I(g.l[:-1] if inc else g.l[1:],g.h[1:] if inc else g.h[:-1])*step
    for j in range(n):
        lo[j+1]=G.down(lo[j]+v.l[j]);hi[j+1]=G.up(hi[j]+v.h[j])
    return I(lo,hi)

def cell(v):return hull(v[:-1],v[1:])

def concatenate(a):
    return I(np.concatenate([z.l for z in a]),np.concatenate([z.h for z in a]))

def rotate_arms(r,z,b,height):
    return r,-z*G.small_trig(b),height+z*G.small_trig(b,True),I(np.broadcast_to(b.l,r.l.shape),np.broadcast_to(b.h,r.h.shape))

def checked(n=1600,m=128,az=128,lat=96):
    xnode=I(np.arange(n+1))/n
    angle=G.PI*trap(xnode,EL,2)/2
    co=G.small_trig(angle,True);sn=G.small_trig(angle)
    ir=prefix(co,L/n,False);iz=prefix(sn,L/n,True)
    Wi,Hi=ir[-1],iz[-1]
    H=Y+Hi;inner=2*Wi;outer=inner*exponential(ELL);waist=outer+Wi
    O=H-SHIFT
    x=I(np.arange(n),np.arange(1,n+1))/n
    unit=I(np.ones(n));zero=I(np.zeros(n));v=I(np.arange(m),np.arange(m)+1)*2/m-1
    rg=[cell(ir),Wi*unit,2*Wi-cell(ir)[::-1]]
    zg=[Z+2*Hi-cell(iz),Z*(1-x)+Hi,cell(iz)[::-1]]
    dr=[cell(co),zero,cell(co)[::-1]]
    dz=[cell(sn),unit,cell(sn)[::-1]]
    support=100.;K=float((G.PI/(2*L*(1-EL))).h)
    K=max(K,float((I(1)/Wi).h))
    blocks=[]
    for r,z,rs,zp in zip(rg,zg,dr,dz):
        blocks.append(rotate_arms(r,z,B,H))
        su=r*zp+z*rs+SHIFT*(rs*G.small_trig(B,True)-zp*G.small_trig(B))
        support=min(support,float(np.min(su.l)))
    radius=inner*exponential(ELL*x)
    betanode=B*(1-smooth2(xnode));b=cell(betanode)
    s,s2=smooth_derivatives(x)
    w=-B*s/ELL
    bp=w/radius
    bpp=-B*s2/(radius.square()*ELL.square())-bp/radius
    cb,sb=G.small_trig(b,True),G.small_trig(b)
    blocks.append((radius,zero,H*unit,b))
    full_angles=(1-v.square()).sqrt()
    for start in range(0,n,20):
        j=np.arange(start,min(n,start+20))
        r,bb,ww,bbp,bbpp,c0,s0=[y[j,None] for y in (radius,b,w,bp,bpp,cb,sb)]
        slope=ww*v;den=(1+slope.square()).sqrt()
        h=(SHIFT*c0-slope*(r+SHIFT*s0*v))/den
        support=min(support,float(np.min(h.l)))
        a=((2*bbp+r*bbpp)*v+bbp*slope.square()*v)/(den*den.square())
        c=bbp*v/den;off=bbp*full_angles/den.square()
        k=(absbox(a+c)+((a-c).square()+4*off.square()).sqrt())/2
        K=max(K,float(np.max(k.h)))
    R=outer+cell(ir);z=H-cell(iz);cc=cell(co);ss=cell(sn)
    for sg in (-1,1):
        blocks.append((R,zero,sg*z,zero))
        h=R*ss+(z-sg*O)*cc
        support=min(support,float(np.min(h.l)))
    blocks.append((waist*unit,zero,Y*(2*x-1),zero))
    support=min(support,float(waist.l));K=max(K,float((I(1)/outer).h))
    # The weak lower disk has the same pointwise analytic enclosure as the registered simple profile.
    R=outer*x;lowB=QI(Q(11,500))
    lb=lowB*(1-x.square())*(1-x.square()).square()
    lp=-6*lowB*x*(1-x.square()).square()/outer
    lpp=-6*lowB*(1-x.square())*(1-5*x.square())/outer.square()
    lw=R*lp
    h=((H+O)*G.small_trig(lb,True)-absbox(lw*R))/(1+lw.square()).sqrt()
    support=min(support,float(np.min(h.l)))
    K=max(K,float(np.max((absbox(2*lp+R*lpp)+absbox(lp)*(1+lw.square())).h)),
          float(np.max((2*absbox(lp)).h)))
    blocks.append((R,zero,-H*unit,-lb))
    blocks=[tuple(I(np.broadcast_to(z.l,b[0].l.shape),np.broadcast_to(z.h,b[0].h.shape)) for z in b) for b in blocks]
    # At every calculated direction, each radial interval is a whole native ring of azimuths.
    R,CY,CZ,BETA=[concatenate([b[j] for b in blocks]) for j in range(4)]
    cb,sb=G.small_trig(BETA,True),G.small_trig(BETA)
    # Width is even under antipodal reversal. The reflection x -> -x is exact.
    # With spherical theta in [0,pi] and elevation in [-pi/2,pi/2], all directions occur.
    # Azimuth lives in [0,pi] after x-reflection AND simultaneous antipodal reversal of elevations.
    al=I(np.arange(az+1))*G.PI/az
    el=I(np.arange(lat+1))*G.PI/lat-G.PI/2
    sy=P.periodic(al);cz=P.periodic(el,True);sz=P.periodic(el)
    upper=0.
    for latitude in range(lat+1):
        Ydir=sy*cz[latitude]
        zz=sz[latitude]
        for k0 in range(0,az+1,8):
            yy=Ydir[k0:k0+8,None]
            # |e dot n_plane|=|z cos b-y sin b|. Endpoint max/min over the entire native circle.
            rot=zz*cb-yy*sb
            delta=R*(1-rot.square()).sqrt()
            c=CY*yy+CZ*zz
            wid=G.up(np.max((c+delta).h,axis=1)-np.min((c-delta).l,axis=1))
            upper=max(upper,float(np.max(wid)))
    gap=G.PI/(2*az)+G.PI/(2*lat)
    Dmax=I(upper)/(1-gap.square()/2)
    # Witness at 91/100 in the top elbow and sin(u)=-1.
    assert n%100==0
    j=91*n//100;rw=ir[j];zw=Z+2*Hi-iz[j]
    yy=-zw*G.small_trig(B)-rw*G.small_trig(B,True)
    zz=H+zw*G.small_trig(B,True)-rw*G.small_trig(B)
    held=100.
    for k,(rad,y,z,bb) in enumerate(blocks):
        if k<4:y=-y;bb=-bb
        vv=yy-y;ww=zz-z;cb=G.small_trig(bb,True);sb=G.small_trig(bb)
        q=vv*cb+ww*sb;t=-vv*sb+ww*cb
        ds=((rad-absbox(q)).square()+t.square()).sqrt()
        held=min(held,float(np.min(ds.l)))
    reach=QI(Q(73,200))
    ratios=dict(reach_over_D=float((reach/Dmax).l),held_over_D=float((I(held)/Dmax).l))
    assert support>reach.h and (reach*I(K)).h<1 and ratios['reach_over_D']>.1 and ratios['held_over_D']>.05,(support,K,held,float(Dmax.h),ratios)
    return dict(radial=n,angular=m,directions=[az+1,lat+1],max_directional_width=upper,
                D_upper=float(Dmax.h),all_support_lower=support,all_K_upper=K,
                held_lower=held,reach='73/200',waist_lower=float(waist.l),
                rigid_cylinder_radius=[float(Wi.l),float(Wi.h)],exact_whole_gram='1/129',**ratios)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--radial',type=int,default=1600)
    ap.add_argument('--angular',type=int,default=128);ap.add_argument('--az',type=int,default=128)
    ap.add_argument('--lat',type=int,default=96);o=ap.parse_args()
    r=checked(o.radial,o.angular,o.az,o.lat)
    print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**r),sort_keys=True))
