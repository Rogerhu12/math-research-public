"""Crossing-sheet Gauss area reconstruction and the true scalar closing equation.

All controls have the same original square-root octic reference. The seed
comes from its measured 3/13 infinitesimal rotation. The corrected inverse
normal longitude has an independently variable value at each material sheet.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.fft import dct

from r935_cubic_rational_rotation_closure_on_the_thick_octic import ThickPade
from r935_continue_the_received_full_cayley_fields_to_larger_fixed_loads import (
    minimax_material,primary_rotations,project_native,
)
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis,State,dots,mesh,moments,reference,symmetric_cloud,
)
from r935_longdouble_refined_meridian_and_rotation_fields import LD,_fraction,_json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


def chebgrid(n):
    r=-np.cos(np.pi*np.arange(n+1)/n)
    V=np.polynomial.chebyshev.chebvander(r,n)
    inv=np.linalg.inv(V)
    eye=np.eye(n+1)
    der=np.polynomial.chebyshev.chebder(eye,axis=0)
    integ=np.polynomial.chebyshev.chebint(eye,axis=0,lbnd=-1)
    D=np.polynomial.chebyshev.chebvander(r,n-1)@der@inv*(2/np.pi)
    I=np.polynomial.chebyshev.chebvander(r,n+1)@integ@inv*(np.pi/2)
    return r*np.pi/2,D,I,inv


def dq(v):
    # Apply the linear operator separately to real/imaginary parts so
    # complex-step differentiation never picks up ambient FFT roundoff.
    def real(a):
        k=np.arange(a.shape[1]//2+1,dtype=float)
        if a.shape[1]%2==0:
            k[-1]=0.
        kk=k.reshape((1,len(k))+(1,)*(a.ndim-2))
        return np.fft.irfft(1j*kk*np.fft.rfft(a,axis=1),n=a.shape[1],axis=1)
    return real(v.real)+1j*real(v.imag) if np.iscomplexobj(v) else real(v)


def periodic(v,q):
    # One real trigonometric polynomial per source latitude. The first
    # angle is exactly zero on every source circle.
    n=v.shape[1]
    k=np.arange(n//2+1)
    f=np.fft.rfft(v,axis=1)/n
    f[:,1:]*=2
    if n%2==0:
        f[:,-1]*=.5
    phase=np.exp(1j*q[:,:,None]*k[None,None,:])
    return np.einsum("ijk,ik->ij",phase,f,optimize=False).real


def ranges(a):
    return [float(np.min(a)),float(np.max(a))]


class Geometry:
    def __init__(self,old,group):
        mid=lambda v:sum(map(Fraction,v))/2
        a=Fraction(old["profile_a"])
        b,d=map(mid,old["static_proof"]["rectangle"])
        self.poly=np.array([float(v) for v in (b,1-b+a-d,3*d-a,-2*d)])
        sig=_fraction(old["sigma"])
        self.q=np.sqrt(_fraction(mid(old["mixed_roots"][group]["q_squared"])))
        self.P=np.array([float(sig+self.q),float(sig-self.q),1.])
        self.ratio=float(mid(old["mixed_roots"][group]["mixed_ratio"]))

    def geo(self,q,l):
        z,u=np.sin(l),np.cos(l)
        t=z*z
        a,b,c,d=self.poly
        val=((d*t+c)*t+b)*t+a
        pt=(3*d*t+2*c)*t+b
        ptt=6*d*t+2*c
        V=np.sqrt(val)
        vs=z*pt/V
        vss=(pt+2*t*ptt)/V-(vs*vs)/V
        A=z*V-u*u*vs
        As=V+3*z*vs-u*u*vss
        h=1/np.sqrt(np.cos(q)**2/self.P[0]+np.sin(q)**2/self.P[1])
        den=np.sqrt(A*A+u*u*h*h)
        return A/den,h*h*(u*u*As+z*A)*u/den**3

    def horizontal(self,q):
        cx,cy=np.cos(q)/np.sqrt(self.P[0]),np.sin(q)/np.sqrt(self.P[1])
        h=1/np.sqrt(cx*cx+cy*cy)
        return cx*h,cy*h,h*h/np.sqrt(self.P[0]*self.P[1])

    def tangents(self,q,l):
        z,u=np.sin(l),np.cos(l)
        t=z*z
        a,b,c,d=self.poly
        V=np.sqrt(((d*t+c)*t+b)*t+a)
        vs=z*((3*d*t+2*c)*t+b)/V
        rho=u*V
        rate=u*u*vs-z*V
        cp,sp,pq=self.horizontal(q)
        zero=np.zeros_like(q)
        Xq=np.stack((-rho*sp*pq/np.sqrt(self.P[0]),rho*cp*pq/np.sqrt(self.P[1]),zero),axis=-1)
        Xl=np.stack((rate*cp/np.sqrt(self.P[0]),rate*sp/np.sqrt(self.P[1]),u+zero),axis=-1)
        return Xq,Xl

    @staticmethod
    def triad(q,p):
        u=np.sqrt(1-p*p)
        zero=0*q
        return (np.stack((p*np.cos(q),p*np.sin(q),-u+zero),axis=-1),
                np.stack((-np.sin(q),np.cos(q),zero),axis=-1),
                np.stack((u*np.cos(q),u*np.sin(q),p+zero),axis=-1))


def physical_seed(old,cfg,geom,opt):
    n,L,ph=opt.get("pole_grid",[384,9,192])
    g=PoleGreenGrid(old,cfg,n,L)
    ids=[g.closest(j) for j in (3,13)]
    w=ThickPade(g,ph,[3,13],ids,Fraction(old["sigma"]))
    eq={str(j):float(np.sqrt(LD(2)/n)*np.sum(dct(w.y[j],type=4,norm="ortho"),dtype=LD)) for j in (3,13)}
    rr=primary_rotations(w,geom.P,eq)
    deg=int(opt.get("seed_degree",42))
    z,wt,p=mesh(int(1.65*deg)+8,4*deg+13,.313)
    s=State(g,geom.P,z,wt,p,deg)
    c=project_native(g,2*(rr[3]+geom.ratio*rr[13]),s)
    normalized=float(s.b.pin()@c/2)
    c/=normalized
    # The exact m=3,13 position rotations fix the polar normal to first
    # order. A finite harmonic projection can leak a constant horizontal
    # vector at the pole. Remove and report just this scalar truncation.
    residual=sum(c[i]*np.sqrt(2*l+1) for i,(k,l,m) in enumerate(s.b.keys) if k==1 and m==0)
    c[s.b.keys.index((1,1,0))]-=residual/np.sqrt(3.)
    return g,c,deg,dict(source_grid=[n,L,ph],indices=ids,equatorial_modes=eq,
        removed_pole_y=float(residual),normalization=normalized,canonical_ratio=geom.ratio,
        eigenvalues=[float(g.mode(j,ii)[0]) for j,ii in zip((3,13),ids,strict=True)])


class Chart:
    def __init__(self,geom,seed,degree,nlat,na,controls,opt):
        self.g,self.opt=geom,opt
        self.l,self.D,self.I,self.inv=self.latitude_operators(nlat)
        self.z=np.sin(self.l)
        self.p=2*np.pi*np.arange(na)/na
        self.Q=np.broadcast_to(self.p[None,:],(len(self.l),na))
        self.la=self.l[:,None]
        self.p0,self.pl=geom.geo(self.Q,self.la)
        self.p0[[0,-1]]=np.array([[-1.],[1.]])
        cp,sp,_=geom.horizontal(self.p)
        self.phi=np.arctan2(sp,cp)
        self.omega=np.zeros((len(self.l),na,3))
        self.omega[1:-1]=Basis(self.z[1:-1],self.phi,degree,"axial").apply(seed)[0]
        self.frame=geom.triad(self.Q,np.clip(self.p0,-1,1))
        self.normal=self.frame[2]
        self.whole=[]
        for order,k,m in controls:
            w=np.polynomial.chebyshev.chebval(2*self.z**2-1,[0.]*k+[1.])
            self.whole.append(np.cos(self.l)[:,None]**m*w[:,None]*np.sin(m*self.phi)[None,:]/(1+k+m))
        self.controls=controls
        # Select one physical latitude interval independently of this
        # collocation grid and keep it on all refinements. The sign of
        # p0_s is independent of longitude by the explicit octic formula.
        if "positive_band" in opt:
            low,hi=map(float,opt["positive_band"])
        else:
            test=np.linspace(.65,1.49,513)
            bad=test[geom.geo(0.,test)[1]<=.025]
            low=max(.80,float(bad[-1]+.045) if len(bad) else .80)
            hi=1.50
            if hi-low<.045:
                raise ArithmeticError("no resolved fixed positive curvature band")
        self.band_interval=[low,hi]
        y=(2*abs(self.l)-low-hi)/(hi-low)
        b=np.maximum(0.,1-y*y)**6
        self.band=b>0.
        denom=float(self.I[-1]@b)
        if denom<=0 or np.min(self.pl[self.band])<=0:
            raise ArithmeticError("chosen material correction band is not strictly positive on this grid")
        self.bump=b[:,None]/denom
        self.quad=np.polynomial.legendre.leggauss(int(opt.get("short_gauss",6)))
        self.keep=slice(1,-1)
        self.last=None

    def latitude_operators(self,n):
        return chebgrid(n)

    def latitude_interpolation(self,lat):
        return np.polynomial.chebyshev.chebvander(2*np.asarray(lat)/np.pi,len(self.l)-1)@self.inv

    def arc(self,q,delta,density):
        x,w=self.quad
        result=np.zeros_like(q)
        for v,h in zip(x,w,strict=True):
            result+=h*self.g.geo(q+delta*(1+v)/2,self.la)[density]
        return result*delta/2

    def seed_angle(self,load):
        ang=load*np.sqrt(dots(self.omega,self.omega))
        v=load*self.omega
        a=np.sinc(ang/np.pi)
        b=.5*np.sinc(ang/(2*np.pi))**2
        cross=np.cross(v,self.normal)
        target=self.normal+a[:,:,None]*cross+b[:,:,None]*np.cross(v,cross)
        offset=np.angle((target[:,:,0]+1j*target[:,:,1])*np.exp(-1j*self.Q))
        offset[[0,-1]]=0.
        return offset,target

    def area_chart(self,coef,t,load):
        offset,seed=self.seed_angle(t*load)
        for v,(k,_,_),basis in zip(coef,self.controls,self.whole,strict=True):
            offset+=v*t**k*basis
        rate=1+dq(offset)
        if np.min(rate)<=.025:
            raise ArithmeticError("seed longitude ceases to be a material circle coordinate")
        chi=self.Q-offset
        for _ in range(8):
            err=chi+periodic(offset,chi)-self.Q
            if np.max(abs(err))<5.e-14:
                break
            chi-=err/periodic(rate,chi)
        chi0=chi.copy()
        j=self.I[-1]@self.arc(self.Q,chi-self.Q,1)
        j=j-np.mean(j)
        for _ in range(7):
            err=self.arc(chi0,chi-chi0,1)+self.bump*j[None,:]
            if np.max(abs(err))<1.e-14:
                break
            chi[self.band]-=err[self.band]/self.g.geo(chi,self.la)[1][self.band]
        cq=1+dq(chi-self.Q)
        if np.min(cq)<=.02:
            raise ArithmeticError("corrected longitude loses orientation")
        H=self.I@self.arc(self.Q,chi-self.Q,1)
        pp=self.p0+dq(H)
        alpha=self.arc(self.Q,chi-self.Q,0)-H
        if np.max(abs(pp[1:-1]))>=1:
            raise ArithmeticError("interior target normal left the unit sphere height chart")
        rec=dict(seed_longitude_min=float(np.min(rate)),corrected_longitude_min=float(np.min(cq)),
                 max_marginal_flux=float(np.max(abs(j))),max_pole_height_error=float(np.max(abs(pp[[0,-1]]-self.p0[[0,-1]]))),
                 interior_height_margin=float(1-np.max(abs(pp[1:-1]))))
        return (chi,pp,alpha),(chi0,rate),rec

    def scalar(self,chi,P,alpha):
        j=self.keep
        cq=1+dq(chi-self.Q)
        cl=self.D@(chi-self.Q)
        pq=dq(P)
        pl=self.D@P
        q=chi[j]
        l=self.la[j]
        n0,_=self.g.geo(q,l)
        e,h,_=self.g.triad(q,n0)
        Xq,Xl=self.g.tangents(q,l)
        T=Xq*cq[j,:,None]
        V=Xl+Xq*cl[j,:,None]
        C,S=np.cos(alpha[j]),np.sin(alpha[j])
        u=np.sqrt(1-P[j]**2)
        a=-pq[j]/u
        b=-pl[j]/u
        qbody=(a*C+u*S)[:,:,None]*e+(-a*S+u*C)[:,:,None]*h
        lbody=(b*C)[:,:,None]*e-(b*S)[:,:,None]*h
        cr=np.cross(T,V)
        area=np.sqrt(dots(cr,cr))
        return (dots(qbody,V)-dots(lbody,T))/area

    def variation(self,F,aux,phase):
        chi,P,alpha=F
        raw,rate=aux
        dc0=-periodic(phase,raw)/periodic(rate,raw)
        density0=self.g.geo(raw,self.la)[1]
        source=density0*dc0
        j=self.I[-1]@source
        j-=np.mean(j)
        dens=self.g.geo(chi,self.la)[1]
        dc=dc0.copy()
        dc[self.band]=(source-self.bump*j[None,:])[self.band]/dens[self.band]
        h=self.I@(dens*dc)
        dp=dq(h)
        da=self.g.geo(chi,self.la)[0]*dc-h
        return dc,dp,da

    def block(self,x,t,load,jac=False):
        F,aux,record=self.area_chart(x,t,load)
        res=self.scalar(*F)
        if not jac:
            return res,record,F
        mat=[]
        for (k,_,_),v in zip(self.controls,self.whole,strict=True):
            var=self.variation(F,aux,t**k*v)
            h=1.e-18
            col=self.scalar(*(a+1j*h*b for a,b in zip(F,var,strict=True))).imag/h
            mat.append(col.ravel())
        return res,record,np.column_stack(mat)


def matrix(g,q0,p0,Q,P,alpha):
    e,h,n=g.triad(q0,p0)
    E,H,N=g.triad(Q,P)
    c,s=np.cos(alpha)[:,:,None],np.sin(alpha)[:,:,None]
    def outer(a,b):
        return a[:,:,:,None]*b[:,:,None,:]
    return outer(c*E+s*H,e)+outer(-s*E+c*H,h)+outer(N,n)


def check_chart(C,F):
    chi,P,alpha=F
    j=C.keep
    cq=1+dq(chi-C.Q)
    cl=C.D@(chi-C.Q)
    p0,pl=C.g.geo(chi,C.la)
    Xq,Xl=C.g.tangents(chi,C.la)
    xq=cq[:,:,None]*Xq
    xl=Xl+cl[:,:,None]*Xq
    R=matrix(C.g,chi,np.clip(p0,-1,1),C.Q,np.clip(P,-1,1),alpha)
    row=lambda a:np.einsum("...ij,...j->...i",R,a,optimize=False)
    values=dq(row(xl))-(C.D@row(xq).reshape(len(C.l),-1)).reshape(xq.shape)
    area=np.sqrt(dots(np.cross(xq,xl),np.cross(xq,xl)))[j]
    cur=values[j]/area[:,:,None]
    nu=C.g.triad(C.Q[j],P[j])[2]
    component=dots(nu,cur)
    scalar=C.scalar(*F)
    tangent=cur-component[:,:,None]*nu
    central=abs(C.l[j])<1.42
    return dict(area_equation_max=float(np.max(abs((C.D@P-pl*cq)[j]))),
        parallel_q_max=float(np.max(abs((dq(alpha)-p0*cq+P)[j]))),
        parallel_latitude_max=float(np.max(abs((C.D@alpha-p0*cl)[j]))),
        true_scalar_max=float(np.max(abs(scalar))),true_scalar_rms=float(np.sqrt(np.mean(scalar**2))),
        independent_numerical_curl_max=float(np.max(np.sqrt(dots(cur,cur)))),
        curl_tangential_max=float(np.max(np.sqrt(dots(tangent,tangent)))),
        curl_tangential_central_max=float(np.max(np.sqrt(dots(tangent,tangent))[central])),
        absolute_scalar_vs_normal_curl=float(np.max(abs(abs(scalar)-abs(component)))),
        rotation_orthogonality_max=float(np.max(abs(np.swapaxes(R,-2,-1)@R-np.eye(3)))))


def kernel_read(C):
    zero=np.zeros(len(C.controls))
    delta=.00001
    fm=C.area_chart(zero,-delta,1.)[0]
    fp=C.area_chart(zero,delta,1.)[0]
    def R(data):
        q,p,al=data
        base=C.g.geo(q,C.la)[0]
        return matrix(C.g,q,np.clip(base,-1,1),C.Q,np.clip(p,-1,1),al)
    rate=(R(fp)-R(fm))/(2*delta)
    w=np.stack(((rate[:,:,2,1]-rate[:,:,1,2])/2,(rate[:,:,0,2]-rate[:,:,2,0])/2,
                (rate[:,:,1,0]-rate[:,:,0,1])/2),axis=-1)
    err=w-C.omega
    norm=lambda a:np.sqrt(dots(a,a))
    nr=norm(err)
    co=abs(C.l)<1.43
    normal_rate=np.cross(C.omega,C.normal)
    best=dict(norm=0.)
    from scipy.optimize import brentq
    for col in np.unique(np.linspace(0,len(C.p)-1,min(13,len(C.p)),dtype=int)):
        q=C.p[col]
        vals=C.p0[:,col]
        turns=vals[1:-1][np.diff(vals)[:-1]*np.diff(vals)[1:]<0]
        cuts=np.unique(np.r_[-1.,turns,1.])
        heights=np.unique(np.r_[np.linspace(-.94,.94,39),(cuts[:-1]+cuts[1:])/2])
        for h in heights:
            indices=np.flatnonzero((vals[:-1]-h)*(vals[1:]-h)<0)
            if len(indices)<2:
                continue
            roots=np.array([brentq(lambda lat:C.g.geo(q,lat)[0]-h,C.l[i],C.l[i+1]) for i in indices])
            L=C.latitude_interpolation(roots)
            data=L@normal_rate[:,col]
            for i in range(len(roots)):
                dist=np.linalg.norm(data-data[i],axis=1)
                j=int(np.argmax(dist))
                if dist[j]>best["norm"]:
                    best=dict(norm=float(dist[j]),normal_longitude=float(q),normal_height=float(h),
                              two_material_latitudes=[float(roots[i]),float(roots[j])])
    return dict(true_seed_rotation_sup=float(np.max(norm(C.omega))),finite_chart_velocity_error_whole=float(np.max(nr[1:-1])),
        central_velocity_error=float(np.max(nr[co])),normal_velocity_is_multisheet=best,
        parabolic_minimum=float(np.min(C.pl)),positive_band=C.band_interval,positive_band_lower=float(np.min(C.pl[C.band])),
        scalar_linearization_max=float(np.max(abs(C.scalar(*fp)-C.scalar(*fm)))/(2*delta)))


def spherical_positions(C,F,base,P,J):
    chi,height,alpha=F
    z,w,p=mesh(int(1.65*J)+7,4*J+16,.17)
    lat=np.arcsin(z)
    ia=C.latitude_interpolation(lat)
    off=ia@(chi-C.Q)
    q=np.arctan2(np.sqrt(P[1])*np.sin(p),np.sqrt(P[0])*np.cos(p))[None,:]
    q=np.broadcast_to(q,(len(z),len(p)))
    Q=q.copy()
    slope=1+dq(off)
    for _ in range(8):
        err=Q+periodic(off,Q)-q
        if np.max(abs(err))<1.e-13:
            break
        Q-=err/periodic(slope,Q)
    pp=periodic(ia@height,Q)
    aa=periodic(ia@alpha,Q)
    p0=C.g.geo(q,lat[:,None])[0]
    if np.max(abs(pp))>=1:
        raise ArithmeticError("Gauss frame interpolation left the open height chart")
    R=matrix(C.g,q,p0,Q,pp,aa)
    X,E,H=reference(base,P,z,p)
    W=w[:,None,None]/len(p)
    dif=lambda a:np.einsum("...ij,...j->...i",R,a,optimize=False)-a
    b=Basis(z,p,J,"polar")
    f=b.adjoint(None,W*dif(E),W*dif(H))
    lp=b.degrees*(b.degrees+1)
    coeff=np.divide(f,lp,out=np.zeros_like(f),where=lp>0)
    zz,ww,ang=mesh(len(z)+7,len(p)+11,.397)
    check=Basis(zz,ang,J,"polar")
    X,E,H=reference(base,P,zz,ang)
    dev,t,h=check.apply(coeff)
    Y,A,B=X+dev,E+t,H+h
    ee,gg=dots(E,E),dots(H,H)
    gr=[(dots(A,A)-ee)/ee,(dots(A,B)-dots(E,H))/np.sqrt(ee*gg),(dots(B,B)-gg)/gg]
    ix=np.unique(np.linspace(0,len(zz)-1,min(23,len(zz)),dtype=int))
    iy=np.unique(np.linspace(0,len(ang)-1,min(45,len(ang)),dtype=int))
    cloud=lambda a:symmetric_cloud(a[ix[:,None],iy])
    nor=np.cross(A,B)
    nor/=np.sqrt(dots(nor,nor))[:,:,None]
    yc,nc=cloud(Y),cloud(nor)
    radius=float("inf")
    for v,n in zip(yc,nc,strict=True):
        ds=yc-v
        sz=dots(ds,ds)
        den=2*abs(ds@n)
        good=(sz>1.e-15)&(den>1.e-15)
        if np.any(good):
            radius=min(radius,float(np.min(sz[good]/den[good])))
    return dict(hodge_degree=J,gram_component_max=[float(np.max(abs(v))) for v in gr],
        registered_material=minimax_material(cloud(X),yc,35),sample_tangent_ball_radius=radius,
        moment=moments(Y,A,B,ww[:,None]/len(ang)),inverse_azimuth_error=float(np.max(abs(Q+periodic(off,Q)-q))))


def solve(C,x,load,times,opt):
    W=np.sqrt(np.maximum(C.I[-1,1:-1]*np.cos(C.l[1:-1]),0.)[:,None]/(2*len(C.p)*len(times)))
    def evaluate(x,jac):
        rows,mat=[],[]
        for t in times:
            res,record,extra=C.block(x,t,load,jac)
            rows.append((W*res).ravel())
            if jac:
                mat.append(extra*np.broadcast_to(W,res.shape).ravel()[:,None])
        return np.concatenate(rows),np.vstack(mat) if jac else None
    hist=[]
    for i in range(int(opt.get("iterations",4))+1):
        r,A=evaluate(x,True)
        score=float(np.linalg.norm(r))
        row=dict(step=i,scalar_rms=score)
        hist.append(row)
        if i==0 and len(x):
            v=np.sin(np.arange(len(x))*.731+.2)
            v/=np.linalg.norm(v)
            q=1.e-6
            fd=(evaluate(x+q*v,False)[0]-evaluate(x-q*v,False)[0])/(2*q)
            row["directional_derivative_relative"]=float(np.linalg.norm(fd-A@v)/max(1.e-15,np.linalg.norm(fd)))
            if row["directional_derivative_relative"]>float(opt.get("maximum_derivative_discrepancy",.018)):
                raise ArithmeticError("scalar chart differential disagrees with frozen-coordinate re-evaluation")
        if i==int(opt.get("iterations",4)) or score<1.e-11:
            break
        eta=float(opt.get("damping",1.e-6))
        step=np.linalg.lstsq(np.vstack((A,eta*np.eye(len(x)))),np.r_[-r,np.zeros(len(x))],rcond=1.e-10)[0]
        for f in (1.,.5,.25,.125,.0625,.03125,.015625):
            try:
                trial=evaluate(x+f*step,False)[0]
            except ArithmeticError:
                continue
            if np.linalg.norm(trial)<score:
                x=x+f*step
                row["accepted"]=f
                break
        else:
            row["accepted"]=0.
            break
    return x,hist


def main(old,cfg,out,group):
    start=monotonic_ns()
    excluded=0
    o=dict(cfg["search"].get("gauss_scalar",{}))
    geo=Geometry(old,group)
    controls=[(int(k),int(l),int(m)) for k,ls,ms in o.get("correction_modes",[
                    [2,[0,1],[2,4,6,8,10,12]],[3,[0,1],[1,3,5,7]]]) for l in ls for m in ms]
    doc=dict(identity=cfg["identity"],static=cfg["static"],group=group,controls=controls,
             fixed_q=float(geo.q),canonical_primary_ratio=geo.ratio,levels=[])
    def emit(label,v):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_GAUSS_SCALAR",label,json.dumps(_json_numbers(v),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        doc["exclusive_science_ns"]=t-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        base,seed,deg,rec=physical_seed(old,cfg,geo,o)
        doc["first_jet"]=rec
        saved={}
        for n,na in o.get("grids",[[44,72],[60,96]]):
            C=Chart(geo,seed,deg,n,na,controls,o)
            row=dict(grid=[n,na],first_velocity=kernel_read(C),loads=[])
            doc["levels"].append(row)
            emit("retained_kernel",dict(grid=[n,na],reading=row["first_velocity"]))
            save()
            for load in o.get("loads",[.06,.10]):
                load=float(load)
                x=saved.get(load,np.zeros(len(controls))).copy()
                times=o.get("time_nodes",[.33,.67,1.])
                record=dict(load=load)
                row["loads"].append(record)
                try:
                    if load in saved:
                        record["frozen_previous_scalar"]=[check_chart(C,C.area_chart(x,t,load)[0])["true_scalar_max"] for t in times]
                    x,record["solver"]=solve(C,x,load,times,o)
                    record["coefficients"]=x.tolist()
                    record["holdout"]=[]
                    for t in o.get("holdout_times",[.167,.5,.833,1.]):
                        field,aux,reading=C.area_chart(x,t,load)
                        hold=check_chart(C,field)
                        hold["positions"]=spherical_positions(C,field,base,geo.P,int(o.get("position_degree",38)))
                        record["holdout"].append(dict(t=t,chart=reading,scalar=hold))
                    saved[load]=x.copy()
                    emit("scalar_family",dict(grid=[n,na],load=load,solver=record["solver"],
                          endpoint=record["holdout"][-1]))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    record["error"]=repr(exc)
                    emit("load_incomplete",dict(load=load,grid=[n,na],error=repr(exc)))
                save()
        doc["status"]="complete fixed-octic area/parallel/scalar/position readings for listed feasible loads"
    except (ArithmeticError,ValueError,RuntimeError,np.linalg.LinAlgError) as exc:
        doc.update(status="crossing-sheet chart reading incomplete",error=repr(exc))
        emit("failure",dict(error=repr(exc)))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],summary_bytes=len(raw),summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    a=argparse.ArgumentParser()
    for k in ("static","config","out"):
        a.add_argument("--"+k,type=Path,required=True)
    a.add_argument("--group",type=int,required=True)
    v=a.parse_args()
    main(json.loads(v.static.read_text()),json.loads(v.config.read_text()),v.out,v.group)
