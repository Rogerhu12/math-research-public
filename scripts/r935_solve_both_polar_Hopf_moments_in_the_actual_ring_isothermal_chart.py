"""Uniformize the actual continuous fifth ring and invert its Codazzi trace.

The curvature and its scalar controls use a single frozen material. The
affine anisotropy is removed by a contractive Beltrami solve. The three
complex low Fourier moments are both polar endpoint conditions of the Hopf
equation. Higher modes integrate in their bounded direction. Ring-chart
coordinate fields, positions and residuals retain their own discrete errors.
"""
import argparse
import hashlib
import json
import traceback
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,make_interp_spline
from scipy.ndimage import map_coordinates,spline_filter
from scipy.special import roots_legendre

from r935_unit_Gauss_scalar_family_on_the_frozen_continuous_fifth_ring import (
    RingGeometry,FixedPhase,Profile,
)
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import dots
from r935_unit_Gauss_rotation_and_scalar_closure_across_the_actual_octic_sheets import dq
from r935_longdouble_refined_meridian_and_rotation_fields import _json_numbers


def gram(a,b):
    return dots(a,a),dots(a,b),dots(b,b)


def dx(v,x):
    return make_interp_spline(x,v,k=7,axis=0).derivative()(x)


def material(g,r,p):
    sh=g.shape_at(r)
    c,s=np.cos(p),np.sin(p)
    a,b=1/np.sqrt(g.P[:2])
    def field(u,v,w):
        return np.stack(np.broadcast_arrays(u,v,w),axis=-1)
    return (field(a*sh.rho*c,b*sh.rho*s,sh.z),
            field(a*sh.rhox*c,b*sh.rhox*s,sh.u**2),
            field(-a*sh.rho*s,b*sh.rho*c,0.),
            field(a*sh.rxx*c,b*sh.rxx*s,-2*sh.z*sh.u**2),
            field(-a*sh.rhox*s,b*sh.rhox*c,0.),
            field(-a*sh.rho*c,-b*sh.rho*s,0.))


def nodal_interpolant(value):
    if np.iscomplexobj(value):
        return (spline_filter(value.real,order=5,mode="grid-wrap")+
                1j*spline_filter(value.imag,order=5,mode="grid-wrap"))
    return spline_filter(value,order=5,mode="grid-wrap")


class UniformRing:
    def __init__(self,g,n,m,R):
        self.g,self.n,self.m,self.R=g,int(n),int(m),float(R)
        self.x=np.linspace(-R,R,n,endpoint=False)
        self.phi=2*np.pi*np.arange(m)/m
        self.sigma=np.mean(g.P[:2])
        self.q=abs(g.P[0]-g.P[1])/2
        self.bound=(np.sqrt((self.sigma+self.q)/(self.sigma-self.q))-1)/(np.sqrt((self.sigma+self.q)/(self.sigma-self.q))+1)
        # x(r) is the isothermal height for the surface with both horizontal
        # factors equal to sigma. r is the original artanh(material height).
        r=np.linspace(0.,R+8,max(12001,round((R+8)*1300)+1))
        sh=g.shape_at(r)
        speed=np.sqrt(self.sigma*sh.u**2/sh.V**2+(sh.l-sh.z)**2)
        xx=cumulative_simpson(speed,x=r,initial=0.)
        self.to_r=CubicSpline(np.r_[-xx[:0:-1],xx],np.r_[-r[:0:-1],r],extrapolate=False)
        x=self.x[:,None]
        p=self.phi[None,:]
        r=self.to_r(x)
        A,Zr,Zp,*_=material(g,r,p)
        X=Zr*self.to_r(x,1)[:,:,None]
        E,F,G=gram(X,Zp)
        mu=(E-G+2j*F)/(E+G+2*np.sqrt(E*G-F**2))
        self.mu=mu
        u,u_x,u_p=self.asymptote(x,p)
        rhs=mu*(u_x-1j*u_p)/2-(u_x+1j*u_p)/2
        kx=(2*np.pi*np.fft.fftfreq(n,d=2*R/n))[:,None]
        kp=np.fft.fftfreq(m,d=1/m)[None,:]
        denom=1j*kx-kp
        sym=np.divide(1j*kx+kp,denom,out=np.ones((n,m),dtype=complex),where=abs(denom)>0)
        # The cylinder zero mode is represented by a linear-in-x part.
        # The original direction and the running mean of the correction
        # are distinguished, so its two polar constants may differ.
        h=np.zeros_like(mu)
        steps=[]
        for j in range(26):
            old=h
            h=rhs+mu*np.fft.ifft2(sym*np.fft.fft2(old))
            steps.append(float(np.sqrt(np.mean(abs(h-old)**2))))
            if steps[-1]<1.e-16:
                break
        hh=np.fft.fft2(h)
        z=np.fft.ifft2(sym*hh)
        self.mean=2*hh[0,0]/(n*m)
        w=np.fft.ifft2(np.divide(2*hh,denom,out=np.zeros_like(hh),where=abs(denom)>0))
        self.fields=[nodal_interpolant(v) for v in (w,h+z,1j*(z-h))]
        self.report=dict(original_grid=[n,m],period_half_width=R,affine_contraction_bound=float(self.bound),
            measured_mu_max=float(np.max(abs(mu))),iteration_difference_rms=steps,
            discrete_equation_max=float(np.max(abs(h-rhs-mu*z))),zero_derivative_mode=[float(self.mean.real),float(self.mean.imag)],
            residual_at_two_outer_mesh_rows=float(max(np.max(abs(rhs[0])),np.max(abs(rhs[-1])))),
            isothermal_meridian_speed_range=[float(np.min(speed)),float(np.max(speed))])
        self.native_seed=None

    def asymptote(self,x,p):
        c,s=np.cos(p),np.sin(p)
        a,b=1/np.sqrt(self.g.P[:2])
        ellipse=a*c+1j*b*s
        lograd=np.log(abs(ellipse))
        angle=np.angle(ellipse*np.exp(-1j*p))
        angular=(-a*s+1j*b*c)/ellipse
        th=np.tanh(x)
        return (x+1j*p-th*lograd+1j*angle,1-(1-th*th)*lograd,
                -th*angular.real+1j*angular.imag)

    def at(self,field,x,p):
        xx,pp=np.broadcast_arrays(x,p)
        pts=np.stack(((xx+self.R)*self.n/(2*self.R),pp*self.m/(2*np.pi)),axis=0)
        if np.iscomplexobj(field):
            return (map_coordinates(field.real,pts,order=5,mode="grid-wrap",prefilter=False)+
                    1j*map_coordinates(field.imag,pts,order=5,mode="grid-wrap",prefilter=False))
        return map_coordinates(field,pts,order=5,mode="grid-wrap",prefilter=False)

    def inverse(self,target,angle):
        T,Y=np.broadcast_arrays(target,angle)
        x,p=T.copy(),Y.copy()
        for _ in range(8):
            f,a,b=self.asymptote(x,p)
            f=f+self.mean*x+self.at(self.fields[0],x,p)
            a=a+self.at(self.fields[1],x,p)
            b=b+self.at(self.fields[2],x,p)
            err=(f.real-T)+1j*np.angle(np.exp(1j*(f.imag-Y)))
            J=a.real*b.imag-b.real*a.imag
            if np.min(J)<=.05:
                raise ArithmeticError("computed isothermal coordinate lost its local orientation")
            if np.max(abs(err))<2.e-12:
                break
            x-=(b.imag*err.real-b.real*err.imag)/J
            p-=(-a.imag*err.real+a.real*err.imag)/J
        if np.max(abs(err))>5.e-10 or np.max(abs(x))>=self.R-.1:
            raise ArithmeticError("isothermal inversion reached its period seam or missed the material point")
        return x,p,b.imag/J,-b.real/J,-a.imag/J,a.real/J,float(np.max(abs(err)))

    def first(self,modes,norm):
        x=self.x
        r=self.to_r(x)
        p=self.phi
        g=self.g
        def omega(v):
            return g.velocity(np.arcsin(np.tanh(v)),p,modes)/norm
        w=omega(r)
        h=.00009
        wr=(omega(r-2*h)-8*omega(r-h)+8*omega(r+h)-omega(r+2*h))/(12*h)
        wp=dq(w)
        _,a,b,*_=material(g,r[:,None],p[None,:])
        N=np.cross(a,b)
        N/=np.sqrt(dots(N,N))[:,:,None]
        e,f,k=gram(a,b)
        bii=dots(N,np.cross(wr,a))
        bij=dots(N,np.cross(wr,b))
        bji=dots(N,np.cross(wp,a))
        bjj=dots(N,np.cross(wp,b))
        H=(k*bii-f*(bij+bji)+e*bjj)/(2*(e*k-f*f))
        # Store derivatives in coordinates (r,phi), transformed explicitly
        # after isothermal inversion. Their southern and northern tails decay.
        self.native_seed=[nodal_interpolant(v) for v in (H,bii,(bij+bji)/2,bjj)]
        self.report["raw_first_symmetry_component_relative"]=float(np.max(abs(bij-bji)/np.sqrt(e*k)))
        cut=abs(x)<self.R-2.5
        self.report["central_first_symmetry_component_relative"]=float(np.max(abs(bij-bji)[cut]/np.sqrt(e*k)[cut]))

    def geometry(self,target,angle):
        x,p,xa,xb,pa,pb,err=self.inverse(target[:,None],angle[None,:])
        r=self.to_r(x)
        rate=self.to_r(x,1)
        ra,rb=rate*xa,rate*xb
        Z,X,Y,XX,XY,YY=material(self.g,r,p)
        N=np.cross(X,Y)
        N/=np.sqrt(dots(N,N))[:,:,None]
        T=X*ra[:,:,None]+Y*pa[:,:,None]
        V=X*rb[:,:,None]+Y*pb[:,:,None]
        e,f,k=gram(T,V)
        W=(e+k)/2
        def transform(v,w,z):
            aa=v*ra**2+2*w*ra*pa+z*pa**2
            ab=v*ra*rb+w*(ra*pb+rb*pa)+z*pa*pb
            bb=v*rb**2+2*w*rb*pb+z*pb**2
            return aa,ab,bb
        aa,ab,bb=transform(*(dots(N,v) for v in (XX,XY,YY)))
        H=(k*aa-2*f*ab+e*bb)/(2*(e*k-f*f))
        K=(aa*bb-ab*ab)/(e*k-f*f)
        q=(aa-bb)/2-1j*ab
        h,da,db,dc=[self.at(a,x,p) for a in self.native_seed]
        aa,ab,bb=transform(da,db,dc)
        q1=((aa-bb)/2-1j*ab)/W
        rep=dict(inverse_error=err,conformal_relative_max=float(np.max(np.sqrt((e-k)**2+4*f*f)/(2*W))),
            isothermal_physical_Gauss_reconstruction=float(np.max(abs(H*H-abs(q/W)**2-K))))
        return dict(Z=Z,T=T,V=V,N=N,E=e,F=f,G=k,W=W,H=H,K=K,q0=q/W,h1=h,q1=q1,reading=rep)


class Hopf:
    def __init__(self,x,p,data):
        self.x,self.p,self.W=x,p,data["W"]
        log=np.log(self.W)
        self.log_derivative=dx(log,x)-1j*dq(log)
        self.modes=np.fft.fftfreq(len(p),d=1/len(p)).astype(float)
        self.modes=np.rint(self.modes).astype(int)
        h=np.diff(x)
        a,w=roots_legendre(6)
        self.gauss=x[:-1,None]+h[:,None]*(1+a[None,:])/2
        self.weight=h[:,None]*w[None,:]/2
        self.center=int(np.argmin(abs(x)))
        self.low=[int(np.flatnonzero(self.modes==j)[0]) for j in (0,1,-1)]

    def solve(self,H,only_moments=False):
        # H has one column per independent real spatial field. q is complex
        # even for real H, so the two signed Fourier modes remain independent.
        W=self.W[:,:,None]
        WH=np.fft.fft(W*H,axis=1)/len(self.p)
        j=self.modes
        g=2*j[None,:,None]*WH-np.fft.fft(self.log_derivative[:,:,None]*W*H,axis=1)/len(self.p)
        use=self.low if only_moments else slice(None)
        source=make_interp_spline(self.x,g[:,use,:],k=7,axis=0)(self.gauss)
        match=[]
        for il,col in enumerate(self.low):
            m=j[col]
            f=source[:,:,il if only_moments else col]
            v=np.einsum("iq,iqk->k",self.weight*np.exp(-m*self.gauss),f)
            # At a truncated end enforce q_j=0 for these three modes.
            # For a smooth polar tensor the neglected terms are O(exp(-3R))
            # for |j|=1 and O(exp(-4R)) for j=0. Actual polar refinements
            # and the physical first form are independent checks.
            v+=-np.exp(-m*self.x[0])*WH[0,col]+np.exp(-m*self.x[-1])*WH[-1,col]
            match.extend((v.real,v.imag))
        avg_fun=make_interp_spline(self.x,WH[:,0].real,k=7,axis=0)(self.gauss)
        match.append(np.einsum("iq,iqk->k",self.weight,avg_fun))
        M=np.asarray(match)
        if only_moments:
            return M
        V=np.zeros_like(WH)
        step=np.diff(self.x)
        for k,m in enumerate(j):
            f=source[:,:,k,:]
            decay=np.exp(-abs(m)*step)
            if abs(m)<=1:
                # Anchor BOTH polar tips for the forbidden three modes.
                # Projection uses exactly the moments above. Matching at
                # the central cut is independently read below.
                V[0,k]=-WH[0,k]
                V[-1,k]=-WH[-1,k]
                forward=np.einsum("iq,iqk->ik",self.weight*np.exp(m*(self.x[1:,None]-self.gauss)),f)
                back=np.einsum("iq,iqk->ik",self.weight*np.exp(-m*(self.gauss-self.x[:-1,None])),f)
                for i in range(self.center):
                    V[i+1,k]=np.exp(m*step[i])*V[i,k]+forward[i]
                for i in range(len(step)-1,self.center,-1):
                    V[i,k]=np.exp(-m*step[i])*V[i+1,k]-back[i]
            elif m>0:
                # q_m-WH_m has the bounded backward Green kernel.
                inside=np.einsum("iq,iqk->ik",self.weight*np.exp(-m*(self.gauss-self.x[:-1,None])),f)
                for i in range(len(step)-1,-1,-1):
                    V[i,k]=decay[i]*V[i+1,k]-inside[i]
            else:
                inside=np.einsum("iq,iqk->ik",self.weight*np.exp(m*(self.x[1:,None]-self.gauss)),f)
                for i in range(len(step)):
                    V[i+1,k]=decay[i]*V[i,k]+inside[i]
        return M,np.fft.ifft(WH+V,axis=1)*len(self.p)/W

    def raw_basis(self,modes,eps,radii,parity=True):
        p=self.p[None,:]
        z,u=np.tanh(self.x),1/np.cosh(self.x)
        fields=[]
        keys=[]
        for m in modes:
            for k in radii:
                if k>=0:
                    v=(u/np.sqrt(u*u+(eps/3)**2))**m
                    b=np.polynomial.chebyshev.chebval(2*z*z-1,[0.]*k+[1.])*v
                else:
                    zc=u*u/(u*u+eps**2)
                    v=(u/np.sqrt(u*u+(eps/3)**2))**m
                    b=(1-zc)*np.polynomial.chebyshev.chebval(2*zc-1,[0.]*(-k-1)+[1.])*v
                fields.append(b[:,None]*np.cos(m*p))
                keys.append([m,k])
        return np.stack(fields,axis=-1),keys

    def correction_functions(self):
        # Six CK rows plus total mean. These low modes include both
        # equatorial and meridional parities solely for the projection.
        z=np.tanh(self.x)[:,None]
        u=1/np.cosh(self.x)[:,None]
        p=self.p[None,:]
        c=[np.broadcast_to(np.ones_like(z),self.W.shape)]
        for k in range(1,5):
            c.append(np.broadcast_to(np.polynomial.chebyshev.chebval(z,[0.]*k+[1.]),self.W.shape))
            for m in range(1,k+1):
                v=u**m*z**(k-m)
                c.extend((v*np.cos(m*p),v*np.sin(m*p)))
        return np.stack(c,axis=-1)

    def columns(self,H):
        repair=self.correction_functions()
        M=self.solve(repair,True)
        U,s,V=np.linalg.svd(M,full_matrices=False)
        rank=s>3.e-10*s[0]
        inv=(V[rank].T/s[rank])@U[:,rank].T
        every=[]
        record=[]
        for i in range(0,H.shape[2],4):
            raw=H[:,:,i:i+4]
            moments=self.solve(raw,True)
            co=inv@moments
            new=raw-repair@co
            after,q=self.solve(new)
            every.append((new,q))
            record.append(dict(first=i,before=float(np.max(abs(moments))),after=float(np.max(abs(after))),
                               correction_max=float(np.max(abs(raw-new)))))
        return (np.concatenate([v[0] for v in every],axis=2),
                np.concatenate([v[1] for v in every],axis=2),
                dict(test_singular_values=s.tolist(),retained_rank=int(sum(rank)),batches=record))


def time_functions(t):
    w=np.pi/2
    a=w*t
    return np.array([np.sin(a)/w,2*(1-np.cos(a))/w**2,
                     (2*np.sin(a)-np.sin(2*a))/w**3,4*(1-np.cos(a))**2/w**4])


class Family:
    def __init__(self,U,x,p,data,eps,opt):
        self.U,self.x,self.p,self.d=U,x,p,data
        op=Hopf(x,p,data)
        # Both time frequencies are present. None of the curvature states
        # is a finite polynomial in physical time. The initial orientation
        # and the full signed mean stay fixed while the shape moves.
        self.times=np.array(opt.get("time_nodes",[.2,.4,.6,.8,1.]))
        even=opt.get("even_modes",[0,2,4,6,8,10,12,14,16,18,24,26,28])
        odd=opt.get("odd_modes",[1,3,5,7,9,11,13,15,17,19,21,23,25,27,29])
        key=list(dict.fromkeys([0]+even+odd))
        B,keys=op.raw_basis(key,eps,opt.get("radial_indices",[0,1,-1,-2]))
        H=np.concatenate((data["h1"][:,:,None],B),axis=2)
        self.h,self.q,self.audit=op.columns(H)
        self.selections=[np.array([1+i for i,(m,k) in enumerate(keys) if m in mods]) for mods in (even,odd,even)]
        self.keys=[(t,k,m) for t,sel in enumerate(self.selections,start=2) for m,k in [keys[i-1] for i in sel]]
        self.first_physical=dict(analytic_scalar_projection_max=float(np.max(abs(self.h[:,:,0]-data["h1"]))),
            full_Hopf_over_W_error=float(np.max(abs(self.q[:,:,0]-data["q1"]))),
            central_Hopf_over_W_error=float(np.max(abs(self.q[abs(x)<3,:,0]-data["q1"][abs(x)<3]))),
            ring_Hopf_over_W_error=float(np.max(abs(self.q[(abs(x)>2)&(abs(x)<5.8),:,0]-data["q1"][(abs(x)>2)&(abs(x)<5.8)]))))
        self.weights=np.sqrt(data["W"]/np.sum(data["W"])/len(self.times))
        self.shape=(len(x),len(p))

    def fields(self,c,t,load):
        v=time_functions(t)
        coef=np.zeros(self.h.shape[2])
        coef[0]=v[0]*load
        i=0
        for f,sel in zip(v[1:],self.selections,strict=True):
            coef[sel]+=f*c[i:i+len(sel)]
            i+=len(sel)
        return self.h@coef,self.q@coef

    def gauss(self,c,t,load):
        h,q=self.fields(c,t,load)
        return h*(2*self.d["H"]+h)-(2*(q*self.d["q0"].conj()).real+abs(q)**2)

    def time_envelope(self,c,load):
        # At each material point the two-frequency curvature proposal has
        # a real Gauss residual of degree FOUR in theta=pi*t/2. Nine phase
        # values uniquely give all Fourier coefficients, including those
        # outside the fit times. The uniform interpolation remainder on
        # the physical time interval is at most dt^2*sup|G''|/8.
        n=9
        v=np.array([self.gauss(c,4*j/n,load) for j in range(n)])
        four=np.fft.rfft(v,axis=0)/n
        k=np.arange(1,5)
        curvature=2*(np.pi/2)**2*np.sum(k[:,None,None]**2*abs(four[1:]),axis=0)
        count=97
        peak=np.zeros(self.shape)
        for t in np.linspace(0.,1.,count):
            phase=np.exp(1j*k*np.pi*t/2)
            sample=four[0].real+2*np.einsum("i,ijk->jk",phase,four[1:],optimize=False).real
            peak=np.maximum(peak,abs(sample))
        envelope=peak+curvature/(8*(count-1)**2)
        return dict(spatial_domain="reported collocation points",time_interval=[0.,1.],temporal_degree=4,
            temporal_coefficient_sup=[float(np.max(abs(a))) for a in four],
            time_net_points=count,time_net_and_space_max=float(np.max(peak)),
            maximum_time_interpolation_allowance=float(np.max(curvature)/(8*(count-1)**2)),
            continuous_time_nodal_Gauss_envelope=float(np.max(envelope)),
            continuous_time_area_rms_envelope=float(np.sqrt(np.sum(envelope**2*self.d["W"])/np.sum(self.d["W"]))))

    def step(self,c,load,opt):
        hist=[]
        for j in range(int(opt.get("iterations",3))+1):
            # Accumulate the exact dense normal equations in chunks of the
            # true full residual. The Jacobian contains every retained
            # spatial column at each represented time and both endpoint jets.
            G=np.zeros((len(c),len(c)))
            rhs=np.zeros(len(c))
            e2=0.
            for t in self.times:
                h,q=self.fields(c,t,load)
                H,Q=self.d["H"]+h,self.d["q0"]+q
                vals=self.gauss(c,t,load)*self.weights
                e2+=np.sum(vals*vals)
                if j==int(opt.get("iterations",3)):
                    continue
                for lo in range(0,len(self.x),12):
                    sl=slice(lo,lo+12)
                    native=2*(H[sl,:,None]*self.h[sl]-(Q[sl,:,None].conj()*self.q[sl]).real)
                    mat=np.concatenate([f*native[:,:,sel] for f,sel in zip(time_functions(t)[1:],self.selections,strict=True)],axis=2)
                    mat=(self.weights[sl,:,None]*mat).reshape(-1,len(c))
                    G+=mat.T@mat
                    rhs-=mat.T@vals[sl].ravel()
            row=dict(step=j,area_weighted_Gauss_rms=float(np.sqrt(e2)))
            hist.append(row)
            if j==int(opt.get("iterations",3)) or e2<1.e-22:
                break
            sv=np.linalg.eigvalsh(G)
            row["normal_spectrum"]=[float(sv[0]),float(sv[-1])]
            damp=float(opt.get("damping",4.e-6))
            delta=np.linalg.solve(G+damp*damp*np.eye(len(c)),rhs)
            for f in (1.,.5,.25,.125,.0625,.03125,.015625):
                trial=c+f*delta
                err=sum(np.sum((self.gauss(trial,t,load)*self.weights)**2) for t in self.times)
                if err<e2:
                    c=trial
                    row["accepted"]=f
                    break
            else:
                row["accepted"]=0.
                break
        return c,hist


def rotations(omega):
    w=omega
    n=np.sqrt(dots(w,w))
    K=np.zeros(w.shape[:-1]+(3,3))
    K[...,0,1]=-w[...,2]
    K[...,1,0]=w[...,2]
    K[...,0,2]=w[...,1]
    K[...,2,0]=-w[...,1]
    K[...,1,2]=-w[...,0]
    K[...,2,1]=w[...,0]
    a=np.asarray(np.sinc(n/np.pi))[...,None,None]
    b=.5*np.asarray(np.sinc(n/(2*np.pi)))[...,None,None]**2
    return np.eye(3)+a*K+b*(K@K)


def fixed_connection(fam,h,q):
    d=fam.d
    W=d["W"]
    a,b,c=W*(h+q.real),-W*q.imag,W*(h-q.real)
    e,f,g=d["E"],d["F"],d["G"]
    det=e*g-f*f
    def angular(A,B):
        vec=((g*A-f*B)[:,:,None]*d["T"]+(e*B-f*A)[:,:,None]*d["V"])/det[:,:,None]
        return -np.cross(d["N"],vec)
    return angular(a,b),angular(b,c)


def whole_connection_read(fam,coef,load):
    # This uses the actual material tangents and actual inverse Gram from
    # the isothermal inversion, including its finite conformality error.
    # The family connection is linear in the four temporal curvature
    # fields, and its curvature is quadratic, so it has degree at most 4.
    d=fam.d
    e,f,g=d["E"],d["F"],d["G"]
    det=e*g-f*f
    Q=d["W"]*d["q0"]
    u=(2*det*d["H"]-(g-e)*Q.real-2*f*Q.imag)/(e+g)
    bref=(u+Q.real,-Q.imag,u-Q.real)
    co=np.cosh(fam.x)[:,None]
    eigspread=np.sqrt((e-g)**2+4*f*f)
    mx=float(np.max(co*np.sqrt((e+g+eigspread)/2)))
    mn=float(np.min(co*np.sqrt(2*det/(e+g+eigspread))))
    normal_mismatch=0.
    round_fields=[]
    parts=[np.zeros(fam.h.shape[2]) for _ in range(4)]
    parts[0][0]=load
    offset=0
    for out,sel in zip(parts[1:],fam.selections,strict=True):
        out[sel]=coef[offset:offset+len(sel)]
        offset+=len(sel)
    hs=np.stack([fam.h@v for v in parts])
    qs=np.stack([fam.q@v for v in parts])
    raw=[fixed_connection(fam,h,q) for h,q in zip(hs,qs,strict=True)]
    wx=np.array([p[0] for p in raw])
    wp=np.array([p[1] for p in raw])
    derivatives=np.array([dx(b,fam.x)-dq(a) for a,b in raw])
    for j in range(9):
        t=4*j/9
        v=time_functions(t)
        angular_x=np.einsum("k,kijc->ijc",v,wx)
        angular_p=np.einsum("k,kijc->ijc",v,wp)
        F=np.einsum("k,kijc->ijc",v,derivatives)+np.cross(angular_x,angular_p)
        h=np.einsum("k,kij->ij",v,hs)
        q=np.einsum("k,kij->ij",v,qs)
        a=bref[0]+d["W"]*(h+q.real)
        b=bref[1]-d["W"]*q.imag
        c=bref[2]+d["W"]*(h-q.real)
        delta=(a*c-b*b)/det-d["K"]
        normal_mismatch=max(normal_mismatch,float(np.max(abs(dots(F,d["N"])/np.sqrt(det)-delta))))
        round_fields.append(F*co[:,:,None]**2)
    four=np.fft.rfft(np.stack(round_fields),axis=0)/9
    k=np.arange(1,5)
    mag=lambda x:np.sqrt(np.sum(abs(x)**2,axis=-1))
    curvature=2*(np.pi/2)**2*np.sum(k[:,None,None]**2*mag(four[1:]),axis=0)
    normal4=np.sum(four*d["N"][None,:,:,:],axis=-1)
    tangent4=four-normal4[:,:,:,None]*d["N"][None,:,:,:]
    peak=np.zeros(fam.shape)
    normal=np.zeros_like(peak)
    tangent=np.zeros_like(peak)
    endpoint=None
    for t in np.linspace(0.,1.,97):
        phase=np.exp(1j*k*np.pi*t/2)
        F=four[0].real+2*np.einsum("i,ijkc->jkc",phase,four[1:],optimize=False).real
        a=dots(F,d["N"])
        b=F-a[:,:,None]*d["N"]
        peak=np.maximum(peak,mag(F))
        normal=np.maximum(normal,abs(a))
        tangent=np.maximum(tangent,mag(b))
        if t==1.:
            endpoint=mag(F)
    envelope=peak+curvature/(8*96**2)
    normal+=2*(np.pi/2)**2*np.sum(k[:,None,None]**2*abs(normal4[1:]),axis=0)/(8*96**2)
    tangent+=2*(np.pi/2)**2*np.sum(k[:,None,None]**2*mag(tangent4[1:]),axis=0)/(8*96**2)
    allf=float(np.max(envelope))
    worst=np.unravel_index(np.argmax(envelope),fam.shape)
    s=fam.x
    mask=lambda a:float(np.max(envelope[a]))
    threshold=np.sqrt(1+1.e-6)-1
    summary=dict(domain="finite material mesh and truncated two-pole cylinder, full t in [0,1]",
        all_time_round_curvature_envelope=allf,all_time_tangential_Codazzi_envelope=float(np.max(tangent)),
        all_time_normal_Gauss_envelope=float(np.max(normal)),normal_check_vs_actual_determinant=normal_mismatch,
        core=mask(abs(s)<2),ring=mask((abs(s)>=2)&(abs(s)<=5.8)),tips=mask(abs(s)>5.8),
        terminal_round_curvature_max=float(np.max(endpoint)),worst_isothermal_coordinates=[float(s[worst[0]]),float(fam.p[worst[1]])],
        measured_initial_round_singular_range=[mn,mx],necessary_input_for_the_15pi_sufficient_Gram_bound=threshold*mn/(15*np.pi*mx),
        measured_above_or_below_threshold=allf/(threshold*mn/(15*np.pi*mx)))
    return summary,dict(h=hs,q_over_W=qs,wx=wx,wp=wp,x=fam.x,phi=fam.p)


def transport(fam,coef,t,load):
    from scipy.spatial.transform import Rotation
    d=fam.d
    h,q=fam.fields(coef,t,load)
    wx,wp=fixed_connection(fam,h,q)
    x,p=fam.x,fam.p
    mid=int(np.argmin(abs(x)))
    n,m=len(x),len(p)
    hphi=2*np.pi/m
    samples=(.5-np.sqrt(3)/6,.5+np.sqrt(3)/6)
    # Fourth-order two-Gauss-node Magnus step for Q'=Q[omega]. For a
    # right-acting connection the commutator is early cross late.
    def increment(a,b,step):
        return rotations(step*(a+b)/2+np.sqrt(3)*step**2*np.cross(a,b)/12)
    def sample_periodic(data,pos):
        z=np.fft.fftfreq(m,d=1/m)
        out=np.fft.ifft(np.fft.fft(data,axis=0)*np.exp(1j*z*pos*hphi)[:,None],axis=0)
        return out.real
    R=np.empty((n,m,3,3))
    R[mid,0]=np.eye(3)
    inc=increment(*(sample_periodic(wp[mid],f) for f in samples),hphi)
    for i in range(m-1):
        R[mid,i+1]=R[mid,i]@inc[i]
    mon=R[mid,-1]@inc[-1]
    axis=Rotation.from_matrix(mon).as_rotvec()
    # For nonflat trial data left-distribute the genuine measured
    # equator monodromy to give a single periodic initial frame. On the
    # exact locus the correction vanishes.
    R[mid]=rotations(-np.arange(m)[:,None]*axis[None,:]/m)@R[mid]
    sp=make_interp_spline(x,wx,k=5,axis=0)
    H=np.diff(x)
    a,b=(sp(x[:-1]+f*H) for f in samples)
    inc=increment(a,b,H[:,None,None])
    for i in range(mid,n-1):
        R[i+1]=R[i]@inc[i]
    for i in range(mid,0,-1):
        R[i-1]=R[i]@np.swapaxes(inc[i-1],-1,-2)
    # Direct independent angular connection residual after integrating
    # the two meridian halves. The q/H compatibility and this residual
    # concern different stages of the physical reconstruction.
    Rdq=dq(R)
    jp=np.stack([np.cross(wp,np.broadcast_to(v,wp.shape)) for v in np.eye(3)],axis=-1)
    er=Rdq-R@jp
    audit=dict(equatorial_rotation_monodromy=float(np.linalg.norm(axis)),
        north_polar_frame_spread=float(np.max(np.linalg.norm(R[-1]-np.mean(R[-1],axis=0),axis=(1,2)))),
        south_polar_frame_spread=float(np.max(np.linalg.norm(R[0]-np.mean(R[0],axis=0),axis=(1,2)))),
        angular_transport_defect_max=float(np.max(np.linalg.norm(er,axis=(2,3)))),
        rotation_orthogonality_max=float(np.max(abs(np.swapaxes(R,-1,-2)@R-np.eye(3)))))
    zref=np.diag([1.,1.,-1.])
    pref=np.diag([1.,-1.,1.])
    audit["equatorial_reflection_frame_error"]=float(np.max(abs(R[::-1]-zref@R@zref)))
    audit["meridional_reflection_frame_error"]=float(np.max(abs(R[:,(-np.arange(m))%m]-pref@R@pref)))
    return R,audit


def full_mesh(n,m,phase):
    z,w=np.polynomial.legendre.leggauss(n)
    return z,w/2,2*np.pi*(np.arange(m)+phase)/m


def project_full(z,p,w,T,P,J):
    from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import radial
    profiles=radial(z,J)
    u=np.sqrt(1-z*z)
    result=[]
    for m in range(J+1):
        v,d=profiles[m]
        sc=1. if m==0 else np.sqrt(2.)
        co,si=sc*np.cos(m*p),sc*np.sin(m*p)
        def average(field,angle):
            return np.einsum("ipc,p->ic",field,angle,optimize=False)*w[:,None]/len(p)
        dc=d.T@average(T,co)-(m*v/u[:,None]).T@average(P,si)
        ds=d.T@average(T,si)+(m*v/u[:,None]).T@average(P,co)
        ell=np.arange(m,J+1)
        lam=ell*(ell+1)
        inv=np.divide(1.,lam,out=np.zeros(len(lam)),where=lam>0)
        result.append(np.stack((inv[:,None]*dc,inv[:,None]*ds)))
    return result


def apply_full(z,p,J,coeff):
    from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import radial
    out,yt,yp=[np.zeros((len(z),len(p),3)) for _ in range(3)]
    profiles=radial(z,J)
    u=np.sqrt(1-z*z)
    for m,(cc,ss) in enumerate(coeff):
        v,d=profiles[m]
        sc=1. if m==0 else np.sqrt(2.)
        co=(sc*np.cos(m*p))[None,:,None]
        si=(sc*np.sin(m*p))[None,:,None]
        vc,vs=v@cc,v@ss
        out+=vc[:,None,:]*co+vs[:,None,:]*si
        yt+=(d@cc)[:,None,:]*co+(d@ss)[:,None,:]*si
        yp+=m*(-vc[:,None,:]*si+vs[:,None,:]*co)/u[:,None,None]
    return out,yt,yp


def complete_moments(F,T,P,weights):
    normal=np.cross(T,P)
    dens=dots(F,normal)*weights
    vol=float(np.sum(dens)/3)
    if vol<=0:
        raise ArithmeticError("reconstructed full-sphere position has nonpositive oriented volume")
    center=np.sum(F*dens[:,:,None],axis=(0,1))/(4*vol)
    Y=F-center
    wc=dots(Y,normal)*weights
    third=np.einsum("ab,abi,abj,abk->ijk",wc,Y,Y,Y)/(6*vol)
    return dict(volume=float(4*np.pi*vol),centroid=center.tolist(),third_volume_tensor_norm=float(np.linalg.norm(third)))


def position(fam,coef,t,load,J):
    from r935_continue_the_received_full_cayley_fields_to_larger_fixed_loads import minimax_material
    R,rec=transport(fam,coef,t,load)
    z,w,p=full_mesh(2*(int(1.65*J)+7),4*J+16,.19)
    def original(z,p):
        geom=fam.U.geometry(np.arctanh(z),p)
        u=np.sqrt(1-z*z)[:,None,None]
        return geom["Z"],-geom["T"]/u,geom["V"]/u,geom
    X,E,H,g=original(z,p)
    rot=make_interp_spline(fam.x,R,k=5,axis=0)(np.arctanh(z))
    angles=np.exp(1j*p[:,None]*np.fft.fftfreq(len(fam.p),d=1/len(fam.p))[None,:])
    rot=np.einsum("pk,zkij->zpij",angles,np.fft.fft(rot,axis=1)/len(fam.p),optimize=True).real
    u,sv,v=np.linalg.svd(rot)
    ort=u@v
    if np.min(np.linalg.det(ort))<=0:
        raise ArithmeticError("interpolated meridian frame lost its positive rotation sign")
    rec["rotation_interpolant_singular_range"]=[float(np.min(sv)),float(np.max(sv))]
    def diff(a):
        return np.einsum("...ij,...j->...i",ort,a)-a
    coeff=project_full(z,p,w,diff(E),diff(H),J)
    # The position belongs to a global regular spherical harmonic space.
    # Its differential is evaluated on new material latitudes/longitudes.
    z,w,p=full_mesh(len(z)+9,len(p)+11,.431)
    Z,E,H,g=original(z,p)
    disp,du,dv=apply_full(z,p,J,coeff)
    Y,M,N=Z+disp,E+du,H+dv
    e,g0=dots(E,E),dots(H,H)
    gr=[(dots(M,M)-e)/e,(dots(M,N)-dots(E,H))/np.sqrt(e*g0),(dots(N,N)-g0)/g0]
    iz=np.unique(np.linspace(0,len(z)-1,min(31,len(z)),dtype=int))
    ip=np.unique(np.linspace(0,len(p)-1,min(41,len(p)),dtype=int))
    def cloud(v):
        return v[iz[:,None],ip].reshape(-1,3)
    X,Yc=cloud(Z),cloud(Y)
    normal=np.cross(M,N)
    normal/=np.sqrt(dots(normal,normal))[:,:,None]
    normal=cloud(normal)
    radius=np.inf
    for y,nor in zip(Yc,normal,strict=True):
        dd=Yc-y
        a=dots(dd,dd)
        b=2*abs(dd@nor)
        ok=(a>1.e-18)&(b>1.e-18)
        if np.any(ok):
            radius=min(radius,float(np.min(a[ok]/b[ok])))
    material=minimax_material(X,Yc,30)
    material.pop("lower_over_D_upper_2p2",None)
    material["lower_over_fixed_initial_diameter_upper"]=material["lower"]/fam.U.g.diam
    rec.update(independent_relative_Gram_max=[float(np.max(abs(v))) for v in gr],
               material=material,sampled_tangent_ball_radius=radius,hodge_degree=J,
               physical_moment=complete_moments(Y,M,N,w[:,None]/len(p)))
    return rec


def main(old,cfg,ring,rootdoc,out):
    start=monotonic_ns()
    excluded=0
    opt=cfg["search"].get("isothermal_Hopf",{})
    root=next(r for r in reversed(rootdoc["targets"]) if r["readings"])
    if (rootdoc["eps"]!=ring["eps"] or rootdoc["ray"]!=ring["ray"] or rootdoc["center_columns"]!=ring["center_columns"]):
        raise ValueError("released source and frozen continuous secant disagree")
    doc=dict(identity=cfg["identity"],static_profile_a=old["profile_a"],fixed_parameters=root["shape"]["fixed_parameters"],
             affine_material=root["frozen_affine_material"],levels=[])
    def emit(label,row):
        nonlocal excluded
        now=monotonic_ns()
        print("R935_RING_HOPF",label,json.dumps(_json_numbers(row),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-now
    def save():
        nonlocal excluded
        now=monotonic_ns()
        doc["exclusive_science_ns"]=now-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-now
        return raw
    try:
        geo=RingGeometry(old,cfg,ring,root)
        step,far,tol=root["shape"]["quality"]
        profile=Profile(old,geo.cols,geo.eps,geo.N,geo.par,far,step)
        modes={j:FixedPhase(profile,j,k,root["shape"]["modes"][str(j)],tol) for j,k in
               zip((3,13),rootdoc["material_sturm_indices"][:2],strict=True)}
        phi=2*np.pi*np.arange(192)/192
        normalization=float(np.mean(geo.velocity(np.array([0.]),phi,modes)[0,:,2]*np.sin(3*phi)))
        doc["first_rotation_pin"]=normalization
        doc["initial_diameter_upper"]=geo.diam
        previous={}
        for n,m,R,nx,na in opt.get("grids",[[768,72,12.,321,72],[1152,96,13.,481,88]]):
            row=dict(grid=[n,m,R,nx,na],loads=[])
            doc["levels"].append(row)
            U=UniformRing(geo,n,m,R)
            U.first(modes,normalization)
            x=np.linspace(-R+2,R-2,nx)
            if nx%2!=1:
                raise ValueError("the physical latitude grid requires its exact equator")
            p=2*np.pi*np.arange(na)/na
            d=U.geometry(x,p)
            row.update(uniformization=U.report,true_geometry=d["reading"])
            emit("chart",dict(grid=row["grid"],geometry=d["reading"],uniformization=U.report))
            save()
            fam=Family(U,x,p,d,geo.eps,opt)
            row.update(decaying_Hopf=fam.audit,true_primary=fam.first_physical,control_keys=fam.keys)
            emit("primary",dict(grid=row["grid"],first=fam.first_physical,rank=fam.audit["retained_rank"]))
            save()
            for load in opt.get("loads",[.05,.10]):
                load=float(load)
                c=previous.get(load,np.zeros(len(fam.keys)))
                rr=dict(load=load)
                row["loads"].append(rr)
                if load in previous:
                    rr["frozen_previous_Gauss_max"]=[float(np.max(abs(fam.gauss(c,t,load)))) for t in fam.times]
                try:
                    c,rr["solver"]=fam.step(c,load,opt)
                    previous[load]=c.copy()
                    rr["coefficients"]=c.tolist()
                    rr["all_time_Gauss"]=fam.time_envelope(c,load)
                    rr["full_material_connection"],fields=whole_connection_read(fam,c,load)
                    now=monotonic_ns()
                    path=out/("time-curvature-fields-"+str(nx)+"-"+str(na)+"-"+str(load)+".npz")
                    np.savez_compressed(path,**fields)
                    rr["field_checkpoint"]=dict(file=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
                    excluded+=monotonic_ns()-now
                    emit("full_connection",dict(grid=row["grid"],load=load,reading=rr["full_material_connection"]))
                    rr["holdout"]=[]
                    save()
                    for t in opt.get("holdout_times",[.33,.67,1.]):
                        residual=fam.gauss(c,t,load)
                        sc=dict(time=t,Gauss_change_max=float(np.max(abs(residual))),
                              Gauss_change_core_max=float(np.max(abs(residual[abs(x)<3]))),
                              Gauss_change_polar_band_max=float(np.max(abs(residual[(abs(x)>2)&(abs(x)<5.8)]))),
                              Gauss_change_area_rms=float(np.sqrt(np.sum(d["W"]*residual**2)/np.sum(d["W"]))))
                        rr["holdout"].append(sc)
                        sc["true_global_hodge_position"]=position(fam,c,t,load,int(opt.get("position_degree",36)))
                    emit("family",dict(load=load,grid=row["grid"],solver=rr["solver"],endpoint=rr["holdout"][-1]))
                except Exception as exc:
                    rr.update(error=repr(exc),traceback=traceback.format_exc())
                    emit("incomplete",dict(grid=row["grid"],load=load,error=repr(exc),traceback=rr["traceback"]))
                save()
        doc["status"]="reported true fixed-material two-frequency Gauss and position readings"
    except Exception as exc:
        doc.update(status="incomplete",error=repr(exc),traceback=traceback.format_exc())
        emit("error",dict(error=repr(exc),traceback=doc["traceback"]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],summary_sha256=hashlib.sha256(raw).hexdigest(),
                        bytes=len(raw)))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for key in ("static","config","ring","previous","out"):
        ap.add_argument("--"+key,type=Path,required=True)
    a=ap.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","ring","previous")),a.out)
