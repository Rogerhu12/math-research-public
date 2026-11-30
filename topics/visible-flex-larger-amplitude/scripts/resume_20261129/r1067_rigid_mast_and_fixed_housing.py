"""The moving rigid R1067 mast and the stationary marked housing.

The main shoulder is external to this module. Physical meridian l increases
from the crown pole across the shaft and foot to the annulus. A polynomial
seed turn and its true normal offset specify a single C2 Cartesian surface.
Every jet below differentiates that same position; the seed parameter need
not be arclength. The radius-.48 foot uses a convex parallel turn in place of
the angle mollifier in R1067, with the same strict curvature and size margins.
"""
import numpy as np


A, B, H = 1.02, 4.65, 10.8
TAU = 2*np.pi
FOOT_WIDTH, FOOT_RADIUS = .006, .48
CROWN_WIDTH, CROWN_SEED_RADIUS = .003, .009
FOOT_RISE = FOOT_RADIUS + FOOT_WIDTH/2
SHAFT_RADIUS = A - FOOT_RISE
CROWN_RADIUS = SHAFT_RADIUS - CROWN_SEED_RADIUS
TOP_FLAT_RADIUS = CROWN_SEED_RADIUS - CROWN_WIDTH/2
CROWN_SHAFT_HEIGHT = H - CROWN_WIDTH/2
SIDE_WIDTH, SIDE_OFFSET, ROOF_STRIP = .015, .50, .035
BOTTOM_RADIUS = B + ROOF_STRIP
FOOT_START = TOP_FLAT_RADIUS + CROWN_WIDTH + CROWN_SHAFT_HEIGHT - FOOT_RISE
ANNULUS_START = FOOT_START + FOOT_WIDTH
TOP_SCALE = ANNULUS_START + (B-A)
TOP_JOIN = ANNULUS_START/TOP_SCALE
SIDE_SCALE = ROOF_STRIP + SIDE_WIDTH + 1.
SIDE_DOWN = 1.-SIDE_WIDTH
MARKS = ((-1.,-.6,.21,0.),(.60,-.65,.37,0.),(.10,.75,.55,0.),(.75,.39,.73,-1.))


def active_radius(u):
    return A + (np.asarray(u)-TOP_JOIN)*TOP_SCALE


def top_breaks():
    l = (0., TOP_FLAT_RADIUS, TOP_FLAT_RADIUS+CROWN_WIDTH,
         TOP_FLAT_RADIUS+CROWN_WIDTH+CROWN_SHAFT_HEIGHT-(H-.5),
         FOOT_START, ANNULUS_START, TOP_SCALE)
    return np.asarray(l)/TOP_SCALE


def side_breaks():
    return np.asarray((0.,ROOF_STRIP,ROOF_STRIP+SIDE_WIDTH,
                       ROOF_STRIP+SIDE_WIDTH+SIDE_DOWN,SIDE_SCALE))/SIDE_SCALE


def _pair(x,y):
    return np.stack(np.broadcast_arrays(x,y),axis=-1)


def _turn(s,width,offset):
    """Positive quarter turn. Output planar displacement, d/ds, d2/ds2.

    Position in the (forward, turned) basis is the polynomial seed integral
    plus offset*(sin(beta),1-cos(beta)). The derivative is parallel to
    (cos(beta),sin(beta)); its speed is seed_speed+offset*beta_s.
    Thus the curvature beta_s/speed is <=1/offset, including both joins.
    """
    t = np.clip(np.asarray(s,float)/width,0.,1.)
    v = t**3*(10+t*(-15+6*t))
    # Use the complementary endpoint polynomial near one.
    c = (1-t)**3*(1+3*t+6*t*t)
    prim = t**4*(2.5+t*(-3+t))
    seed = width*_pair(t-prim,prim)
    j = 30*t*t*(1-t)**2/width
    jj = 60*t*(1-t)*(1-2*t)/width**2
    speed = np.hypot(c,v)
    co, si = c/speed, v/speed
    beta_s = j/speed**2
    speed_s = j*(v-c)/speed
    beta_ss = jj/speed**2 - 2*beta_s*speed_s/speed
    tang = _pair(co,si)
    left = _pair(-si,co)
    pos = seed + offset*_pair(si,1-co)
    full_speed = speed + offset*beta_s
    first = full_speed[...,None]*tang
    second = (speed_s+offset*beta_ss)[...,None]*tang + (full_speed*beta_s)[...,None]*left
    return np.stack((pos,first,second),axis=-2)


def _line(s,r,z,dr,dz):
    s = np.asarray(s,float); zero = np.zeros_like(s)
    return np.stack((_pair(r+dr*s,z+dz*s),_pair(dr+zero,dz+zero),_pair(zero,zero)),axis=-2)


def _lift(profile,q,scale=1.):
    """Revolve a real meridian and differentiate the linear material parameter."""
    rr,rz = profile[...,0,0],profile[...,0,1]
    pr,pz = scale*profile[...,1,0],scale*profile[...,1,1]
    sr,sz = scale**2*profile[...,2,0],scale**2*profile[...,2,1]
    c,s = np.cos(q),np.sin(q); zero = np.zeros_like(c)
    def vec(r,h):
        return np.stack((r*c,r*s,h),axis=-1)
    def angular(r):
        return np.stack((-r*s,r*c,zero),axis=-1)
    return np.stack((vec(rr,rz),vec(pr,pz),angular(rr),vec(sr,sz),angular(pr),vec(-rr,zero)),axis=-2)


def _mast_meridian(l):
    l = np.asarray(l,float)
    cf = TOP_FLAT_RADIUS
    stop = cf+CROWN_WIDTH
    flat = _line(l,0.,H+CROWN_RADIUS,1.,0.)
    crown = _turn(l-cf,CROWN_WIDTH,CROWN_RADIUS).copy()
    crown[...,1] *= -1
    crown[...,0,:] += (cf,H+CROWN_RADIUS)
    shaft = _line(l-stop,SHAFT_RADIUS,CROWN_SHAFT_HEIGHT,0.,-1.)
    # The foot is traversed in the opposite direction to its positive turn.
    foot = _turn(ANNULUS_START-l,FOOT_WIDTH,FOOT_RADIUS).copy()
    foot[...,0] *= -1
    foot[...,0,:] += (A,0.)
    foot[...,1,:] *= -1
    on = lambda x:x[...,None,None]
    return np.where(on(l<cf),flat,np.where(on(l<stop),crown,np.where(on(l<FOOT_START),shaft,foot)))


def mast(u,q,frame):
    u,q = np.broadcast_arrays(np.asarray(u,float),np.asarray(q,float))
    base = _lift(_mast_meridian(u*TOP_SCALE),q,TOP_SCALE)
    return np.einsum("ij,...kj->...ki",np.asarray(frame,float),base,optimize=True)


def _side_meridian(l):
    l = np.asarray(l,float)
    w,d = SIDE_WIDTH,SIDE_OFFSET
    v0,v1 = ROOF_STRIP+w,ROOF_STRIP+w+SIDE_DOWN
    roof = _line(l,B,0.,1.,0.)
    upper = _turn(l-ROOF_STRIP,w,d).copy()
    upper[...,1] *= -1
    upper[...,0,:] += (BOTTOM_RADIUS,0.)
    wall = _line(l-v0,BOTTOM_RADIUS+w/2+d,-w/2-d,0.,-1.)
    lower = _turn(SIDE_SCALE-l,w,d).copy()
    lower[...,0,:] += (BOTTOM_RADIUS,-2.)
    lower[...,1,:] *= -1
    on = lambda x:x[...,None,None]
    return np.where(on(l<ROOF_STRIP),roof,np.where(on(l<v0),upper,np.where(on(l<v1),wall,lower)))


def side(u,q):
    u,q = np.broadcast_arrays(np.asarray(u,float),np.asarray(q,float))
    return _lift(_side_meridian(u*SIDE_SCALE),q,SIDE_SCALE)


def _marks(x,y):
    """The four physical C2 lower marks, including their true pole Hessians."""
    result = np.zeros(x.shape+(6,))
    for cx,cy,power,depth in MARKS:
        dx,dy = x-cx,y-cy
        v = (dx*dx+dy*dy)/.18**2
        t = np.maximum(1-v,0.)
        e = 1+power/2
        g = depth+v**e
        p = e*v**(e-1)
        pp = e*(e-1)*np.maximum(v,1e-280)**(e-2)
        b = t**5*g
        bp = -5*t**4*g+t**5*p
        bpp = 20*t**3*g-10*t**4*p+t**5*pp
        vx,vy = 2*dx/.18**2,2*dy/.18**2
        h = 2/.18**2
        result += 1e-11*np.stack((b,bp*vx,bp*vy,bpp*vx*vx+bp*h,
                                  bpp*vx*vy,bpp*vy*vy+bp*h),axis=-1)
    return result


def bottom(u,q):
    u,q = np.broadcast_arrays(np.asarray(u,float),np.asarray(q,float))
    raw = _lift(_line(u*BOTTOM_RADIUS,0.,-2.,1.,0.),q,BOTTOM_RADIUS)
    xy = raw[...,:2]
    x,xu,xq,xuu,xuq,xqq = np.moveaxis(xy,-2,0)
    m = _marks(x[...,0],x[...,1]); grad=m[...,1:3]
    hessian = np.stack((_pair(m[...,3],m[...,4]),_pair(m[...,4],m[...,5])),axis=-2)
    def dot(v):
        return np.sum(grad*v,axis=-1)
    def bil(a,b):
        return np.einsum("...i,...ij,...j->...",a,hessian,b,optimize=True)
    raw[...,2] = np.stack((-2.+m[...,0],dot(xu),dot(xq),dot(xuu)+bil(xu,xu),
                           dot(xuq)+bil(xu,xq),dot(xqq)+bil(xq,xq)),axis=-1)
    return raw


def landmarks():
    out = {"crown-pole":("top",0.,0.),"annulus-inner":("top",TOP_JOIN,0.),
           "fixed-roof-rim":("top",1.,0.)}
    for i,(x,y,_,_) in enumerate(MARKS):
        out["lower-mark-"+str(i+1)] = ("bottom",float(np.hypot(x,y)/BOTTOM_RADIUS),
                                      float(np.arctan2(y,x)%TAU))
    return out


def tip(frame):
    return np.asarray(frame,float)[:,2]*(H+CROWN_RADIUS)


def grip_pair():
    # Both material labels lie inside the open fixed floor and clear all marks.
    return np.array([[-3.7,0.,-2.],[3.7,0.,-2.]])
