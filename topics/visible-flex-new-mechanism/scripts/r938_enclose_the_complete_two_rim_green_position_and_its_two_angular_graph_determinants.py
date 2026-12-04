"""Read a common nodal Hermite position and certify its whole angular graph by integer dot products."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from scipy.interpolate import BPoly

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def up(x):return np.nextafter(x,np.inf)
def down(x):return np.nextafter(x,-np.inf)
def interval(a,b):return [down(a),up(b)]
def add(a,b):return interval(a[0]+b[0],a[1]+b[1])
def sub(a,b):return interval(a[0]-b[1],a[1]-b[0])
def times(a,b):
    z=np.stack([a[i]*b[j] for i in range(2) for j in range(2)])
    return interval(z.min(axis=0),z.max(axis=0))
def square(a):
    h=np.maximum(abs(a[0]),abs(a[1]))
    l=np.maximum(np.maximum(a[0],-a[1]),0)
    return interval(l*l,h*h)


class Position:
    """The exact definition uses one dyadic nodal triple on both sides of every break."""
    def __init__(self,x,L,nodes):
        self.x=np.asarray(x);self.L=F(L);self.modes=np.arange(nodes.shape[2]);self.nodes=nodes
        if not (0==x[0]<x[-1]==1 and np.all(np.diff(x)>0)):raise ValueError('Invalid radial partition')
        h=float(self.L)*np.diff(x)[:,None,None]
        a,b=nodes[:-1,0],nodes[1:,0];v,w=nodes[:-1,1],nodes[1:,1];d,e=nodes[:-1,2],nodes[1:,2]
        self.C=np.stack((a,a+h*v/5,a+(2*h/5)*v+(h*h/20)*d,b-(2*h/5)*w+(h*h/20)*e,b-h*w/5,b),axis=0)
        self.re=BPoly(self.C.real,x);self.im=BPoly(self.C.imag,x)
        # Archive a bound on the absolute error of each Cartesian real or
        # imaginary control in these floating evaluations of the exact formula.
        self.large=max(1.,float(np.max(abs(nodes[:,0]))),float(np.max(abs(nodes[:,1]))*max(h.ravel())),
                  float(np.max(abs(nodes[:,2]))*max(h.ravel())**2))
        self.error=1e-13*self.large

    def field(self,x,u):
        k=self.modes;wave=np.exp(1j*np.outer(k,u));L=float(self.L)
        c=[(self.re(x,nu=i)+1j*self.im(x,nu=i))/L**i for i in range(3)]
        return np.stack([np.einsum('ikd,ku->iud',c[i],wave*(1j*k[:,None])**j,optimize=True).real for i,j in ORD])


def reconstruct(st,L,edge):
    L=F(L)
    x=st['x'];re=BPoly(st['real'],x);im=BPoly(st['imag'],x)
    nodes=np.stack([(re(x,nu=i)+1j*im(x,nu=i))/float(L)**i for i in range(3)],axis=1)
    for i,side in ((0,'original_left'),(-1,'original_right')):
        raw=edge[side];nodes[i]=0;nodes[i,:,:raw.shape[1]]=raw
    return Position(x,L,nodes)


class TrigTable:
    def __init__(self,N,n):
        self.N=N
        units=2**24;self.units=units
        # Only N different roots of unity are needed. Pick dyadic integer
        # representatives and verify the absolute error with directed radii.
        v=2*arb.pi()/N
        co=[];si=[]
        for j in range(N):
            a=(v*j).cos()*units;b=(v*j).sin()*units
            d,e=round(float(a.mid())),round(float(b.mid()))
            if not (abs(a-d)<1 and abs(b-e)<1):raise ArithmeticError('Unresolved root of unity')
            co.append(d);si.append(e)
        i=(np.arange(n)[:,None]*np.arange(N)[None,:])%N
        self.C=np.array(co,dtype=np.int64)[i];self.S=np.array(si,dtype=np.int64)[i]
        q=6.284/N+1/units
        self.circle=[interval(np.array(z)/units-q,np.array(z)/units+q) for z in (co,si)]

    def hull(self,arr,order,err):
        # arr has dimensions radial Bernstein control, span, frequency, xyz.
        # Accumulate exact signed int64 products; with <=1024 complex modes
        # each real/imaginary sum is <2^60. Convert once on the final sum.
        k=np.arange(arr.shape[2]);a=arr*(1j*k[None,None,:,None])**order
        n=len(k)
        if n>1024 or not np.isfinite(a).all():raise ValueError('Unexpected Fourier input')
        M=max(1e-150,float(np.max(abs(a.real))),float(np.max(abs(a.imag))))
        exp=int(np.ceil(np.log2(M)));S=2.**(24-exp);U=self.units
        oc=np.rint(a.real*S).astype(np.int64);os=np.rint(a.imag*S).astype(np.int64)
        if max(abs(oc).max(),abs(os).max())>2**25:raise ArithmeticError('Integer dot product scale overflow')
        mi=np.moveaxis(oc,2,-1)@self.C-np.moveaxis(os,2,-1)@self.S
        y=np.moveaxis(mi.astype(float)/(S*U),-1,2)
        # One unit covers coefficient quantization and the floating multiplication by k.
        # Use the l1 Fourier norm for all angular rounding remainders.
        l1=np.sum(abs(a.real)+abs(a.imag),axis=2)*(1+1e-11)+1e-285
        dy=(2*n/S+(l1+2*n/S)/U+4e-15*(l1+1)+2*n*max(1,(n-1)**order)*err)
        d2=np.sum((abs(a.real)+abs(a.imag))*k[None,None,:,None]**2,axis=2)*(1+1e-11)
        d2+=2*n*max(1,(n-1)**(order+2))*err+1e-285
        # 6.284/N bounds the true angular mesh width. Piecewise linear
        # interpolation of each control costs its second derivative times h^2/8.
        gap=up((dy+d2*(6.284/self.N)**2/8)*(1+1e-12)+1e-275)
        if order==0:
            # Convexity of the Euclidean norm in the radial Bernstein row
            # and along each angular chord avoids mixing unrelated coordinate extrema.
            vv=up(np.sum(y*y,axis=3)*(1+1e-14)+1e-280)
            ge=up(np.sqrt(np.sum(gap*gap,axis=2)*(1+1e-14)+1e-280))
            self.origin_upper=float(np.max(up((np.sqrt(vv)+ge[:,:,None])*(1+1e-14))))
        other=np.roll(y,-1,axis=2);lo=down(np.minimum(y,other)-gap[:,:,None,:]);hi=up(np.maximum(y,other)+gap[:,:,None,:])
        return [interval(lo[:,:,:,j].min(axis=0),hi[:,:,:,j].max(axis=0)) for j in range(3)]


def proof(field,table,lam,R):
    C=field.C;h=float(field.L)*np.diff(field.x);e=field.error
    V=5*np.diff(C,axis=0)/h[None,:,None,None]
    ev=up(12*(e+4e-15*max(1.,float(abs(C).max())))/min(h))
    P=table.hull(C,0,e);radius=table.origin_upper;T=table.hull(V,0,ev);U=table.hull(C,1,e)
    az=sub(times(P[0],U[1]),times(P[1],U[0]))
    J=[sub(times(U[(i+1)%3],T[(i+2)%3]),times(U[(i+2)%3],T[(i+1)%3])) for i in range(3)]
    zaxis=interval(lam,lam)
    M=add(add(times(J[0],P[0]),times(J[1],P[1])),times(J[2],times(zaxis,P[2])))
    rr=add(add(square(P[0]),square(P[1])),square(P[2]))
    # The position at the original left rim has positive projection on
    # the material angle's unit vector. The straight homotopy to that
    # unit vector avoids the origin and fixes its winding to one.
    proj=add(*[times([v[0] for v in P[i]],table.circle[i]) for i in (0,1)])
    degree_one=float(proj[0].min())>0
    # Use both the coordinate box over each entire cell and the angular
    # interpolation of individual vector-valued Bernstein controls.
    def at(v,side):
        f=np.argmin(v) if side=='min' else np.argmax(v);i,j=np.unravel_index(f,v.shape)
        return [int(i),int(j)]
    rrmax=min(float(rr[1].max()),float(up(radius*radius)))
    return dict(positive_azimuth_lower=float(az[0].min()),positive_flow_area_lower=float(M[0].min()),
        squared_origin_upper=rrmax,origin_upper=float(up(np.sqrt(rrmax))),upper_z_positive=float(P[2][0].min()),
        minimum_azimuth_cell=at(az[0],'min'),minimum_flow_cell=at(M[0],'min'),
        maximum_coordinate_box_radius_cell=at(rr[1],'max'),angular_cells=table.N,radial_cells=len(h),primary_control_absolute_error=float(e),
        first_radial_control_absolute_error=float(ev),left_degree_one_lower=float(proj[0].min()),graph=bool(degree_one and az[0].min()>0 and M[0].min()>0 and P[2][0].min()>0),
        within_ball=bool(F(float(rrmax))<F(R)**2))
