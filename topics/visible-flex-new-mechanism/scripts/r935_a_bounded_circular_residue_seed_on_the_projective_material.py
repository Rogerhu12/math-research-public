"""A bounded projective-time seed with orthogonal real and imaginary polar residues."""
from copy import copy
from types import SimpleNamespace
import numpy as np
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import unary

# A tagged mode is k^power times a physical coordinate of the frozen middle.
SPECIAL=[(-j,k,t) for j in (1,2) for k,t in ((1,0),(1,1),(0,0))]
def physical_axis(k,t):
    return t if k else 2


def extend(world,grids):
    required=[(1,0,0),(3,0,0)]+[(j,1,t) for j in range(3) for t in (0,1)]+SPECIAL
    extra=[m for m in required if m not in world.modes]
    modes=world.modes+extra
    def add(c):
        if not extra:return c
        n=c.labels;u=np.eye(3)[np.argmin(abs(n),axis=1)]
        u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        one=z*0;one[:,0]=1.;z2=product(z,z)
        leg=(one,z,(3*z2-one)/2,(5*product(z,z2)-3*z)/2)
        H=(3*one+z)/4
        k2=3*H-2.25*product(H,H)
        kv=np.sqrt(k2[:,0])
        k1=unary(k2,kv,.5/kv,-.25/(kv**3))
        def mode(j,k,t):
            if j<0:return product(k1 if j==-1 else k2,c.X[:,:,physical_axis(k,t)])
            return leg[j] if k==0 else product(leg[j],x if t==0 else y)
        vals=np.stack([mode(j,k,t) for j,k,t in extra],axis=2)
        e=copy(c);nold=len(world.modes)
        e.P=np.concatenate((c.P[:,:,:nold],vals,c.P[:,:,nold:]),axis=2);e.dim=c.dim+3*len(extra)
        return e
    def power(i):
        p=world.powers(i)
        if not extra:return p
        j=1+3*len(world.modes)
        return np.concatenate((p[:,:j],np.zeros((len(p),3*len(extra))),p[:,j:]),axis=1)
    w=SimpleNamespace(original=world.original,digest=world.digest,model=world.model,axis=world.axis,
       descriptor=world.descriptor,fields=world.fields,modes=modes,available=world.available,powers=power,
       dimension=world.dimension+3*len(extra),added_scalar_modes=extra)
    return w,[(add(c),add(b),r) for c,b,r in grids]


def bounded_circle(world,scale):
    # Let V=z(0,-n_y,n_x). W is z times a proper cyclic permutation
    # of ((c+d z)n_x,(c+d z)n_y,e(1-z²)). The positional numerator is
    # t V + t²W -(3/2)Ht²V. Its endpoint and all physical reads use these same binary coefficients.
    c=(2*np.sqrt(3.)+np.sqrt(15.))/8
    d=(2*np.sqrt(3.)-np.sqrt(15.))/8
    e=(np.sqrt(30.)-np.sqrt(6.))/8
    A=np.zeros((10,world.dimension));B=A.copy()
    def at(j,k,t,axis):return 1+3*world.modes.index((j,k,t))+axis
    A[1,at(1,1,1,1)]=-scale;A[1,at(1,1,0,2)]=scale
    A[2,at(1,0,0,0)]=2*e*scale/5;A[2,at(3,0,0,0)]=-2*e*scale/5
    for trig,axis in ((0,1),(1,2)):
        for j,value in ((0,d/3),(1,c),(2,2*d/3)):A[2,at(j,1,trig,axis)]=scale*value
    B[2]=-1.5*A[1]
    return A,B

def rigid_latitude(world,axis,sign):
    # Rodrigues about the same Cartesian axis at every point of a given latitude.
    if axis not in (0,1) or sign not in (-1,1):
        raise ValueError('the seed requires a signed horizontal Cartesian unit axis')
    def ix(power,source,output):
        k,t=((1,0),(1,1),(0,0))[source]
        return 1+3*world.modes.index((-power,k,t))+output
    j=(axis+1)%3;k=(axis+2)%3
    A=np.zeros((10,world.dimension));B=A.copy()
    A[1,ix(1,j,k)]=2.*sign;A[1,ix(1,k,j)]=-2.*sign
    A[2,ix(2,j,j)]=-2.;A[2,ix(2,k,k)]=-2.
    B[2]=-1.5*A[1]
    return A,B
