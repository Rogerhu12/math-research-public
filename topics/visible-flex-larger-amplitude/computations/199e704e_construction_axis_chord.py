"""Explicit first Gram correction on the two cylindrical axis sectors of the fixed 8bb design.

All formulas use developed Cartesian coordinates (z,y), z in the direction
which bends on the cylinder and y along its straight rulings. The routine
returns physical corrections and first derivatives in the ambient moving
orthonormal frame (T, e_y, n), before any native chart change.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

EDGE = 1/500
START = 7/2000
RHO = .08500000000000796
L = 1.7948668297213946
B = 131767909691487530634544045009752031232 / 57792666533282501994293943584010381093
C = 2847855834916073817802912168618535944192 / 19264222177760833998097981194670127031
RIM = RHO + L * EDGE + C * EDGE**4 / 4


class Jet:
    """Taylor coefficients through degree three in a single scalar."""
    def __init__(self, *c):
        self.c = tuple(c) + (0.,) * (4-len(c))

    def __add__(self, other):
        other = asjet(other)
        return Jet(*(a+b for a,b in zip(self.c,other.c)))
    __radd__ = __add__

    def __mul__(self, other):
        other = asjet(other)
        return Jet(*(sum(self.c[j]*other.c[i-j] for j in range(i+1)) for i in range(4)))
    __rmul__ = __mul__

    def __pow__(self, k):
        if k < 0:
            return self.reciprocal()**(-k)
        if k == 0:
            return Jet(1.)
        half = self**(k//2)
        value = half*half
        return value if k%2==0 else value*self

    def reciprocal(self):
        c=[1/self.c[0]]
        for i in range(1,4):
            c.append(-c[0]*sum(self.c[j]*c[i-j] for j in range(1,i+1)))
        return Jet(*c)


def asjet(a):
    return a if isinstance(a,Jet) else Jet(a)


def radial(v):
    x=1-np.asarray(v)
    return RHO+L*x+C*x**4/4


def fjet(z,y):
    """f=(r_new²-r_flat²)/r_flat⁴ and its first three z derivatives."""
    r=np.hypot(z,y)
    shift=r-RIM
    xi=shift/(L+C*EDGE**3)
    for _ in range(3):
        x=EDGE+xi
        value=xi*(L+C*(EDGE**3+xi*(1.5*EDGE**2+xi*(EDGE+xi/4))))
        xi-=(value-shift)/(L+C*x**3)
    x=EDGE+xi
    if np.any(x>START+2e-13):
        raise ValueError("point beyond the fixed R1324 crossover")
    a=L+C*x**3;ap=3*C*x*x;app=6*C*x
    rz=z/r; rzz=y*y/r**3; rzzz=-3*z*y*y/r**5
    d1=rz/a;d2=rzz/a-ap*rz**2/a**3
    d3=rzzz/a-3*ap*rz*rzz/a**3+(3*ap**2/a**5-app/a**4)*rz**3
    U=Jet(xi,d1,d2/2,d3/6); X=U+EDGE; T=U*(1/(START-EDGE))
    tail=T**5*(126+T*(-420+T*(540+T*(-315+70*T))))
    delta=tail*X**3*(B+X*(-C/4))
    rad=Jet(r,rz,rzz/2,rzzz/6)
    f=delta*(2*rad+delta)*rad**(-4)
    return np.stack([np.where(shift>0,q*d,0.) for q,d in zip(f.c,(1,1,2,6))])


def correction(z,y,kappa,kappa_z=0.,order=32):
    """Cartesian small displacement and exact first jets, in frame (T,e_y,n).

    Supply the signed curvature of the active cylinder, with T'=kappa*n.
    Points must stay in a one-roll sector and away from its flat threshold.
    """
    z,y,kappa,kappa_z=np.broadcast_arrays(z,y,kappa,kappa_z)
    if np.any(abs(kappa)<1e-12) or np.any(abs(z)<1e-9):
        raise ValueError("a nonzero curvature and a local axis chart are required")
    nodes,weights=leggauss(order)
    # The functions vanish before this lower limit. Splitting there integrates
    # the analytic active piece and avoids differentiating a moving boundary.
    t0=np.sign(y)*np.minimum(abs(y),np.sqrt(np.maximum(0,(RIM-abs(z))*(RIM+abs(z)))))
    h=(y-t0)/2
    t=t0[...,None]+h[...,None]*(1+nodes)
    zz=z[...,None]
    f,f1,f2,f3=fjet(zz,t)
    def I(q):
        return h*np.sum(q*weights,axis=-1)
    gap=y[...,None]-t
    q1=2*zz*f+zz**2*f1
    q2=2*f+4*zz*f1+zz**2*f2
    q3=6*f1+6*zz*f2+zz**2*f3
    V=.5*I(zz**2*f)
    Vz=.5*I(q1); Vzz=.5*I(q2)
    U=-I(zz*t*f+.5*gap*q1)
    Uz=-I(t*(f+zz*f1)+.5*gap*q2)
    Uzz=-I(t*(2*f1+zz*f2)+.5*gap*q3)
    f,fz,*_=fjet(z,y)
    fy=fz*y/z
    Vy=z*z*f/2;Uy=-z*y*f-Vz
    W=(Uz-y*y*f/2)/kappa
    Wz=(Uzz-y*y*fz/2-W*kappa_z)/kappa
    Wy=(-y*(f+z*fz)-Vzz-y*f-y*y*fy/2)/kappa
    delta=np.stack([U,V,W],axis=-1)
    dz=np.stack([Uz-kappa*W,Vz,Wz+kappa*U],axis=-1)
    dy=np.stack([Uy,Vy,Wy],axis=-1)
    return delta,np.stack([dz,dy],axis=-2)


def main():
    # The primary and transverse rolls each have constant signed curvature in
    # a neighborhood of their own two axes. The comparison uses small
    # physical radii and the angular scale of the grazing material chords.
    import json
    import sys
    from pathlib import Path
    from importlib import import_module
    actual=import_module("199e704e_construction_collar").Collar(Path(sys.argv[1]))
    if abs(actual.outer-RIM)>1e-13: raise ValueError("wrong true polar cap")
    for roll in [actual.primary,actual.second]:
        for ds in [1e-4,5e-5,2.5e-5,1.25e-5,6.25e-6,3.125e-6,1.5625e-6,7.8125e-7]:
            angle=np.linspace(0,min(.10,3*np.sqrt(ds/RIM)),81)
            r=RIM+ds;z=r*np.cos(angle);y=r*np.sin(angle)
            if z.min()<=roll.eta+roll.ramp:
                raise ValueError("sample outside the constant-curvature sector")
            D,J=correction(z,y,-roll.c,order=24)
            _,J2=correction(z,y,-roll.c,order=40)
            f=fjet(z,y)[0]
            old=np.max(abs(f)*r*r)
            G=np.einsum("...ai,...bi->...ab",J,J)
            peak=np.max(np.linalg.eigvalsh(G)[...,-1])
            target=np.stack([y*y*f,-y*z*f,z*z*f],axis=-1)
            recovered=np.stack([2*J[:,0,0],J[:,0,1]+J[:,1,0],2*J[:,1,1]],axis=-1)
            print(json.dumps(dict(kappa=-roll.c,s=ds,pure_columnar=old,
                     residual_upper=peak,relative=peak/old,
                     linear_identity=np.max(abs(target-recovered)),
                     quadrature=np.max(abs(J-J2)),displacement=np.max(abs(D)))))


if __name__=="__main__":
    main()
