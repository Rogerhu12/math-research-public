"""An exact full-return position seed with both planar principal generators and explicit regular bridge shoulders."""
from functools import lru_cache
import numpy as np
from scipy.special import erf
from scipy.interpolate import CubicHermiteSpline
from numpy.polynomial.legendre import leggauss
from r859_material_two_jets_with_variations import Jet,lift,variable
from r885_complete_named_scientific_operands import aid,sha,raw
from r932_released_two_hard_ports_and_whole_geometry import bend,six_arrays
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r937_two_open_hard_collars_and_exact_material_coordinates import meridian,cutoff
from r935_a_flat_full_return_and_bounded_curvature_short_rotational_material import (
    JUNCTION,T,V0,A,L,npoly,pf,ip)
from r935_area_on_the_shared_r937_open_wings import PORT_PARAMETERS

ID='R935-Mplus-explicit-folded-full-return-and-isoradial-right-shoulder-v1'
ZTOP=47/40
SEAM=.75
NODES,WEIGHTS=leggauss(8)


def profile_jet(a,ad,add):
    return Jet(coefficients={(0,0,0):a,(1,0,0):ad,(2,0,0):add/2})


@lru_cache(maxsize=1)
def straight_tails():
    _,bp,bm=PORT_PARAMETERS
    result=[]
    for x in (-SEAM,SEAM):
        v=variable(x,(1,0,0));q=bend(v,lift(0.),lift(ZTOP),lift(bp),lift(bm))
        result.append([(float(q[i].value),float(q[i].at(1,0))) for i in (0,2)])
    return result


def planar_fold(x,y,z):
    _,bp,bm=PORT_PARAMETERS
    # The prescribed upper open strip uses the constant-slope portion up to
    # |x|=.80..., so the same tangent rays at .75 agree on all its material.
    # This continuation also avoids a reversal of the fold on a larger R circle.
    low=x.value < -SEAM;high=x.value > SEAM
    xc=x.where(~low,-SEAM).where(~high,SEAM)
    out=bend(xc,y,lift(ZTOP),lift(bp),lift(bm))
    for mask,cut,data in zip((low,high),(-SEAM,SEAM),straight_tails(),strict=True):
        for i,(value,slope) in zip((0,2),data,strict=True):
            out[i]=(value+slope*(x-cut)).where(mask,out[i])
    out[2]=out[2]+z-ZTOP
    return out


def smoothturn(x):
    z=np.clip(x,0.,1.)
    return z**4*(35.+z*(-84.+z*(70.-20.*z)))


def right_vertical(t):
    # sqrt(1-S7(t)^2) evaluated without cancellation at the flat end.
    w=1-t
    return w*w*np.sqrt((1.+smoothturn(t))*(35.+w*(-84.+w*(70.-20.*w))))


def right_vertical_prime(t):
    s=smoothturn(t);w=right_vertical(t)
    return np.divide(-140.*s*t**3*(1-t)**3,w,out=np.zeros_like(t),where=w!=0.)


class ExplicitWing:
    def __init__(self,F,width,amplitude,panels=48,waist_x=0.):
        self.base=F;self.frozen=F;self.book=F.book
        if not 0.<width<=.55 or not 0.<amplitude<=1.:raise ValueError('invalid entire-return parameters')
        self.width=float(width);self.amp=float(amplitude);self.waist_x=float(waist_x);self.j=float(JUNCTION)
        self.start=next(a for a,b,v,g in F.right if any(g))
        self.ramp=self.j-self.start;self.left=self.start-width
        if self.left<=0:raise ValueError('known inlet invaded')
        self.scale=min(width/5,.04/max(.78,F.cr))
        t=np.linspace(0.,1.,panels+1);self.w=CubicHermiteSpline(t,right_vertical(t),right_vertical_prime(t))
        cuts=np.unique(np.r_[self.start+t*self.ramp,F.right[-1][0],self.j])
        self.cuts=cuts[(cuts>=self.start)&(cuts<=self.j)]
        self.ztail=np.zeros(len(self.cuts));self.ztail[-1]=ZTOP
        for i in reversed(range(len(self.cuts)-1)):
            self.ztail[i]=self.ztail[i+1]-self.height_integral(self.cuts[i],self.cuts[i+1])
        self.desc=dict(identity=ID,material=F.desc,width=width,amplitude=amplitude,waist_shift=waist_x,panels=panels,
                       vertical_velocity='cubic Hermite interpolation of sqrt(1-U**2) with shared endpoint jets')
        self._tag=[ID,sha(raw(self.desc))]

    def tag(self):return self._tag
    def reference(self,y):return self.frozen.reference(y)
    def prepared(self):return self.frozen.prepared()
    def amplitude(self):return 0.
    def original(self,*args):return self.base.original(*args)
    def raw(self,y,p):return self.orbit(y,p,0.)['six']
    def added_displacement(self):
        # Bound distance to the stationary center (0,0,ZTOP) along the two
        # unit-speed horizontal fold coordinates and the changing height.
        step=1./(len(self.w.x)-1)
        wmax=float(np.max(np.sum(abs(self.w.c)*step**np.arange(3,-1,-1)[:,None],axis=0)))
        vj=floatq(self.base.desc['junction_speed'])
        drop=self.ramp*2.25*vj*wmax+.78*self.width+abs(self.base.cr-.78)*self.scale
        return self.amp*(self.base.dm+drop+2.92)+abs(self.waist_x)

    def velocity(self,y):
        y=np.asarray(y,float);v=np.full_like(y,self.base.cr);a=np.zeros_like(y)
        for lo,hi,poly,_ in self.base.right:
            mask=(y>=lo)&(y<=hi);t=(y[mask]-lo)/(hi-lo)
            if not mask.any():continue
            v[mask]=npoly(poly,t)
            if len(poly)>1:a[mask]=npoly([k*p for k,p in enumerate(poly) if k],t)/(hi-lo)
        return v,a

    def height_integral(self,a,b):
        a,b=np.broadcast_arrays(a,b);h=(b-a)/2.;x=((b+a)/2.)[...,None]+h[...,None]*NODES
        v,_=self.velocity(x)
        return h*np.sum(v*self.w((x-self.start)/self.ramp)*WEIGHTS,axis=-1)

    def profile(self,y):
        y=np.asarray(y,float);uf,ix=np.unique(y,return_inverse=True)
        radial=self.base.reference(uf)['material_radius'];r=radial[ix].reshape(y.shape)
        rp=np.zeros_like(y);rpp=np.zeros_like(y);z=np.zeros_like(y);zp=z.copy();zpp=z.copy()
        left=y<self.start;d=self.start-y[left];ell=self.scale;cr=self.base.cr
        # Extend the constant radius back across the spatial splice. Only the
        # height changes, with second derivative zero at the common ramp endpoint.
        r[left]=self.base.dm
        z[left]=self.ztail[0]-.78*d-(cr-.78)*ell*np.sqrt(np.pi)/2.*erf(d/ell)
        gauss=np.exp(-(d/ell)**2);zp[left]=.78+(cr-.78)*gauss
        zpp[left]=(cr-.78)*gauss*2*d/ell**2
        right=(y>=self.start)&(y<self.j);yy=y[right]
        if yy.size:
            v,vy=self.velocity(yy);t=(yy-self.start)/self.ramp
            U=smoothturn(t);Uy=140.*t**3*(1-t)**3/self.ramp
            rp[right]=-v*U;rpp[right]=-vy*U-v*Uy
            k=np.clip(np.searchsorted(self.cuts,yy,side='right')-1,0,len(self.cuts)-2)
            z[right]=self.ztail[k]+self.height_integral(self.cuts[k],yy)
            zp[right]=v*self.w(t);zpp[right]=vy*self.w(t)+v*self.w(t,1)/self.ramp
        tail=y>=self.j
        if tail.any():
            yy=y[tail];u=1-yy;tt=u/float(T)
            # The join itself uses its proved exact radius/radial derivatives;
            # this avoids deciding the original .80 chart by a rounded rebuild.
            uv=variable(.04+.78*(float(A)+float(L)*yy),(1,0,0));rho=meridian(uv)[0]
            p=-float(V0)*rho.at(1,0)+self.base.k*30*tt**2*(1-tt)**2/float(T)
            pp=float(V0)**2*rho.at(2,0)+self.base.k*60*tt*(1-tt)*(1-2*tt)/float(T)**2
            for h,n,c in self.base.rr:
                p+=c*pf(u,h,n)
                pp+=c*2*n*16**n*h**(2*n)*u**(2*n-1)*(h-u)/(h+u)**(4*n+1)
            rp[tail]=-p;rpp[tail]=pp;z[tail]=ZTOP
            edge=y==self.j
            if edge.any():
                r[edge]=self.base.rj;rp[edge]=-floatq(self.base.desc['junction_speed'])
                rpp[edge]=-self.velocity(np.array([self.j]))[1][0]
        return profile_jet(r,rp,rpp),profile_jet(z,zp,zpp)

    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            q=p+beta;source=self.base.input.raw(y,q);out=source.copy()
            use=y>self.left
            if use.any():
                yy=y[use];ang=variable(q[use],(0,1,0))
                sn,cs=ang.sincos();r,z=self.profile(yy)
                planar=planar_fold(r*cs,r*sn,z);target=six_arrays(planar,yy.shape)
                gate=self.amp*cutoff((variable(yy,(1,0,0))-self.left)/self.width)
                g,a,b=(gate.at(i,0)[...,None] for i in (0,1,2))
                diff=target-source[use];d0,d1,d2,d11,d12,d22=np.moveaxis(diff,-2,0)
                out[use]+=np.stack((g*d0,g*d1+a*d0,g*d2,g*d11+2*a*d1+b*d0,
                                   g*d12+a*d2,g*d22),axis=-2)
            if self.waist_x:
                yy=variable(y,(1,0,0));z=yy/.68
                z=z.where(z.value<1.,1.)
                add=64*self.waist_x*(z*(1.-z))**3
                for slot,order in ((0,0),(1,1),(3,2)):out[...,slot,0]+=add.at(order,0)
            if not np.isfinite(out).all():raise ArithmeticError('nonfinite full profile')
            return dict(six=rotate(out,beta))
        return self.book.unit('entire flat folded return and a real matched shell',[self.tag(),aid(y),aid(p),float(beta)],read)


def floatq(v):
    from fractions import Fraction
    return float(Fraction(v))
