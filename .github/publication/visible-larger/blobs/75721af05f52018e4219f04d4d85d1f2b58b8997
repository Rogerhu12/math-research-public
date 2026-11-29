"""The actual elliptic flat roof, rounded side, raised far end and marked lower plate."""
import numpy as np
from scipy.special import fresnel
from r1028_registered_two_height_annulus import A,B,LOG,clock,arch,physical_breaks,rot_y,rot_z

LEFT=1.96
TIP=6.8
MAJOR=(TIP+LEFT)/2
CX=(TIP-LEFT)/2
MINOR=3.0
RHO=.41
TAU=.012
HALF=RHO*np.pi/2+TAU/2
LIFT=.32
START=2.05
FINISH=6.60
# Four distinct C^(2,alpha) point types. Three in one plane and the fourth
# starts .0008 below it, so the marked centers are affinely independent.
MARKS=((-1.,-.6,.21,.00055,0.),(.60,-.65,.37,.00055,0.),
       (.10,.75,.55,.00055,0.),(.75,.39,.73,.00055,-.0008))
RAD=.18


def wall_profile(l):
    l=np.asarray(l,float)
    u=np.minimum(l,2*HALF-l);v=np.minimum(u,TAU)
    factor=np.sqrt(np.pi*RHO*TAU)
    fs,fc=fresnel(v/factor)
    angle0=TAU/(2*RHO);middle=(u-TAU/2)/RHO
    d=factor*fc+np.where(u>TAU,RHO*(np.sin(middle)-np.sin(angle0)),0.)
    z=-factor*fs+np.where(u>TAU,RHO*(np.cos(middle)-np.cos(angle0)),0.)
    au=np.where(u<=TAU,u*u/(2*RHO*TAU),middle)
    h=-factor*fresnel(TAU/factor)[0]-RHO*np.cos(angle0)
    flip=l>HALF
    angle=np.where(flip,np.pi-au,au)
    z=np.where(flip,2*h-z,z)
    rate=np.minimum(u/TAU,1.)/RHO
    return d,z,angle,rate


def roof_lift(x):
    v=np.clip((np.asarray(x)-START)/(FINISH-START),0.,1.)
    f=v**3*(10+v*(-15+6*v))
    d=30*v*v*(1-v)**2/(FINISH-START)
    dd=60*v*(1-v)*(1-2*v)/(FINISH-START)**2
    return LIFT*f,LIFT*d,LIFT*dd


def bottom_marks(x,y):
    h,hx,hy,hxx,hxy,hyy=(np.zeros_like(x) for _ in range(6))
    for a,b,p,amplitude,height in MARKS:
        dx=(x-a)/RAD;dy=(y-b)/RAD;u=dx*dx+dy*dy
        good=u<1;v=np.maximum(1-u,0);k=1+p/2
        uk=np.maximum(u,np.finfo(float).tiny)
        core=height+amplitude*u**k
        cp=amplitude*k*uk**(k-1);cpp=amplitude*k*(k-1)*uk**(k-2)
        f=v**5*core;du=-5*v**4*core+v**5*cp
        ddu=20*v**3*core-10*v**4*cp+v**5*cpp
        h+=np.where(good,f,0.)
        hx+=np.where(good,2*dx*du/RAD,0.);hy+=np.where(good,2*dy*du/RAD,0.)
        hxx+=np.where(good,(2*du+4*ddu*dx*dx)/RAD**2,0.)
        hyy+=np.where(good,(2*du+4*ddu*dy*dy)/RAD**2,0.)
        hxy+=np.where(good,4*ddu*dx*dy/RAD**2,0.)
    return h,hx,hy,hxx,hxy,hyy


def ellipse(q):
    c=np.cos(q);s=np.sin(q)
    co=c*c/MAJOR**2+s*s/MINOR**2
    mid=CX*c/MAJOR**2
    r=(mid+np.sqrt(mid*mid+co*(1-CX**2/MAJOR**2)))/co
    x=r*c;y=r*s
    t=np.arctan2(y/MINOR,(x-CX)/MAJOR)
    return x,y,t


def curv(j):
    a,b,aa,ab,bb=(j[...,i,:] for i in range(1,6))
    nn=np.cross(a,b);area=np.linalg.norm(nn,axis=-1)
    n=nn/area[...,None]
    dot=lambda x,y:np.sum(x*y,axis=-1)
    e,f,g=dot(a,a),dot(a,b),dot(b,b)
    l,m,w=dot(aa,n),dot(ab,n),dot(bb,n)
    h=(l*g-2*m*f+w*e)/(2*area**2)
    delta=np.sqrt(np.maximum(0.,h*h-(l*w-m*m)/area**2))
    return n,np.maximum(abs(h-delta),abs(h+delta))


def planes(x,y,bottom=False):
    h,s,ss=roof_lift(x)
    z0=float(wall_profile(np.array([2*HALF]))[1][0]) if bottom else 0.
    if bottom:
        mark,mx,my,mxx,mxy,myy=bottom_marks(x,y)
    else:
        mark,mx,my,mxx,mxy,myy=(0*x for _ in range(6))
    z=z0+h+mark
    n=np.stack((-s-mx,-my,np.ones_like(x)),axis=-1)
    n/=np.linalg.norm(n,axis=-1,keepdims=True)
    if bottom:n=-n
    # For a Cartesian graph the absolute curvature is bounded by the Hessian norm.
    trace=ss+mxx+myy;dif=ss+mxx-myy
    hb=(abs(trace)+np.hypot(dif,2*mxy))/2
    p=np.stack((x,y,z),axis=-1)
    return p,n,hb


def wall(q,latitude):
    """Six exact derivatives in (profile arclength, ellipse normal angle)."""
    _,_,t=ellipse(q)
    normal=np.stack((np.cos(t)/MAJOR,np.sin(t)/MINOR),axis=-1)
    normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
    cos,sin=normal.T
    n=np.column_stack((cos,sin,0*cos));tan=np.column_stack((-sin,cos,0*cos))
    den=np.hypot(MAJOR*cos,MINOR*sin)
    p0=np.column_stack((CX+MAJOR**2*cos/den,MINOR**2*sin/den,0*cos))
    rad=MAJOR**2*MINOR**2/den**3
    radp=-3*rad*(MINOR**2-MAJOR**2)*sin*cos/den**2
    d,z,angle,k=wall_profile(latitude)
    vz=np.array([0.,0.,1.])
    st=lambda a:np.asarray(a)[:,None,None]
    p=p0+st(d)*n+st(z)*vz
    pl=st(np.cos(angle))*n-st(np.sin(angle))*vz
    pg=(rad[None,:,None]+st(d))*tan
    pll=-st(k)*(st(np.sin(angle))*n+st(np.cos(angle))*vz)
    plg=st(np.cos(angle))*tan
    pgg=radp[None,:,None]*tan-(rad[None,:,None]+st(d))*n
    h,dx,dxx=roof_lift(p[...,0])
    p[...,2]+=h
    for u,v,w in ((pll,pl,pl),(plg,pl,pg),(pgg,pg,pg)):
        u[...,2]+=dx*u[...,0]+dxx*v[...,0]*w[...,0]
    for u in (pl,pg):u[...,2]+=dx*u[...,0]
    j=np.stack((p,pl,pg,pll,plg,pgg),axis=-2)
    normals,kappa=curv(j)
    return p,normals,kappa


def rigid_rings(q,level=2):
    er=np.column_stack((np.cos(q),np.sin(q),0*q))
    theta_samples=(9,13,17)[level]
    grip=(np.linspace(0,A,theta_samples+1)[:-1,None,None]*er)[1:]
    grip_n=np.broadcast_to([0.,0.,1.],grip.shape).copy()
    x,y,_=ellipse(q);radius=np.hypot(x,y)
    v=np.linspace(0,1,theta_samples+1)[1:,None]
    radii=B+(radius-B)*v
    top=planes(radii*np.cos(q),radii*np.sin(q))
    # Top includes the first wall ring; bottom includes the last wall ring.
    lat=np.unique(np.r_[np.linspace(0,2*HALF,2*theta_samples+1),TAU/2,TAU,HALF,2*HALF-TAU,2*HALF-TAU/2])[1:-1]
    side=wall(q,lat)
    radii=np.linspace(1,0,theta_samples+1)[:-1,None]*radius
    bottom=planes(radii*np.cos(q),radii*np.sin(q),True)
    pole=planes(np.array([0.]),np.array([0.]),True)
    p=np.concatenate((top[0],side[0],bottom[0]),axis=0)
    n=np.concatenate((top[1],side[1],bottom[1]),axis=0)
    facts=dict(top_hessian=float(np.max(top[2])),side_principal=float(np.max(side[2])),
               bottom_hessian=float(np.max(bottom[2])),eccentric_top_tip=[TIP,0.,LIFT],
               mark_xyz=[[a,b,float(wall_profile(np.array([2*HALF]))[1][0]+h)] for a,b,_,_,h in MARKS])
    return grip,grip_n,p,n,pole[0],pole[1],facts


def analytic_macro(d,z):
    # Pointwise convex-hull bounds on each B-spline radial blend. Every real
    # trigonometric factor is bounded by one, including the entire warped tail.
    shape,_=d.split(z)
    byrow=np.sum(np.abs(shape),axis=(1,2))
    correction=float(np.max(byrow,initial=0.))
    # Monotonic tilt clock and one-humped nonnegative elevation bound the entire
    # continuous seed on each actual interval; the S1 angular maximization is exact.
    cut=np.unique(np.r_[np.linspace(A,B,65),physical_breaks(),A*np.exp(LOG*np.array([d.spec["ramp"],.5,1-d.spec["ramp"]]))])
    hh=arch(cut)[0];ff=clock(cut,d.spec["ramp"])[0]
    local=np.maximum(hh[:-1],hh[1:])*np.cos(d.theta/2)+cut[1:]*np.sin(d.theta*ff[:-1])
    arm=B+max(hh)*np.sin(d.theta/2)+correction
    high=float(np.max(local))+correction
    initial_high=max(LIFT,high)
    outer_horizontal=2*MAJOR+2*(RHO+TAU)
    horizontal=max(outer_horizontal,2*arm,arm+TIP+RHO+TAU)
    depth=max(2*(RHO+TAU)+.002,high)
    upper=float(np.hypot(horizontal,initial_high+depth))
    old_tip=(TIP,0.,LIFT)
    final_z=TIP*np.sin(2*d.theta)+LIFT*np.cos(2*d.theta)
    held=max(0.,float(final_z-initial_high))
    return dict(basis_l1_world_correction_upper=correction,initial_z_upper=float(initial_high),
                initial_whole_diameter_upper=upper,held_lower=held,grip_diameter=2*A,
                held_ratio_lower=held/upper,grip_ratio_lower=2*A/upper,terminal_old_tip=old_tip,
                terminal_tip_z=float(final_z),theta=d.theta,whole_E3_strict_if_embedded=True,
                E3_argument="In the unheld outer frame four affine-independent points of distinct intrinsic surface differentiability fix any ambient isometry, including reflections. Both terminal disks include the same origin with different tangent planes there; embedded equality would give a unique plane.",
                rigorous_scope="analytic inequalities for coefficients as real numbers; numerical evaluation is floating point; reach and embedding separate")


def registered(d,alpha):
    turn=rot_z(alpha);s0=rot_y(d.theta)
    active=turn@s0@turn.T
    return s0@active.T,turn
