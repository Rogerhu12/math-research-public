"""Whole three-mirror sphere from a radial squared-distance potential.

A scalar Monge--Ampere experiment with an actual cylindrical polar disk.
The fixed mode retains the serialized radial metric. Design mode changes it.
Small scalar residuals are not world-coordinate or reach certificates.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.integrate import cumulative_simpson,simpson,solve_ivp
from scipy.linalg import qr,solve
from scipy.optimize import brentq
from bbc97128_weak_cylindrical import Cap,CurvedRaw,SLOTS
from bbc97128_arclength_clock import clock
from bbc97128_slow_collar import add_slow
from bbc97128_fixed_quarter import FixedQuarter,clock_edges,independent,projection_audit,choose_width

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def primitive(v):
    c=np.fft.rfft(v,axis=-1);k=np.arange(c.shape[-1]);f=np.zeros(len(k),complex)
    f[1:]=1/(1j*k[1:])
    if v.shape[-1]%2==0:f[-1]=0
    return np.fft.irfft(c*f,n=v.shape[-1],axis=-1)

def knots(J):
    return np.r_[np.zeros(6),np.arange(1,J)/J,np.ones(6)]

class Radial:
    def __init__(self,J):
        self.J=J;self.n=J+5;self.sp=BSpline(knots(J),np.eye(self.n),5)
        C=np.array([self.sp(0,1),self.sp(1,0),self.sp(1,1),self.sp(1,2)])
        self.scale=np.max(abs(C),axis=1);C=C/self.scale[:,None]
        piv=qr(C,mode="economic",pivoting=True)[2][:4]
        self.free=np.setdiff1d(np.arange(self.n),piv)
        self.T=np.zeros((self.n,len(self.free)));self.T[self.free,np.arange(len(self.free))]=1
        self.T[piv]=-np.linalg.solve(C[:,piv],C[:,self.free])
        self.right=np.zeros((self.n,4));self.right[piv]=np.linalg.inv(C[:,piv])/self.scale[None,:]
    def particular(self,end):
        return self.right@np.r_[0.,end]

class CapCompatibleRadial:
    """Quintic radial profile equal to the flat polar metric on the entire final knot span."""
    def __init__(self,J):
        self.J=J;self.n=J+5;self.sp=BSpline(knots(J),np.eye(self.n),5)
        self.greville=np.array([np.mean(knots(J)[i+1:i+6]) for i in range(self.n)])
        self.free=np.r_[0,np.arange(2,self.n-6)]
        self.T=np.zeros((self.n,len(self.free)))
        self.T[self.free,np.arange(len(self.free))]=1.;self.T[1,0]=1.
    def particular(self,end):
        rho,slope,_=end
        out=np.zeros(self.n);out[-6:]=rho+slope*(self.greville[-6:]-1.)
        return out

def polar_lift(cap,p,L,t,u):
    """All derivatives are in t and the true end material angle u."""
    t=np.atleast_1d(t);u=np.atleast_1d(u);r=cap.rho+L*(1-t)
    rr=np.broadcast_to(r[:,None],(len(t),len(u)));sn=np.sin(u)[None,:];cs=np.cos(u)[None,:]
    Z=np.zeros_like(rr)
    flat=np.array([
        np.stack((Z+p,-rr*sn,rr*cs)),
        np.stack((Z,L*np.broadcast_to(sn,rr.shape),-L*np.broadcast_to(cs,rr.shape))),
        np.stack((Z,-rr*cs,-rr*sn)),
        np.zeros((3,*rr.shape)),
        np.stack((Z,L*np.broadcast_to(cs,rr.shape),L*np.broadcast_to(sn,rr.shape))),
        np.stack((Z,rr*sn,-rr*cs))])
    J=cap.jets(t,u,L)
    for i,(a,b) in enumerate(SLOTS):J[i]*=L**a
    dot=lambda a,b:np.sum(a*b,axis=0)
    X=flat[0]+J[0]
    out=[
        dot(flat[0],J[0])+.5*dot(J[0],J[0]),
        dot(flat[1],J[0])+dot(X,J[1]),
        dot(flat[2],J[0])+dot(X,J[2]),
        2*dot(flat[1],J[1])+dot(J[1],J[1])+dot(X,J[3]),
        dot(flat[4],J[0])+dot(flat[1],J[2])+dot(flat[2],J[1])+dot(J[1],J[2])+dot(X,J[4]),
        dot(flat[5],J[0])+2*dot(flat[2],J[2])+dot(J[2],J[2])+dot(X,J[5])]
    return np.array(out).reshape(6,-1)

class State:
    def __init__(self,path=None,**kw):
        if path is not None:
            q=np.load(path,allow_pickle=False)
            self.J=int(q["J"]);self.K=int(q["K"]);self.L=float(q["L"])
            self.pc=q["pc"];self.rj=int(q["rj"]);self.rc=q["rc"];self.p=float(q["p"])
            self.cap=Cap(**json.loads(str(q["cap"])));self.origin=str(q["origin"])
            self.metric_id=str(q["metric_id"]) if "metric_id" in q else ""
            if "slow_degree" in q:
                self.slow_degree=int(q["slow_degree"]);self.slow_coef=q["slow_coef"]
            self.collar_width=float(q["collar_width"]) if "collar_width" in q else 0.
            self.collar_transition=float(q["collar_transition"]) if "collar_transition" in q else 0.
        else:
            self.__dict__.update(kw)
        self.collar_width=getattr(self,"collar_width",0.)
        self.collar_transition=getattr(self,"collar_transition",0.)
        self.slow_degree=getattr(self,"slow_degree",-1)
        self.slow_coef=np.asarray(getattr(self,"slow_coef",np.zeros((0,self.K+1))),dtype=float)
        if self.slow_degree< -1 or self.slow_coef.shape!=(self.slow_degree+1,self.K+1):
            raise ValueError("wrong serialized slow potential layer")
        if self.slow_degree>=0 and not self.collar_width:
            raise ValueError("a slow potential layer requires a physical flat collar")
        self.ps=BSpline(knots(self.J),self.pc,5)
        self.sigma=BSpline(knots(self.rj),self.rc,5);self.rs=self.sigma
        if self.collar_width:
            from bbc97128_flat_collar import FlatRadius
            self.rs=FlatRadius(self.sigma,self.L,self.cap.rho,self.collar_width,self.collar_transition)
    def free_fields(self,t,u):
        t=np.atleast_1d(t);u=np.atleast_1d(u);m=2*np.arange(self.K+1)
        out=[]
        for a,b in SLOTS:
            tr=m[:,None]**b*np.cos(m[:,None]*u+b*np.pi/2)
            out.append(self.ps(t,a)@tr)
        return np.array(out).reshape(6,-1)+polar_lift(self.cap,self.p,self.L,t,u)
    def fields(self,t,u):
        P=self.free_fields(t,u)
        if not self.collar_width:return P
        from bbc97128_flat_collar import blend
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        r=np.stack([np.repeat(self.sigma(t,i),len(u)) for i in range(3)])
        P=blend(t,u,self.L,self.cap,self.p,self.collar_width,self.collar_transition,P,r)[0]
        return add_slow(P,t,u,self.L,self.collar_width,self.collar_transition,self.slow_coef)
    def save(self,path):
        identity=np.asarray([self.L],dtype="<f8").tobytes()+np.asarray(self.rc,dtype="<f8").tobytes()+str(self.rj).encode()
        if self.collar_width:
            identity=hashlib.sha256(identity).hexdigest().encode()+json.dumps(
                dict(activation="logistic-reciprocal-Cinfty-v1",rho=self.cap.rho,
                     width=self.collar_width,transition=self.collar_transition),sort_keys=True).encode()
        ident=hashlib.sha256(identity).hexdigest()
        self.metric_id=ident
        extra=dict(slow_degree=self.slow_degree,slow_coef=self.slow_coef) if self.slow_degree>=0 else {}
        np.savez_compressed(path,J=self.J,K=self.K,L=self.L,pc=self.pc,rj=self.rj,rc=self.rc,p=self.p,
                            cap=json.dumps(dict(rho=self.cap.rho,**self.cap.description()),sort_keys=True),
                            origin=self.origin,metric_id=ident,collar_width=self.collar_width,collar_transition=self.collar_transition,**extra)

class Model:
    def __init__(self,state,J,K,free_metric,nt,nu,args):
        self.old=state;self.cap=state.cap;self.p=state.p;self.J=J;self.K=K
        self.collar_width=getattr(args,"flat_collar_width",None)
        self.collar_transition=getattr(args,"flat_collar_transition",None)
        if self.collar_width is None:self.collar_width=getattr(state,"collar_width",0.)
        if self.collar_transition is None:self.collar_transition=getattr(state,"collar_transition",0.)
        if not free_metric and (self.collar_width!=getattr(state,"collar_width",0.) or
                                self.collar_transition!=getattr(state,"collar_transition",0.)):
            raise ValueError("fixed mode must retain the serialized physical collar")
        self.free_metric=free_metric;self.args=args;self.rad=Radial(J);self.nf=len(self.rad.free);self.np=self.nf*(K+1)
        self.compatible_cap=free_metric and bool(getattr(args,"compatible_cap",False))
        if self.compatible_cap and self.collar_width:raise ValueError("choose a physical smooth collar or the finite flat-tail basis")
        self.rrad=CapCompatibleRadial(J) if self.compatible_cap else self.rad
        self.rnf=len(self.rrad.free)
        self.world=bool(getattr(args,"world_metric",False))
        self.free_pole=bool(getattr(args,"free_pole",False))
        if getattr(args,"world_geometry",False) and not self.world:raise ValueError("actual world geometry requires world transport")
        requested_degree=getattr(args,"slow_degree",None)
        self.slow_degree=state.slow_degree if requested_degree is None else requested_degree
        if self.slow_degree< -1 or (self.slow_degree>=0 and not self.collar_width):
            raise ValueError("slow_degree requires a real serialized or designed physical collar")
        self.slow_shape=(self.slow_degree+1,K+1);self.ns=int(np.prod(self.slow_shape))
        self.rsl=slice(self.np,self.np+(self.rnf if free_metric else 0))
        self.ssl=slice(self.rsl.stop,self.rsl.stop+self.ns)
        self.pindex=self.ssl.stop if self.free_pole else None
        self.t=np.unique(np.r_[np.linspace(0,1,nt),1-np.linspace(0,state.cap.width,25)/state.L])
        if self.collar_width:
            self.t=np.unique(np.r_[self.t,1-(self.collar_width+np.linspace(0,1,17)*self.collar_transition)/state.L])
        self.t=self.t[(self.t>=0)&(self.t<=1)]
        if self.world:
            from bbc97128_potential_transport import midpoint_grid
            self.t=midpoint_grid(self.t)
        self.u=np.linspace(0,np.pi/2,nu);self.nt=len(self.t);self.nu=nu
        self.nr=self.nt*nu;self.m=self.ssl.stop+int(self.free_pole)+int(free_metric)
        modes=2*np.arange(nu);U=self.u[:,None]
        self.De=(-modes[None,:]*np.sin(U*modes[None,:]))@np.linalg.inv(np.cos(U*modes[None,:]))
        inner=2*np.arange(1,nu-1);self.Do=np.zeros((nu,nu))
        self.Do[:,1:-1]=(inner[None,:]*np.cos(U*inner[None,:]))@np.linalg.inv(np.sin(self.u[1:-1,None]*inner[None,:]))
        self.D=[];self.B=[]
        k=2*np.arange(K+1)
        for a,b in SLOTS:
            B=self.rad.sp(self.t,a);tr=k[:,None]**b*np.cos(k[:,None]*self.u+b*np.pi/2)
            self.B.append(B)
            self.D.append(np.einsum("ti,ku->tuik",B@self.rad.T,tr).reshape(self.nr,self.np))
        self.RB=[self.rad.sp(self.t,d) for d in range(3)]
        self.targetL=state.L
        free_radius=state.sigma if self.collar_width else state.rs
        self.fixedr=[np.repeat(free_radius(self.t,d),nu) for d in range(3)]
        self.cacheKey=None;self.cacheBase=None
        self.even=(self.D[0][0]+self.D[0][self.nu-1])/2
        self.odd=(self.D[0][0]-self.D[0][self.nu-1])/2
        candidates=np.arange(self.nf)*(self.K+1)+1
        self.apivot=int(candidates[np.argmax(abs(self.odd[candidates]))])
        row=self.rrad.sp(0.)@self.rrad.T
        self.rpivot=int(np.argmax(abs(row)));self.rpivot_value=float(row[self.rpivot])
        wa=self.old.fields([0.],[0.,np.pi/2])[0]
        self.asign=1. if wa[0]>=wa[1] else -1.
        self.fixed_quarter_active=not free_metric and bool(getattr(args,"hard_quarter",False))
        self.fixed_quarter=FixedQuarter(self,polar_lift) if self.fixed_quarter_active else None
    def parts(self,L,p=None):
        p=self.p if p is None else p
        pc=self.rad.particular([.5*(p*p+self.cap.rho**2),-L*self.cap.rho,L*L])
        rc=self.rrad.particular([self.cap.rho,-L,0.])
        return pc,rc
    def base(self,L,p=None):
        p=self.p if p is None else p
        if self.cacheKey==(L,p):return self.cacheBase
        pc,rc=self.parts(L,p);base=polar_lift(self.cap,p,L,self.t,self.u)
        for i,(a,b) in enumerate(SLOTS):
            if b==0:base[i]+=np.repeat(self.B[i]@pc,self.nu)
        self.cacheKey=(L,p);self.cacheBase=(base,rc)
        return self.cacheBase
    def packed(self,z,L):
        old=self.old.slow_coef;slow=np.zeros(self.slow_shape)
        h=min(old.shape[0],slow.shape[0]);k=min(old.shape[1],slow.shape[1])
        if np.any(old[h:]) or np.any(old[:h,k:]):
            raise ValueError("refinement must retain all nonzero slow potential coefficients")
        slow[:h,:k]=old[:h,:k];z=np.r_[z,slow.ravel()]
        if self.free_pole:z=np.r_[z,self.old.p]
        if self.free_metric:z=np.r_[z,np.log(L)]
        return z
    def initial(self):
        if self.old.J==self.J and self.old.K<=self.K and (not self.free_metric or self.old.rj==self.J):
            coeff=np.zeros((self.nf,self.K+1));coeff[:,:self.old.K+1]=self.old.pc[self.rad.free,:]
            z=coeff.ravel()
            if self.free_metric:
                z=np.r_[z,self.old.rc[self.rrad.free]]
            return self.packed(z,self.old.L)
        t=np.linspace(0,1,12*self.J+1);u=np.arange(max(128,8*self.K))*2*np.pi/max(128,8*self.K)
        L=self.old.L;pc,rc=self.parts(L);B=self.rad.sp(t);A=B@self.rad.T
        raw=self.old.free_fields(t,u)[0].reshape(len(t),len(u))-polar_lift(self.cap,self.p,L,t,u)[0].reshape(len(t),len(u))
        cc=2*np.fft.rfft(raw,axis=1).real/len(u);cc[:,0]*=.5
        coeff=[]
        for k in range(self.K+1):
            y=cc[:,2*k] if 2*k<cc.shape[1] else np.zeros(len(t))
            if k==0:y=y-B@pc
            coeff.append(np.linalg.lstsq(A,y,rcond=1e-12)[0])
        z=np.column_stack(coeff).ravel()
        if self.free_metric:
            old_radius=self.old.sigma if self.collar_width else self.old.rs
            rz=np.linalg.lstsq(B@self.rrad.T,old_radius(t)-B@rc,rcond=1e-12)[0]
            z=np.r_[z,rz]
        return self.packed(z,L)
    def project(self,z):
        z=np.array(z,copy=True);L=np.exp(z[-1]) if self.free_metric else self.old.L
        if not .5<L<4:raise ValueError("meridian length outside the regular chart")
        p=z[self.pindex] if self.free_pole else self.p
        if not .05<p<2.5:raise ValueError("pole location outside the positive star chart")
        base,rc=self.base(L,p)
        if getattr(self.args,"hard_amplitude",False):
            c=float((base[0,0]+base[0,self.nu-1])/2+self.even@z[:self.np])
            d=self.args.amplitude
            if c<=d*d/4:raise ValueError("waist radius cannot pay the material chord")
            desired=self.asign*d/2*np.sqrt(2*c-d*d/4)
            current=float((base[0,0]-base[0,self.nu-1])/2+self.odd@z[:self.np])
            if self.fixed_quarter_active:z+=(desired-current)*self.fixed_quarter.odd_dir
            else:z[self.apivot]+=(desired-current)/self.odd[self.apivot]
        if self.fixed_quarter_active:self.fixed_quarter.project(z,base)
        if self.free_metric and getattr(self.args,"hard_quarter",False):
            pp=base[0,:self.nu]+self.D[0][:self.nu]@z[:self.np]
            pu=base[2,:self.nu]+self.D[2][:self.nu]@z[:self.np]
            if min(pp)<=0:raise ValueError("nonpositive waist potential")
            S=2*pp
            def length(r):return float(simpson(np.sqrt(np.maximum(0,r*r/S-pu*pu/S**2)),x=self.u))
            lower=float(np.max(abs(pu)/np.sqrt(S)))*(1+2e-12)+1e-12
            if length(lower)>=np.pi/2:raise ValueError("waist cannot have a closed constant-speed polar curve")
            upper=max(2.,2*lower)
            while length(upper)<np.pi/2:upper*=2
            chosen=brentq(lambda r:length(r)-np.pi/2,lower,upper,xtol=2e-14)
            current=float(self.rad.sp(0.)@(rc+self.rrad.T@z[self.rsl]))
            z[self.np+self.rpivot]+=(chosen-current)/self.rpivot_value
        return z
    def fields(self,z,jac=False):
        try:z=self.project(z)
        except (ValueError,OverflowError,FloatingPointError):return None
        L=np.exp(z[-1]) if self.free_metric else self.old.L
        p=z[self.pindex] if self.free_pole else self.p
        base,rc=self.base(L,p);P=base+np.array([D@z[:self.np] for D in self.D])
        if self.free_metric:
            rcoef=rc+self.rrad.T@z[self.rsl]
            r=[np.repeat(B@rcoef,self.nu) for B in self.RB]
        else:r=self.fixedr
        if not jac:
            if self.collar_width:
                from bbc97128_flat_collar import blend
                P,r,_,_=blend(self.t,self.u,L,self.cap,p,self.collar_width,self.collar_transition,P,r)
                add_slow(P,self.t,self.u,L,self.collar_width,self.collar_transition,z[self.ssl].reshape(self.slow_shape))
            return P,r,L
        dP=np.zeros((6,self.nr,self.m))
        for i in range(6):dP[i,:,:self.np]=self.D[i]
        dr=np.zeros((3,self.nr,self.m));dL=np.zeros(self.m)
        if self.free_metric:
            for i in range(3):dr[i,:,self.rsl]=np.repeat(self.RB[i]@self.rrad.T,self.nu,axis=0)
            ep=2e-6;plus,rcp=self.base(L*np.exp(ep),p);minus,rcm=self.base(L*np.exp(-ep),p)
            dP[:,:,-1]=(plus-minus)/(2*ep)
            for i in range(3):dr[i,:,-1]=np.repeat(self.RB[i]@(rcp-rcm)/(2*ep),self.nu)
            dL[-1]=L
        if self.free_pole:
            lift=self.cap.jets(self.t,self.u,L);part=self.rad.particular([p,0.,0.])
            for i,(a,b) in enumerate(SLOTS):
                dP[i,:,self.pindex]=(L**a*lift[i,0]).ravel()
                if b==0:dP[i,:,self.pindex]+=np.repeat(self.B[i]@part,self.nu)
        if getattr(self.args,"hard_amplitude",False):
            c=float((P[0,0]+P[0,self.nu-1])/2);d=self.args.amplitude
            derivative=self.asign*d/(2*np.sqrt(2*c-d*d/4))
            dc=(dP[0,0]+dP[0,self.nu-1])/2
            do=(dP[0,0]-dP[0,self.nu-1])/2
            correction=derivative*dc-do
            if self.fixed_quarter_active:
                for i in range(6):dP[i]+=self.fixed_quarter.odd_fields[i][:,None]*correction
            else:
                for i in range(6):dP[i]+=self.D[i][:,self.apivot,None]*(correction/self.odd[self.apivot])
        if self.fixed_quarter_active:self.fixed_quarter.derivative(P,dP,p)
        if self.free_metric and getattr(self.args,"hard_quarter",False):
            pp=P[0,:self.nu];pu=P[2,:self.nu];S=2*pp;r0=r[0][0]
            c=np.sqrt(r0*r0/S-pu*pu/S**2)
            dp=dP[0,:self.nu];du=dP[2,:self.nu]
            dc=(-2*r0*r0*dp/S[:,None]**2-2*pu[:,None]*du/S[:,None]**2+4*pu[:,None]**2*dp/S[:,None]**3)/(2*c[:,None])
            slope=float(simpson(r0/(S*c),x=self.u))
            goal=-simpson(dc,x=self.u,axis=0)/slope
            correction=(goal-dr[0,0])/self.rpivot_value
            for i in range(3):dr[i]+=np.repeat(self.RB[i]@self.rrad.T[:,self.rpivot],self.nu)[:,None]*correction
        if self.collar_width:
            from bbc97128_flat_collar import blend
            dpole=np.zeros(self.m)
            if self.free_pole:dpole[self.pindex]=1.
            P,r,dP,dr=blend(self.t,self.u,L,self.cap,p,self.collar_width,self.collar_transition,P,r,dP,dr,dL,dpole)
            add_slow(P,self.t,self.u,L,self.collar_width,self.collar_transition,z[self.ssl].reshape(self.slow_shape),
                     dP,self.ssl,self.m-1 if self.free_metric else None)
        return P,r,L,dP,dr,dL
    def quantities(self,z,jac=False):
        val=self.fields(z,jac)
        if val is None:return None
        P,(r,rt,rtt),L=val[:3]
        p,pt,pu,ptt,ptu,puu=P
        if L<.5 or L>4 or min(r)<=.025 or min(p)<=.01:return None
        W2=2*p-pt*pt/L**2-pu*pu/r**2
        if min(W2)<=.0004:return None
        W=np.sqrt(W2);R=np.sqrt(2*p)
        A=1-ptt/L**2;B=(-ptu+rt*pu/r)/(L*r);C=1-puu/r**2-rt*pt/(L**2*r)
        K=-rtt/(L**2*r);MA=A*C-B*B-K*W2
        root=np.hypot((A-C)/2,B);num=abs(A+C)/2+root;kappa=num/W
        ans=dict(P=P,r=r,rt=rt,rtt=rtt,L=L,W=W,R=R,A=A,B=B,C=C,K=K,MA=MA,kappa=kappa)
        if not jac:return ans
        dP,dr,dL=val[3:];dp,dpt,dpu,dptt,dptu,dpuu=dP;dr0,drt,drtt=dr
        dl=dL[None,:];rv=r[:,None];pv=pt[:,None];uv=pu[:,None]
        dA=-dptt/L**2+2*ptt[:,None]*dl/L**3
        dB=(-dptu+((drt/rv-rt[:,None]*dr0/rv**2)*uv+rt[:,None]*dpu/rv))/(L*rv)-B[:,None]*(dl/L+dr0/rv)
        term=rt*pt/(L**2*r)
        dC=-dpuu/rv**2+2*puu[:,None]*dr0/rv**3-(drt*pv+rt[:,None]*dpt)/(L**2*rv)+term[:,None]*(2*dl/L+dr0/rv)
        dW2=2*dp-2*pv*dpt/L**2+2*pv**2*dl/L**3-2*uv*dpu/rv**2+2*uv**2*dr0/rv**3
        dK=-drtt/(L**2*rv)-K[:,None]*(2*dl/L+dr0/rv)
        dMA=dA*C[:,None]+A[:,None]*dC-2*B[:,None]*dB-dK*W2[:,None]-K[:,None]*dW2
        dW=dW2/(2*W[:,None]);dR=dp/R[:,None]
        dk=(np.sign(A+C)[:,None]*(dA+dC)/2+((A-C)[:,None]*(dA-dC)/4+B[:,None]*dB)/np.maximum(root[:,None],1e-14))/W[:,None]-num[:,None]*dW/W[:,None]**2
        ans.update(dP=dP,dr=dr,dL=dL,dMA=dMA,dW=dW,dR=dR,dk=dk)
        return ans
    def physical_rows(self,q,path,dpath,jac):
        """True world support and C1 positive-semidefinite curvature penalties."""
        from bbc97128_world_shape import geometry
        kw=dict(dP=q["dP"],dr=q["dr"],dL=q["dL"],dpath=dpath) if jac else {}
        vals,dvals=geometry(self.t,self.u,q["P"],[q["r"],q["rt"],q["rtt"]],q["L"],path,
                            fields=("support","s11","s12","s22"),**kw)
        v={k:x.ravel() for k,x in vals.items()}
        if jac:dv={k:x.reshape(-1,self.m) for k,x in dvals.items()}
        a=self.args;w=np.ones(((self.nt+1)//2,self.nu));w[:,[0,-1]]=np.sqrt(.5);w=w.ravel()
        # This C1 replacement has exactly the same zero set as the positive part.
        def positive(x,eps):
            y=np.maximum(x,0.);return y*y/(y+eps),y*(y+2*eps)/(y+eps)**2
        support,ds=positive(a.support-v["support"],1e-5)
        res=[a.geometry*w*support];der=[-a.geometry*(w*ds)[:,None]*dv["support"]] if jac else []
        k=a.curvature;half=(v["s11"]+v["s22"])/(2*k)
        split=(v["s11"]-v["s22"])/(2*k);off=v["s12"]/k
        square=split*split+off*off
        if jac:
            dh=(dv["s11"]+dv["s22"])/(2*k)
            dd=(dv["s11"]-dv["s22"])/(2*k);do=dv["s12"]/k
            dq=2*(split[:,None]*dd+off[:,None]*do)
        for sign in (-1.,1.):
            tau=1+sign*half
            for value,derivative in ((-tau,-sign*dh if jac else None),
                                     (square-tau*tau,dq-2*(sign*tau)[:,None]*dh if jac else None)):
                z,dz=positive(value,1e-4)
                scale=a.curve_weight*k*w
                res.append(scale*z)
                if jac:der.append((scale*dz)[:,None]*derivative)
        return np.concatenate(res),np.vstack(der) if jac else None
    def energy(self,z,jac=False):
        q=self.quantities(z,jac)
        if q is None:return None
        a=self.args;ma=q["MA"];R=q["R"];W=q["W"];kp=q["kappa"]
        actual=bool(getattr(a,"world_geometry",False))
        wt=np.ones(self.nr);wt.reshape(self.nt,self.nu)[:,[0,-1]]=np.sqrt(.5)
        ma_fac=np.sqrt(1+(ma/a.peak)**2) if a.peak>0 else np.ones(self.nr)
        rm=ma*ma_fac
        rawR=R-a.radius;rawW=a.support-W;rawk=kp-a.curvature
        i,j=0,self.nu-1;gap=R[i]-R[j];sg=1 if gap>=0 else -1
        amp=max(0,a.amplitude-abs(gap))
        p=q["P"][0,:self.nu];pu=q["P"][2,:self.nu];r=q["r"][:self.nu];S=2*p
        c=np.sqrt(r*r/S-pu*pu/S**2)
        close=0. if self.fixed_quarter_active else float(simpson(c,x=self.u)-np.pi/2)
        res=np.r_[wt*rm,wt*a.geometry*np.maximum(rawR,0),wt*a.geometry*np.maximum(rawW,0),
                  wt*a.curve_weight*np.maximum(rawk,0),a.anchor_weight*amp,a.closure_weight*close]
        extra=[];extra_j=[]
        if self.world:
            from bbc97128_potential_transport import transport
            args=(self.t,self.u,q["P"],[q["r"],q["rt"],q["rtt"]],q["L"])
            if jac:
                transported=transport(*args,q["dP"],q["dr"],q["dL"],return_end=True,return_path=actual)
            else:
                transported=transport(*args,return_end=True,return_path=actual)
            BB,CC,dBB,dCC,vend,dvend=transported[:6]
            if actual:
                try:physical,physical_jac=self.physical_rows(q,transported[6],transported[7],jac)
                except (ValueError,FloatingPointError):return None
            for value,der in ((BB,dBB if jac else None),(CC,dCC if jac else None)):
                v=value.ravel();fac=np.sqrt(1+(v/a.peak)**2) if a.peak>0 else np.ones_like(v)
                extra.append(v*fac)
                if jac:
                    w=(1+2*(v/a.peak)**2)/fac if a.peak>0 else fac
                    extra_j.append(der.reshape(-1,self.m)*w[:,None])
            extra.append(a.cap_frame_weight*vend.ravel())
            if jac:extra_j.append(a.cap_frame_weight*dvend.reshape(-1,self.m))
            if getattr(a,"cap_jet_weight",0.)>0:
                dv=np.column_stack((self.De@vend[:,1],self.Do@vend[:,2]));re=R[-self.nu:]
                extra.append((a.cap_jet_weight*re[:,None]*dv).ravel())
                if jac:
                    ddv=np.stack((self.De@dvend[:,1],self.Do@dvend[:,2]),axis=1)
                    jet=a.cap_jet_weight*(q["dR"][-self.nu:,None,:]*dv[:,:,None]+re[:,None,None]*ddv)
                    extra_j.append(jet.reshape(-1,self.m))
            res[:self.nr]*=a.scalar_weight
        if actual:res=np.r_[res[:2*self.nr],physical,res[4*self.nr:]]
        if not jac:return np.r_[*extra,res]
        dm=q["dMA"]*((1+2*(ma/a.peak)**2)/ma_fac)[:,None] if a.peak>0 else q["dMA"]
        rows=[wt[:,None]*dm*(a.scalar_weight if self.world else 1.),wt[:,None]*a.geometry*(rawR>0)[:,None]*q["dR"],
              -wt[:,None]*a.geometry*(rawW>0)[:,None]*q["dW"],
              wt[:,None]*a.curve_weight*(rawk>0)[:,None]*q["dk"]]
        if actual:rows=rows[:2]+[physical_jac]
        da=-a.anchor_weight*sg*(q["dR"][i]-q["dR"][j]) if amp else np.zeros(self.m)
        dp=q["dP"][0,:self.nu];dpu=q["dP"][2,:self.nu];dr=q["dr"][0,:self.nu]
        dc=(2*r[:,None]*dr/S[:,None]-2*r[:,None]**2*dp/S[:,None]**2-2*pu[:,None]*dpu/S[:,None]**2+4*pu[:,None]**2*dp/S[:,None]**3)/(2*c[:,None])
        dz=np.zeros(self.m) if self.fixed_quarter_active else a.closure_weight*simpson(dc,x=self.u,axis=0)
        return np.vstack([*extra_j,*rows,da,dz])
    def state(self,z):
        z=self.project(z)
        L=np.exp(z[-1]) if self.free_metric else self.old.L
        p=z[self.pindex] if self.free_pole else self.p
        pc,rc=self.parts(L,p);pc=pc[:,None]*np.eye(1,self.K+1)+self.rad.T@z[:self.np].reshape(self.nf,self.K+1)
        if self.free_metric:rj=self.J;rc=rc+self.rrad.T@z[self.rsl]
        else:rj=self.old.rj;rc=self.old.rc.copy()
        return State(J=self.J,K=self.K,L=L,pc=pc,rj=rj,rc=rc,p=p,cap=self.cap,origin=self.old.origin,metric_id=self.old.metric_id,
                     collar_width=self.collar_width,collar_transition=self.collar_transition,
                     slow_degree=self.slow_degree,slow_coef=z[self.ssl].reshape(self.slow_shape).copy())

def prepare(path,out,J,K):
    raw=CurvedRaw(path);nt=601;nu=768;t=np.linspace(0,1,nt);u=np.arange(nu)*2*np.pi/nu
    X=raw.at(t,u);S=raw.at(t,u,1)/raw.l;V=raw.at(t,u,0,1);SV=raw.at(t,u,1,1)/raw.l
    _,_,eb,rb=clock(S.reshape(3,-1),V.reshape(3,-1),SV.reshape(3,-1),nt,nu)
    e=eb.reshape(nt,nu)[:,0];r=rb.reshape(nt,nu)[:,0]
    ss=CubicSpline(t,raw.l*np.sqrt(e)).antiderivative();L=float(ss(1)-ss(0));newt=(ss(t)-ss(0))/L
    w=np.linalg.norm(V,axis=0);wt=np.sum(V*SV,axis=0)/w
    I=primitive(w);h=(primitive(wt)-wt.mean(1)[:,None]/r[:,None]*I)/w
    phi=u[None,:]+I/r[:,None];phi-=phi[:,:1]
    nf=max(128,8*K);v=np.arange(nf)*2*np.pi/nf
    vals=[];dvals=[]
    P=.5*np.sum(X*X,axis=0);Pd=np.sum(X*(S-h[None,:,:]*V),axis=0)*L/np.sqrt(e)[:,None]
    for i in range(nt):
        xx=np.r_[phi[i],2*np.pi]
        vals.append(CubicSpline(xx,np.r_[P[i],P[i,0]],bc_type="periodic")(v))
        dvals.append(CubicSpline(xx,np.r_[Pd[i],Pd[i,0]],bc_type="periodic")(v))
    tt=np.linspace(0,1,12*J+1);rad=Radial(J);B=rad.sp(tt);Bd=rad.sp(tt,1);A=B@rad.T;Ad=Bd@rad.T
    p=float(raw.p);cap=raw.endcap;lift=polar_lift(cap,p,L,tt,v)
    y=CubicSpline(newt,np.array(vals),axis=0)(tt)-lift[0].reshape(len(tt),nf)
    dy=CubicSpline(newt,np.array(dvals),axis=0)(tt)-lift[1].reshape(len(tt),nf)
    yy=2*np.fft.rfft(y,axis=1).real/nf;yy[:,0]*=.5
    ddy=2*np.fft.rfft(dy,axis=1).real/nf;ddy[:,0]*=.5
    pc0=rad.particular([.5*(p*p+cap.rho**2),-L*cap.rho,L*L]);pc=np.zeros((J+5,K+1))
    mat=np.vstack((A,.012*Ad))
    for k in range(K+1):
        target=yy[:,2*k]-(B@pc0 if k==0 else 0)
        deriv=ddy[:,2*k]-(Bd@pc0 if k==0 else 0)
        co=np.linalg.lstsq(mat,np.r_[target,.012*deriv],rcond=1e-12)[0]
        pc[:,k]=rad.T@co+(pc0 if k==0 else 0)
    rbase=rad.particular([cap.rho,-L,0.])
    ri=CubicSpline(newt,r);co=np.linalg.lstsq(mat,np.r_[ri(tt)-B@rbase,.012*(ri(tt,1)-Bd@rbase)],rcond=1e-12)[0]
    rc=rbase+rad.T@co
    state=State(J=J,K=K,L=L,pc=pc,rj=J,rc=rc,p=p,cap=cap,origin=digest(path),metric_id="")
    state.save(out)
    print(json.dumps(dict(stage="prepared",source_sha256=state.origin,metric_id=state.metric_id,L=L,
                          source_L=raw.l,radial_metric_fit_max=float(abs(ri(tt)-BSpline(knots(J),rc,5)(tt)).max()),
                          scope="The fitted radial metric is explicitly chosen here; it is not the exact original angular integral.")),flush=True)

def report(state,per=7,nu=128):
    # nu here denotes the number of subintervals in a material quadrant.
    args=argparse.Namespace(peak=0.,radius=1.285,support=.257,curvature=3.88,geometry=2.,curve_weight=.08,amplitude=.52,anchor_weight=40.,closure_weight=8.)
    b=Model(state,state.J,state.K,False,per*state.J+1,nu+1,args)
    z=b.initial();q=b.quantities(z)
    if q is None:return dict(valid_star_chart=False)
    W,R,ma=q["W"],q["R"],q["MA"];P=q["P"];r=q["r"]
    c=np.sqrt(r[:b.nu]**2/(2*P[0,:b.nu])-P[2,:b.nu]**2/(4*P[0,:b.nu]**2))
    rad=np.linspace(0,state.cap.rho,41);u=np.linspace(0,2*np.pi,513)
    cap,n,k=state.cap.polar(state.p,rad,u);capR=np.linalg.norm(cap,axis=0);capW=np.sum(cap*n,axis=0)
    Rmax=float(max(R.max(),capR.max()));Wmin=float(min(W.min(),capW.min()));kp=float(max(q["kappa"].max(),abs(k).max()))
    dens=(state.L*r*W/R**3).reshape(b.nt,b.nu)
    area=float(simpson(simpson(dens,x=b.u,axis=1),x=b.t))
    # Exact polar metric on the real disk; the first angular quadrant suffices.
    ur=np.linspace(0,np.pi/2,257);rr=np.linspace(0,state.cap.rho,81);cx,cn,_=state.cap.polar(state.p,rr,ur)
    cr=np.linalg.norm(cx,axis=0);cw=np.sum(cx*cn,axis=0)
    area+=float(simpson(simpson(rr[:,None]*cw/cr**3,x=ur,axis=1),x=rr))
    point=np.unravel_index(abs(ma).argmax(),(b.nt,b.nu))
    return dict(valid_star_chart=True,J=state.J,K=state.K,L=state.L,pole_position=state.p,metric_id=state.metric_id,
                physical_flat_collar_width=state.collar_width,physical_flat_collar_transition=state.collar_transition,
                MA_sample_max=float(abs(ma).max()),round_curvature_defect_sample_max=float((abs(ma)*(R/W)**4).max()),
                MA_peak=[float(b.t[point[0]]),float(b.u[point[1]])],sample_Rmax=Rmax,sample_Wmin=Wmin,
                sample_curvature=kp,sample_curvature_D=2*Rmax*kp,sample_support_over_D=Wmin/(2*Rmax),
                candidate_waist_chord_lower=float(abs(R[0]-R[b.nu-1])),
                candidate_waist_over_D=float(abs(R[0]-R[b.nu-1])/(2*Rmax)),
                quadrant_round_length=float(simpson(c,x=b.u)),independent_waist_period=independent(state),
                octant_round_area=area,octant_area_defect=area-np.pi/2,
                radial_K_range=[float(q["K"].min()),float(q["K"].max())],
                waist_Gauss=float(-state.rs(0.,2)/(state.L**2*state.rs(0.))),
                cap_metric_derivatives_2_to_5=[float(state.rs(1.,d)) for d in range(2,6)],
                cap_exterior_Gauss_linear_coefficient=float(state.rs(1.,3)/(state.L**3*state.cap.rho)),
                cap_exterior_Gauss_cubic_coefficient_if_lower_jets_zero=float(state.rs(1.,5)/(6*state.L**5*state.cap.rho)),
                cap_sixth_control_offset=float(state.rc[-6]-(state.cap.rho+state.L*(1-np.mean(knots(state.rj)[state.rj:state.rj+5])))),
                scope="Scalar residual and local differential invariants; develop and verify the actual world surface independently.")

def jacobian_check(b,z):
    rng=np.random.default_rng(413);d=rng.normal(size=len(z));d/=np.linalg.norm(d)
    J=b.energy(z,True)
    if J is None:return None
    an=J@d;records=[];passed=0
    for h in (2e-7,6e-8,2e-8,6e-9,2e-9):
        f=b.energy(z+h*d);g=b.energy(z-h*d)
        if f is None or g is None:raise ArithmeticError("direction leaves the regular chart")
        fd=(f-g)/(2*h);err=float(np.linalg.norm(fd-an)/max(1,np.linalg.norm(fd)))
        record=dict(h=h,relative=err,finite_difference_norm=float(np.linalg.norm(fd)),
                    block_absolute={k:float(np.sqrt(2*v)) for k,v in objective_costs(b,fd-an).items()})
        records.append(record);print(json.dumps(dict(stage="model_jacobian_scale",**record)),flush=True)
        passed=passed+1 if err<=3e-5 else 0
        if passed>=2:break
    details=dict(stage="model_jacobian",random_relative=err,scales=records)
    if b.free_pole:
        direction=np.zeros(len(z));direction[b.pindex]=1.
        polean=J[:,b.pindex];pole_records=[];pole_passed=0
        center=b.quantities(z,True)
        for h in (2e-7,6e-8,2e-8,6e-9,2e-9):
            plus=b.energy(z+h*direction);minus=b.energy(z-h*direction)
            if plus is None or minus is None:raise ArithmeticError("pole test leaves regular chart")
            polefd=(plus-minus)/(2*h)
            pe=float(np.linalg.norm(polefd-polean)/max(1,np.linalg.norm(polefd)))
            qp=b.quantities(z+h*direction);qm=b.quantities(z-h*direction)
            kfd=(qp["kappa"]-qm["kappa"])/(2*h);kd=center["dk"][:,b.pindex]
            bad=int(np.argmax(abs(kfd-kd)))
            pf=(qp["P"]-qm["P"])/(2*h);pa=center["dP"][:,:,b.pindex]
            rec=dict(h=h,relative=pe,finite_difference_norm=float(np.linalg.norm(polefd)),
                     block_absolute={k:float(np.sqrt(2*v)) for k,v in objective_costs(b,polefd-polean).items()},
                     six_potential_derivative_relative=[float(np.linalg.norm(x-y)/max(1,np.linalg.norm(x))) for x,y in zip(pf,pa)],
                     unhinged_curvature_relative=float(np.linalg.norm(kfd-kd)/max(1,np.linalg.norm(kfd))),
                     curvature_worst=dict(t=float(b.t[bad//b.nu]),u=float(b.u[bad%b.nu]),
                        center=float(center["kappa"][bad]),minus=float(qm["kappa"][bad]),plus=float(qp["kappa"][bad]),
                        finite_difference=float(kfd[bad]),analytic=float(kd[bad]),
                        hinge_distance=float(center["kappa"][bad]-b.args.curvature),
                        half_trace=float((center["A"][bad]+center["C"][bad])/2),
                        eigenvalue_split=float(np.hypot((center["A"][bad]-center["C"][bad])/2,center["B"][bad]))))
            pole_records.append(rec);print(json.dumps(dict(stage="pole_jacobian_scale",**rec)),flush=True)
            pole_passed=pole_passed+1 if pe<=3e-5 else 0
            if pole_passed>=2:break
        details["pole_relative"]=pe;details["pole_scales"]=pole_records
        if pole_passed<2:raise ArithmeticError("pole derivative did not converge "+str(details))
    print(json.dumps(details),flush=True)
    if passed<2:raise ArithmeticError("directional derivative did not converge "+str(details))
    return err

def objective_costs(b,res):
    pieces=[]
    if b.world:
        n=((b.nt+1)//2)*b.nu
        pieces.extend([("world_B",n),("world_C",n),("cap_frame",3*b.nu)])
        if getattr(b.args,"cap_jet_weight",0.)>0:pieces.append(("cap_angular_jet",2*b.nu))
    actual=bool(getattr(b.args,"world_geometry",False));nworld=((b.nt+1)//2)*b.nu
    pieces.extend([("scalar",b.nr),("radius",b.nr),("support",nworld if actual else b.nr),
                   ("curvature",4*nworld if actual else b.nr),("amplitude",1),("period",1)])
    result={};offset=0
    for name,n in pieces:
        value=res[offset:offset+n];result[name]=float(value@value/2);offset+=n
    if offset!=len(res):raise ArithmeticError("incorrect residual partition")
    return result

def solve_model(state,out,args):
    b=Model(state,args.J,args.K,args.mode=="design",(2 if args.world_metric else 3)*args.J+1,4*args.K+1,args);z=b.initial()
    if b.ns:
        from bbc97128_slow_collar import check_slow
        print(json.dumps(dict(stage="slow_layer_independent_jets",**check_slow())),flush=True)
    if b.fixed_quarter_active:
        if args.quarter_widths:choose_width(b,z,[float(v) for v in args.quarter_widths.split(",")],develop)
        print(json.dumps(dict(stage="fixed_metric_hard_quarter_projection",**projection_audit(b,z))),flush=True)
    res=b.energy(z)
    if res is None:raise ValueError("initial scalar star chart is invalid")
    if b.collar_width:
        initial=b.state(z);start=Path(out).with_name("activated-initial.npz");initial.save(start);saved=State(start)
        fields,radial,L=b.fields(z)
        saved_fields=saved.fields(b.t,b.u)
        six=abs(saved_fields-fields).max(axis=1)
        if b.ns:
            cf=saved.slow_coef
            if not np.array_equal(cf,z[b.ssl].reshape(b.slow_shape)):raise ArithmeticError("slow coefficients failed roundtrip")
            common=dict(degree=saved.slow_degree,dimension=b.ns,retained_nonzero=int(np.count_nonzero(cf)),
                        metric_id=saved.metric_id,original_metric_id=state.metric_id,coefficient_roundtrip=True)
            if not np.any(cf):
                saved.slow_coef=np.zeros((0,saved.K+1))
                no_layer=saved.fields(b.t,b.u);saved.slow_coef=cf
                common["zero_extension_equal"]=bool(np.array_equal(saved_fields,no_layer))
                if not common["zero_extension_equal"]:raise ArithmeticError("zero slow layer changed the physical map")
            if not b.free_metric and state.metric_id and state.metric_id!=saved.metric_id:raise ArithmeticError("slow layer changed frozen metric identity")
            print(json.dumps(dict(stage="slow_layer_roundtrip",**common)),flush=True)
        three=[float(abs(np.repeat(saved.rs(b.t,j),b.nu)-radial[j]).max()) for j in range(3)]
        print(json.dumps(dict(stage="activated_state_roundtrip",metric_id=saved.metric_id,
                              six_jet_error=six.tolist(),three_metric_jet_error=three)),flush=True)
        if max(max(six),max(three))>2e-8:raise ArithmeticError("serialized activated fields disagree with the solver")
        from bbc97128_potential_transport import transport,summary
        B,C,_,_,vend,_=transport(b.t,b.u,fields,radial,L,return_end=True)
        actual=summary(B,C,b.t[::2],b.u);actual["terminal_v_max"]=float(abs(vend).max())
        print(json.dumps(dict(stage="activated_full_world_start",**actual)),flush=True)
        if actual["spectral_max"]>.12 or actual["terminal_v_max"]>.2:
            raise ArithmeticError("changed complete world input is outside the screened starting neighborhood")
    print(json.dumps(dict(stage="initial",jacobian_relative_check=jacobian_check(b,z),parameters=len(z),cost=float(res@res/2),objective_costs=objective_costs(b,res))),flush=True)
    mu=1e-3;cost=float(res@res/2)
    for it in range(args.steps):
        jac=b.energy(z,True);H=jac.T@jac;grad=jac.T@res;diag=np.maximum(H.diagonal(),1e-8)
        accepted=False
        for retry in range(12):
            dz=solve(H+np.diag(mu*diag),-grad,assume_a="pos")
            new=b.energy(z+dz)
            if new is not None and np.isfinite(new).all() and new@new/2<cost:
                previous=cost;z+=dz;res=new;cost=float(new@new/2);mu=max(1e-11,mu*.4);accepted=True;break
            mu*=5
        if it%10==0 or it==args.steps-1 or not accepted:
            current=b.state(z);current.save(out)
            print(json.dumps(dict(stage="iterate",iteration=it,cost=cost,damping=mu,accepted=accepted,
                                  local_MA_max=float(abs(b.quantities(z)["MA"]).max()),pole_position=current.p,
                                  objective_costs=objective_costs(b,res))),flush=True)
        if not accepted or previous-cost<1e-15*max(1,cost):break
    current=b.state(z);current.save(out);print(json.dumps(dict(stage="final",**report(current))),flush=True)

def coframe(state,t,u):
    P=state.fields([t],u);p,pt,pu,ptt,ptu,puu=P;S=2*p;L=state.L;r=state.rs(t);rt=state.rs(t,1)
    E=L*L/S-pt*pt/S**2;F=-pt*pu/S**2;G=r*r/S-pu*pu/S**2
    Et=-2*L*L*pt/S**2-2*pt*ptt/S**2+4*pt**3/S**3
    Eu=-2*L*L*pu/S**2-2*pt*ptu/S**2+4*pt*pt*pu/S**3
    Ft=-(ptt*pu+pt*ptu)/S**2+4*pt*pt*pu/S**3
    Gt=2*r*rt/S-2*r*r*pt/S**2-2*pu*ptu/S**2+4*pu*pu*pt/S**3
    a=np.sqrt(E);at=Et/(2*a);au=Eu/(2*a);bb=F/a;bt=Ft/a-F*at/a**2
    c=np.sqrt(G-bb*bb);ct=(Gt-2*bb*bt)/(2*c)
    om=(au-bt)/c
    return a,bb,c,om,P

def develop(state,out,nt,nu):
    u=np.arange(nu)*2*np.pi/nu;ue=np.linspace(0,2*np.pi,nu+1)
    a,b,c,om,P=coframe(state,0.,ue)
    sampled_closure=float(simpson(c,x=ue)-2*np.pi)
    theta=clock_edges(state,ue);closure=float(theta[-1]-2*np.pi)
    phase_scale=1. if abs(closure)<2.e-11 else 2*np.pi/theta[-1]
    theta*=phase_scale
    th=theta[:-1];M=np.zeros((nu,3,3));M[:,:,0]=np.column_stack((0*th,np.sin(th),np.cos(th)))
    M[:,:,1]=np.array([1.,0.,0.]);M[:,:,2]=np.column_stack((0*th,np.cos(th),-np.sin(th)))
    def ode(t,y):
        a,b,c,w,P=coframe(state,t,u);frame=y.reshape(nu,3,3);A=np.zeros((nu,3,3))
        A[:,0,1]=-a;A[:,1,0]=a;A[:,1,2]=w;A[:,2,1]=-w
        return np.einsum("nij,njk->nik",frame,A).ravel()
    tt=np.linspace(0,1,nt);sol=solve_ivp(ode,(0,1),M.ravel(),t_eval=tt,rtol=2e-10,atol=2e-12)
    if not sol.success:raise RuntimeError(sol.message)
    frame=sol.y.T.reshape(nt,nu,3,3);P=state.fields(tt,u).reshape(6,nt,nu);R=np.sqrt(2*P[0])
    X=R[:,:,None]*frame[:,:,:,0];Xt=np.empty_like(X);Xtt=np.empty_like(X)
    for i,t in enumerate(tt):
        a,_,_,omega,_=coframe(state,t,u)
        pt,ptt=P[1,i],P[3,i];S=R[i]**2
        Rt=pt/R[i];Rtt=ptt/R[i]-pt**2/R[i]**3
        Et=-2*pt*(state.L**2+ptt)/S**2+4*pt**3/S**3
        at=Et/(2*a)
        Xt[i]=Rt[:,None]*frame[i,:,:,0]+(R[i]*a)[:,None]*frame[i,:,:,1]
        Xtt[i]=(Rtt-R[i]*a*a)[:,None]*frame[i,:,:,0]+(2*Rt*a+R[i]*at)[:,None]*frame[i,:,:,1]-(R[i]*a*omega)[:,None]*frame[i,:,:,2]
    def angular(value,order=1):
        f=np.fft.rfft(value,axis=1);freq=np.arange(f.shape[1],dtype=float)
        if order%2 and nu%2==0:freq[-1]=0
        return np.fft.irfft(f*(1j*freq[None,:,None])**order,n=nu,axis=1)
    Xu=angular(X);Xtu=angular(Xt);Xuu=angular(X,2)
    rr=state.rs(tt)[:,None]
    E=np.sum(Xt*Xt,axis=2);F=np.sum(Xt*Xu,axis=2);G=np.sum(Xu*Xu,axis=2)
    A=E/state.L**2-1;B=F/(state.L*rr);C=G/rr**2-1
    spec=abs((A+C)/2)+np.hypot((A-C)/2,B)
    normal=np.cross(Xt,Xu);area=np.linalg.norm(normal,axis=2);normal/=np.maximum(area,1e-15)[:,:,None]
    support=np.sum(X*normal,axis=2)
    ell=np.sum(Xtt*normal,axis=2);mix=np.sum(Xtu*normal,axis=2);enn=np.sum(Xuu*normal,axis=2)
    den=np.maximum(area*area,1e-24)
    H=(ell*G-2*mix*F+enn*E)/(2*den);KG=(ell*enn-mix*mix)/den
    kapp=abs(H)+np.sqrt(np.maximum(0,H*H-KG))
    latitude=enn[0]/G[0];K0=float(-state.rs(0.,2)/(state.L**2*state.rs(0.)))
    ix=int(np.argmin(abs(latitude)));required=float(abs(K0)/max(abs(latitude[ix]),1e-30))
    rho=state.cap.rho;sn,cs=np.sin(u),np.cos(u);zero=np.zeros_like(u)
    cap,ncap,_=state.cap.polar(state.p,np.array([rho]),u);cap=cap[:,0].T;ncap=ncap[:,0].T
    corr,D,DD,_,_=state.cap.values(rho*cs)
    xr=(np.stack((zero,-sn,cs))+D*cs).T
    xu=(np.stack((zero,-rho*cs,-rho*sn))-D*(rho*sn)).T
    xrr=(DD*cs**2).T
    xru=(np.stack((zero,-cs,-sn))-DD*(rho*sn*cs)-D*sn).T
    xuu=(np.stack((zero,rho*sn,-rho*cs))+DD*(rho*sn)**2-D*(rho*cs)).T
    target=np.array([cap,-state.L*xr,xu,state.L**2*xrr,-state.L*xru,xuu])
    U,ss,V=np.linalg.svd(cap.T@X[-1]);Q=U@V
    actual=np.array([X[-1],Xt[-1],Xu[-1],Xtt[-1],Xtu[-1],Xuu[-1]])
    seams=np.max(abs(target@Q-actual),axis=(1,2))
    nseam=float(abs(ncap@Q-normal[-1]).max())
    orth=float(abs(np.einsum("ntji,ntjk->ntik",frame,frame)-np.eye(3)).max())
    if out is not None:
        np.savez_compressed(out,t=tt,u=u,X=X,Xt=Xt,Xu=Xu,Xtt=Xtt,Xtu=Xtu,Xuu=Xuu,
                           metric_r=rr,L=state.L,cap_rotation=Q,metric_id=state.metric_id)
    result=dict(stage="development",metric_id=state.metric_id,grid=[nt,nu],
         world_Gram_sample_max=float(spec.max()),world_components=[float(abs(v).max()) for v in (A,B,C)],
         world_sample_support=float(support.min()),world_nonpositive_support_count=int(np.count_nonzero(support<=0)),
         world_sample_curvature=float(kapp.max()),world_min_area_ratio=float((area/(state.L*rr)).min()),
         equator_round_length_defect=closure,coarse_waist_length_defect=sampled_closure,waist_phase_scale=phase_scale,frame_orthogonality_error=orth,
         actual_cap_two_jet_seams=seams.tolist(),actual_cap_normal_seam=nseam,ode_evaluations=sol.nfev,
         waist_Gauss=K0,waist_signed_normal_curvature_range=[float(latitude.min()),float(latitude.max())],
         waist_min_abs_normal_curvature=float(abs(latitude[ix])),waist_weak_curvature_angle=float(u[ix]),
         waist_Gauss_over_curvature_required=required,waist_actual_meridian_curvature_at_witness=float(ell[0,ix]/E[0,ix]),
         pole_position=state.p,
         scope="Actual periodic world integration with independent angular derivatives and full cap two-jets. Nonzero seams must still be closed.")
    if out is not None:print(json.dumps(result),flush=True)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("mode",choices=["prepare","design","fixed","audit","develop"])
    p.add_argument("source");p.add_argument("out",nargs="?")
    p.add_argument("--J",type=int,default=30);p.add_argument("--K",type=int,default=14);p.add_argument("--steps",type=int,default=55)
    p.add_argument("--peak",type=float,default=.01);p.add_argument("--radius",type=float,default=1.285)
    p.add_argument("--support",type=float,default=.257);p.add_argument("--curvature",type=float,default=3.88)
    p.add_argument("--amplitude",type=float,default=.520);p.add_argument("--geometry",type=float,default=2.)
    p.add_argument("--curve-weight",type=float,default=.08);p.add_argument("--anchor-weight",type=float,default=40.)
    p.add_argument("--world-metric",action="store_true");p.add_argument("--world-geometry",action="store_true")
    p.add_argument("--hard-amplitude",action="store_true")
    p.add_argument("--hard-quarter",action="store_true");p.add_argument("--cap-frame-weight",type=float,default=10.)
    p.add_argument("--scalar-weight",type=float,default=.01)
    p.add_argument("--cap-jet-weight",type=float,default=0.);p.add_argument("--free-pole",action="store_true")
    p.add_argument("--compatible-cap",action="store_true")
    p.add_argument("--flat-collar-width",type=float)
    p.add_argument("--flat-collar-transition",type=float)
    p.add_argument("--quarter-widths",help="normalized widths for actual world screening of gap-preserving mean corrections")
    p.add_argument("--slow-degree",type=int,help="Legendre degree of an independent slow potential transition")
    p.add_argument("--closure-weight",type=float,default=8.);p.add_argument("--nt",type=int,default=161);p.add_argument("--nu",type=int,default=192)
    a=p.parse_args()
    if a.mode=="prepare":
        prepare(a.source,a.out,a.J,a.K);print(json.dumps(report(State(a.out))),flush=True);return
    state=State(a.source)
    if a.mode in ("design","fixed"):solve_model(state,a.out,a)
    elif a.mode=="audit":print(json.dumps(report(state,9,a.nu)),flush=True)
    else:develop(state,a.out,a.nt,a.nu)
if __name__=="__main__":main()
