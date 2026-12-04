"""A single cylindrical Cartesian position with a positive longitude map and two prescribed mirror curves."""
from fractions import Fraction as Q
from math import comb,factorial
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BPoly,BSpline
import r938_build_one_fourier_hermite_bridge_from_two_physical_mirrors_and_clamp_the_complete_rotated_disk as old


class Taylor:
    """Ordinary Taylor coefficients through separate orders two in s and u."""
    def __init__(self,terms):
        self.a=terms
    @classmethod
    def value(cls,value):
        return cls({(0,0):value})
    def __add__(self,other):
        other=as_field(other)
        return Taylor({k:self.a.get(k,0)+other.a.get(k,0) for k in self.a.keys()|other.a.keys()})
    __radd__=__add__
    def __neg__(self):
        return Taylor({k:-v for k,v in self.a.items()})
    def __sub__(self,other):
        return self+(-as_field(other))
    def __rsub__(self,other):
        return as_field(other)+(-self)
    def __mul__(self,other):
        other=as_field(other);out={}
        for (i,j),x in self.a.items():
            for (k,l),y in other.a.items():
                t=(i+k,j+l)
                if t[0]<=2 and t[1]<=2:out[t]=out.get(t,0)+x*y
        return Taylor(out)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return Taylor.value(1)
        if n==1:return self
        h=self**(n//2);p=h*h
        return p if n%2==0 else p*self
    def reciprocal(self):
        a=self.a[0,0];d=Taylor({k:-v/a for k,v in self.a.items() if k!=(0,0)})
        return (1+d+d**2+d**3+d**4)*(1/a)
    def __truediv__(self,other):
        return self*as_field(other).reciprocal()
    def sincos(self):
        x=self.a[0,0];d=Taylor({k:v for k,v in self.a.items() if k!=(0,0)})
        d2=d*d
        sd=d-d*d2*(1/6);cd=1-d2*.5+d2*d2*(1/24)
        return cd*np.sin(x)+sd*np.cos(x),cd*np.cos(x)-sd*np.sin(x)
    def derivative(self,a,b):
        return self.a.get((a,b),0)*(factorial(a)*factorial(b))


def as_field(x):
    return x if isinstance(x,Taylor) else Taylor.value(x)


def radial(p,s):
    return Taylor({(i,0):p(s,nu=i)[:,None]/factorial(i) for i in range(3)})


def angular(triple):
    return Taylor({(0,j):v[None,:]/factorial(j) for j,v in enumerate(triple)})


def directional_primitive(u,m,sign):
    # Integral of cos^(2m)(u) minus its mean, or the one shifted by pi/2.
    k=np.arange(1,m+1);h=np.array([float(Q(2*comb(2*m,m-j),4**m))*sign**j for j in k.tolist()])
    e=np.exp(2j*np.outer(u,k))
    return angular([((e*(2j*k)**b)@(h/(2j*k))).real for b in range(3)])


def scalar_spline(s,derivatives):
    return BPoly.from_derivatives(s,np.transpose(derivatives),extrapolate=False)


class PhysicalGraph:
    def __init__(self,prototype,cert,original_controls,labels,left,right,op):
        self.L=L=float(Q(cert['exact_length']));self.cut=op['seam_length']
        self.modes=np.arange(len(labels)//2+1);self.labels=labels
        if 2*self.cut>=L:raise ValueError('Two physical collars overlap')
        # Knot insertion retains the original f on the common, finer z grid.
        source=np.array([float(Q(v)) for v in cert['original_knots']])
        K=np.array([float(Q(v)) for v in cert['z_knots']]);x=np.unique(K);n=len(K)-4
        f=BSpline(source,np.array([[float(Q(v)) for v in row] for row in cert['original_f']]).T,3)
        for knot in x[1:-1]:
            if knot not in source:f=f.insert_knot(knot)
        if not np.array_equal(f.t,K):raise ValueError('Incompatible angular turning representation')
        B=BSpline(K,np.eye(n),3,extrapolate=False)
        model=SimpleNamespace(n=n,A=prototype.A,frames=prototype.frames,s=SimpleNamespace(x=x,B=B,I=B.antiderivative()),
                              decode=lambda w:(L,float(original_controls[-1]),f.c.T,None))
        t=np.unique(np.r_[np.linspace(0.,1.,op['radial_stations']),x])*L
        self.knots=t
        ps=np.array([[float(Q(v)) for v in a] for a in cert['degree_eleven_p_controls']]).T
        self.p=BPoly(ps,x*L,extrapolate=False)
        c1,_=old.polar_series(t,L,model,original_controls,cert,op['arc_order'])
        c2,_=old.polar_series(t,L,model,original_controls,cert,op['arc_order']+8)
        self.arc_error=float(abs(c1-c2).max())
        # Recover the true axial positions and required transverse angular accelerations
        # of the common-radius mirror data, at each finite radial Hermite node.
        self.M=[];self.Auu=[]
        for i,axis in enumerate((0.,np.pi/2)):
            e=np.exp(1j*np.arange(7)*axis);k=np.arange(7)
            a=np.einsum('jtmk,m->jtk',c1,e).real
            b=np.einsum('jtmk,m->jtk',c1,-k*k*e).real
            self.M.append([scalar_spline(t,a[:,:,j]) for j in (i,2)])
            self.Auu.append([scalar_spline(t,b[:,:,j]) for j in (i,2)])
        # Bernstein radial lower bound applies to the actual finite axial curves.
        minimum=[float(m[0].c.min()) for m in self.M]
        if min(minimum)<=0:raise ArithmeticError('A positive radial graph is unavailable on the returned mirrors')
        pmax=float(ps.max())
        self.qsum=pmax*sum(1/a for a in minimum)
        for self.m in (3,5,8,12,20,36,64,96):
            self.mean=float(Q(comb(2*self.m,self.m),4**self.m))
            if self.mean*self.qsum<.95:break
        else:raise ArithmeticError('The proposed longitude density cannot be certified positive from its radial controls')
        self.axis_width=op['axis_localization_order']
        if type(self.axis_width) is not int or self.axis_width<2:raise ValueError('The far mirror window must vanish through second order')
        if [a['angular_sign'] for a in prototype.A]!=[1,-1]:raise ValueError('The chart requires the registered positive physical azimuth orientation')
        self.fft_errors=[];self.rims=[]
        for J in (left,right):
            c,err=old.unique_rims(J,labels,True);self.rims.append(c);self.fft_errors.append(err)
        self.hs=BPoly.from_derivatives([0.,self.cut],[np.eye(3),np.zeros((3,3))],extrapolate=False)
        self.chart_certificate=dict(mirror_radius_Bernstein_minimum=minimum,maximum_radius_profile=pmax,
                    longitude_order=self.m,horizontal_speed_sum_upper=self.qsum,
                    positive_longitude_baseline_lower=(1-self.mean*self.qsum)/(1-2*self.mean),
                    localized_axis_order=self.axis_width)

    def chart(self,s,u):
        p=radial(self.p,s)
        M=[[radial(f,s) for f in m] for m in self.M];V=[[radial(f,s) for f in m] for m in self.Auu]
        q=[p/m[0] for m in M]
        c=(1-self.mean*(q[0]+q[1]))/(1-2*self.mean)
        phi=angular([u,np.ones_like(u),np.zeros_like(u)])
        phi+=((q[0]-c)*directional_primitive(u,self.m,1)+(q[1]-c)*directional_primitive(u,self.m,-1))
        sin,cos=phi.sincos();ss=sin*sin;cc=cos*cos
        # Each correction has value and first derivative zero on both mirrors,
        # second derivative one on its own physical azimuth, zero on the other.
        patches=[.5*ss*(cc**self.axis_width),.5*cc*(ss**self.axis_width)]
        polar=[]
        for j in range(2):
            A=M[0][j]*cc+M[1][j]*ss
            for i in range(2):
                required=V[i][j]/(q[i]*q[i])+(M[i][0] if j==0 else 0)
                A+=patches[i]*(required-2*(M[1-i][j]-M[i][j]))
            polar.append(A)
        return [polar[0]*cos,polar[0]*sin,polar[1]],(phi,polar)

    def jets(self,s,u,with_details=False):
        s=np.atleast_1d(s);u=np.atleast_1d(u);xyz,(phi,polar)=self.chart(s,u)
        tb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        def extract(fields,a,b,n):
            return np.stack([np.broadcast_to(j.derivative(a,b),(n,len(u))) for j in fields],axis=-1)
        Y=np.stack([extract(xyz,a,b,len(s)) for a,b in tb]);angle_d=phi.derivative(0,1)
        R=polar[0].derivative(0,0)
        fixed_velocity=np.stack([z.derivative(1,0)-z.derivative(0,1)*phi.derivative(1,0)/angle_d for z in polar],axis=-1)
        charts=dict(minimum_longitude_derivative=float(np.min(angle_d)),minimum_graph_radius=float(np.min(R)),
                    minimum_fixed_azimuth_meridian_speed=float(np.min(np.linalg.norm(fixed_velocity,axis=-1))),
                    minimum_raw_chart_area_lower=float(np.min(R*angle_d*np.linalg.norm(fixed_velocity,axis=-1))))
        if len(s)>1:self.last_chart=charts
        for i,sign in ((0,1),(1,-1)):
            end=0 if i==0 else self.L;d=sign*(s-end);inside=(d>=0)&(d<=self.cut)
            if not inside.any():continue
            rim,_=self.chart(np.array([end]),u)
            for ind,(a,b) in enumerate(tb):
                w=self.hs(d[inside],nu=a)
                for k in range(3):
                    donor=old.fourier(u,self.rims[i][k],self.modes,b)
                    difference=donor-extract(rim,k,b,1)[0]
                    Y[ind,inside]+=(w[:,k]*sign**(k+a))[:,None,None]*difference[None]
        return (Y,charts) if with_details else Y
