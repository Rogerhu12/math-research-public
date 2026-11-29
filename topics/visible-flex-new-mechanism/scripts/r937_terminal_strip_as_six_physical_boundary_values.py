"""Clamped two-ended physical surface on the full R937 return strip. The eight-angle target is unchanged."""
import numpy as np
from scipy.interpolate import BSpline,CubicHermiteSpline
from r859_material_two_jets_with_variations import lift,variable
from r932_released_two_hard_ports_and_whole_geometry import PORTS,parameters,bend,six_arrays
from r937_two_open_hard_collars_and_exact_material_coordinates import T,TRIM,TOP,WIDTH,meridian,cutoff,product_six
from r937_periodic_two_route_cauchy_shooting import LEFT,Material
from r937_gauss_codazzi_between_two_complete_hard_circles import System,Physical,dot
from r937_fit_both_rims_and_replay_the_clamped_world import Original,ClosedSamples


CUT=T+TRIM-2*TRIM*WIDTH
FAR=T+TRIM-3*TRIM*WIDTH
HIGH=T+TRIM-TRIM*WIDTH


def height_data(w):
    # Stable meridian height difference and its genuine first two physical w derivatives.
    ww=variable(np.asarray(w,float),(1,0,0));g=2.-ww;c=(g.log()/3.).exp()
    f=1.-ww**3*g;z=1.-ww*c;fw=-3*ww**2*g+ww**3
    zw=-c+ww/(3*c*c)
    radius=.82-.02*f**3*z
    rw=-.02*(3*f*f*fw*z+f**3*zw);zw0=.01*fw
    v=-zw0/rw;l=(1+v*v).sqrt()
    rho=radius+.105*v/l
    dh=-.01*ww**3*g-.105*v*v/(l*(1+l))
    hn=cutoff((ww-WIDTH)/WIDTH)*dh
    return rho,hn


def rate(w):
    rho,h=height_data(w)
    r,r2=rho.at(1,0,0),rho.at(2,0,0);z,z2=h.at(1,0,0),h.at(2,0,0)
    s=np.hypot(r,z)
    if np.any(r<=0):raise ArithmeticError('lost the increasing true meridian')
    den=s+r;dv=(r*r2+z*z2)/s+r2
    return z*z/den,2*z*z2/den-z*z*dv/den**2


class EndCap(Original):
    def __init__(self,n):
        self.w=np.linspace(WIDTH,2*WIDTH,n+1)
        val,der=rate(self.w);val[0]=0.;der[0]=0.
        self.speed=CubicHermiteSpline(self.w,val,der)
        self.shift=self.speed.antiderivative()
        self.origin=float(self.shift(WIDTH));self.edge=float(self.shift(2*WIDTH)-self.origin)
        self.edge1=float(self.speed(2*WIDTH));self.edge2=float(self.speed(2*WIDTH,1))
        self.ports=parameters(np.zeros(3),np.zeros(3))
    def surplus(self,w):
        x=w.value;k=np.clip(x,WIDTH,2*WIDTH);d=np.maximum(0.,x-2*WIDTH)
        v=self.shift(k)-self.origin+d*(self.edge1+.5*d*self.edge2)
        v1=self.speed(k)+d*self.edge2;v2=self.speed(k,1)
        v=np.where(x<=WIDTH,0.,v);v1=np.where(x<=WIDTH,0.,v1);v2=np.where(x<=WIDTH,0.,v2)
        h=w-x
        return lift(v)+v1*h+.5*v2*h*h
    def field(self,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        old=super().field(tt,pp);idx=(tt>FAR)&(tt<HIGH)
        if not idx.any():return old
        t1=variable(tt[idx],(1,0,0));angle=variable(pp[idx],(0,1,0));sn,cs=angle.sincos()
        rho,unused,w=meridian(t1);rs=rho+self.surplus(w)
        sheet=six_arrays(bend(rs*cs,rs*sn,lift(TOP),self.ports[1],self.ports[2]),w.value.shape)
        h=1.-cutoff((w-2*WIDTH)/WIDTH)
        H=np.stack([h.at(i,0,0)+np.zeros_like(w.value) for i in (0,1,2)],axis=-1)
        old[idx]+=product_six(sheet-old[idx],H)
        return old
    def finite_debit(self):
        # Actual CubicHermite derivative on every cell, compared to the canonical integrand at
        # an independent interior rule. The paper's <1e-14 statement concerns the exact primitive.
        pts=(self.w[:-1,None]+np.diff(self.w)[:,None]*np.array([.11,.31,.51,.71,.91])).ravel()
        z=rate(pts)[0];r,h=height_data(pts);rp=r.at(1,0,0);hp=h.at(1,0,0)
        fp=rp+self.speed(pts)
        return dict(shift_2a=self.edge,rate_peak=float(max(abs(z-self.speed(pts)))),
                    radial_relative_peak=float(max(abs(fp*fp/(rp*rp+hp*hp)-1))),
                    number_of_intervals=len(self.w)-1)


class Truncated(Material):
    def __init__(self,k):
        super().__init__(k)
        q=np.argmin(abs(self.nodes-CUT))
        if self.nodes[q]!=CUT:raise AssertionError('the actual 2a knot must be retained')
        self.nodes=self.nodes[:q+1];self.values=self.values[:q+1];self.rates=self.rates[:q+1]
        self.factor_values=self.factor_values[:q+1];self.actual_factor_slopes=self.actual_factor_slopes[:q+1];self.used_factor_slopes=self.used_factor_slopes[:q+1]
        self.midpoint=self.midpoint[self.midpoint[:,0]<=CUT]


class TerminalSystem(System):
    def __init__(self,m,n,endcap,warm=None):
        super().__init__(m,n)
        self.endcap=endcap
        tr,aa=np.meshgrid(self.t,self.p,indexing='ij')
        angles=aa-self.omega(self.t)[:,None]
        self.seed=endcap.field(tr,angles)
        self.initial=self.from_six(self.seed if warm is None else warm.field(tr,angles))
        for i in (0,-1):
            Y,U,A,UU,UA,AA=np.moveaxis(self.seed[i],1,0)
            speed=self.m[i];c=self.c[i];ct=self.ct[i]
            V=(U-c*A)/speed;P=A/self.D[i];N=np.cross(V,P)
            vv=(UU-2*c*UA+c*c*AA-ct*A-self.mt[i]*V)/(speed*speed)
            va=(UA-c*AA)/speed
            self.initial[i]=np.concatenate([Y,V,P,N,(dot(AA,N)/self.D[i])[:,None],
                                    (self.D[i]*dot(va,N))[:,None],dot(vv,N)[:,None]],axis=1)
        self.exact_six=self.seed[[0,-1]].copy()


class Extended(Physical):
    def field(self,t,p):
        tt,pp=np.broadcast_arrays(t,p);ref=self.S.endcap.field(tt,pp)
        keep=(tt>LEFT)&(tt<CUT)
        if keep.any():
            ref[keep]+=super().field(tt[keep],pp[keep])-Original().field(tt[keep],pp[keep])
        return ref


def filtered(raw,number,roughness,angular_scale):
    # Clamped cubic splines ignore field-frame mismatch on very small radial cells. Position
    # and tangent targets still come from this actual two-ended world. All replays are independent.
    S=raw.S;t=S.t;length=np.r_[0.,np.cumsum(S.ds[:,0])]
    breaks=np.interp(np.linspace(0.,length[-1],number+1),length,t)
    knots=np.r_[np.repeat(t[0],4),breaks[1:-1],np.repeat(t[-1],4)]
    ncoef=len(knots)-4
    if ncoef<7:raise ValueError('too few independently clamped cubic coefficients')
    matrix=BSpline(knots,np.eye(ncoef)[:,3:-3],3,extrapolate=False)
    w=np.sqrt(np.r_[S.ds[0,0]/2,(S.ds[:-1,0]+S.ds[1:,0])/2,S.ds[-1,0]/2])
    v=raw.poly(t).reshape(len(t),-1);vt=(raw.poly(t,1)/S.m[:,None,None]).reshape(len(t),-1)
    rows=[w[:,None]*matrix(t),.035*w[:,None]*matrix(t,1)/S.m[:,None]]
    targets=[w[:,None]*v,.035*w[:,None]*vt]
    loc,qw=np.polynomial.legendre.leggauss(4)
    for lo,hi in zip(breaks[:-1],breaks[1:],strict=True):
        q=(lo+hi)/2+(hi-lo)*loc/2;wq=np.sqrt(qw*(hi-lo)/2)
        rows.append(roughness*wq[:,None]*matrix(q,2));targets.append(np.zeros((len(q),v.shape[1])))
    coeff=np.linalg.lstsq(np.vstack(rows),np.vstack(targets),rcond=1.e-12)[0].reshape(ncoef-6,len(raw.k),3)
    coeff/=1.+(abs(raw.k)[None,:,None]/angular_scale)**4
    allcoef=np.zeros((ncoef,len(raw.k),3),dtype=complex);allcoef[3:-3]=coeff
    obj=object.__new__(Extended);obj.S=S;obj.k=raw.k.copy()
    obj.poly=BSpline(knots,allcoef,3,axis=0,extrapolate=False)
    return obj


class TerminalObserver(ClosedSamples):
    def __init__(self,n,count,ind,cap):
        super().__init__(list(PORTS),n,count,ind,np.zeros(3))
        local=T+TRIM*(1.-np.r_[cap.w,cap.w[:-1]+np.diff(cap.w)*(.683 if ind else .317)])
        self.t=np.unique(np.r_[self.t,local[::max(1,len(local)//12)]])
        from r937_actual_fixed_target_and_whole_shell_principal_steps import target
        self.c,self.m,self.D=target(self.t,np.zeros(3))
