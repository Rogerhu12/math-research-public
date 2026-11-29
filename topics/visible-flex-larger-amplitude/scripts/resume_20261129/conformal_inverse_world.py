"""One frozen inverse metric and complete two-rim world development."""
from hashlib import sha256
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import CubicHermiteSpline,CubicSpline
import conformal_inverse_material as cm
import codazzi_world_development as geom


def identity(*arr):
    h=sha256()
    for z in arr:
        a=np.ascontiguousarray(z,dtype="<f8")
        h.update(str(a.shape).encode()+b"\0"+a.tobytes())
    return h.hexdigest()


class Material:
    def __init__(self,x,eta,etap,grain):
        le=-np.log(eta);lp=-etap/eta**2
        self.log=CubicHermiteSpline(x,le,lp,extrapolate=False)
        self.patch=SimpleNamespace(grain=lambda:grain.copy())
        self.identity=identity(x,le,lp)

    def metric(self,r):
        x=np.clip(np.log(np.asarray(r)/cm.A),0,cm.L)
        e=np.exp(self.log(x))
        return e**2,2*e**2*self.log(x,1)/np.asarray(r)

    def values(self,x):
        q=np.clip(x,0,cm.L);e=np.exp(self.log(q))
        return e,e*self.log(q,1)


class Frozen:
    def __init__(self,source):
        x=source["x"].copy();xx=x[-1];L=cm.L
        ii=np.r_[True,np.diff(x)>4e-11];x=x[ii]
        eta=source["eta"][ii].copy();etap=source["etap"][ii].copy()
        a=np.column_stack((source["a0"],source["a"]))[ii]
        b=np.column_stack((source["m"],source["b"]))[ii]
        y=np.column_stack((source["m"]*0,source["y"]))[ii]
        # A failed radial-end budget is still exported as an explicit alternate
        # capped Cartesian shell. The radius rescaling and introduced residuals
        # are reported, and cannot be counted as successful R828 calibration.
        pad=max(L-xx,.003*L);renorm=(L-pad)/xx;x=x*renorm;etap/=renorm
        self.boundary=dict(raw_log_radius=xx,required=cm.L,rescaling=renorm,
               positive_flat_log_budget=bool(xx<L),pad=pad,
               raw_density_end=eta[-1],raw_final_angular_row=float(np.max(abs(b[-1,1:]))))
        self.n=np.arange(a.shape[1]);N=len(self.n)
        e=1/eta
        bx=(a+e[:,None]*y*self.n)/renorm
        yx=(-e[:,None]*a*self.n-y)/renorm
        # Put the exact analytic outer plane in the final part uniformly.
        # Failed terminal density/rim rows are transitioned over this real pad
        # by the metric and field splines, hence charged in K and in actual F0.
        extra=x[-1]+pad*np.array([.72,1.]);x=np.r_[x,extra];x[-1]=L
        eta=np.r_[eta,1.,1.];etap=np.r_[etap,0.,0.]
        zeros=np.zeros((2,N))
        a=np.vstack((a,zeros));b=np.vstack((b,zeros));y=np.vstack((y,zeros))
        bx=np.vstack((bx,zeros));yx=np.vstack((yx,zeros))
        # C1 piecewise cubic a whose derivative stays zero on a plane interval.
        ax=CubicSpline(x,a,axis=0)(x,1);ax[-2:]=0;ax[0]=0
        self.aspl=CubicHermiteSpline(x,a,ax,axis=0)
        self.bspl=CubicHermiteSpline(x,b,bx,axis=0)
        self.yspl=CubicHermiteSpline(x,y,yx,axis=0)
        grain=cm.A*np.exp(x[np.unique(np.linspace(0,len(x)-1,24,dtype=int))])
        mat=Material(x,eta,etap,grain);self.s=SimpleNamespace(x=x,mat=mat)
        self.metric_identity=mat.identity;self.shape_identity=identity(x,a,ax,b,bx,y,yx)
        self.max_tail=N-1

    def eval(self,x,phi,N,full=False):
        x=np.clip(np.atleast_1d(x),0,cm.L);phi=np.atleast_1d(phi);n=self.n[:N+1]
        co=np.cos(n[:,None]*phi);si=np.sin(n[:,None]*phi)
        a=self.aspl(x)[:,:N+1];b=self.bspl(x)[:,:N+1];y=self.yspl(x)[:,:N+1]
        e,ex=self.s.mat.values(x)
        A=a@co;B=b@co;Y=y@si
        if not full:return e,ex,A,Y
        bx=self.bspl(x,1)[:,:N+1];yx=self.yspl(x,1)[:,:N+1]
        ap=-(a*n)@si;bp=-(b*n)@si;yp=(y*n)@co
        G=A*B-Y*Y-(ex/e**3)[:,None]
        Gp=ap*B+A*bp-2*Y*yp
        D1=bx@co-A-e[:,None]*yp
        D2=yx@si-e[:,None]*ap+Y
        D1p=-(bx*n)@si-ap+e[:,None]*((y*n*n)@si)
        D2p=(yx*n)@co+e[:,None]*((a*n*n)@co)+yp
        d=e[:,None]
        return dict(G=G,Gp=Gp,codazzi_b=D1,codazzi_y=D2,
               connection=np.sqrt((d*G)**2+D1**2+D2**2),
               connection_phi=np.sqrt((d*Gp)**2+D1p**2+D2p**2),
               curvature=.5*(abs(A+B)+np.sqrt((A-B)**2+4*Y*Y))/(cm.A*np.exp(x[:,None])))


def build(field,radial,angles,tail):
    return geom.World(field,radial,angles,min(tail,field.max_tail))
