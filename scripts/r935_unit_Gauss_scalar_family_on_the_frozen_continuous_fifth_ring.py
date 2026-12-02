"""The global Gauss scalar equation on the actual frozen continuous secant ring.

No shape or eigenvalue root is sought. Matched phase amplitudes are
reconstructed at the exact archived eigenvalues and normalization, including
the actual 13-mode index. The surface derivatives retain the released ring.
"""
import argparse
import hashlib
import json
import traceback
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from time import monotonic_ns
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit

from r935_unit_Gauss_rotation_and_scalar_closure_across_the_actual_octic_sheets import (
    Geometry,Chart,check_chart,kernel_read,spherical_positions,solve,chebgrid,dq,periodic,
)
from r935_two_ended_polar_work_on_the_continuously_tracked_ring import ContinuousMode
from r935_continuous_sturm_phase_and_the_released_ring_width import Profile
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid
from r935_longdouble_refined_meridian_and_rotation_fields import LD,_json_numbers
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import dots


class FixedPhase(ContinuousMode):
    def __init__(self,profile,j,index,record,tol):
        self.j,self.k,self.lam=j,index,float(record["eigenvalue"])
        self.mid=.85 if j in (3,13) else profile.xr-.13
        self.parts=[]
        nu=np.sqrt(j*j-self.lam)
        def rhs(x,u):
            c,s=np.cos(u[0]),np.sin(u[0])
            p=(j*j-(j*j-1)*profile.probe(x)[0]-self.lam)/j
            return [p*c*c-j*s*s,(j+p)*c*s]
        for a,b,initial in ((0.,self.mid,[0.,0.]),(profile.far,self.mid,[-np.arctan(nu/j),0.])):
            cut=sorted({np.clip(v,min(a,b),max(a,b)) for v in (a,b,1.75,profile.xr-1.,profile.xr+.65)},reverse=b<a)
            sections=[]
            for lo,hi in zip(cut,cut[1:]):
                mid=(lo+hi)/2
                h=.025 if profile.xr-1.<=mid<=profile.xr+.65 else (.06 if mid<1.75 else .25)
                o=solve_ivp(rhs,(lo,hi),initial,method="DOP853",dense_output=True,rtol=tol,atol=.002*tol,max_step=h)
                if not o.success:
                    raise ArithmeticError("saved-eigenvalue normalized mode evolution failed")
                sections.append((min(lo,hi),max(lo,hi),o.sol))
                initial=o.y[:,-1]
            self.parts.append(sections)
        a=self.parts[0][-1][2](self.mid)
        b=self.parts[1][-1][2](self.mid)
        self.shift=a[1]-b[1]
        self.scale=float(record["normalization"])
        self.record=dict(record)
        self.record.update(index=index,fixed_energy=self.lam,retained_normalization=self.scale,
                           phase_mismatch=a[0]-b[0]+index*np.pi)


class RingGeometry(Geometry):
    def __init__(self,old,cfg,ring,root):
        super().__init__(old,ring["ray"])
        self.eps=float(ring["eps"])
        self.N=int(ring["sharpness"])
        self.cols=ring["center_columns"]
        self.par=root["shape"]["fixed_parameters"]
        self.width=self.par[2]
        self.q=root["frozen_affine_material"]["q"]
        self.x=root["frozen_affine_material"]["primary_L2_x"]
        self.ratio=root["frozen_affine_material"]["physical_ratio"]
        sigma=float(Q(old["sigma"]))
        self.P=np.array([sigma+self.q,sigma-self.q,1.])
        self.octic=PoleGreenGrid(old,cfg,96,7)
        cs=np.zeros(len(self.octic.basis))
        cs[self.cols]=self.par[:2]
        self.octic.set(cs)
        lo=-46.
        hi=np.log(1/self.eps)+1.
        def ode(t,y):
            gamma,_=self.cap_coefs(t)
            return 2*(gamma-y)
        cap=solve_ivp(ode,(lo,hi),[np.exp(2*self.width)],rtol=6.e-14,atol=2.e-15,
                      method="DOP853",dense_output=True,max_step=min(.04,2/self.N))
        if not cap.success:
            raise ArithmeticError("failed to recover the fixed polar average")
        self.average=cap.sol
        self.inverse_t=np.linspace(lo,hi,5000)
        self.inverse_s=self.inverse_t+np.log(self.average(self.inverse_t)[0])/2
        self.cache={}
        self.inverse_defect=0.
        self.diam=self.diameter_upper(old)

    def diameter_upper(self,old):
        a=Q(old["profile_a"])
        b,d=(sum(map(Q,v))/2 for v in old["static_proof"]["rectangle"])
        poly=[b,1-b+a-d,3*d-a,-2*d]
        v=sum(abs(Q(float(c)))/(i+1)**2 for i,c in zip(self.cols,self.par,strict=False))
        if v>=1:
            raise ArithmeticError("octical logarithmic diameter envelope out of its range")
        factor=1/(1-v)**2/(Q(old["sigma"])-abs(Q(float(self.q))))
        best=Q(0)
        for i in range(256):
            t,e=Q(i,256),Q(i+1,256)
            low=high=poly[-1]
            for c in reversed(poly[:-1]):
                choices=[low*t,low*e,high*t,high*e]
                low,high=min(choices)+c,max(choices)+c
            best=max(best,e+factor*(1-t)*high)
        a=best.numerator<<256
        den=best.denominator
        q=isqrt(a//den)
        return float(np.nextafter(float(2*Q(q+int(q*q*den<a),1<<128)),np.inf))

    def cap_coefs(self,t):
        a=2*self.N*(t+self.width)
        b=2*self.N*t
        return np.exp(2*self.width+(np.logaddexp(0,b)-np.logaddexp(0,a))/self.N),1+2*(expit(b)-expit(a))

    def shape_at(self,x):
        x=np.asarray(x,dtype=float)
        key=(x.shape,x.tobytes())
        if key in self.cache:
            return self.cache[key]
        sh=self.octic.shape_at(x)
        z,u=np.asarray(sh.z,dtype=float),np.asarray(sh.u,dtype=float)
        target=np.log(u/self.eps)
        if np.min(target)<self.inverse_s[0]:
            raise ArithmeticError("requested a meridian ordinate outside the fixed cap coordinate")
        t=np.interp(target,self.inverse_s,self.inverse_t)
        def av(v):
            return self.average(np.asarray(v).ravel())[0].reshape(np.shape(v))
        for _ in range(5):
            avg=av(t)
            gamma,_=self.cap_coefs(t)
            t-=(t+.5*np.log(avg)-target)*avg/gamma
        avg=av(t)
        gamma,k=self.cap_coefs(t)
        self.inverse_defect=max(self.inverse_defect,float(np.max(abs(t+.5*np.log(avg)-target))))
        delta=avg/gamma
        l0=np.asarray(sh.l,dtype=float)
        l=l0-z*(delta-1)
        p=np.asarray(sh.potential,dtype=float)+l*l-l0*l0+z*z*delta*(2-(1+k)*delta)-u*u*(delta-1)
        V=np.asarray(sh.V,dtype=float)*np.exp(t-target)
        rho=u*V
        res=SimpleNamespace(z=z,u=u,V=V,l=l,potential=p,rho=rho,rhox=rho*(l-z),
                            rxx=rho*(p-2*z*l+2*z*z-1))
        # The larger arrays are the common angular/meridian nodes in all
        # rotation iterations. Scalar root probes need no persistent cache.
        if x.size>1:
            self.cache[key]=res
        return res

    def geo(self,q,l):
        sh=self.shape_at(np.arcsinh(np.tan(l)))
        A=sh.V*(sh.z-sh.l)
        h2=1/(np.cos(q)**2/self.P[0]+np.sin(q)**2/self.P[1])
        den=np.sqrt(A*A+sh.u*sh.u*h2)
        return A/den,h2*sh.u*sh.V*(1-sh.potential)/den**3

    def tangents(self,q,l):
        sh=self.shape_at(np.arcsinh(np.tan(l)))
        cp,sp,rate=self.horizontal(q)
        A=sh.V*(sh.l-sh.z)
        zero=0*q
        return (np.stack((-sh.rho*sp*rate/np.sqrt(self.P[0]),sh.rho*cp*rate/np.sqrt(self.P[1]),zero),axis=-1),
                np.stack((A*cp/np.sqrt(self.P[0]),A*sp/np.sqrt(self.P[1]),sh.u+zero),axis=-1))

    def velocity(self,lat,phi,modes):
        x=np.arcsinh(np.tan(lat))
        sh=self.shape_at(x)
        phi=phi[None,:]
        cp,sp=np.cos(phi),np.sin(phi)
        u,z,V,l=(np.asarray(a)[:,None] for a in (sh.u,sh.z,sh.V,sh.l))
        rho,rx=sh.rho[:,None],sh.rhox[:,None]
        sc=np.sqrt(self.P)
        def cart(a,b,c):
            return np.stack(np.broadcast_arrays(a*cp-b*sp,a*sp+b*cp,c+0*cp),axis=-1)
        X=cart(rx,0.,u*u)/sc
        Y=cart(0.,rho,0.)/sc
        nx=np.sqrt(dots(X,X))
        e=X/nx[:,:,None]
        cross=dots(Y,e)
        raw=Y-cross[:,:,None]*e
        ny=np.sqrt(dots(raw,raw))
        f=raw/ny[:,:,None]
        normal=np.cross(e,f)
        first=np.zeros_like(X)
        second=np.zeros_like(Y)
        for j,scale in ((3,1.),(13,self.x)):
            # The polar modes are normalized in continuous L2 on the
            # half-meridian. Their original physical cubic ray uses self.x.
            y,yp=modes[j].read(abs(x))
            y=y[:,None]
            yp=yp[:,None]*np.sign(x)[:,None]
            a=u*y
            b=-a/j
            ax=u*(yp-z*y)
            bx=-ax/j
            c=(rho*bx-rx*(j*a+b))/(j*u*u)
            cx=-rx*ax/(u*u)+V*modes[j].lam*y/(j*j)
            co,si=np.cos(j*phi),np.sin(j*phi)
            first+=scale*cart(ax*co,bx*si,cx*co)*sc
            second+=scale*cart((-j*a-b)*si,(a+j*b)*co,-j*c*si)*sc
        t=first/nx[:,:,None]
        w=(second-cross[:,:,None]*t)/ny[:,:,None]
        wr=np.cross(e,t)+np.cross(f,w)
        return wr-.5*dots(normal,wr)[:,:,None]*normal


class QuadraticSeed:
    def __init__(self,old,cfg,ring,geom,profile,modes,ids,opt):
        from scipy.interpolate import CubicSpline
        from r935_two_ended_polar_work_on_the_continuously_tracked_ring import TwoEndGrid,RingWork
        n,L,na=opt.get("quadratic_grid",[768,12,112])
        g=TwoEndGrid(old,cfg,n,L)
        g.ring(geom.par,geom.cols,geom.eps,geom.N)
        g.install(profile,modes,dict(panel_degree=14,panel_strides=[2,1]))
        # No cubic or fifth projection is solved in this construction.
        work=RingWork(g,na,[3,13,5],ids,Q(old["sigma"]))
        P=np.asarray(geom.P,dtype=LD)
        V=work.first[3]+LD(geom.x)*work.first[13]
        W=work.second(work.strain(V,V,P,True))
        X,Y=np.asarray(work.reference_fields(P)[:2],dtype=float)
        nx=np.sqrt(dots(X,X))
        e=X/nx[:,:,None]
        a=dots(Y,e)
        r=Y-a[:,:,None]*e
        ny=np.sqrt(dots(r,r))
        f=r/ny[:,:,None]
        nor=np.cross(e,f)
        def axial(d1,d2):
            v=d1/nx[:,:,None]
            w=(d2-a[:,:,None]*v)/ny[:,:,None]
            A=np.cross(e,v)+np.cross(f,w)
            return A-.5*dots(nor,A)[:,:,None]*nor
        first=tuple(np.asarray(q*np.sqrt(P),dtype=float) for q in V[:2])
        second=tuple(np.asarray(q*np.sqrt(P),dtype=float) for q in W[:2])
        omega=axial(*first)
        target=[u-.5*np.cross(omega,np.cross(omega,v)) for u,v in zip(second,(X,Y),strict=True)]
        rate=axial(*target)
        remainder=[y-np.cross(rate,v) for y,v in zip(target,(X,Y),strict=True)]
        second_count=len(g.bvp_log)
        rates=[rate]
        cubic=None
        if opt.get("cubic_seed",True):
            U,units,rr=work.response(work.strain(V,W,P))
            factor=LD(rr["5"]["rhs_projection"])/LD(rr["5"]["eigenvalue"])
            actual=U+factor*units[5]
            term=[]
            for dQ,bq in zip(actual,(X,Y),strict=True):
                v=np.asarray(dQ*np.sqrt(P),dtype=float)
                mix=.5*(np.cross(omega,np.cross(rate,bq))+np.cross(rate,np.cross(omega,bq)))
                cube=np.cross(omega,np.cross(omega,np.cross(omega,bq)))/6
                term.append(v-mix-cube)
            third=axial(*term)
            rates.append(third)
            cubic=dict(actual_fifth_pole_factor=float(factor),projections=rr,
                maximum_frame_error=[float(np.max(np.sqrt(dots(y-np.cross(third,bq),y-np.cross(third,bq)))/np.sqrt(dots(bq,bq))))
                                     for y,bq in zip(term,(X,Y),strict=True)])
        self.report=dict(grid=[n,L,na],quadratic_source_boundary_problems=second_count,cubic=cubic,
            maximum_frame_error=[float(np.max(np.sqrt(dots(a,a))/np.sqrt(dots(b,b)))) for a,b in zip(remainder,(X,Y),strict=True)])
        dx=np.asarray(g.x,dtype=float)
        self.max_x=float(dx[-1])
        self.spl=[CubicSpline(np.r_[-dx[::-1],dx],np.concatenate((r[::-1]*np.array([-1.,-1.,1.]),r),axis=0),axis=0) for r in rates]
        self.na=na

    def save(self,path,identity):
        # Store the actual piecewise-polynomial fields, including every
        # Fourier sample and both hemispheres, before chart optimization.
        # A later replay can restore these coefficients without any BVP.
        metadata=dict(identity=identity,report=self.report,na=self.na,max_x=self.max_x)
        arrays=dict(metadata=np.asarray(json.dumps(_json_numbers(metadata),sort_keys=True,allow_nan=False)))
        for i,sp in enumerate(self.spl):
            arrays["knots_"+str(i)]=sp.x
            arrays["coeff_"+str(i)]=sp.c
        temp=path.with_suffix(".tmp")
        with temp.open("wb") as f:
            np.savez_compressed(f,**arrays)
        temp.replace(path)

    @classmethod
    def restore(cls,path,identity):
        from scipy.interpolate import PPoly
        self=cls.__new__(cls)
        with np.load(path,allow_pickle=False) as archive:
            meta=json.loads(str(archive["metadata"].item()))
            if meta["identity"]!=identity:
                raise ValueError("prepared BVP splines belong to a different material, source, grid or cubic choice")
            self.na=int(meta["na"])
            self.max_x=float(meta["max_x"])
            self.report=meta["report"]
            self.spl=[]
            for i in range(1+int(identity["cubic_seed"])):
                knots=np.asarray(archive["knots_"+str(i)],dtype=float)
                co=np.asarray(archive["coeff_"+str(i)],dtype=float)
                if (len(knots)!=2*identity["quadratic_grid"][0] or co.shape!=(4,len(knots)-1,self.na,3)
                        or np.min(np.diff(knots))<=0 or not np.isfinite(co).all()):
                    raise ValueError("prepared BVP spline has incompatible dimensions or invalid coefficients")
                self.spl.append(PPoly(co,knots,axis=0))
        return self

    def read(self,x,phi,order=2):
        if max(abs(x))>self.max_x:
            raise ArithmeticError("quadratic meridian field ends before the requested interior chart nodes")
        fields=self.spl[order-2](x)
        coeff=np.fft.rfft(fields,axis=1)/self.na
        coeff[:,1:]*=2
        if self.na%2==0:
            coeff[:,-1]*=.5
        phase=np.exp(1j*np.asarray(phi)[:,None]*np.arange(self.na//2+1)[None,:])
        return np.einsum("qk,ikc->iqc",phase,coeff,optimize=False).real


class RingChart(Chart):
    def __init__(self,geom,modes,quadratic,norm,n,na,controls,opt):
        from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import Basis
        small=Basis(np.array([.31]),np.array([.19]),2,"axial")
        super().__init__(geom,np.zeros(small.size),2,n,na,controls,opt)
        self.omega[1:-1]=geom.velocity(self.l[1:-1],self.phi,modes)/norm
        self.omega2=np.zeros_like(self.omega)
        self.omega3=np.zeros_like(self.omega)
        if quadratic is not None:
            xx=np.arcsinh(np.tan(self.l[1:-1]))
            self.omega2[1:-1]=quadratic.read(xx,self.phi,2)/norm**2
            if len(quadratic.spl)>1:
                self.omega3[1:-1]=quadratic.read(xx,self.phi,3)/norm**3
        self.whole=[]
        u=np.cos(self.l)
        r=u*u/(u*u+geom.eps**2)
        nc=int(opt.get("central_radial_modes",4))
        for order,k,m in controls:
            taper=(u/np.sqrt(u*u+(geom.eps/3)**2))**m
            w=2*self.z*self.z-1 if k<nc else 2*r-1
            degree=k if k<nc else k-nc
            radial=np.polynomial.chebyshev.chebval(w,[0.]*degree+[1.])
            if k>=nc:
                radial=radial*(1-r)
            self.whole.append(taper[:,None]*radial[:,None]*np.sin(m*self.phi)[None,:]/(1+degree+m)**.5)
        self.time_orders=np.array([a[0] for a in controls])
        coeff=np.fft.rfft(np.stack(self.whole,axis=-1),axis=1)/len(self.p)
        coeff[:,1:]*=2
        if len(self.p)%2==0:
            coeff[:,-1]*=.5
        self.mode_fft=coeff

    def latitude_operators(self,n):
        # Resolve both true normal-curvature transitions in the actual cap
        # coordinate. Distinct panels share values. The endpoint row of a
        # derivative is the average of its adjacent one-sided polynomial
        # derivatives. Integration is continuous from the southern pole.
        g=self.g
        ts=np.array([-g.width-.68,-g.width-3/g.N,-g.width,-g.width+3/g.N,-3/g.N,0.,3/g.N,.68])
        u=g.eps*np.exp(ts)*np.sqrt(g.average(ts)[0])
        ring=np.sort(np.arccos(u))
        edges=np.unique(np.r_[-np.pi/2,-ring[::-1],0.,ring,np.pi/2])
        self.elements=[]
        blocks=[]
        start=0
        for a,b in zip(edges,edges[1:]):
            k=max(25,n//3) if b-a>.4 else max(7,n//12)
            x,D,I,inv=chebgrid(k)
            y=(a+b)/2+(b-a)*x/np.pi
            y[0],y[-1]=a,b
            ix=np.arange(start,start+k+1)
            self.elements.append((a,b,ix,inv))
            blocks.append((ix,y,D*np.pi/(b-a),I*(b-a)/np.pi))
            start+=k
        m=start+1
        lat=np.zeros(m)
        D,I=np.zeros((m,m)),np.zeros((m,m))
        copies=np.zeros(m)
        cumulative=np.zeros(m)
        for ix,y,der,integ in blocks:
            lat[ix]=y
            D[np.ix_(ix,ix)]+=der
            copies[ix]+=1
            over=np.broadcast_to(cumulative,(len(ix),m)).copy()
            over[:,ix]+=integ
            I[ix]=over
            cumulative=over[-1].copy()
        return lat,D/copies[:,None],I,None

    def latitude_interpolation(self,lat):
        lat=np.asarray(lat)
        M=np.zeros((len(lat),len(self.l)))
        for a,b,ix,inv in self.elements:
            pick=(lat>=a-2.e-14)&(lat<=b+2.e-14)
            if np.any(pick):
                loc=(2*lat[pick]-a-b)/(b-a)
                M[np.ix_(np.flatnonzero(pick),ix)]=np.polynomial.chebyshev.chebvander(loc,len(ix)-1)@inv
        return M

    def local_scalar(self,q,P,al,cq,cl,pq,pl):
        lat=self.la[1:-1]
        base=self.g.geo(q,lat)[0]
        e,h,_=self.g.triad(q,base)
        a,b=self.g.tangents(q,lat)
        T=a*cq[:,:,None]
        V=b+a*cl[:,:,None]
        C,S=np.cos(al),np.sin(al)
        u=np.sqrt(1-P*P)
        A,B=-pq/u,-pl/u
        Q=(A*C+u*S)[:,:,None]*e+(-A*S+u*C)[:,:,None]*h
        L=(B*C)[:,:,None]*e-(B*S)[:,:,None]*h
        cr=np.cross(T,V)
        return (dots(Q,V)-dots(L,T))/np.sqrt(dots(cr,cr))

    def block(self,x,t,load,jac=False):
        F,aux,rec=self.area_chart(x,t,load)
        if not jac:
            return self.scalar(*F),rec,F
        chi,P,alpha=F
        off=chi-self.Q
        args=[w[1:-1] for w in (chi,P,alpha,1+dq(off),self.D@off,dq(P),self.D@P)]
        partials=[]
        for j in range(7):
            q=list(args)
            q[j]=q[j]+1.e-19j
            partials.append(self.local_scalar(*q).imag/1.e-19)
        raw,rate=aux
        angles=np.exp(1j*raw[:,:,None]*np.arange(self.mode_fft.shape[1])[None,None,:])
        dc0=-(angles@self.mode_fft).real*(t**self.time_orders)[None,None,:]/periodic(rate,raw)[:,:,None]
        den=self.g.geo(chi,self.la)[1]
        source=self.g.geo(raw,self.la)[1][:,:,None]*dc0
        J=np.einsum("i,ijk->jk",self.I[-1],source,optimize=True)
        J-=np.mean(J,axis=0)
        dc=dc0.copy()
        dc[self.band]=(source-self.bump[:,:,None]*J[None,:,:])[self.band]/den[self.band,:,None]
        def radial(matrix,field):
            return (matrix@field.reshape(len(self.l),-1)).reshape(field.shape)
        h=radial(self.I,den[:,:,None]*dc)
        dp=dq(h)
        da=self.g.geo(chi,self.la)[0][:,:,None]*dc-h
        mat=np.zeros_like(dc[1:-1])
        for a,b in zip(partials,(dc,dp,da,dq(dc),radial(self.D,dc),dq(dp),radial(self.D,dp)),strict=True):
            mat+=a[:,:,None]*b[1:-1]
        return self.local_scalar(*args),rec,mat.reshape(-1,len(self.controls))

    def seed_angle(self,load):
        v=load*self.omega+load*load*self.omega2+load**3*self.omega3
        n=np.sqrt(dots(v,v))
        step=np.cross(v,self.normal)
        target=(self.normal+np.sinc(n/np.pi)[:,:,None]*step
                +.5*np.sinc(n/(2*np.pi))[:,:,None]**2*np.cross(v,step))
        off=np.angle((target[:,:,0]+1j*target[:,:,1])*np.exp(-1j*self.Q))
        off[[0,-1]]=0.
        return off,target


def new_band(geom):
    test=np.linspace(.1,1.52,721)
    good=geom.geo(0.,test)[1]>.035
    spans=[]
    start=None
    for i,b in enumerate(np.r_[good,False]):
        if b and start is None:
            start=i
        elif not b and start is not None:
            if test[i-1]-test[start]>.12:
                spans.append([float(test[start]+.022),float(test[i-1]-.022)])
            start=None
    if not spans:
        raise ArithmeticError("no resolved regular latitude band for global flux repair")
    return max(spans,key=lambda p:p[1]-p[0])


def main(old,cfg,ring,rootdoc,out,prepared=None):
    begin=monotonic_ns()
    excluded=0
    o=dict(cfg["search"].get("ring_gauss_scalar",{}))
    if (rootdoc["eps"]!=ring["eps"] or rootdoc["ray"]!=ring["ray"] or
            rootdoc["center_columns"]!=ring["center_columns"]):
        raise ValueError("frozen root and meridian material chart do not agree")
    root=next(r for r in reversed(rootdoc["targets"]) if r["readings"])
    ids=rootdoc["material_sturm_indices"]
    doc=dict(identity=cfg["identity"],static=cfg["static"],source_identity=rootdoc["identity"],
        eps=ring["eps"],ray=ring["ray"],fixed_parameters=root["shape"]["fixed_parameters"],
        frozen_affine_material=root["frozen_affine_material"],levels=[])
    def emit(label,row):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_RING_GAUSS",label,json.dumps(_json_numbers(row),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        doc["exclusive_science_ns"]=t-begin-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        geom=RingGeometry(old,cfg,ring,root)
        h,far,rtol=root["shape"]["quality"]
        prof=Profile(old,geom.cols,geom.eps,geom.N,geom.par,far,h)
        modes={j:FixedPhase(prof,j,k,root["shape"]["modes"][str(j)],rtol) for j,k in zip((3,13,5),ids,strict=True)}
        p=2*np.pi*np.arange(192)/192
        norm=float(np.mean(geom.velocity(np.array([0.]),p,modes)[0,:,2]*np.sin(3*p)))
        if abs(norm)<1.e-8:
            raise ArithmeticError("actual released first mode has vanishing physical pin")
        # Exercise positive/negative multi-latitude and unequal angular axes.
        # This inexpensive check runs before the forced second/cubic fields.
        probe_lat=np.array([-.42,.13,.64])
        probe_phi=np.array([.11,.34,.52,.83,.95])
        probe=geom.velocity(probe_lat,probe_phi,modes)
        if probe.shape!=(3,5,3) or not np.isfinite(probe).all():
            raise ValueError("multi-latitude physical first rotation has incompatible geometry")
        doc["first_rotation_shape_probe"]=list(probe.shape)
        quad=None
        if o.get("quadratic_seed",True):
            identity=dict(frozen_shape=root["shape"],affine=root["frozen_affine_material"],
                          columns=geom.cols,material_sturm_indices=ids,eps=geom.eps,sharpness=geom.N,
                          static_sha256=hashlib.sha256(json.dumps(old,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
                          quadratic_grid=list(o.get("quadratic_grid",[768,12,112])),cubic_seed=bool(o.get("cubic_seed",True)))
            if prepared is None:
                quad=QuadraticSeed(old,cfg,ring,geom,prof,modes,ids,o)
                now=monotonic_ns()
                out.mkdir(parents=True,exist_ok=True)
                checkpoint=out/"gauss-quadratic-cubic-fields.npz"
                quad.save(checkpoint,identity)
                checksum=hashlib.sha256(checkpoint.read_bytes()).hexdigest()
                doc["prepared_bvp"]=dict(file=checkpoint.name,sha256=checksum,bytes=checkpoint.stat().st_size,restored=False)
                excluded+=monotonic_ns()-now
            else:
                now=monotonic_ns()
                quad=QuadraticSeed.restore(prepared,identity)
                doc["prepared_bvp"]=dict(file=prepared.name,sha256=hashlib.sha256(prepared.read_bytes()).hexdigest(),
                                         bytes=prepared.stat().st_size,restored=True)
                excluded+=monotonic_ns()-now
        doc["quadratic_seed"]=quad.report if quad else None
        save()
        doc["fixed_modes"]={str(j):m.record for j,m in modes.items()}
        doc["first_rotation_normalization"]=norm
        doc["diameter_upper"]=geom.diam
        if "positive_band" not in o:
            o["positive_band"]=new_band(geom)
        doc["positive_band"]=o["positive_band"]
        controls=[(int(k),int(l),int(m)) for k,ls,ms in o.get("correction_modes",[
                         [2,list(range(8)),[2,4,6,8,10,12,14,16,18,24,26,28]],[3,[0,1,4,5],list(range(1,44,2))]]) for l in ls for m in ms]
        doc["controls"]=controls
        saved={}
        for n,na in o.get("grids",[[84,88],[112,112]]):
            C=RingChart(geom,modes,quad,norm,n,na,controls,o)
            row=dict(grid=[n,na],actual_latitude_nodes=len(C.l),first_velocity=kernel_read(C),loads=[])
            doc["levels"].append(row)
            emit("kernel",dict(grid=[n,na],modes=doc["fixed_modes"],first=row["first_velocity"],
                              quadratic=doc["quadratic_seed"],fixed_diameter_upper=geom.diam))
            save()
            for load in o.get("loads",[.035,.07]):
                load=float(load)
                x=saved.get(load,np.zeros(len(controls))).copy()
                times=o.get("time_nodes",[.33,.67,1.])
                rec=dict(load=load)
                row["loads"].append(rec)
                try:
                    if load in saved:
                        rec["frozen_previous_scalar"]=[check_chart(C,C.area_chart(x,t,load)[0])["true_scalar_max"] for t in times]
                    x,rec["solver"]=solve(C,x,load,times,o)
                    rec["coefficients"]=x.tolist()
                    rec["holdout"]=[]
                    for t in o.get("holdout_times",[.167,.5,.833,1.]):
                        F,_,state=C.area_chart(x,t,load)
                        sc=check_chart(C,F)
                        rr=C.scalar(*F)
                        modes_amp=np.sqrt(np.mean(abs(np.fft.rfft(rr,axis=1)/len(C.p))**2,axis=0))
                        hit=np.unravel_index(np.argmax(abs(rr)),rr.shape)
                        sc["residual_lon_modes"]=[[int(i),float(modes_amp[i])] for i in np.argsort(modes_amp)[-12:][::-1]]
                        sc["worst_material_latitude_and_normal_longitude"]=[float(C.l[1:-1][hit[0]]),float(C.p[hit[1]])]
                        sc["compact_max"]=float(np.max(abs(rr[abs(C.l[1:-1])<1.30])))
                        phys=spherical_positions(C,F,geom,geom.P,int(o.get("position_degree",50)))
                        reg=phys["registered_material"]
                        reg.pop("lower_over_D_upper_2p2",None)
                        reg["lower_over_actual_ring_diameter_upper"]=reg["lower"]/geom.diam
                        rec["holdout"].append(dict(t=t,chart=state,scalar=sc,positions=phys))
                    saved[load]=x.copy()
                    emit("family",dict(grid=[n,na],load=load,solver=rec["solver"],endpoint=rec["holdout"][-1]))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    rec.update(error=repr(exc),traceback=traceback.format_exc())
                    emit("load_incomplete",dict(grid=[n,na],load=load,error=repr(exc),traceback=rec["traceback"]))
                save()
        doc["cap_inverse_max_log_defect"]=geom.inverse_defect
        doc["status"]="unit normal chart at the received continuous work candidate with a fixed material"
    except Exception as exc:
        doc.update(status="ring Gauss chart reading incomplete",error=repr(exc),traceback=traceback.format_exc())
        emit("failure",dict(error=repr(exc),traceback=doc["traceback"]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","ring","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--prepared",type=Path,help="exact BVP spline archive previously generated on the identical fixed input")
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","ring","previous")),a.out,a.prepared)
