#!/usr/bin/env python3
"""Run157 geometry: a closed C2 world surface, one designed radial metric.

Scientific use is restricted to the complete public Run157 contract. This file
does not run a search on import. Every finite valid candidate is a world map:
the upper cap has the ACTUAL band two-jet at its mouth and a Cartesian pole;
the other cap is its quarter-shifted image under A(x,y,z)=(-y,x,-z).
No Gauss--Codazzi residual is substituted for the three induced Gram entries.
"""
from __future__ import annotations
import hashlib
import json
import math
from dataclasses import dataclass, asdict
from functools import lru_cache
import numpy as np
from numpy.polynomial import chebyshev as CH
from scipy.special import ellipe, ellipeinc, eval_jacobi
import torch

torch.set_default_dtype(torch.float64)
DT = torch.float64
A_ELL = 9.0 / 5.0
B_ELL = 1.0
L_BAND = 37.0 / 20.0
MOVIE_WINDOW = 1.0 / 1024.0
METRIC_CUT = 9.0 / 10.0
METRIC_DEGREE = 24
F0 = 2.0 * A_ELL * float(ellipe(1.0 - B_ELL**2/A_ELL**2)) / math.pi
A_WORLD = np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,-1.]])
DESIGN_SEEDS = [
    (a0, kappa, bump)
    for a0 in (-1.2, -0.6)
    for kappa in (0.15, 0.30, 0.60)
    for bump in (1.0, 2.5)
]

@dataclass(frozen=True)
class Stage:
    name: str
    nr: int
    nm: int
    nt: int
    outer_steps: int
    krylov_steps: int
    metric_free: bool
    anchor_modes: int

STAGES = (
    Stage("D1",12,12,3,96,64,True,96),
    Stage("D2",24,24,4,128,96,True,128),
    Stage("D3",40,40,5,160,128,True,160),
    Stage("F1",56,56,6,160,160,False,192),
    Stage("F2",72,72,7,192,192,False,224),
    Stage("F3",88,88,8,224,224,False,256),
)

def manifest():
    return {
        "run":157, "source_contract":"R1233",
        "input":{"ellipse_axes":[[9,5],[1,1]],"band_length":[37,20],
                 "movie_window":[1,1024],"metric_cut":[9,10],
                 "metric_degree":METRIC_DEGREE},
        "design_seeds":[list(x) for x in DESIGN_SEEDS],
        "stages":[asdict(s) for s in STAGES],
        "nonlinear_line_search_trials":10,
        "residual_radial_block":24,
        "execution_worker_block_steps":32,
        "anchor_newton_steps_per_level":32,
        "anchor_levels":"32,64,and_the_stage_anchor_modes",
        "metric_freeze":"once, after every seed has completed D3",
        "refinement":"F1,F2,F3 share the identical metric JSON/hash",
        "angular_symmetry":"reflection and half-turn; all allowed modes grow",
        "pole":"Cartesian immersion with kappa times the exact det-one S_eta",
        "mouth":"actual world position, first derivatives, and all second jets",
        "success_scope":"numerical candidate only; continuous reach/all-time proof is a separate mandatory gate",
    }

def canonical_json(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)

def sha_json(obj):
    return hashlib.sha256(canonical_json(obj).encode()).hexdigest()

def tt(a):
    return torch.as_tensor(np.asarray(a,dtype=np.float64),dtype=DT)

def cheb_matrix(x, n, derivative=0, chain=1.0):
    x=np.asarray(x,dtype=float)
    ans=np.empty((x.size,n+1))
    for j in range(n+1):
        c=np.zeros(n+1); c[j]=1.
        if derivative:
            c=CH.chebder(c,m=derivative)
        ans[:,j]=CH.chebval(x,c)*chain**derivative
    return ans

def time_basis(t, nt):
    t=np.asarray(t,float)
    b=np.empty((len(t),nt+1)); b[:,0]=1.
    b[:,1:]=MOVIE_WINDOW*t[:,None]*cheb_matrix(2*t-1,nt-1)
    return b

def smooth_rise(x,a,b):
    """C-infinity step and first derivative; no dependence on solve variables."""
    x=np.asarray(x,float); z=(x-a)/(b-a)
    val=np.zeros_like(z); der=np.zeros_like(z)
    val[z>=1]=1.
    sel=(z>0)&(z<1)
    if np.any(sel):
        y=z[sel]
        logit=-1/y+1/(1-y)
        # Algebraic logistic evaluation, keeping its exact flat endpoint values.
        vv=np.empty_like(y)
        pos=logit>=0
        vv[pos]=1/(1+np.exp(-logit[pos]))
        ee=np.exp(logit[~pos]); vv[~pos]=ee/(1+ee)
        val[sel]=vv
        der[sel]=vv*(1-vv)*(1/y**2+1/(1-y)**2)/(b-a)
    return val,der

def mouth_cut(u):
    s,ds=smooth_rise(u,0.08,0.28)
    return 1-s,-ds

def outer_cut(u):
    s,ds=smooth_rise(u,0.72,0.92)
    return 1-s,-ds

def inner_cut(u):
    return smooth_rise(u,0.48,0.70)

def anchor_clock(v):
    """J and J',J'',J''' for the exact A=9/5,B=1 input."""
    v=np.asarray(v,float)
    m=1-B_ELL**2/A_ELL**2
    h=np.sqrt(A_ELL**2*np.cos(v)**2+B_ELL**2*np.sin(v)**2)
    hp=(B_ELL**2-A_ELL**2)*np.sin(2*v)/(2*h)
    hpp=(B_ELL**2-A_ELL**2)*np.cos(2*v)/h-hp**2/h
    rho=A_ELL**2*B_ELL**2/h**3
    rhop=-3*rho*hp/h
    rhopp=rho*(12*(hp/h)**2-3*hpp/h)
    J=A_ELL*ellipeinc(v,m)-F0*v+hp
    return np.stack((J,rho-F0,rhop,rhopp),axis=0)

def anchor_banks(v):
    a=anchor_clock(v); b=anchor_clock(np.asarray(v)+math.pi/2)
    return (b-a)/L_BAND,(a+b)/(2*F0)

def anchor_theta(nmode):
    """Full predeclared spectral Newton construction, not a preliminary search.

    The continuum input is the same odd/anti-quarter Dirichlet ODE at every
    stage. These are numerical representations of it, not new input metrics.
    All three levels are executed; the returned dense-grid residual is reported.
    """
    coeff=None; old=0; history=[]
    for n in (32,64,int(nmode)):
        inds=2*np.arange(n)+1
        nq=16*n
        v=(np.arange(nq)+.5)*(math.pi/2)/nq
        p=anchor_banks(v)[0][0]
        omega=2*inds
        S=np.sin(v[:,None]*omega)
        D=np.cos(v[:,None]*omega)*omega
        DD=-S*omega**2
        cc=np.zeros(n)
        if coeff is not None:
            cc[:min(old,n)]=coeff[:min(old,n)]
        for it in range(32):
            y=S@cc; yp=D@cc; ypp=DD@cc
            den=np.cos(y)+p*np.sin(y)
            z=(p*np.cos(y)-np.sin(y))/den
            rr=ypp-(1-yp**2)*z
            jac=DD+(2*yp*z)[:,None]*D+((1-yp**2)*(1+z*z))[:,None]*S
            projected=S.T@rr/nq
            matrix=S.T@jac/nq
            dc=np.linalg.solve(matrix,-projected)
            accepted=False
            base=float(np.max(np.abs(rr)))
            for ls in range(10):
                trial=cc+(2.**(-ls))*dc
                yt=S@trial; ypt=D@trial
                dent=np.cos(yt)+p*np.sin(yt)
                if np.min(dent)<=.05 or np.max(np.abs(ypt))>=.98:
                    continue
                zt=(p*np.cos(yt)-np.sin(yt))/dent
                rt=DD@trial-(1-ypt*ypt)*zt
                if np.max(np.abs(rt))<=base*(1+1e-9)+4e-15:
                    cc=trial; accepted=True; break
            history.append({"modes":n,"iteration":it+1,
                            "max_residual":base,"accepted":accepted})
        coeff=cc; old=n
    vv=(np.arange(64*n)+.271828)*(math.pi/2)/(64*n)
    p=anchor_banks(vv)[0][0]
    om=2*(2*np.arange(n)+1)
    yy=np.sin(vv[:,None]*om)@coeff
    yp=(np.cos(vv[:,None]*om)*om)@coeff
    ypp=(-np.sin(vv[:,None]*om)*om**2)@coeff
    rr=ypp-(1-yp*yp)*(p*np.cos(yy)-np.sin(yy))/(np.cos(yy)+p*np.sin(yy))
    # The fundamental observation is fixed once by an independent full quadrature.
    q=(np.arange(32768)+.5)*math.pi/32768
    ap=float(2*np.mean(anchor_banks(q)[0][0]*np.sin(2*q)))
    return {"coeff":coeff,"ap":ap,"holdout_max":float(np.max(np.abs(rr))),
            "history":history}

def trig(v,modes,derivative=0,kind="sin"):
    v=np.asarray(v,float); m=np.asarray(modes,float)
    angle=v[:,None]*m+derivative*math.pi/2
    z=np.sin(angle) if kind=="sin" else np.cos(angle)
    return z*m[None,:]**derivative

def jet_add(a,b):
    return [x+y for x,y in zip(a,b)]

def jet_scale(a,s):
    return [x*s for x in a]

def jet_mul(a,b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(len(a))]

def jet_sqrt(a):
    y=[torch.sqrt(torch.clamp(a[0],min=1e-12))]
    for k in range(1,len(a)):
        y.append((a[k]-sum(y[j]*y[k-j] for j in range(1,k)))/(2*y[0]))
    return y

def jet_sincos(a):
    s=[torch.sin(a[0])]; c=[torch.cos(a[0])]
    for k in range(1,len(a)):
        s.append(sum(j*a[j]*c[k-j] for j in range(1,k+1))/k)
        c.append(-sum(j*a[j]*s[k-j] for j in range(1,k+1))/k)
    return s,c

class Layout:
    def __init__(self,stage):
        self.stage=stage; self.entries=[]; self.slices={}; self.shapes={}
        n=0; nr,nm,nt=stage.nr,stage.nm,stage.nt
        shapes={
            "metric":(METRIC_DEGREE+2,),
            "eta":(nt+1,), "pole_z":(nt+1,),
            "p":(len([j for j in range(3,nm+1,2)]),nt),
            "k":(len([j for j in range(2,nm+1,2)]),nt),
            "theta":(len([j for j in range(1,nm+1,2)]),nt),
            "outer_x":(nr+1,nm,nt+1),
            "outer_y":(nr+1,nm,nt+1),
            "outer_z":(nr+1,nm+1,nt+1),
            "inner_x":(nr//2+1,nm,nt+1),
            "inner_y":(nr//2+1,nm,nt+1),
            "inner_z":(nr//2+1,nm+1,nt+1),
        }
        for key,shape in shapes.items():
            size=int(np.prod(shape))
            self.entries.append(key); self.slices[key]=slice(n,n+size)
            self.shapes[key]=shape; n+=size
        self.size=n
    def split(self,x):
        return {k:x[self.slices[k]].reshape(self.shapes[k]) for k in self.entries}
    def pack(self,d):
        return np.concatenate([np.asarray(d[k],float).reshape(-1) for k in self.entries])
    def zeros(self):
        return {k:np.zeros(s) for k,s in self.shapes.items()}

def metric_descriptor(m):
    m=np.asarray(m,float)
    return {"definition":"f=f0*(1-u^4); alpha=-f_u*sqrt(1+kappa^2*f^2)+f0*b*exp(A)",
            "f0_exact":"(2*(9/5)/pi)*EllipticE(1-25/81)",
            "cut":[9,10],"b":"exp(-u^2/(cut^2-u^2)) below cut, zero otherwise",
            "A":"a0+u^2*sum_{j=0}^{23} a[j]*T_j(2*u/cut-1)",
            "coeff_hex":[float(x).hex() for x in m],
            "interpretation":"m[0]=a0; m[1]=log(kappa); m[2:]=a[0:24]"}

def sampled_constraint_report(quality):
    """Evaluate the original candidate inequalities on one complete sample grid."""
    comparisons={
        "lower_clock":(.12,-1.,quality["min_q0_prime"]),
        "upper_clock":(.12,-1.,quality["min_q1_prime"]),
        "absolute_frame_slope":(-.94,1.,quality["max_abs_theta_prime"]),
        "minimum_kappa":(.025,-1.,quality["kappa"]),
        "maximum_kappa":(-2.35,1.,quality["kappa"]),
        "cap_radius":(-1.99,1.,quality["max_cap_radius"]),
        "vertical_speed":(0.,-1.,quality["min_cap_vertical_speed"]),
        "pole_curvature":(-2.40,1.,quality["max_pole_curvature"]),
    }
    low,high=quality["pole_height_range"]
    comparisons["minimum_pole_height"]=(-1.99,-1.,low)
    comparisons["maximum_pole_height"]=(-1.99,1.,high)
    violations={}
    for name,(offset,sign,value) in comparisons.items():
        violations[name]=(max(0.,offset+sign*float(value))
                          if value is not None and math.isfinite(float(value)) else None)
    finite=all(v is not None for v in violations.values())
    return {"finite":finite,"violations":violations,
            "all_pass":finite and all(v==0. for v in violations.values())}

def seed_metric(seed):
    a0,kappa,bump=DESIGN_SEEDS[int(seed)]
    # Exactly specified interpolation is part of the full scientific run.
    j=np.arange(96); z=np.cos(math.pi*(j+.5)/96)
    u=METRIC_CUT*(z+1)/2
    target=-1+bump/(.68**2)*np.exp(-((u-.68)/.12)**2)
    cc=CH.chebfit(z,target,METRIC_DEGREE-1)
    return np.r_[a0,math.log(kappa),cc]

class Geometry:
    def __init__(self,stage,anchor,frozen_metric=None):
        self.stage=stage; self.layout=Layout(stage); self.anchor=anchor
        self.frozen_metric=None if frozen_metric is None else tt(frozen_metric)
        self.odd=np.arange(1,2*stage.nm,2)
        self.even=np.arange(0,2*stage.nm+1,2)
        self.pind=np.arange(3,stage.nm+1,2)
        self.kind=np.arange(2,stage.nm+1,2)
        self.tind=np.arange(1,stage.nm+1,2)
        self.nband=1 << int(math.ceil(math.log2(max(512,16*stage.nm+64))))
        self.cfreq=np.arange(1,4*stage.nm+2)
        self.vband=np.arange(self.nband)*2*math.pi/self.nband
        self._vcache={}; self._ucache={}
        self._c_cos=tt(np.cos(self.vband[:,None]*self.cfreq))
        self._c_sin=tt(np.sin(self.vband[:,None]*self.cfreq))
    def fields(self,x):
        d=self.layout.split(x)
        if self.frozen_metric is not None:
            d=dict(d); d["metric"]=self.frozen_metric
        return d
    def vcontext(self,v):
        v=np.asarray(v,float); key=v.tobytes()
        if key in self._vcache: return self._vcache[key]
        pp,kk=anchor_banks(v)
        om=2*(2*np.arange(len(self.anchor["coeff"]))+1)
        th=np.stack([trig(v,om,k)@self.anchor["coeff"] for k in range(5)])
        c={"v":tt(v),"p0":tt(pp),"k0":tt(kk),"th0":tt(th)}
        for name,inds in (("p",self.pind),("k",self.kind),("theta",self.tind)):
            maxder=4 if name=="theta" else 3
            c[name]=[tt(trig(v,2*inds,k)) for k in range(maxder+1)]
        c["n"]=[tt(np.stack((np.cos(v+k*math.pi/2),
                            np.sin(v+k*math.pi/2),
                            np.zeros_like(v)),axis=-1)/math.factorial(k))
                for k in range(4)]
        c["T"]=[tt(np.stack((-np.sin(v+k*math.pi/2),
                             np.cos(v+k*math.pi/2),
                             np.zeros_like(v)),axis=-1)/math.factorial(k))
                for k in range(4)]
        c["first"]=[tt(trig(v,[2],k)[:,0]) for k in range(4)]
        c["Ccos"]=[tt(trig(v,self.cfreq,k,"cos")) for k in range(4)]
        c["Csin"]=[tt(trig(v,self.cfreq,k,"sin")) for k in range(4)]
        self._vcache[key]=c
        return c
    def ucontext(self,u):
        u=np.asarray(u,float); key=u.tobytes()
        if key in self._ucache: return self._ucache[key]
        xi=1-u**4; xiu=-4*u**3
        cb,cbu=mouth_cut(u); co,cou=outer_cut(u); ci,ciu=inner_cut(u)
        # A rational saturation keeps the true cubic mouth zero well scaled.
        z=(u/.2)**3
        hh=z/(1+z); hhu=3*u**2/(.2**3*(1+z)**2)
        oo=co*hh; oou=cou*hh+co*hhu
        C=cheb_matrix(2*u-1,self.stage.nr)
        Cu=cheb_matrix(2*u-1,self.stage.nr,1,2.)
        out=oo[:,None]*C
        outu=oou[:,None]*C+oo[:,None]*Cu
        def radial(modes,which):
            r=[]; ru=[]; n=self.stage.nr//2
            for m in modes:
                power=max(int(m),3 if which=="xy" else 4)
                # power-m is a nonnegative even integer in this symmetry class.
                cols=[]; dcols=[]
                for j in range(n+1):
                    P=eval_jacobi(j,0,power,2*xi*xi-1)
                    Pd=np.zeros_like(xi) if j==0 else (
                        2*(j+power+1)*xi*
                        eval_jacobi(j-1,1,power+1,2*xi*xi-1))
                    val=xi**power*P
                    dx=power*xi**(power-1)*P+xi**power*Pd
                    cols.append(ci*val)
                    dcols.append(ciu*val+ci*dx*xiu)
                r.append(np.stack(cols,axis=1)); ru.append(np.stack(dcols,axis=1))
            return tt(np.stack(r,axis=2)),tt(np.stack(ru,axis=2))
        ri,riu=radial(self.odd,"xy")
        rz,rzu=radial(self.even,"z")
        # Outside the cutoff the bump and its derivative are identically zero.
        # Evaluate the polynomial only on its material support and combine
        # log(b) with A before taking the exponential.
        active=u<METRIC_CUT
        metricB=np.zeros((len(u),METRIC_DEGREE))
        metricBu=np.zeros_like(metricB)
        metricB[active]=cheb_matrix(2*u[active]/METRIC_CUT-1,METRIC_DEGREE-1)
        metricBu[active]=cheb_matrix(2*u[active]/METRIC_CUT-1,METRIC_DEGREE-1,1,2/METRIC_CUT)
        logb=np.zeros_like(u); dlogb=np.zeros_like(u)
        den=METRIC_CUT**2-u[active]**2
        logb[active]=-u[active]**2/den
        dlogb[active]=-2*u[active]*METRIC_CUT**2/den**2
        c={k:tt(a) for k,a in {
            "u":u,"xi":xi,"xiu":xiu,"f":F0*xi,"fu":F0*xiu,
            "fuu":-12*F0*u*u,"cb":cb,"cbu":cbu,"ci":ci,"ciu":ciu,
            "out":out,"outu":outu,"metricB":metricB,"metricBu":metricBu,
            "metric_active":active,"logb":logb,"dlogb":dlogb}.items()}
        c.update({"ri":ri,"riu":riu,"rz":rz,"rzu":rzu})
        self._ucache[key]=c
        return c
    def metric(self,d,uc):
        m=d["metric"]; u=uc["u"]; f=uc["f"]; fu=uc["fu"]
        kap=torch.exp(m[1])
        pol=uc["metricB"]@m[2:]
        polu=uc["metricBu"]@m[2:]
        av=m[0]+u*u*pol
        avu=2*u*pol+u*u*polu
        active=uc["metric_active"]>0
        zero=torch.zeros_like(av)
        logex=torch.where(active,uc["logb"]+av,zero)
        ex=torch.where(active,F0*torch.exp(logex),zero)
        exu=ex*torch.where(active,uc["dlogb"]+avu,zero)
        sq=torch.sqrt(1+kap*kap*f*f)
        alpha=-fu*sq+ex
        alphau=-uc["fuu"]*sq-fu*(kap*kap*f*fu/sq)+exu
        return alpha,alphau,kap,F0*torch.exp(m[0])
    def bank_core(self,d,vc,t):
        tb=tt(time_basis(t,self.stage.nt)); bv=tb[:,1:]
        ts=tt(np.asarray(t))[:,None]
        p=[]; k=[]; theta=[]
        for j in range(4):
            pj=vc["p0"][j][:,None]+vc["p"][j]@d["p"]@bv.T
            pj=pj-MOVIE_WINDOW*self.anchor["ap"]*vc["first"][j][:,None]*ts.T
            kj=vc["k0"][j][:,None]+vc["k"][j]@d["k"]@bv.T
            p.append(pj); k.append(kj)
        for j in range(5):
            theta.append(vc["th0"][j][:,None]+vc["theta"][j]@d["theta"]@bv.T)
        tj=[theta[j]/math.factorial(j) for j in range(4)]
        Z=[-theta[j+1]/math.factorial(j) for j in range(4)]
        one=[torch.ones_like(Z[0])]+[torch.zeros_like(Z[0]) for _ in range(3)]
        zz=jet_mul(Z,Z)
        ell=jet_sqrt([one[j]-zz[j] for j in range(4)])
        st,ct=jet_sincos(tj)
        P=[]; Y=[]; X=[]
        ez=torch.tensor([0.,0.,1.],dtype=DT)
        for j in range(4):
            P.append(-sum(Z[l][...,None]*vc["n"][j-l][:,None,:]
                          for l in range(j+1))+ell[j][...,None]*ez)
        for j in range(4):
            Y.append(sum(ct[l][...,None]*vc["T"][j-l][:,None,:]+
                         st[l][...,None]*P[j-l] for l in range(j+1)))
            X.append(sum(-st[l][...,None]*vc["T"][j-l][:,None,:]+
                         ct[l][...,None]*P[j-l] for l in range(j+1)))
        pj=[p[j]/math.factorial(j) for j in range(4)]
        R=[X[j]+sum(pj[l][...,None]*Y[j-l] for l in range(j+1))
           for j in range(4)]
        return {"p":p,"k":k,"theta":theta,
                "Y":Y,"X":X,
                "R":[R[j]*math.factorial(j) for j in range(4)]}
    def band(self,d,v,t):
        vc=self.vcontext(v)
        core=self.bank_core(d,vc,t)
        qc=self.bank_core(d,self.vcontext(self.vband),t)
        vel=F0*(1+qc["k"][1])[...,None]*qc["Y"][0]
        cs=torch.einsum("bn,btc->ntc",self._c_cos,vel)*(2/self.nband)
        sn=torch.einsum("bn,btc->ntc",self._c_sin,vel)*(2/self.nband)
        n=tt(self.cfreq)[:,None]
        odd=tt((self.cfreq%2)==1)[:,None]
        even2=tt((self.cfreq%4)==2)[:,None]
        s=tt(np.sin(math.pi*self.cfreq/2))[:,None]
        ax=(-sn[:,:,0]+s*cs[:,:,1])/(2*n)*odd
        dz=-sn[:,:,2]/n*even2
        zero=torch.zeros_like(ax)
        Ccos=torch.stack((ax,zero,dz),dim=-1)
        Csin=torch.stack((zero,s*ax,zero),dim=-1)
        C=[torch.einsum("vn,ntc->vtc",vc["Ccos"][j],Ccos)+
           torch.einsum("vn,ntc->vtc",vc["Csin"][j],Csin) for j in range(4)]
        R=core["R"]; p=core["p"]; k=core["k"]
        q1=vc["v"][:,None]+k[0]+L_BAND*p[0]/(2*F0)
        dq=1+k[1]+L_BAND*p[1]/(2*F0)
        dqq=k[2]+L_BAND*p[2]/(2*F0)
        dqqq=k[3]+L_BAND*p[3]/(2*F0)
        # Guards are for trial steps only. A valid candidate must never activate one.
        ds=torch.clamp(dq,min=.05)
        uw=-p[0]/(F0*ds)
        uwv=-(p[1]*ds-p[0]*dqq)/(F0*ds*ds)
        B=2*p[1]*uw/F0+dqq*uw*uw
        uww=-B/ds
        Bv=2*(p[2]*uw+p[1]*uwv)/F0+dqqq*uw*uw+2*dqq*uw*uwv
        uwwv=-Bv/ds+B*dqq/(ds*ds)
        G=[C[j]+L_BAND*R[j]/2 for j in range(4)]
        Fw=R[0]+G[1]*uw[...,None]
        Fwv=R[1]+G[2]*uw[...,None]+G[1]*uwv[...,None]
        Fww=2*R[1]*uw[...,None]+G[2]*(uw*uw)[...,None]+G[1]*uww[...,None]
        Fwwv=(2*R[2]*uw[...,None]+2*R[1]*uwv[...,None]+
              G[3]*(uw*uw)[...,None]+2*G[2]*(uw*uwv)[...,None]+
              G[2]*uww[...,None]+G[1]*uwwv[...,None])
        core.update({"C":C,"Ccos":Ccos,"Csin":Csin,"q1":q1,"dq":dq,
                     "dqq":dqq,"G":G,"Fw":Fw,"Fwv":Fwv,"Fww":Fww,"Fwwv":Fwwv})
        return core
    @staticmethod
    def phase(c,tb):
        return torch.einsum("...j,tj->...t",c,tb)
    def cap(self,x,u,v,t,include_position=True):
        d=self.fields(x); uc=self.ucontext(u); bd=self.band(d,v,t)
        tb=tt(time_basis(t,self.stage.nt))
        alpha,alphau,kap,alpha0=self.metric(d,uc)
        U=uc["u"][:,None,None,None]
        cb=uc["cb"][:,None,None,None]; cbu=uc["cbu"][:,None,None,None]
        g=bd["G"][0][None,...]; gv=bd["G"][1][None,...]
        w=alpha0*bd["Fw"][None,...]; wv=alpha0*bd["Fwv"][None,...]
        ww=alpha0*alpha0*bd["Fww"][None,...]
        wwv=alpha0*alpha0*bd["Fwwv"][None,...]
        H=g+U*w+.5*U*U*ww
        Hu=w+U*ww
        Hv=gv+U*wv+.5*U*U*wwv
        F=cb*H; Fu=cbu*H+cb*Hu; Fv=cb*Hv
        vv=tt(np.asarray(v))
        co=torch.cos(vv[:,None]*tt(self.odd)[None,:])
        so=torch.sin(vv[:,None]*tt(self.odd)[None,:])
        ce=torch.cos(vv[:,None]*tt(self.even)[None,:])
        cot=-torch.sin(vv[:,None]*tt(self.odd)[None,:])*tt(self.odd)[None,:]
        sot=torch.cos(vv[:,None]*tt(self.odd)[None,:])*tt(self.odd)[None,:]
        cet=-torch.sin(vv[:,None]*tt(self.even)[None,:])*tt(self.even)[None,:]
        outval=[]; outu=[]; outv=[]
        for key,ang,angv in (("outer_x",co,cot),("outer_y",so,sot),("outer_z",ce,cet)):
            coeff=self.phase(d[key],tb)
            outval.append(torch.einsum("ur,rmt,vm->uvt",uc["out"],coeff,ang))
            outu.append(torch.einsum("ur,rmt,vm->uvt",uc["outu"],coeff,ang))
            outv.append(torch.einsum("ur,rmt,vm->uvt",uc["out"],coeff,angv))
        F=F+torch.stack(outval,dim=-1)
        Fu=Fu+torch.stack(outu,dim=-1)
        Fv=Fv+torch.stack(outv,dim=-1)
        q=bd["q1"]; dq=bd["dq"]
        f=uc["f"][:,None,None]; fu=uc["fu"][:,None,None]
        eta=self.phase(d["eta"],tb)
        z0=self.phase(d["pole_z"],tb)
        cetap=torch.sqrt(1+eta*eta)
        cp=torch.cos(q); sp=torch.sin(q)
        shape=cetap[None,:]-eta[None,:]*torch.cos(2*q)
        P=torch.stack((f*cp[None,...],f*sp[None,...],
                       z0[None,None,:]-.5*kap*f*f*shape[None,...]),dim=-1)
        Pu=torch.stack((fu*cp[None,...],fu*sp[None,...],
                        -kap*f*fu*shape[None,...]),dim=-1)
        Pv=torch.stack((-f*sp[None,...]*dq[None,...],
                         f*cp[None,...]*dq[None,...],
                        -kap*f*f*eta[None,None,:]*torch.sin(2*q)[None,...]*dq[None,...]),dim=-1)
        ci=uc["ci"][:,None,None,None]; ciu=uc["ciu"][:,None,None,None]
        F=F+ci*P; Fu=Fu+ciu*P+ci*Pu; Fv=Fv+ci*Pv
        inv=[]; inu=[]; invv=[]
        for key,modes,which in (("inner_x",self.odd,"cos"),
                                ("inner_y",self.odd,"sin"),
                                ("inner_z",self.even,"cos")):
            mm=tt(modes)[None,None,:]
            aq=q[...,None]*mm
            if which=="cos":
                ang=torch.cos(aq); av=-torch.sin(aq)*mm*dq[...,None]
            else:
                ang=torch.sin(aq); av=torch.cos(aq)*mm*dq[...,None]
            coeff=self.phase(d[key],tb)
            rv,ru=(uc["rz"],uc["rzu"]) if key=="inner_z" else (uc["ri"],uc["riu"])
            inv.append(torch.einsum("urm,rmt,vtm->uvt",rv,coeff,ang))
            inu.append(torch.einsum("urm,rmt,vtm->uvt",ru,coeff,ang))
            invv.append(torch.einsum("urm,rmt,vtm->uvt",rv,coeff,av))
        F=F+torch.stack(inv,dim=-1)
        Fu=Fu+torch.stack(inu,dim=-1)
        Fv=Fv+torch.stack(invv,dim=-1)
        den=uc["f"][:,None,None]*bd["dq"][None,...]
        # The optimization grid has neither polar endpoint nor f=0.
        g11=torch.sum(Fu*Fu,dim=-1)/alpha[:,None,None]**2-1
        g12=torch.sum(Fu*Fv,dim=-1)/(alpha[:,None,None]*den)
        g22=torch.sum(Fv*Fv,dim=-1)/(den*den)-1
        return {"F":F,"Fu":Fu,"Fv":Fv,"gram":(g11,g12,g22),
                "alpha":alpha,"alphau":alphau,"kappa":kap,"alpha0":alpha0,
                "eta":eta,"pole_z":z0,"band":bd,"d":d}
    def band_gram(self,bd,w):
        w=tt(np.asarray(w))
        a=w[:,None,None,None]-L_BAND/2
        V=bd["C"][1][None,...]+a*bd["R"][1][None,...]
        D=1+bd["k"][1][None,...]+(w[:,None,None]-L_BAND/2)*bd["p"][1][None,...]/F0
        Fq=V/D[...,None]
        Fw=bd["R"][0][None,...]-(bd["p"][0][None,...]/F0)[...,None]*Fq
        return (torch.sum(Fw*Fw,dim=-1)-1,
                torch.sum(Fw*Fq,dim=-1)/F0,
                torch.sum(Fq*Fq,dim=-1)/F0**2-1)
    @staticmethod
    def balanced_time(r):
        # The base error and the actual fixed-window change are both retained.
        # This is conditioning, not a new amplitude or a relaxed metric target.
        return torch.cat((r[...,:1],(r[...,1:]-r[...,:1])/MOVIE_WINDOW),dim=-1)
    def residual(self,x,grid):
        ncap=len(grid["u"])*len(grid["v"])*len(grid["t"])
        return self.residual_block(x,grid,ncap,True)
    def residual_block(self,x,grid,full_cap_count,include_common):
        """One exact block of the full objective; global weights are unchanged."""
        c=self.cap(x,grid["u"],grid["v"],grid["t"])
        pieces=[]
        for g in c["gram"]:
            z=self.balanced_time(g)
            pieces.append(z.reshape(-1)/math.sqrt(full_cap_count))
        radius=torch.linalg.vector_norm(c["F"],dim=-1)
        pieces.append(torch.relu(radius-1.99).reshape(-1)/math.sqrt(full_cap_count))
        vertical=c["Fu"][...,2]/c["alpha"][:,None,None]
        pieces.append(torch.relu(-vertical).reshape(-1)/math.sqrt(full_cap_count))
        if include_common:
            bg=self.band_gram(c["band"],grid["w"])
            for g in bg:
                z=self.balanced_time(g)
                pieces.append(z.reshape(-1)/math.sqrt(z.numel()))
            bd=c["band"]
            for z in (torch.relu(.12-(1+bd["k"][1]-L_BAND*bd["p"][1]/(2*F0))),
                      torch.relu(.12-bd["dq"]),
                      torch.relu(torch.abs(bd["theta"][1])-.94)):
                pieces.append(10*z.reshape(-1)/math.sqrt(z.numel()))
            # Zero-cost inequalities do not impose a physical Gram error floor.
            kap=c["kappa"]
            pieces.append(torch.stack((torch.relu(.025-kap),torch.relu(kap-2.35))))
            pieces.append(torch.relu(torch.abs(c["pole_z"])-1.99).reshape(-1))
            pole_curv=kap*(torch.sqrt(1+c["eta"]**2)+torch.abs(c["eta"]))
            pieces.append(torch.relu(pole_curv-2.40).reshape(-1))
        return torch.cat(pieces)
    def physical_summary(self,x,grid):
        with torch.no_grad():
            c=self.cap(tt(x),grid["u"],grid["v"],grid["t"])
            bg=self.band_gram(c["band"],grid["w"])
            bd=c["band"]
            gc=[float(torch.max(torch.abs(g))) for g in c["gram"]]
            gb=[float(torch.max(torch.abs(g))) for g in bg]
            d0=1+bd["k"][1]-L_BAND*bd["p"][1]/(2*F0)
            rr=bd["theta"][2]-(1-bd["theta"][1]**2)*(
                bd["p"][0]*torch.cos(bd["theta"][0])-torch.sin(bd["theta"][0]))/(
                torch.cos(bd["theta"][0])+bd["p"][0]*torch.sin(bd["theta"][0]))
            return {
                "cap_gram_max":gc,"band_gram_max":gb,
                "max_gram":max(gc+gb),
                "max_cap_radius":float(torch.max(torch.linalg.vector_norm(c["F"],dim=-1))),
                "min_cap_vertical_speed":float(torch.min(c["Fu"][...,2]/c["alpha"][:,None,None])),
                "max_pole_curvature":float(torch.max(c["kappa"]*(torch.sqrt(1+c["eta"]**2)+torch.abs(c["eta"])))),
                "min_q0_prime":float(torch.min(d0)),
                "min_q1_prime":float(torch.min(bd["dq"])),
                "max_abs_theta_prime":float(torch.max(torch.abs(bd["theta"][1]))),
                "actual_band_ode_max":float(torch.max(torch.abs(rr))),
                "kappa":float(c["kappa"]),
                "pole_eta_range":[float(torch.min(c["eta"])),float(torch.max(c["eta"]))],
                "pole_height_range":[float(torch.min(c["pole_z"])),float(torch.max(c["pole_z"]))],
                "metric_hash":sha_json(metric_descriptor(self.fields(tt(x))["metric"].detach().numpy())),
                "continuous_certificate":False,
            }

def solve_grid(stage,holdout=False):
    nr=(2*stage.nr+5)*(2 if holdout else 1)
    u=(1-np.cos(math.pi*(np.arange(nr)+.5)/nr))/2
    nv=(4*stage.nm+8)*(2 if holdout else 1)
    v=(np.arange(nv)+(0.314159 if holdout else 0.0))*2*math.pi/nv
    nt=2*stage.nt+5+(4 if holdout else 0)
    t=(1-np.cos(math.pi*np.arange(nt)/(nt-1)))/2
    w=np.linspace(0,L_BAND,17 if holdout else 9)
    return {"u":u,"v":v,"t":t,"w":w}

def preconditioner(layout):
    p=np.ones(layout.size)
    for key in layout.entries:
        shape=layout.shapes[key]
        a=np.ones(shape)
        if key.startswith("outer") or key.startswith("inner"):
            rr=np.arange(shape[0])[:,None,None]
            mm=np.arange(shape[1])[None,:,None]
            a=1/(1+rr+2*mm)
            a=np.broadcast_to(a,shape).copy()
        elif key in ("p","k","theta"):
            mm=(np.arange(shape[0])+1)[:,None]
            a=np.broadcast_to(1/(1+4*mm**2),shape).copy()
        elif key=="metric":
            a[2:]=1/(1+np.arange(shape[0]-2))
        p[layout.slices[key]]=a.reshape(-1)
    return p

def prolong(old_layout,old_x,new_layout):
    a=old_layout.split(np.asarray(old_x)); b=new_layout.zeros()
    for key in b:
        old=np.asarray(a[key]); new=b[key]
        sl=tuple(slice(0,min(j,k)) for j,k in zip(old.shape,new.shape))
        new[sl]=old[sl]
    return new_layout.pack(b)

def seed_state(geometry,seed):
    d=geometry.layout.zeros()
    d["metric"]=seed_metric(seed)
    d["pole_z"][0]=1.60
    d["eta"][0]=0.
    # This is only a finite initial world guess; it is not called an isometry.
    # Fitting the complete outer and inner basis is inside the full Run157 input.
    nr=geometry.stage.nr; nm=geometry.stage.nm
    u=(1-np.cos(math.pi*(np.arange(4*nr+32)+.5)/(4*nr+32)))/2
    uc=geometry.ucontext(u)
    C=np.asarray(uc["out"])
    ci=np.asarray(uc["ci"])
    cb=np.asarray(uc["cb"])
    r=F0*(1-u**4)
    kap=DESIGN_SEEDS[int(seed)][1]
    ztarget=L_BAND/2+.68*np.sin(math.pi*u/2)
    # Round outer-reference fit supplies all three coordinates. The actual
    # nonround mouth and its true derivatives are already hard wired in H.
    xtarget=r
    zbase=ci*(d["pole_z"][0]-.5*kap*r*r)
    xbase=ci*r
    xrhs=xtarget-xbase-cb*F0
    zrhs=ztarget-zbase-cb*(L_BAND/2+F0*u)
    cx=np.linalg.lstsq(C,xrhs,rcond=1e-12)[0]
    cz=np.linalg.lstsq(C,zrhs,rcond=1e-12)[0]
    d["outer_x"][:,0,0]=cx
    d["outer_y"][:,0,0]=cx
    d["outer_z"][:,0,0]=cz
    return geometry.layout.pack(d)
