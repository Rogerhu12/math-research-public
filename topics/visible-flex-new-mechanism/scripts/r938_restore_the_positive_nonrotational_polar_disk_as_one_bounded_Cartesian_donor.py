"""A fixed Cartesian position donor from the returned positive, nonrotational polar disk.

The finite definition keeps one Fourier interpolant for each of the three radial
position traces. All mixed/longitude derivatives come from those same coefficients.
The exact comparison uses the underlying smooth polar disk at the prescribed scale.
"""
from pathlib import Path
import hashlib

import numpy as np
from scipy.interpolate import BPoly


def _coeff(x):
    n=len(x)
    c=np.fft.rfft(x,axis=0)/n
    c[1:-1]*=2
    return c


class ShallowDisk:
    def __init__(self,path,sha,P=.37,height=1.41):
        self.P=float(P);self.height=float(height);path=Path(path)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
            raise ValueError('Different single normalized disk')
        with np.load(path,allow_pickle=False) as z:
            idx=z['spatial_ring_indices'].astype(int)
            arc=z['travel'][idx]*P
            if (P<=0 or idx[0]!=0 or idx[-1]!=len(z['p'])-1 or np.any(np.diff(arc)<=0)
                or len(z['u'])!=512 or abs(z['p'][-1]-1)>2e-10
                or abs(z['v'][-1]+.95)>2e-10 or abs(z['w'][-1]-.14)>2e-10):
                raise ValueError('Different normalized polar field or angle')
            self.arc=arc
            self.rim=float(arc[-1])
            self.c=float(z['c'])
            self.w0=float(z['w'][0])
            uu=z['u'].copy()
            if np.max(abs(uu-2*np.pi*np.arange(len(uu))/len(uu)))>2e-13:
                raise ValueError('Unregistered disk angles')
            X=P*z['position'];X[...,2]+=height
            T=z['frame'][:,:,:,1]
            N=z['frame'][:,:,:,2]
            # The archived meridian unit tangent points toward the pole. Outward
            # distance thus has position derivative -T and second derivative nN/P.
            jets=np.stack((X,-T,z['n'][idx,:,None]*N/P),axis=1)
        self.harm=np.arange(len(uu)//2+1)
        co=np.array([[_coeff(v) for v in row] for row in jets])
        measured=co.copy()
        # Enforce the two physical mirrors and the half turn on one *position*.
        # The even positive donor has the registered x/y principal pole axes.
        odd=(self.harm%2==1);even=~odd
        co[:,:,even,:2]=0;co[:,:,odd,2]=0
        co[:,:,:,0]=co[:,:,:,0].real
        co[:,:,:,1]=1j*co[:,:,:,1].imag
        co[:,:,:,2]=co[:,:,:,2].real
        self.symmetry_projection_frobenius=float(np.linalg.norm(measured-co))
        co[0]=0;co[0,0,0,2]=height
        co[0,1,1,0]=1;co[0,1,1,1]=-1j
        co[0,2,0,2]=-self.c/P
        co[0,2,2,2]=self.c*np.exp(-self.w0)/P
        self.polar_curvatures=self.c/P*np.array([1-np.exp(-self.w0),1+np.exp(-self.w0)])
        # A single Bernstein polynomial per interval shares the same three
        # Cartesian traces at both ends. The pole has exactly the permitted
        # constant, first-order and second-order harmonics.
        h=np.diff(arc)[:,None,None]
        B=np.stack([co[:-1,0],co[:-1,0]+h*co[:-1,1]/5,
                    co[:-1,0]+2*h*co[:-1,1]/5+h*h*co[:-1,2]/20,
                    co[1:,0]-2*h*co[1:,1]/5+h*h*co[1:,2]/20,
                    co[1:,0]-h*co[1:,1]/5,co[1:,0]])
        self.poly=BPoly(B,arc,extrapolate=False)
        self.boundary=co[-1].copy()
        self.co=co

    def origin_bound(self,bits=49):
        """Bound the actual mathematical, shared-trace Hermite donor, including its exterior collar.

        Each underlying stored Fourier coefficient and radial knot is interpreted
        as its exact dyadic value. Bernstein controls below use rational arithmetic;
        the floating BPoly used to evaluate physical labels approximates this model.
        """
        from fractions import Fraction as Q
        from math import isqrt
        unit=1<<bits
        def ceil(x):
            return -((-x.numerator*unit)//x.denominator)
        def upnorm(rows,mult):
            horiz=0;vert=0
            for k in self.harm:
                # By both material mirrors x_k,z_k are real and y_k is purely
                # imaginary. The sum of absolute coefficients in X+iY at ±k is
                # (|x_k+y_k.imag|+|x_k-y_k.imag|)/2=max(|x_k|,|y_k.imag|).
                if k%2:
                    vals=[sum(m*Q.from_float(float(getattr(trace[k,j],part)))
                              for trace,m in zip(rows,mult,strict=True))
                          for j,part in ((0,'real'),(1,'imag'))]
                    horiz+=ceil(max(abs(z) for z in vals))
                else:
                    z=sum(m*Q.from_float(float(trace[k,2].real))
                          for trace,m in zip(rows,mult,strict=True))
                    vert+=ceil(abs(z))
            square=horiz*horiz+vert*vert;rt=isqrt(square)
            return Q(rt+(rt*rt!=square),unit)
        disk=Q(0)
        for i in range(len(self.arc)-1):
            step=Q.from_float(float(self.arc[i+1]))-Q.from_float(float(self.arc[i]))
            for j,h in ((i,step),(i+1,-step)):
                for co in ([Q(1)],[Q(1),h/5],[Q(1),2*h/5,h*h/20]):
                    disk=max(disk,upnorm(self.co[j,:len(co)],co))
        # The extension parameter is the exact real e in [0,3/100]; a quadratic
        # has three Bernstein controls there. These retain radial/vertical cancellation.
        e=Q(3,100);extension=disk
        for co in ([Q(1)],[Q(1),e/2],[Q(1),e,e*e/2]):
            extension=max(extension,upnorm(self.boundary[:len(co)],co))
        return dict(positive_disk_bound=str(disk),extended_donor_bound=str(extension),
                    arithmetic='exact shared dyadic traces and knots/rational Bernstein; upward dyadic square root')

    def eval(self,t,u,pole_time,pace,rotation=0):
        """Return X,Xt,Xu,Xtt,Xtu,Xuu at the same material labels.

        Positive arc runs from pole to rim. The extension beyond the complete
        rim uses its true three position traces and saturates at 0.03. Both
        temporal derivatives of this extension are included.
        """
        t=np.asarray(t);u=np.asarray(u)
        if t.ndim!=1 or not np.isfinite(pace) or pace<=0 or rotation not in (0,1):
            raise ValueError('Invalid polar clock or orientation')
        if u.ndim==1:u=np.broadcast_to(u,(len(t),len(u)))
        if u.ndim!=2 or u.shape[0]!=len(t):raise ValueError('Wrong material angles')
        if t.max()>pole_time:raise ValueError('Point outside the disk clock')
        s=pace*(pole_time-t);inside=s<=self.rim
        k=self.harm
        a=np.empty((3,len(t),len(k),3),complex)
        if inside.any():
            for j in range(3):
                a[j,inside]=self.poly(s[inside],nu=j)*(-pace)**j
        if (~inside).any():
            # e'=1-3x²+2x³ on the transition. e'' vanishes at both joins.
            z=s[~inside]-self.rim;d=.06
            x=np.minimum(z/d,1.);e=d*(x-x**3+x**4/2)
            ep=-pace*(1-3*x*x+2*x**3)
            epp=pace**2*(-6*x+6*x*x)/d
            v=self.boundary[1]+e[:,None,None]*self.boundary[2]
            a[0,~inside]=self.boundary[0]+e[:,None,None]*(self.boundary[1]+e[:,None,None]*self.boundary[2]/2)
            a[1,~inside]=ep[:,None,None]*v
            a[2,~inside]=epp[:,None,None]*v+ep[:,None,None]**2*self.boundary[2]
        phi=(np.pi/2)*rotation
        out=[np.empty(u.shape+(3,)) for _ in range(6)]
        for i in range(0,len(t),6):
            sl=slice(i,min(i+6,len(t)))
            F=np.exp(1j*(u[sl,:,None]-phi)*k)
            for j,(jt,ju) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                v=np.einsum('tuk,tkc->tuc',F*(1j*k)**ju,a[jt,sl],optimize=True).real
                if rotation:v=v[:,:,[1,0,2]]*np.array([-1.,1.,1.])
                out[j][sl]=v
        return out
