"""Fixed-arclength, finitely bending closed annulus and the two complete rounded geometric fillings."""
from functools import lru_cache
import json
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
from numpy.polynomial.legendre import leggauss

R0, R1, ROUND = 1.003, 1.004, 1.001
RAMP0, RAMP1 = .004, .003
S, H, GAP, HALF_WIDTH = 2.94, 1.016, .010, .15
BASE_START = R0*np.pi/2-RAMP0/2
BASE_END = BASE_START+RAMP0
Z,W = leggauss(40)


def step(v):
    return v**3*(10.+v*(-15.+6.*v))


def primitive(v):
    return v**4*(2.5+v*(-3.+v))


def angle0(x):
    x = np.asarray(x,dtype=float)
    v = np.clip((x-BASE_START)/RAMP0,0.,1.)
    angle = np.where(x<=BASE_START,x/R0,(BASE_START+RAMP0*(v-primitive(v)))/R0)
    return np.where(x>=BASE_END,np.pi/2,angle), (1.-step(v))/R0


def base_tangent(x,lam):
    a,ap = angle0(x)
    p = np.sin(a)
    c = np.where(np.asarray(x)>=BASE_END,0.,np.cos(a))
    b = np.hypot(c,np.sqrt((1.-lam)*(1.+lam))*p)
    k = np.divide(lam*c*ap,b,out=np.zeros_like(b),where=b>0.)
    return b,lam*p,k


def base(x,lam):
    x = np.asarray(x,dtype=float)
    a = np.minimum(x,BASE_START)/R0
    px = R0*ellipeinc(a,lam*lam)
    pz = lam*R0*(1.-np.cos(a))
    ds = np.clip(x-BASE_START,0.,RAMP0)
    pts = BASE_START+ds[...,None]*(1+Z)/2
    tx,tz,_ = base_tangent(pts,lam)
    tail = np.maximum(x-BASE_END,0.)
    px += ds*np.sum(tx*W,axis=-1)/2+tail*np.sqrt((1.-lam)*(1.+lam))
    pz += ds*np.sum(tz*W,axis=-1)/2+tail*lam
    tx,tz,k = base_tangent(x,lam)
    return px,pz,tx,tz,k


def circle_piece(t,theta):
    t = np.asarray(t,dtype=float)
    amount = np.pi/2+theta
    arc = R1*amount+RAMP1
    phase0 = theta-RAMP1/(2*R1)
    width = np.clip(t,0.,RAMP1)
    xx = width[...,None]*(1+Z)/2
    angles = theta-RAMP1*primitive(xx/RAMP1)/R1
    dx = width*np.sum(np.cos(angles)*W,axis=-1)/2
    dz = width*np.sum(np.sin(angles)*W,axis=-1)/2
    middle = np.clip(t-RAMP1,0.,arc-2*RAMP1)
    ph = phase0-middle/R1
    dx += R1*(np.sin(phase0)-np.sin(ph))
    dz += R1*(np.cos(ph)-np.cos(phase0))
    end = np.clip(t-arc+RAMP1,0.,RAMP1)
    xx = end[...,None]*(1+Z)/2
    angles = -np.pi/2+RAMP1*primitive(1.-xx/RAMP1)/R1
    dx += end*np.sum(np.cos(angles)*W,axis=-1)/2
    dz += end*np.sum(np.sin(angles)*W,axis=-1)/2
    v = np.clip(t/RAMP1,0.,1.)
    e = np.clip((arc-t)/RAMP1,0.,1.)
    angle = np.where(t<RAMP1, theta-RAMP1*primitive(v)/R1,
                     np.where(t>arc-RAMP1,-np.pi/2+RAMP1*primitive(e)/R1,ph))
    tangent = np.stack((np.cos(angle),np.sin(angle)),axis=-1)
    curvature = -step(v)*step(e)/R1
    return np.stack((dx,dz),axis=-1),tangent,curvature


SOFT_LENGTH = H+float(base(S,1.)[1])+np.pi*R1+RAMP1+GAP
QUARTER = S+SOFT_LENGTH
PERIMETER = 4*QUARTER


@lru_cache(maxsize=128)
def lengths(lam):
    if not .02<=lam<=1.:
        raise ValueError("phase outside [.02,1]")
    x,z,tx,tz,_ = base(S,lam)
    theta = np.arcsin(lam)
    arc = R1*(np.pi/2+theta)+RAMP1
    displacement,_,_ = circle_piece(arc,theta)
    before = (SOFT_LENGTH-arc-H-z-displacement[1])/(1.+tz)
    after = SOFT_LENGTH-arc-before
    if min(before,after)<0:
        raise ArithmeticError((lam,before,after))
    return np.array([x,H+z]),np.array([tx,tz]),theta,arc,before,after


def quadrant(s,lam):
    s = np.asarray(s,dtype=float)
    foot,tangent,theta,arc,before,after = lengths(float(lam))
    x,z,tx,tz,k0 = base(np.minimum(s,S),lam)
    l = np.clip(s-S,0.,SOFT_LENGTH)
    t = np.clip(l-before,0.,arc)
    disp,tt,k = circle_piece(t,theta)
    end = np.maximum(l-before-arc,0.)
    X2 = foot+np.minimum(l,before)[...,None]*tangent+disp
    X2[...,1] -= end
    X = np.where((s<=S)[...,None],np.stack((x,H+z),axis=-1),X2)
    T = np.where((l<before)[...,None],tangent,
                 np.where((l>before+arc)[...,None],np.array([0.,-1.]),tt))
    T = np.where((s<=S)[...,None],np.stack((tx,tz),axis=-1),T)
    k = np.where(s<=S,k0,np.where((l>=before)&(l<=before+arc),k,0.))
    return X,T,k


def curve(u,lam):
    """Normalized material angle in radians. Returns planar position, arclength tangent, signed curvature."""
    u = np.asarray(u,dtype=float)
    arc = np.remainder(u/(2*np.pi),1.)*PERIMETER
    i = np.clip(np.floor(arc/QUARTER).astype(int),0,3)
    local = arc-i*QUARTER
    s = np.where((i%2)==0,local,QUARTER-local)
    X,T,k = quadrant(s,lam)
    R = np.stack((np.where(i<2,1.,-1.),np.where((i==0)|(i==3),1.,-1.)),axis=-1)
    X = X*R
    T = T*R*np.where(i%2==0,1.,-1.)[...,None]
    return X,T,k


def cylinder(y,u,lam):
    """True wall six-jets X,y,u,yy,yu,uu and outward normal. |y|<.15 is an unchanged open collar."""
    y,u = np.broadcast_arrays(np.asarray(y,dtype=float),np.asarray(u,dtype=float))
    X,T,k = curve(u,lam)
    zero = np.zeros_like(y)
    pos = np.stack((X[...,0],y,X[...,1]),axis=-1)
    N = np.stack((-T[...,1],zero,T[...,0]),axis=-1)
    ey = np.stack((zero,1.+zero,zero),axis=-1)
    du = (PERIMETER/(2*np.pi))*np.stack((T[...,0],zero,T[...,1]),axis=-1)
    duu = ((PERIMETER/(2*np.pi))**2*k)[...,None]*N
    return np.stack((pos,ey,du,np.zeros_like(pos),np.zeros_like(pos),duu),axis=-2),N


def rounded(u,theta,lam,side=1):
    """Side-preserving quarter roll to the upper/lower flat cap. theta=0 is at |y|=.15."""
    if side not in (-1,1):
        raise ValueError("side must be +/-1")
    u,theta = np.broadcast_arrays(np.asarray(u,dtype=float),np.asarray(theta,dtype=float))
    F,N = cylinder(side*HALF_WIDTH+np.zeros_like(u),u,lam)
    ey = np.zeros_like(N)
    ey[...,1] = side
    direction = np.cos(theta)[...,None]*N+np.sin(theta)[...,None]*ey
    return F[...,0,:]+ROUND*(direction-N),direction


def cap_horizontal_halfwidth(z,lam):
    """Halfwidth of the top/bottom planar inner offset at z=0 only."""
    if float(z)!=0.:
        raise ValueError("the certified diameter chord is at z=0")
    p,_,_ = quadrant(np.asarray(QUARTER),lam)
    return float(p[0])-ROUND


def main():
    out = Path("result")
    out.mkdir(exist_ok=True)
    rows = []
    for i,lam in enumerate([1.,.999,.98,.9,.75,.50,.25,.10,.02]):
        regular = np.arange(6144)*2*np.pi/6144
        p,t,theta,arc,before,after = lengths(lam)
        joins = np.array([0.,BASE_START,BASE_END,S,S+before,S+before+RAMP1,
                          S+before+arc-RAMP1,S+before+arc,QUARTER])
        phases = np.concatenate((joins,2*QUARTER-joins,2*QUARTER+joins,4*QUARTER-joins))
        u = np.unique(np.r_[regular,np.remainder(phases/PERIMETER,1.)*2*np.pi])
        wall,N = cylinder(0.,u,lam)
        X,T,k = curve(u,lam)
        th = np.linspace(0.,np.pi/2,19)
        rr,rn = rounded(u[None,:],th[:,None],lam)
        if np.max(np.abs(np.linalg.norm(T,axis=-1)-1))>3e-13:
            raise ArithmeticError("arclength speed mismatch")
        np.savez_compressed(out/f"four-marks-on-one-closed-material-annulus-{i}.npz",
                            lam=lam,u=u,wall_jets=wall,wall_normals=N,angle=th,
                            rounded_upper=rr,rounded_upper_normals=rn,curvature=k,
                            upperright=p,lowerupperaxis=cap_horizontal_halfwidth(0.,lam))
        xmax = cap_horizontal_halfwidth(0.,lam)+ROUND
        rows.append(dict(lam=lam,upper=p.tolist(),total_perimeter=PERIMETER,cap_before=before,
                         cap_arc=arc,cap_after=after,width=2*xmax,peak=float(np.max(np.abs(k))),
                         material_speed_defect=float(np.max(np.abs(np.linalg.norm(T,axis=-1)-1)))))
    (out/"summary.json").write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows,indent=2))


if __name__ == "__main__":
    main()
