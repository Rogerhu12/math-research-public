#!/usr/bin/env python3
"""Run158: two exact spindle cores and a common-metric world shoulder.

This module defines the complete original input. It runs no search on import.
All scientific execution belongs in the full public Actions contract.
Every finite coefficient vector defines a closed C2 world map, including the
actual two-jet seams. Immersion, embedding, metric error and reach remain gates.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from functools import lru_cache
import hashlib
import json
import math
import numpy as np
from numpy.polynomial import chebyshev as CH
from numpy.polynomial import polynomial as PO
from scipy.special import ellipeinc
import torch

torch.set_default_dtype(torch.float64)
DT=torch.float64
A0=27.0/40.0
R_CORE=23.0/20.0
MOVIE_WINDOW=1.0/4096.0
F_RIM=math.sin(R_CORE)
COT_RIM=math.cos(R_CORE)/F_RIM
METRIC_COUNT=25
A_WORLD=np.array([[-1.,0.,0.],[0.,0.,1.],[0.,-1.,0.]])
DESIGN_SEEDS=[(w,c,p) for w in (.55,.85) for c in (.12,.24,.36)
              for p in (.10,.28)]
LIMITS={"min_length":.25,"max_length":1.25,
        "min_radius":.45,"max_radius":1.45,
        "min_center":.095,"max_center":.42,
        "max_world_radius":1.30,"min_normalized_area":.75,
        "max_operator_curvature":3.80}

@dataclass(frozen=True)
class Stage:
    name:str
    nr:int
    nm:int
    nt:int
    outer_steps:int
    krylov_steps:int
    metric_free:bool

STAGES=(
    Stage("D1",12,12,3,96,64,True),
    Stage("D2",24,24,4,128,96,True),
    Stage("D3",40,40,5,160,128,True),
    Stage("F1",56,56,6,160,160,False),
    Stage("F2",72,72,7,192,192,False),
    Stage("F3",88,88,8,224,224,False),
)

def manifest():
    return {"run":158,"schema":"run158-original-spindle-input-v1",
        "input":{"a0":[27,40],"core_radius":[23,20],
                 "movie_window":[1,4096],
                 "material_clock":"pi/2 times the fixed smooth step at 4*T",
                 "metric_coefficients":METRIC_COUNT+1,
                 "world_symmetry":"A(x,y,z)=(-x,z,-y), material quarter shift",
                 "lower_core":"(-c(T)-S_x,S_y,-S_z)",
                 "upper_core":"A lower_core(s,q-pi/2)"},
        "stages":[asdict(s) for s in STAGES],
        "design_seeds":[list(x) for x in DESIGN_SEEDS],
        "limits":LIMITS,"line_search_trials":10,
        "residual_radial_block":24,"worker_outer_steps":32,
        "freeze":"once after all twelve complete D3 outputs",
        "anchor":"analytic EllipticE and analytic jets; no theta ODE",
        "audit_scope":"full declared sampled world checks; continuous certificate is false"}

def canonical_json(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)

def sha_json(obj):
    return hashlib.sha256(canonical_json(obj).encode()).hexdigest()

def tt(x):
    return torch.as_tensor(np.asarray(x,dtype=np.float64),dtype=DT)

def smooth_rise(x):
    x=np.asarray(x,float)
    out=np.zeros_like(x); out[x>=1]=1.
    take=(x>0)&(x<1)
    y=x[take]; z=-1/y+1/(1-y)
    v=np.empty_like(z); pos=z>=0
    v[pos]=1/(1+np.exp(-z[pos]))
    ex=np.exp(z[~pos]); v[~pos]=ex/(1+ex)
    out[take]=v
    return out

def material_clock(t):
    return (math.pi/2)*smooth_rise(4*np.asarray(t,float))

def time_basis(t,nt):
    t=np.asarray(t,float); b=np.empty((len(t),nt+1))
    b[:,0]=1.
    b[:,1:]=MOVIE_WINDOW*t[:,None]*CH.chebvander(2*t-1,nt-1)
    return b

def cheb_matrix(x,n,derivative=0,chain=1.):
    x=np.asarray(x,float); ans=np.empty((x.size,n+1))
    for j in range(n+1):
        c=np.zeros(n+1); c[j]=1.
        ans[:,j]=CH.chebval(x,CH.chebder(c,m=derivative))*chain**derivative
    return ans

def radial_basis(u,n):
    """P_j=u^3[T_j-d_j/d_(j+1) T_(j+1)], P'_j(1)=0.
    The minus basis is (1-u)P_j; its value and second derivative vanish at 1.
    Both bases have a true zero of order at least three at the core seam.
    """
    u=np.asarray(u,float)
    T=[cheb_matrix(2*u-1,n+1,k,2.) for k in range(3)]
    j=np.arange(n+1); ratio=(3+2*j*j)/(3+2*(j+1)**2)
    V=[a[:,:-1]-a[:,1:]*ratio for a in T]
    plus=[u[:,None]**3*V[0],
          3*u[:,None]**2*V[0]+u[:,None]**3*V[1],
          6*u[:,None]*V[0]+6*u[:,None]**2*V[1]+u[:,None]**3*V[2]]
    minus=[(1-u[:,None])*plus[0],
           (1-u[:,None])*plus[1]-plus[0],
           (1-u[:,None])*plus[2]-2*plus[1]]
    return plus,minus

# Bivariate Taylor algebra. Entry (i,j) is the coefficient of ds^i*dq^j,
# with 0<=i,j<=2. Composition uses total order four, so all seam jets,
# including F_ssqq, are derivatives of the same analytic world formula.
def jc(v):
    v=np.asarray(v,float)
    z=[np.zeros_like(v) for _ in range(9)]; z[0]=v
    return z

def jadd(a,b):
    return [x+y for x,y in zip(a,b)]

def jscale(a,b):
    return [x*b for x in a]

def jmul(a,b):
    out=[]
    for i in range(3):
        for j in range(3):
            out.append(sum(a[k*3+l]*b[(i-k)*3+j-l]
                           for k in range(i+1) for l in range(j+1)))
    return out

def jcompose(a,coef):
    h=list(a); h[0]=np.zeros_like(a[0])
    p=jc(np.ones_like(a[0])); out=jc(coef[0])
    for n in range(1,5):
        p=jmul(p,h); out=jadd(out,jscale(p,coef[n]))
    return out

def jpower(a,p):
    base=a[0]; co=[]; binom=1.
    for n in range(5):
        if n: binom*= (p-(n-1))/n
        co.append(binom*base**(p-n))
    return jcompose(a,co)

def jsin(a):
    return jcompose(a,[np.sin(a[0]+n*math.pi/2)/math.factorial(n)
                       for n in range(5)])

def jcos(a):
    return jcompose(a,[np.cos(a[0]+n*math.pi/2)/math.factorial(n)
                       for n in range(5)])

def jatan(a):
    z=a[0]; den=1+z*z; g=[]
    for n in range(4):
        if n==0: g.append(1/den)
        else: g.append(-(2*z*g[n-1]+(g[n-2] if n>=2 else 0))/den)
    return jcompose(a,[np.arctan(z)]+[g[n-1]/n for n in range(1,5)])

def upoly_mul(a,b,n):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n+1)]

def upoly_power(a,p,n):
    one=np.ones_like(a[0]); zero=np.zeros_like(a[0])
    delta=[zero]+[a[j]/a[0] for j in range(1,n+1)]
    power=[one]+[zero for _ in range(n)]
    out=[one]+[zero for _ in range(n)]
    binom=1.
    for k in range(1,n+1):
        power=upoly_mul(power,delta,n); binom*=(p-(k-1))/k
        out=[out[j]+binom*power[j] for j in range(n+1)]
    return [v*a[0]**p for v in out]

def jellipe_of_sine(z,a):
    """J(z)=E(asin(z)|a^2); its derivative is sqrt(1-a^2*z^2)/sqrt(1-z^2)."""
    v=z[0]; zero=np.zeros_like(v)
    ep=[1-a*a*v*v,-2*a*a*v,-a*a+zero,zero]
    dp=[1-v*v,-2*v,-np.ones_like(v),zero]
    g=upoly_mul(upoly_power(ep,.5,3),upoly_power(dp,-.5,3),3)
    co=[ellipeinc(np.arcsin(v),a*a)]+[g[n-1]/n for n in range(1,5)]
    return jcompose(z,co)

def core_jets(s,q,t):
    """Lower-core jets before the translation -c(T)e_x.

    The exact analytic surface is evaluated, with numerical rounding only.
    No sampled normals or differentiated quadrature stand in for its jets.
    """
    s=np.asarray(s,float); q=np.asarray(q,float); t=np.asarray(t,float)
    shape=(len(s),len(q),len(t))
    ss=np.broadcast_to(s[:,None,None],shape)
    qq=np.broadcast_to(q[None,:,None],shape)
    a=np.broadcast_to((A0+MOVIE_WINDOW*t)[None,None,:],shape)
    sj=jc(ss); sj[3]=np.ones(shape)
    qj=jc(qq); qj[1]=np.ones(shape)
    sn,cs=jsin(sj),jcos(sj)
    z=jmul(sn,jsin(qj))
    y=jmul(sn,jcos(qj))
    d=jpower(jadd(jc(np.ones(shape)),jscale(jmul(z,z),-1.)),.5)
    phi=jatan(jmul(y,jpower(cs,-1.)))
    angle=jscale(phi,1/a)
    xx=jscale(jmul(d,jcos(angle)),-a)
    yy=jscale(jmul(d,jsin(angle)),a)
    zz=jscale(jellipe_of_sine(z,a),-1.)
    return {(i,j):np.stack((xx[3*i+j],yy[3*i+j],zz[3*i+j]),axis=-1)
                       *math.factorial(i)*math.factorial(j)
            for i in range(3) for j in range(3)}

def metric_descriptor(m):
    return {"definition":"core ds^2+sin(s)^2dq^2; two reflected shoulders W^2du^2+f(u)^2dq^2",
        "a0":[27,40],"core_radius":[23,20],"movie_window":[1,4096],
        "W":"exp(m[0])",
        "log_f":"log(sin R)+a1*u+a2*u^2-(a1+2*a2)*u^3*(u-1)+sum m[j+1]*P_j",
        "a1":"W*cot R","a2":"-W^2/(2*sin(R)^2)",
        "P_j":"u^3*(T_j(2*u-1)-(3+2*j^2)/(3+2*(j+1)^2)*T_(j+1)(2*u-1))",
        "coeff_hex":[float(v).hex() for v in np.asarray(m,float)],
        "count":METRIC_COUNT+1,
        "midpoint":"f_u(1)=0; reflected common metric",
        "input_rule":"the complete metric descriptor and W freeze once"}

class Layout:
    def __init__(self,stage):
        self.stage=stage; self.entries=[]; self.slices={}; self.shapes={}
        shapes={"metric":(METRIC_COUNT+1,),"center":(stage.nt+1,),
                "world_x":(stage.nr+1,stage.nm+1,stage.nt+1),
                "world_plus":(stage.nr+1,stage.nm,stage.nt+1),
                "world_minus":(stage.nr+1,stage.nm,stage.nt+1)}
        n=0
        for key,shape in shapes.items():
            size=int(np.prod(shape)); self.entries.append(key)
            self.slices[key]=slice(n,n+size); self.shapes[key]=shape; n+=size
        self.size=n
    def split(self,x):
        return {k:x[self.slices[k]].reshape(self.shapes[k]) for k in self.entries}
    def zeros(self):
        return {k:np.zeros(v) for k,v in self.shapes.items()}
    def pack(self,d):
        return np.concatenate([np.asarray(d[k],float).reshape(-1) for k in self.entries])

class Geometry:
    def __init__(self,stage,frozen_metric=None):
        self.stage=stage; self.layout=Layout(stage)
        self.frozen_metric=None if frozen_metric is None else tt(frozen_metric)
        self.odd=2*np.arange(stage.nm)+1
        self.even=2*np.arange(stage.nm+1)
        self._anchors={}; self._radial={}; self._angular={}; self._cores={}

    def fields(self,x):
        d=self.layout.split(x)
        if self.frozen_metric is not None:
            d=dict(d); d["metric"]=self.frozen_metric
        return d

    def radial(self,u):
        u=np.asarray(u,float); key=u.tobytes()
        if key in self._radial: return self._radial[key]
        P,M=radial_basis(u,self.stage.nr)
        PM,_=radial_basis(u,METRIC_COUNT-1)
        # Quintic Hermite basis on the WHOLE connector, x=u/2.
        hc=np.array([[1,0,0,-10,15,-6],
                     [0,1,0,-6,8,-3],
                     [0,0,.5,-1.5,1.5,-.5],
                     [0,0,0,10,-15,6],
                     [0,0,0,-4,7,-3],
                     [0,0,0,.5,-1,.5]],float)
        H=[np.stack([PO.polyval(u/2,PO.polyder(row,k))*(.5**k)
                     for row in hc],axis=1) for k in range(3)]
        out={"u":tt(u),"P":[tt(v) for v in P],"M":[tt(v) for v in M],
             "PM":[tt(v) for v in PM],"H":[tt(v) for v in H]}
        self._radial[key]=out
        return out

    def angular(self,q):
        q=np.asarray(q,float); key=q.tobytes()
        if key in self._angular: return self._angular[key]
        def trig(m,kind,k):
            angle=q[:,None]*m[None,:]+k*math.pi/2
            return tt((np.cos(angle) if kind=="cos" else np.sin(angle))*m[None,:]**k)
        out={"x":[trig(self.even,"cos",k) for k in range(3)],
             "y":[trig(self.odd,"cos",k) for k in range(3)],
             "z":[trig(self.odd,"sin",k) for k in range(3)],
             "x_plus":tt((np.arange(self.stage.nm+1)%2)==1),
             "sign":tt(np.sin(math.pi*self.odd/2))}
        self._angular[key]=out
        return out

    def anchors(self,q,t):
        q=np.asarray(q,float); t=np.asarray(t,float)
        key=(q.tobytes(),t.tobytes())
        if key not in self._anchors:
            low=core_jets([R_CORE],q,t)
            high=core_jets([R_CORE],q-math.pi/2,t)
            self._anchors[key]=(
                {(i,j):tt(low[i,j][0]) for i in range(3) for j in range(3)},
                {(i,j):tt(np.einsum("ab,qtb->qta",A_WORLD,high[i,j][0]))
                 for i in range(3) for j in range(3)})
        return self._anchors[key]

    @staticmethod
    def phase(c,tb):
        return torch.einsum("...j,tj->...t",c,tb)

    def metric(self,d,uc):
        m=d["metric"]; u=uc["u"]; W=torch.exp(m[0])
        a1=W*COT_RIM; a2=-W*W/(2*F_RIM*F_RIM)
        h=u**4-u**3; hp=4*u**3-3*u*u; hpp=12*u*u-6*u
        lf=math.log(F_RIM)+a1*u+a2*u*u-(a1+2*a2)*h+uc["PM"][0]@m[1:]
        lfu=a1+2*a2*u-(a1+2*a2)*hp+uc["PM"][1]@m[1:]
        lfuu=2*a2-(a1+2*a2)*hpp+uc["PM"][2]@m[1:]
        f=torch.exp(lf); fu=f*lfu; fuu=f*(lfuu+lfu*lfu)
        return W,f,fu,fuu

    def shoulder(self,x,u,q,t):
        d=self.fields(x); uc=self.radial(u); ac=self.angular(q)
        tb=tt(time_basis(t,self.stage.nt))
        center=self.phase(d["center"],tb)
        W,f,fu,fuu=self.metric(d,uc)
        low,high=self.anchors(q,t)
        ex=torch.tensor([1.,0.,0.],dtype=DT)
        anchor=[]
        for j in range(3):
            a=low[0,j]-(center[None,:,None]*ex if j==0 else 0.)
            b=high[0,j]+(center[None,:,None]*ex if j==0 else 0.)
            anchor.append(torch.stack((a,2*W*low[1,j],4*W*W*low[2,j],
                                        b,-2*W*high[1,j],4*W*W*high[2,j]),dim=0))
        cx=self.phase(d["world_x"],tb)
        cp=self.phase(d["world_plus"],tb)
        cm=self.phase(d["world_minus"],tb)
        xp=ac["x_plus"][None,:,None]
        sign=ac["sign"][None,:,None]
        jets={}
        names={(0,0):"F",(1,0):"Fu",(0,1):"Fq",
               (2,0):"Fuu",(1,1):"Fuq",(0,2):"Fqq"}
        for (i,j),name in names.items():
            base=torch.einsum("uh,hqtc->uqtc",uc["H"][i],anchor[j])
            dx=(torch.einsum("ur,rmt,qm->uqt",uc["P"][i],cx*xp,ac["x"][j])+
                torch.einsum("ur,rmt,qm->uqt",uc["M"][i],cx*(1-xp),ac["x"][j]))
            dy=(torch.einsum("ur,rmt,qm->uqt",uc["P"][i],cp,ac["y"][j])+
                torch.einsum("ur,rmt,qm->uqt",uc["M"][i],cm,ac["y"][j]))
            dz=(-torch.einsum("ur,rmt,qm->uqt",uc["P"][i],cp*sign,ac["z"][j])+
                 torch.einsum("ur,rmt,qm->uqt",uc["M"][i],cm*sign,ac["z"][j]))
            jets[name]=base+torch.stack((dx,dy,dz),dim=-1)
        F,Fu,Fq=jets["F"],jets["Fu"],jets["Fq"]
        gram=(torch.sum(Fu*Fu,dim=-1)/(W*W)-1,
              torch.sum(Fu*Fq,dim=-1)/(W*f[:,None,None]),
              torch.sum(Fq*Fq,dim=-1)/(f[:,None,None]**2)-1)
        cross=torch.linalg.cross(Fu,Fq,dim=-1)
        area2=torch.sum(cross*cross,dim=-1)
        guarded=torch.clamp(area2,min=1e-24)
        N=cross/torch.sqrt(guarded)[...,None]
        ge=torch.sum(Fu*Fu,dim=-1); gf=torch.sum(Fu*Fq,dim=-1)
        gg=torch.sum(Fq*Fq,dim=-1)
        he=torch.sum(jets["Fuu"]*N,dim=-1)
        hf=torch.sum(jets["Fuq"]*N,dim=-1)
        hg=torch.sum(jets["Fqq"]*N,dim=-1)
        trace=(gg*he-2*gf*hf+ge*hg)/guarded
        kg=(he*hg-hf*hf)/guarded
        disc=torch.clamp(trace*trace-4*kg,min=0.)
        op=(torch.abs(trace)+torch.sqrt(disc))/2
        # Smooth upper approximation only in the optimization penalty.
        # The unmodified operator norm is retained for physical gate reports.
        pressure=(torch.sqrt(trace*trace+1e-12)+torch.sqrt(disc+1e-12))/2
        jets.update({"normal":N,"area2":area2,
            "normalized_area":torch.sqrt(area2)/(W*f[:,None,None]),
            "normalized_area_penalty":torch.sqrt(guarded)/(W*f[:,None,None]),
            "curvature_operator":op,"curvature_penalty_operator":pressure,"actual_gauss":kg,"gram":gram,
            "W":W,"f":f,"fu":fu,"fuu":fuu,"center":center,"d":d})
        return jets

    def core(self,x,s,q,t):
        d=self.fields(x); tb=tt(time_basis(t,self.stage.nt))
        center=self.phase(d["center"],tb)
        ckey=(np.asarray(s,float).tobytes(),np.asarray(q,float).tobytes(),
              np.asarray(t,float).tobytes())
        if ckey not in self._cores:
            self._cores[ckey]=core_jets(s,q,t)
        cj=self._cores[ckey]
        out={}
        for key,pair in {"F":(0,0),"Fs":(1,0),"Fq":(0,1),
                         "Fss":(2,0),"Fsq":(1,1),"Fqq":(0,2)}.items():
            out[key]=tt(cj[pair])
        ex=torch.tensor([1.,0.,0.],dtype=DT)
        out["F"]=out["F"]-center[None,None,:,None]*ex
        f=tt(np.sin(np.asarray(s,float)))[:,None,None]
        # Core grids used here omit the polar coordinate singularity.
        out["gram"]=(torch.sum(out["Fs"]**2,dim=-1)-1,
                     torch.sum(out["Fs"]*out["Fq"],dim=-1)/f,
                     torch.sum(out["Fq"]**2,dim=-1)/(f*f)-1)
        cross=torch.linalg.cross(out["Fs"],out["Fq"],dim=-1)
        out["normal"]=cross/torch.linalg.vector_norm(cross,dim=-1)[...,None]
        aa=tt(A0+MOVIE_WINDOW*np.asarray(t,float))[None,None,:]
        sv=tt(np.sin(np.asarray(s,float)))[:,None,None]*tt(np.sin(np.asarray(q,float)))[None,:,None]
        e=torch.sqrt(1-aa*aa*sv*sv); cv=torch.sqrt(1-sv*sv)
        out["curvature_operator"]=e/(aa*cv)
        out["center"]=center
        return out

    @staticmethod
    def balanced_time(z):
        return torch.cat((z[...,:1],(z[...,1:]-z[...,:1])/MOVIE_WINDOW),dim=-1)

    def residual_block(self,x,grid,full_count,include_common):
        sh=self.shoulder(x,grid["u"],grid["q"],grid["t"])
        pieces=[self.balanced_time(v).reshape(-1)/math.sqrt(full_count)
                for v in sh["gram"]]
        for violation in (
            torch.relu(torch.linalg.vector_norm(sh["F"],dim=-1)-LIMITS["max_world_radius"]),
            torch.relu(LIMITS["min_normalized_area"]-sh["normalized_area_penalty"]),
            torch.relu(sh["curvature_penalty_operator"]-LIMITS["max_operator_curvature"])):
            pieces.append(violation.reshape(-1)/math.sqrt(full_count))
        # These are inequalities on the same frozen metric, not target floors.
        nrad=grid["full_radial_count"]
        for violation in (torch.relu(LIMITS["min_radius"]-sh["f"]),
                          torch.relu(sh["f"]-LIMITS["max_radius"])):
            pieces.append(violation.reshape(-1)/math.sqrt(nrad))
        if include_common:
            co=self.core(x,grid["s"],grid["q"],grid["t"])
            cr=torch.linalg.vector_norm(co["F"],dim=-1)
            pieces.append(torch.relu(cr-LIMITS["max_world_radius"]).reshape(-1)/math.sqrt(cr.numel()))
            for violation in (torch.relu(LIMITS["min_center"]-sh["center"]),
                              torch.relu(sh["center"]-LIMITS["max_center"])):
                pieces.append(violation.reshape(-1)/math.sqrt(violation.numel()))
            pieces.append(torch.stack((torch.relu(LIMITS["min_length"]-sh["W"]),
                                       torch.relu(sh["W"]-LIMITS["max_length"]))))
        return torch.cat(pieces)

    def physical_summary(self,x,grid):
        with torch.no_grad():
            sh=self.shoulder(tt(x),grid["u"],grid["q"],grid["t"])
            co=self.core(tt(x),grid["s"],grid["q"],grid["t"])
            gs=[float(torch.max(torch.abs(v))) for v in sh["gram"]]
            gc=[float(torch.max(torch.abs(v))) for v in co["gram"]]
            return {"shoulder_gram_max":gs,"core_gram_max":gc,"max_gram":max(gs+gc),
                "max_world_radius":max(float(torch.max(torch.linalg.vector_norm(sh["F"],dim=-1))),
                                       float(torch.max(torch.linalg.vector_norm(co["F"],dim=-1)))),
                "min_normalized_area":float(torch.min(sh["normalized_area"])),
                "max_operator_curvature":max(float(torch.max(sh["curvature_operator"])),
                                             float(torch.max(co["curvature_operator"]))),
                "min_radius":float(torch.min(sh["f"])),"max_radius":float(torch.max(sh["f"])),
                "length":float(sh["W"]),
                "min_center":float(torch.min(sh["center"])),"max_center":float(torch.max(sh["center"])),
                "minimum_actual_area_squared":float(torch.min(sh["area2"])),
                "metric_hash":sha_json(metric_descriptor(self.fields(tt(x))["metric"].detach().numpy())),
                "continuous_certificate":False}

def sampled_constraint_report(q):
    raw={
        "minimum_length":LIMITS["min_length"]-q["length"],
        "maximum_length":q["length"]-LIMITS["max_length"],
        "minimum_radius":LIMITS["min_radius"]-q["min_radius"],
        "maximum_radius":q["max_radius"]-LIMITS["max_radius"],
        "minimum_center":LIMITS["min_center"]-q["min_center"],
        "maximum_center":q["max_center"]-LIMITS["max_center"],
        "maximum_world_radius":q["max_world_radius"]-LIMITS["max_world_radius"],
        "minimum_normalized_area":LIMITS["min_normalized_area"]-q["min_normalized_area"],
        "maximum_operator_curvature":q["max_operator_curvature"]-LIMITS["max_operator_curvature"]}
    violations={k:max(0.,float(v)) if math.isfinite(float(v)) else None for k,v in raw.items()}
    finite=all(v is not None for v in violations.values())
    return {"finite":finite,"violations":violations,
            "all_pass":finite and all(v==0. for v in violations.values())}

def merge_quality(a,b):
    if a is None: return b
    a=dict(a)
    for key in ("shoulder_gram_max","core_gram_max"):
        a[key]=[max(x,y) for x,y in zip(a[key],b[key])]
    for key in ("max_gram","max_world_radius","max_operator_curvature","max_radius","max_center"):
        a[key]=max(a[key],b[key])
    for key in ("min_normalized_area","min_radius","min_center","minimum_actual_area_squared"):
        a[key]=min(a[key],b[key])
    for key in ("metric_hash","length"):
        if a[key]!=b[key]: raise RuntimeError("One complete summary changed its metric")
    return a

def solve_grid(stage,holdout=False):
    nr=(2*stage.nr+5)*(2 if holdout else 1)
    u=(1-np.cos(math.pi*(np.arange(nr)+.5)/nr))/2
    nq=(4*stage.nm+8)*(2 if holdout else 1)
    q=(np.arange(nq)+(.314159 if holdout else 0.))*2*math.pi/nq
    nt=2*stage.nt+5+(4 if holdout else 0)
    t=(1-np.cos(math.pi*np.arange(nt)/(nt-1)))/2
    ns=17 if holdout else 9
    s=R_CORE*(np.arange(ns)+.5)/ns
    return {"u":u,"q":q,"t":t,"s":s,"full_radial_count":nr}

def preconditioner(layout):
    p=np.ones(layout.size)
    for key,shape in layout.shapes.items():
        a=np.ones(shape)
        if key.startswith("world_"):
            j=np.arange(shape[0])[:,None,None]
            m=2*np.arange(shape[1])[None,:,None]+(0 if key=="world_x" else 1)
            a=np.broadcast_to(.5/(1+j*j+m*m),shape).copy()
        elif key=="metric":
            a[0]=.1; a[1:]=.2/(1+np.arange(shape[0]-1)**2)
        elif key=="center":
            a[:]=.2
        p[layout.slices[key]]=a.reshape(-1)
    return p

def prolong(old_layout,x,new_layout):
    a=old_layout.split(np.asarray(x)); b=new_layout.zeros()
    for key in b:
        old=np.asarray(a[key]); new=b[key]
        sl=tuple(slice(0,min(j,k)) for j,k in zip(old.shape,new.shape))
        new[sl]=old[sl]
    return new_layout.pack(b)

def seed_state(geom,seed):
    W,c,p=DESIGN_SEEDS[int(seed)]
    d=geom.layout.zeros()
    d["metric"][0]=math.log(W)
    # P_0=.4*u^3*(4-3u); this is the declared nonflat metric seed.
    d["metric"][1]=2.5*p
    d["center"][0]=c
    # The whole quintic connector already uses both true spindle two-jets.
    # Its isometry and geometric inequalities are not presumed.
    return geom.layout.pack(d)
