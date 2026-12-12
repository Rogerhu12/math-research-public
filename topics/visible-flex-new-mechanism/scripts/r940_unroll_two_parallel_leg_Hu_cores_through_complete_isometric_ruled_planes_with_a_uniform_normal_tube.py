"""A complete family of isometric ruled planes, restricted to two moving, separated Hu disks."""
from fractions import Fraction as F
from math import factorial,isqrt
import numpy as np
from numpy.polynomial.legendre import leggauss
import r940_certify_one_whole_isometric_hu_bending_disk_with_both_macro_distances_and_all_core_and_hard_rolling_contacts as old

rho=F(31,100);width=F(3,250);mu=F(1,25)
u,wu=leggauss(8);u=(u+1)/2;wu=wu/2


def states(t):
    def smooth(x):
        y=float(np.clip(x,0.,1.))
        return y**3*(10+y*(-15+6*y))
    lift=smooth(3*t);alpha=1.-smooth(3*t-1.)
    rotation=(np.pi/2)*smooth(3*t-2.)
    return alpha,.915+.135*lift,rotation


def curve(p,alpha):
    """Integrate the real tangent angle. Its curvature is continuous at both splice points."""
    r=float(rho);w=float(width);s0=r*np.pi/2-w/2
    x=np.abs(p);first=np.minimum(x,s0);v=np.clip((x-s0)/w,0.,1.)
    a=alpha*first/r
    X=first*np.sinc(a/np.pi)
    Y=.5*(alpha/r)*first**2*np.sinc(a/(2*np.pi))**2
    q=v[:,None]*u
    phase=(alpha/r)*(s0+w*(q-q*q/2))
    X+=w*v*(np.cos(phase)@wu);Y+=w*v*(np.sin(phase)@wu)
    tail=np.maximum(0.,x-(s0+w))
    X+=tail*np.cos(alpha*np.pi/2);Y+=tail*np.sin(alpha*np.pi/2)
    phi=alpha*(first+w*(v-v*v/2))/r
    curvature=np.where(x<s0,alpha/r,np.where(x<s0+w,alpha*(1-v)/r,0.))
    return np.sign(p)*X,Y,np.sign(p)*phi,curvature


def coordinates(px,yy,t,frame):
    alpha,h,beta=states(t)
    X,Y,phi,_=curve(px,alpha);sb,cb=np.sin(beta),np.cos(beta)
    position=np.c_[X,Y-.5*alpha+sb*yy,h+cb*yy]@frame.T
    normal=np.c_[cb*np.sin(phi),-cb*np.cos(phi),sb*np.cos(phi)]@frame.T
    return position,normal


def disk(mat,t,frame):
    p=float(old.LAM)*mat[:,:,0];q=float(mu)*mat[:,:,1];alpha,h,beta=states(t)
    X,Y,phi,curv=curve(p[0],alpha);cs,sn=np.cos(phi),np.sin(phi)
    z=np.zeros((*p.shape,3));z[0,:,0]=X;z[0,:,1]=Y-.5*alpha
    z[:,:,2]=np.cos(beta)*q;z[0,:,2]+=h;z[1:,:,0]=p[1:]*cs;z[1:,:,1]=p[1:]*sn
    z[:,:,1]+=np.sin(beta)*q
    for i,(j,k) in enumerate(((1,1),(1,2),(2,2)),3):
        z[i,:,0]-=curv*sn*p[j]*p[k];z[i,:,1]+=curv*cs*p[j]*p[k]
    return z@frame.T


def certificate():
    # 333/106 < pi < 355/113. Bounding the smooth splice against the sharp
    # round U uses sup angle displacement w/(2r), over total length w.
    p=old.LAM*old.A;pi_lo=F(333,106);newr=old.R;bc=F(1,2);z0=F(183,200);z1=F(21,20)
    angle=width/(2*rho);pos=width*angle
    y=max(bc,p-rho*pi_lo/2+rho-bc)
    cap=old.sqrt_up((rho+pos)**2+(y+pos)**2)
    initial_height=z0+mu*old.A
    hard=old.sqrt_down((old.RE-cap)**2+(z0-mu*old.A-old.Z0)**2)
    # The material orientation agrees with the top outer rim: in this frame
    # the OUTWARD normal is (sin(phi),-cos(phi),0), hence the inner center
    # on a straight leg has horizontal first coordinate rho-R.
    dpad=rho-newr
    shifted=max(bc-newr,old.sqrt_up(dpad*dpad+y*y))+pos+newr*angle
    ball=old.sqrt_up(shifted**2+initial_height**2)+newr
    e=old.LAM*old.B;yext=max(bc,e-rho*pi_lo/2+rho-bc)
    ext=old.sqrt_up((rho+pos)**2+(yext+pos)**2+(z0+mu*old.B)**2)
    direct=p-rho-pos;unmarked=old.sqrt_down(p*p+z1**2)-old.HARD
    err=2*width*angle**8/factorial(8)
    assert err<F(2,10**20) and ball<old.HARD and ext<old.HARD
    assert hard>2*newr and z1-mu*old.A-old.Z0>2*newr
    assert 2*(z0-mu*old.A)>2*newr and newr/rho<1
    assert direct>F(3,10)*old.D and unmarked>F(13,100)
    return dict(initial_expanded_disk_radius_upper=str(ext),inward_offset_balls_radius_upper=str(ball),
                hard_lifting_distance_lower=str(hard),hard_unrolling_distance_lower=str(z1-mu*old.A-old.Z0),
                start_opposite_distance_lower=str(2*(z0-mu*old.A)),two_sign_material_lower=str(direct),
                unmarked_lower=str(unmarked),complete_plane_reach_lower=str(rho),quadrature_analytic_error=str(err),
                low_pose_mixed_error=str(low_pose_error()),raised_rim_tangent_screen=all_rim_extensions())



def low_pose_error():
    # The old low parallel-leg placement has a true hard-rim/soft-tip shortcut.
    s=F(9,100);p=old.LAM*old.A;r=F(27,100)
    lo,hi=F(333,106),F(355,113)
    ylo=p-rho*hi/2+rho-F(1,2);yhi=p-rho*lo/2+rho-F(1,2)
    ex=F(636,1000)-rho-F(3,5)*s
    ey=max(abs(F(848,1000)-y-F(7,5)*s) for y in (ylo,yhi))
    ez=old.Z0-F(7,10)+F(4,5)*s
    d=old.sqrt_up(ex*ex+ey*ey+ez*ez)+width**2/(2*rho)+s*s/r
    angle=F(117,100)
    assert d<2*r*old.signed_trig(angle,1,9)[0]
    intrinsic=2*s+2*r*angle
    end2=(p-F(636,1000))**2+F(848,1000)**2+(old.Z1-old.Z0)**2
    return (end2-intrinsic**2)/(end2+intrinsic**2)


def all_rim_extensions():
    """Fixed-direction dual lower bound on the best two-geodesic extrapolation majorant."""
    unit=10**9;side=1<<20;R=270259000
    def up(a,b):return -((-a)//b)
    def cn(a):return (a,a)
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def neg(a):return -a[1],-a[0]
    def mul(a,b):
        v=[x*y for x in a for y in b]
        return min(v)//unit,up(max(v),unit)
    def trig(a,b):
        def cs(i):return unit*(side*side-i*i),side*side+i*i
        def sn(i):return 2*unit*side*i,side*side+i*i
        c0,c1,s0,s1=cs(b),cs(a),sn(a),sn(b)
        return ((c0[0]//c0[1],up(*c1)),(s0[0]//s0[1],up(*s1)))
    def absmin(x):return max(x[0],-x[1],0)
    pending=[(g,j,0,side,0,side,0) for g in range(2) for j in range(4)]
    minval=2*unit;depth=leaves=0
    while pending:
        g,j,a,b,c,d,n=pending.pop()
        tc,ts=trig(a,b)
        if g==0:
            x=mul(cn(310000000),ts);y=add(mul(cn(310000000),add(cn(unit),neg(tc))),cn(-500000000))
        else:
            x=cn(310000000)
            y=add(cn(-190000000),(a*698100000//side,up(b*698100000,side)))
            tc,ts=cn(0),cn(unit)
        ca,sa=trig(c,d)
        for j0 in range(j):ca,sa=neg(sa),ca
        dx=add(mul(cn(1060000000),ca),neg(x));dy=add(mul(cn(1060000000),sa),neg(y))
        t=add(mul(tc,dx),mul(ts,dy));dt=max(abs(t[0]),abs(t[1]))
        d2=absmin(dx)**2+absmin(dy)**2+568400000**2
        result=isqrt(d2)-up(R*(d2+dt*dt),2*d2)-233000-5231000
        if result>541000000:
            minval=min(minval,result);depth=max(depth,n);leaves+=1
        elif n>36:raise ArithmeticError('unresolved rim direction cell')
        elif b-a>d-c:
            m=(a+b)//2;pending.extend(((g,j,a,m,c,d,n+1),(g,j,m,b,c,d,n+1)))
        else:
            m=(c+d)//2;pending.extend(((g,j,a,b,c,m,n+1),(g,j,a,b,m,d,n+1)))
    return dict(lower_ticks=minval,denominator=unit,boxes=leaves,max_depth=depth)


if __name__=='__main__':
    for key,val in certificate().items():print(key,val)
