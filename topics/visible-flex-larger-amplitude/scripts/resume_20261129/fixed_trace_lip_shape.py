"""Fixed spherical trace of R855 and exact preallocated circular mass and vector primitives."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander
import density_lip_controls as old
from density_lip_moment import Arc as LinearArc

L=.90
H=.47
R=.17
THETAS={"theta-02":.02,"theta-06":.06,"theta-12":.12}


def size(sp):
    return (2,sp["radial_modes"],1+2*sp["angular_modes"],sp["time_modes"],1)


def lift(z,sp):
    out=np.zeros(size(sp));_,r,a,t,_=z.shape;out[:,:r,:a,:t]=z;return out


def radial(s,n):
    # A constant in s cancels in the normalized residual density.
    return chebvander(2*s-1,n)[...,1:]


def clock(t):
    a,b,c=old.clock(t)
    k=(L-1)/(old.L-1)
    return t+k*(a-t),1+k*(b-1),k*c


def trace(s,theta):
    phi,ps,eta,es=old.base_angles(s,theta)
    p=np.cos(phi);q=np.sin(phi);c=np.cos(eta);h=np.sin(eta)
    T=np.stack((p,q*c,q*h),axis=-1)
    ts=np.stack((-q*ps,p*c*ps-q*h*es,p*h*ps+q*c*es),axis=-1)
    return T,ts,np.hypot(ps,q*es)


def primitive(s,theta):
    phi,_,eta,_=old.base_angles(s,theta)
    c=np.cos(theta);v=np.sin(theta)
    left=s<=.38;right=s>=.62
    mass=np.where(left,phi,np.where(right,phi+2*theta,np.pi/2+theta-eta))
    x=np.where(left|right,np.sin(phi),1.)
    y=np.where(left,(1-np.cos(phi))*c,np.where(right,c+2*v-c*np.cos(phi),c+v-np.sin(eta)))
    z=np.where(left,(1-np.cos(phi))*v,np.where(right,v+v*np.cos(phi),v+np.cos(eta)-c))
    return R*mass,R*np.stack((x,y,z),axis=-1)


class Arc(LinearArc):
    # The inherited integral/adjoint act only on the *residual* part. The
    # full preallocated length and position are analytical at every query.
    def __init__(self,s,p,l,theta):
        return old.shared_arc_init_feedback(R, primitive, trace, self, s, p, l, theta)


# Common driver formulas retain their caller-supplied dependencies.
def shared_init(control, field, np, stencil, self, world, sp):
    self.w = world
    self.sp = sp
    self.cut=sp["inverse_radius"]
    self.ts = np.linspace(0., 1., sp["intervals"]+1)
    count = sp["angular_train"] + sp["exterior_angles"]
    donor = world.donor
    fixed = []
    for lo, hi in ((.027,.083),(.117,.243)):
        for offset in (0., np.pi):
            fixed.extend(donor.psi_at_longitude(np.linspace(lo, hi, 7)+offset, 0.))
    nodes = np.sort(np.r_[2*np.pi*(np.arange(count)+.233)/count, fixed, .009,
                          donor.center, donor.center+donor.shift, donor.center+np.pi,
                          donor.center+donor.shift+np.pi])
    self.q = nodes[np.r_[True, np.diff(nodes)>.00015]]
    self.v = np.unique(np.r_[np.linspace(0,control.L,sp["radial_train"]),.003,.008,.012,
                             control.L-.012,control.L-.008,control.L-.003])
    D = (stencil.differential(self.q,1,2*np.pi),stencil.differential(self.q,2,2*np.pi),
         stencil.differential(self.v,1))
    self.tiles = []
    self.cores = []
    xx, qq = np.meshgrid(np.linspace(.02,.98,7),self.q,indexing="ij")
    for t in self.ts:
        # Every angular row is differentiated, including both sides of
        # the old static cell and the fixed-core grip longitudes.
        self.tiles.append([field.Tile(world,i,self.q,self.v,t,D) for i in range(2)])
        self.cores.append([world.chart(i,xx,qq,t) for i in (0,2)])
    self.old = world.chart(0,np.array([1.]),np.array([donor.center]),0.)[0,0]
    ri, ai, ti = np.indices(world.z.shape[1:4])
    self.pen = (1+(ri/5)**2+((ai+1)//2/7)**2+(ti/4)**2)[None,:,:,:,None]
    self.scale = 1/np.sqrt(2*len(self.ts)*len(self.q)*len(self.v))
    self.ls = dict(inverse_radius=sp["inverse_radius"],gram_weight=0.,
             curvature_weight=sp["curvature_weight"],placement_weight=sp["placement_weight"],
             placement_radius=sp["placement_radius"],witness_weight=sp["witness_weight"],
             witness_distance=.94)
    if world.family == "theta-12":
        self.ls["curvature_weight"] *= 1.4
