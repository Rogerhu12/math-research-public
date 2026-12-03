"""Continuous full-angle position recovery on a given retained negative strip.

The mathematical map integrates its smooth unit circumferential tangent in
angle with zero mean, and the mean unit transverse velocity in t. Fourier
operations here evaluate that definition by independent quadratures. The
actual position includes the original nontruncated smooth waist. Its norm
and shape are never inferred from the prescribed three shape entries.
"""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.signal import resample
import r938_balanced_negative_development_from_the_true_circular_sector_background as balanced


def dot(a,b):
    return np.einsum("...j,...j->...",a,b)


def times(s,a):
    return np.asarray(s)[...,None]*a


def norm(a):
    return np.linalg.norm(a,axis=-1)


def angular_primitive(f):
    n=len(f);c=np.fft.rfft(f,axis=0);j=np.arange(1,len(c))[:,None]
    c[1:]/=1j*j;c[0]=0
    if n%2==0:c[-1]=0
    return np.fft.irfft(c,n=n,axis=0)


def reflected(f,kind):
    # e is an angular derivative of X; T is a meridian derivative of X.
    # Their y-reflection signs are opposite. Under an angular half-turn both
    # vectors transform by diag(-1,-1,1); mean E vanishes even after unitization.
    n=len(f);ids=(-np.arange(n))%n
    sign=np.array([1.,-1.,1.])*(1 if kind=="T" else -1)
    q=(f+f[ids]*sign)/2
    return (q+np.roll(q,n//2,axis=0)*np.array([-1.,-1.,1.]))/2


def normalize(x,xt,xtt=None):
    d=norm(x)
    if d.min()<.2:raise ArithmeticError("The archived continuous-frame chart is unresolved")
    n=x/d[:,None];dt=dot(n,xt);nt=(xt-times(dt,n))/d[:,None]
    if xtt is None:return n,nt
    dtt=dot(n,xtt)+d*dot(nt,nt)
    return n,nt,(xtt-times(dtt,n)-2*times(dt,nt))/d[:,None]


class AngularPosition:
    """One fixed interpolation on the original t knots, with evaluator refinements."""
    def __init__(self,archive,azimuth_multiplier,waist_order=48):
        self.t=np.asarray(archive["t"],float);self.n=len(archive["u"])
        if azimuth_multiplier not in (1,2,4) or self.n%4 or len(self.t)<2 or self.t[0]!=0 or np.any(np.diff(self.t)<=0):
            raise ValueError("Need a real complete waist followed by at least one retained circle")
        self.prof=balanced.old.NegativeMaterial(archive["controls"],order=waist_order)
        base=balanced.CircleBackground(self.n,waist_order,self.prof)
        archive_tangent=np.asarray(archive["true_waist_u"],float)
        if archive_tangent.shape!=(self.n,3) or not np.array_equal(archive["e"][0],archive_tangent):
            raise ValueError("Initial angular frame does not reproduce the archived waist samples")
        self.bg=balanced.CircleBackground(self.n*azimuth_multiplier,waist_order,self.prof)
        self.size=len(self.bg.u);self.axes=np.array([0,self.size//4])
        self.e=[];self.tan=[];self.parity=0.
        self.raw_X=np.asarray(archive["X"]);self.raw_e=np.asarray(archive["e"])
        self.raw_T=np.asarray(archive["T"])
        for i,t in enumerate(self.t):
            p,v,ddp=self.prof.at(t)
            e,T,N=(archive[k][i] for k in ("e","T","N"));l,m,n=archive["shape"][i].T
            Ls=np.sqrt(base.k**2-v**2)
            nu=balanced.old.old.derivative(n+ddp/Ls)+ddp*base.k*base.d/Ls**3
            mt=nu/p-2*v*m/p
            et=times(m,N)
            ett=times(mt,N)-times(m*m,e)-times(m*n,T)
            er=np.stack((e-archive_tangent,et,ett))
            tr=np.stack((T-base.z,times(n,N)))
            for arr,k in ((er,"e"),(tr,"T")):
                for j,row in enumerate(arr):
                    reduced=reflected(row,k);self.parity=max(self.parity,float(np.max(norm(reduced-row))))
                    arr[j]=reduced
            self.e.append(er);self.tan.append(tr)
        self.e=np.asarray(self.e);self.tan=np.asarray(self.tan)
        if np.max(abs(self.e[0,0]))>1e-11 or np.max(abs(self.tan[0,0]))>1e-11:
            raise ValueError("Archived initial frame differs from the original smooth waist")
        self.e[0,0]=0.;self.tan[0,0]=0.
        self.h5=[Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5])]
        self.h3=[Polynomial([1,0,-3,2]),Polynomial([0,1,-2,1])]

    def definition(self):
        """Save these exact binary64 coefficients once. All evaluator refinements
        then use the very same continuous Hermite/trigonometric frame and
        untruncated smooth waist, rather than recomputing any boundary jet.
        """
        return dict(t=self.t.copy(),controls=np.array([self.prof.T,self.prof.peak]),
                    angular_samples=np.array(self.n),tangent_radial_jets=self.e.copy(),
                    transverse_radial_jets=self.tan.copy(),raw_parity_cleanup=np.array(self.parity),
                    native_X=self.raw_X,native_T=self.raw_T,
                    waist_parameters=np.array([balanced.old.R,balanced.old.B,balanced.old.EPS,.01]))

    @classmethod
    def frozen(cls,definition,azimuth_multiplier,waist_order=48):
        """Actual higher-accuracy rereading of one previously saved definition."""
        obj=cls.__new__(cls);obj.t=np.asarray(definition["t"],float);obj.n=int(definition["angular_samples"])
        obj.e=np.asarray(definition["tangent_radial_jets"]);obj.tan=np.asarray(definition["transverse_radial_jets"])
        if (azimuth_multiplier not in (1,2,4) or obj.n%4 or obj.e.shape!=(len(obj.t),3,obj.n,3)
                or obj.tan.shape!=(len(obj.t),2,obj.n,3) or not np.array_equal(definition["waist_parameters"],
                    np.array([balanced.old.R,balanced.old.B,balanced.old.EPS,.01]))):
            raise ValueError("Different physical frame or original waist")
        obj.raw_X=np.asarray(definition["native_X"]);obj.raw_T=np.asarray(definition["native_T"])
        obj.parity=float(definition["raw_parity_cleanup"])
        obj.prof=balanced.old.NegativeMaterial(definition["controls"],order=waist_order)
        obj.bg=balanced.CircleBackground(obj.n*azimuth_multiplier,waist_order,obj.prof)
        obj.size=len(obj.bg.u);obj.axes=np.array([0,obj.size//4])
        obj.h5=[Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5])]
        obj.h3=[Polynomial([1,0,-3,2]),Polynomial([0,1,-2,1])]
        return obj

    def jets(self,j,z,field):
        D=self.e if field=="e" else self.tan
        polys=self.h5 if field=="e" else self.h3
        h=self.t[j+1]-self.t[j];ans=[]
        for d in range(len(polys)):
            f=sum(h**(k-d)*(pol.deriv(d)(z)*D[j,k]+(-1)**(d+k)*pol.deriv(d)(1-z)*D[j+1,k])
                  for k,pol in enumerate(polys))
            ans.append(resample(f,self.size,axis=0) if self.size!=self.n else f)
        if field=="e":ans[0]+=self.bg.e0
        else:ans[0]+=self.bg.z
        return ans

    def frame(self,j,z):
        x,xt,xtt=self.jets(j,z,"e");E,Et,Ett=normalize(x,xt,xtt)
        y,yt=self.jets(j,z,"T");a=dot(E,y);at=dot(Et,y)+dot(E,yt)
        w=y-times(a,E);wt=yt-times(at,E)-times(a,Et);T,Tt=normalize(w,wt)
        # Exact u derivative of the smooth initial datum plus the finite
        # Fourier residual, not a second differentiation of the waist position.
        xu=self.bg.k[:,None]*self.bg.N0+balanced.old.old.derivative(x-self.bg.e0)
        Eu=(xu-times(dot(E,xu),E))/norm(x)[:,None]
        return E,Et,Ett,Eu,T,Tt,float(np.min(norm(x))),float(np.min(norm(w)))

    def field(self,j,z,center_height):
        t=(1-z)*self.t[j]+z*self.t[j+1];p,v,ddp=self.prof.at(t)
        E,Et,Ett,Eu,T,Tt,piv1,piv2=self.frame(j,z)
        # Full continuous periodic mean is zero by the two parities. Subtract
        # the true waist derivative before taking the angular primitive, so
        # evaluation at t=0 reproduces the full smooth gamma itself.
        X=self.bg.X0+angular_primitive(p*E-self.bg.e0);X[:,2]+=center_height-.01
        Xtu=v*E+p*Et
        Xt=angular_primitive(Xtu);Xt[:,2]+=np.mean(T[:,2])
        Xtt=angular_primitive(ddp*E+2*v*Et+p*Ett);Xtt[:,2]+=np.mean(Tt[:,2])
        Xu=p*E;Xuu=p*Eu;K=Xt-T
        err=norm(K);Eu0=dot(Xt,Xt);cross=dot(Xt,E)
        defect=np.array((Eu0-1,cross,dot(E,E)-1))
        ar=np.cross(Xt,E);area=norm(ar);ok=area>1e-12
        peak=None;hot=None
        if np.any(ok):
            no=ar[ok]/area[ok,None]
            a,b,c=(dot(no,q[ok]) for q in (Xtt,Xtu/p,Xuu/p**2))
            H=(a-2*b*cross[ok]+c*Eu0[ok])/(2*area[ok]**2);Ga=(a*c-b*b)/area[ok]**2
            vals=abs(H)+np.sqrt(np.maximum(0.,H*H-Ga))
            k=np.argmax(vals);peak=float(vals[k]);hot=int(np.flatnonzero(ok)[k])
        im=int(np.argmax(err))
        rec=dict(t=float(t),Gram=np.max(abs(defect),axis=1).tolist(),true_Gram_op=float(np.max(
            (abs(Eu0-1)+np.hypot(Eu0-1,2*cross))/2)),velocity_error=float(err[im]),worst_velocity_label=float(self.bg.u[im]),
            normalized_area_min=float(area.min()),
            smallest_singular_value=float(np.min(area/np.sqrt(
                (Eu0+1+np.hypot(Eu0-1,2*cross))/2))),sampled_curvature=peak,worst_curvature_label=None if hot is None else float(self.bg.u[hot]),
            upper_strip_half_turn_chord_lower=float(2*np.max(norm(X[:,:2]))),
            two_reflected_shoulders_diameter_lower=float(2*np.max(norm(X))),frame_pivots=[piv1,piv2],raw_parity_cleanup=self.parity,
            normalizing_period_mean_after_projection=np.mean(E,axis=0).tolist())
        return (X,Xt,Xu,Xtt,Xtu,Xuu),rec

    def evaluate(self,quadrature=4,subdivision=2):
        """Apply the same t interpolation and read the genuine lifted axes/disk port.

        The height integral is a positive Gauss quadrature; repeating with a
        higher order and/or angular multiplier evaluates the same candidate.
        These finite readings do not assert a continuum bound.
        """
        z,w=leggauss(quadrature);rows=[];ends=[];h=.01
        for i,(lo,hi) in enumerate(zip(self.t[:-1],self.t[1:],strict=True)):
            cuts=np.linspace(0.,1.,subdivision+1)
            for k in range(subdivision):
                left,right=cuts[k:k+2]
                xyz,read=self.field(i,left,h);rows.append(read)
                if k==0:
                    ids=np.arange(0,self.size,self.size//self.n)
                    read["same_native_labels_position_difference"]=float(np.max(norm(xyz[0][ids]-self.raw_X[i])))
                    read["native_frame_vs_true_Xt"]=float(np.max(norm(xyz[1][ids]-self.raw_T[i])))
                    ends.append(xyz[0][self.axes].copy())
                pts=(left+right)/2+(right-left)*z/2
                mean_T=np.array([np.mean(self.frame(i,a)[4][:,2]) for a in pts])
                h+=(hi-lo)*(right-left)/2*(w@mean_T)
        xyz,last=self.field(len(self.t)-2,1.,h);rows.append(last)
        ids=np.arange(0,self.size,self.size//self.n)
        last["same_native_labels_position_difference"]=float(np.max(norm(xyz[0][ids]-self.raw_X[-1])))
        last["native_frame_vs_true_Xt"]=float(np.max(norm(xyz[1][ids]-self.raw_T[-1])))
        ends.append(xyz[0][self.axes].copy())
        return rows,np.asarray(ends),xyz
