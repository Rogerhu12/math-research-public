"""Carry the registered full angular shoulder and both unit-speed mirror curves into one Cartesian polar disk."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline, PchipInterpolator

import r938_recover_the_moving_meridians_and_common_curvature_with_a_bracket_on_every_true_arclength_spline as inverse
import r938_extend_the_two_reached_polar_meridian_jets_to_one_complete_cartesian_disk_with_bounded_angular_acceleration as extension

model=inverse.problem
curves=model.curves
sp=extension.sp


def midtext(s):
    value=s.strip('[] ').split('+/-')[0].strip()
    return float(value or 0.)


class Meridians:
    """One arclength inverse and one integrated unit velocity for each mirror."""
    def __init__(self,data,proof):
        self.L=float(data['normalized_length'])
        self.V=data['parameters'].copy()
        self.r=1./self.V[1]
        self.R=self.r*self.L
        self.H=self.r*self.V[0]
        self.angles=data['theta'].copy()
        self.d=float(data['delta'])
        self.work=SimpleNamespace(theta=self.angles)
        self.shape=curves.Integrals(data['breaks'],self.angles)
        self.n=self.shape.n
        self.coeff=np.maximum(data['axes'],0.).copy()
        self.coeff[:,1]=self.coeff[:,0]
        self.coeff[1,-1]=self.coeff[0,-1]*np.sqrt(self.angles[1]*data['ell'][1]/(self.angles[0]*data['ell'][0]))
        for i,rec in enumerate(proof['exact_endpoint_corrections']):
            for p in rec['pivots']:
                self.coeff[i,p['indices']]+=midtext(p['change'])
            self.V[2+i*self.n:2+(i+1)*self.n]=self.coeff[i]
        if self.coeff.min()<0:raise ValueError('Negative physical density')
        self.cache={}
    def rate(self,i,x):
        return inverse.monotone_rate(self,i,self.V,np.atleast_1d(x),False)[:2]
    def values(self,s):
        s=np.asarray(s);key=s.tobytes()
        if key in self.cache:return self.cache[key]
        out=np.zeros((3,len(s),2,2));turn=np.zeros((len(s),2))
        for i,c in enumerate(self.coeff):
            rate,y=self.rate(i,s/self.R);a=self.angles[i]*curves.psi(y)
            co,si=self.shape.moments(i,y,16)
            out[0,:,i,0]=self.r*((1+self.d)*np.sin(a)+co@c)
            out[0,:,i,1]=-self.r*((1+self.d)*2*np.sin(a/2)**2+si@c)
            T=np.stack((np.cos(a),-np.sin(a)),axis=-1)
            N=np.stack((np.sin(a),np.cos(a)),axis=-1)
            turn[:,i]=rate/self.r
            out[1,:,i]=T;out[2,:,i]=-turn[:,i,None]*N
        self.cache[key]=(out,turn)
        return self.cache[key]


class Radius:
    """Integrate one continuous acceleration twice for a coherent C2 spatial reference."""
    def __init__(self,mer,data,count):
        self.m=mer;self.windows=data['windows'];self.z=data['amplitudes']
        w=data['multiplier_controls'].copy()
        w[0]=w[1]=max(mer.rate(i,np.array([0.]))[0][0] for i in range(2))
        w[-1]=max(data['ell'])*mer.r
        self.w=BSpline(np.r_[np.zeros(3),data['multiplier_breaks'],np.ones(3)],w,3)
        sites=[np.linspace(0,1,count),data['multiplier_breaks'],self.windows.ravel()]
        for i,c in enumerate(mer.coeff):
            y=mer.shape.breaks
            sites.append(((1+mer.d)*mer.angles[i]*curves.psi(y)+mer.shape.mass(y)@c)/mer.L)
        self.x=extension.separated(np.concatenate(sites),1.)
        self.x=np.clip(self.x,0.,1.);self.x=np.unique(np.r_[0.,self.x,1.])
        k=np.concatenate([self.true_k(v) for v in np.array_split(self.x,1+len(self.x)//4096)])
        K=PchipInterpolator(self.x,k);R=mer.R
        def eq(x,y):return [y[1],-R**2*float(K(x))*y[0]]
        sol=solve_ivp(eq,[0.,1.],[0.,R],t_eval=self.x,rtol=2e-12,atol=2e-14,max_step=.002)
        if not sol.success:raise ArithmeticError(sol.message)
        self.acc=PchipInterpolator(self.x*R,-sol.y[0]*k)
        self.v=self.acc.antiderivative();self.p=self.v.antiderivative()
        self.K0=k[0]
        self.ode_max_value_residual=np.max(abs(self.evaluate(self.x*R)[0]-sol.y[0]))
    def true_k(self,x):
        m=self.m;a=m.rate(0,x)[0];b=m.rate(1,x)[0]
        w=self.w(x);shift=np.zeros_like(x)
        for z,(al,ar) in zip(self.z,self.windows):
            t=np.clip((x-al)/(ar-al),0.,1.);shift+=z*64*t**3*(1-t)**3
        return (w+w*(1-w)*shift)*model.lower_rate(a,b,x)[0]/m.r**2
    def evaluate(self,s):
        s=np.asarray(s);p=self.p(s)+s;v=self.v(s)+1.
        k=np.divide(-self.acc(s),p,out=np.full_like(p,self.K0),where=p!=0)
        return p,v,k


def hermite_basis(u,mirrors):
    # Three elementary factors give a trigonometric cardinal with double zeros at
    # every other mirror. At its own site symmetry gives zero first derivative.
    t=u[:,None]-mirrors[None,:]
    out=np.empty((2,3,len(mirrors),len(u)))
    for j in range(len(mirrors)):
        L=np.ones(len(u));L1=np.zeros(len(u));L2=np.zeros(len(u))
        for m in range(len(mirrors)):
            if m==j:continue
            den=1-np.cos(mirrors[j]-mirrors[m])
            f=(1-np.cos(t[:,m]))/den;f1=np.sin(t[:,m])/den;f2=np.cos(t[:,m])/den
            L,L1,L2=L*f,L1*f+L*f1,L2*f+2*L1*f1+L*f2
        co=np.cos(t[:,j]);si=np.sin(t[:,j]);out[0,:,j]=[L,L1,L2]
        out[1,:,j]=[si*L,co*L+si*L1,-si*L+2*co*L1+si*L2]
    return out


class Disk(extension.Polar):
    def __init__(self,mer,radius,source,ruling,opt):
        self.mer=mer;self.radius=radius;self.ruling=ruling;self.R=mer.R;self.H=mer.H
        self.ell=source['ell'];self.angles=mer.angles;self.B=1/mer.r
        self.mir=np.arange(4)*np.pi/2;self.axis_side=np.array([0,1,0,1])
        self.param=[None,None];self.intvel=[lambda s,i=i:mer.values(s)[0][0,:,i] for i in range(2)]
        self.heading=[SimpleNamespace(physical=lambda s,p,i=i:(None,mer.values(s)[1][:,i])) for i in range(2)]
        self.band=np.array(opt['frequency_edges']);self.widths=self.R*np.array(opt['width_fractions'])
        self.hard_distance=opt['true_seam_distance'];self.rim_cache={}
        a=2*np.pi*np.arange(opt['native_sampling'])/opt['native_sampling']
        self.fourier=[]
        raw=self.raw(a)[0]
        c=np.fft.rfft(raw[:,0],axis=1)/len(a);c[:,1:-1]*=2
        for lo,hi in zip(np.r_[0,self.band[:-1]],self.band):
            self.fourier.append((np.arange(lo,hi),c[:,lo:hi]))
        self.axis_raw=self.raw(self.mir)
        self.axis_rim=self.rim_data(self.mir)
        tau=radius.x[::max(1,len(radius.x)//opt['source_stations'])]
        self.trace_s=self.R*extension.separated(np.r_[0,np.geomspace(1e-8,.06,81),np.linspace(0,1,opt['source_stations']),tau,
            1-self.widths/self.R,source['windows'].ravel(),1.],1.)
        self.y=np.log(self.trace_s[1:]/self.R);d=self.forcing(self.trace_s[1:])
        self.force_pre_closure=d[-1].copy()
        d-=sp.cutoff(self.R-self.trace_s[1:],self.widths[-1])[0][:,None,None]*d[-1:].copy()
        d[-1]=0.;self.dtab=d;self.forces=PchipInterpolator(self.y,d,axis=0,extrapolate=False)
        self.F=self.forces.antiderivative(2);self.F1=self.F.derivative()
    def curve(self,s):
        q=self.mer.values(s)[0].copy();q[0,:,:,1]+=self.H;return q
    def raw(self,u):
        whole=self.ruling.rectangle(self.hard_distance,u)[0]*np.array([1.,-1.,1.])[:,None,None,None]
        remainder=whole-self.low(np.array([self.R]),u)[:,:,0];parts=[]
        for k,c in self.fourier:
            E=np.exp(1j*np.outer(k,u))
            f=np.stack([np.einsum('ikc,ku->iuc',c,E*(1j*k[:,None])**j).real for j in range(3)],axis=1)
            parts.append(f);remainder-=f
        parts.append(remainder);return parts
    def rim_data(self,u):
        u=np.asarray(u);key=u.tobytes()
        if key not in self.rim_cache:
            h=hermite_basis(u,self.mir);out=[];total=0.
            for band,axis in zip(self.raw(u),self.axis_raw):
                proj=np.einsum('ijmc,jlmu->iluc',axis[:,:2],h,optimize=True)
                out.append(band-proj);total=total+proj
            out.append(total);self.rim_cache[key]=out
        return self.rim_cache[key]
