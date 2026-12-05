"""An explicit nonround unit-speed planar section supplies a whole exact-length annular band."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as prox
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as jets


def section(u,e,P):
    if not 0.<e<1/3 or P<=0:raise ValueError('The counterclockwise oval must be strictly convex')
    z=np.exp(1j*u);q=z*z
    C=P*(e/z+(1-e*e)*np.arctanh(np.sqrt(e)*z)/np.sqrt(e))
    V=1j*P*z*(1-e/q)/(1-e*q)
    turn=1+4*(e*q/(1-e*q)).real
    return C,V,1j*turn*V


def rational_rotation(matrix):
    a,b,c,d=[int(round(p*2**27)) for p in Rotation.from_matrix(matrix).as_quat()]
    n=a*a+b*b+c*c+d*d
    M=[[n-2*(b*b+c*c),2*(a*b-c*d),2*(a*c+b*d)],
       [2*(a*b+c*d),n-2*(a*a+c*c),2*(b*c-a*d)],
       [2*(a*c-b*d),2*(b*c+a*d),n-2*(a*a+b*b)]]
    return [[F(p,n) for p in row] for row in M],[a,b,c,d]


class Cylinder:
    def __init__(self,center,rotation,quaternion,e,P,phase,s0,s1,v):
        self.center=np.asarray(center);self.matrix=rotation
        self.R=np.asarray(rotation,dtype=float)
        self.Q=quaternion
        self.e,self.P,self.phase,self.s0,self.s1,self.v=e,P,phase,s0,s1,v
        self.mid=(s0+s1)*.5

    def jets(self,s,u):
        C,U,D=section(u+self.phase,self.e,self.P)
        out=np.zeros((6,)+s.shape+(3,))
        out[0,...,0]=C.real;out[0,...,1]=C.imag;out[0,...,2]=self.v*(s-self.mid)
        out[1,...,2]=self.v
        out[2,...,0]=U.real;out[2,...,1]=U.imag
        out[5,...,0]=D.real;out[5,...,1]=D.imag
        out=out@self.R.T;out[0]+=self.center
        return out

    def certificate(self,poly,r):
        e,P=map(prox.a,(float(self.e),float(self.P)))
        A=(P*(e+(1-e*e)*e.sqrt().atanh()/e.sqrt())).upper()
        root2=2**34
        bound=F(int(np.ceil(float(A)*root2))+2,root2)
        if not A<prox.a(bound):raise ArithmeticError('Oval radial support rounding')
        k=((1+3*e)/((1-e)*P)).upper()
        center=[F(float(v)) for v in self.center]
        half=F(float(self.v))*(F(float(self.s1))-F(float(self.s0)))/2
        # Both endpoint disks are bounded by their true horizontal projection in the physical tilted frame.
        minimum=None
        for q,h,b in zip(poly.q,poly.u,poly.b):
            q=list(map(lambda z:F(float(z)),q))
            comp=[sum(v*row[j] for v,row in zip(q,self.matrix)) for j in range(3)]
            margin=F(float(h))-F(float(b))-sum(v*w for v,w in zip(q,center))-half*abs(comp[2])
            value=prox.a(margin)-prox.a(bound)*prox.a(comp[0]**2+comp[1]**2).sqrt()
            if minimum is None or value.lower()<minimum:minimum=value.lower()
        return dict(all_slabs_inactive=bool(minimum>0),minimum_slack=str(minimum),
                    radius_upper=str(A),curvature_upper=str(k),normal_radius_lower=str((1/k).lower()),
                    crosses_tube_budget=bool(k*prox.a(float(r))<1),Z_angular=-1,mixed_shape=0,
                    dyadic_quaternion=self.Q,center=self.center.tolist(),material_speed=self.P,
                    e=self.e,phase=self.phase,interval=[self.s0,self.s1],physical_length=str(2*half))


def fit(W,s,u,e,P,phase,s0,s1,v,axis_move):
    weights=np.exp(-((s-(s0+s1)*.5)/max(s1-s0,.1))**4)
    weights/=weights.sum()
    C=section(u+phase,e,P)[0]
    knot=np.stack((C.real,C.imag,v*(s-(s0+s1)*.5)),axis=-1)
    center=np.einsum('ij,ijk->k',weights,W[0])
    mean=np.einsum('ij,ijk->k',weights,knot)
    cross=np.einsum('ij,ija,ijb->ab',weights,W[0]-center,knot-mean)
    U,_,V=np.linalg.svd(cross)
    R=U@np.diag([1.,1.,np.linalg.det(U@V)])@V
    Q,quat=rational_rotation(R)
    center+=np.asarray(axis_move)-np.asarray(Q,dtype=float)@mean
    center=np.rint(center*2**28)/2**28
    return Cylinder(center,Q,quat,e,P,phase,s0,s1,v)


def bounded_field(W,s,u,L,c,recipe):
    if not 0.<recipe['left_open']*L<c.s0<c.s1<recipe['right_open']*L<L:
        raise ValueError('The closed middle band needs two disjoint true outer collars')
    lo=jets.narrow_gate(s,L,[recipe['left_open'],c.s0/L])
    hi=jets.narrow_gate(s,L,[c.s1/L,recipe['right_open']])
    one=np.zeros_like(hi);one[0]=1.
    w=jets.product(lo,one-hi)
    C=c.jets(s,u)
    X=W+jets.multiply(w,C-W)
    X[:,w[0]==1.]=C[:,w[0]==1.]
    X[:,w[0]==0.]=W[:,w[0]==0.]
    return X


def passage(c,lower,upper,m):
    us=2*np.pi*np.arange(m)/m
    lo=c.jets(np.full(m,c.s0),us)[0]
    hi=c.jets(np.full(m,c.s1),us)[0]
    l=cdist(lo,lower).min(axis=1)
    r=cdist(hi,upper).min(axis=1)
    angle=abs(np.angle(np.exp(1j*(us[:,None]-us))))
    cyl=np.hypot((c.s1-c.s0)*c.v,c.P*angle)
    total=l[:,None]+cyl+r[None,:]
    i,j=np.unravel_index(np.argmin(total),total.shape)
    return dict(rim_cloud_stationary_min=float(total[i,j]),material_angles=[float(us[i]),float(us[j])],
                legs=[float(l[i]),float(cyl[i,j]),float(r[j])])
