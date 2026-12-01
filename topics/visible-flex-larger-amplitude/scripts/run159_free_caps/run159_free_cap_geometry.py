#!/usr/bin/env python3
"""Run159 static free spindle disk, free return, and a round marked portal."""
from __future__ import annotations
from dataclasses import asdict
from functools import lru_cache
import math
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial import chebyshev as CH
from numpy.polynomial import polynomial as PO
import torch

SHARED = Path(__file__).resolve().parents[1] / "run158_spindle_cores"
sys.path.insert(0, str(SHARED))
from run158_spindle_geometry import (STAGES, DESIGN_SEEDS, A0, R_CORE, A_WORLD,
    core_jets, material_clock, canonical_json, sha_json, tt, DT, cheb_matrix)

PI = math.pi
WIDTH = PI - 2 * R_CORE
N_METRIC = 25
PORTAL, BLEND_END = .10, .60
FREE_BEGIN, FREE_END = .090, .30
MARK_W = .009
MARKS = ((.025, 0., 4e-6, .2), (0., .025, 4e-6, .4),
         (-.025, -.012, 4e-6, .6), (0., -.040, -4e-6, .8))
LIMITS = {"radius":1.30, "area":.70, "curvature":3.80, "material_ratio":.2}
ZONES = ((0., R_CORE), (R_CORE, PI/2), (PI/2, PI-R_CORE), (PI-R_CORE, PI))
JET_NAMES = ("F","Fu","Fq","Fuu","Fuq","Fqq")
JET_IJ = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
HERMITE = np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
    [0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],
    [0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])

def manifest():
    return {"run":159,"schema":"run159-free-caps-static-v1",
        "a0":[27,40],"core_radius":[23,20],"designed_metric_count":3*N_METRIC,
        "stages":[asdict(s) for s in STAGES],"design_seeds":[list(s) for s in DESIGN_SEEDS],
        "limits":LIMITS,"zones":[list(v) for v in ZONES],"rigid_portal_radius":FREE_BEGIN,"planar_base_end":PORTAL,"marker_radius":MARK_W,"markers":[list(v) for v in MARKS],
        "free_field":"independent three-dimensional coefficients for each sine/cosine up to 2*nm over the whole sphere, with a fixed open south portal",
        "worker_outer_steps":32,"residual_radial_block":24,"line_search_trials":10,
        "clock":"pi/2 times the fixed smooth rise at 4*T; rigid rotation on the marked portal",
        "optimization":"static geometry, evaluated on all original clock samples; no fitted time coefficients",
        "freeze":"one target after all twelve complete D1-D3 searches; F1-F3 retain the selected metric",
        "certificate":False}

def step2(x, left, right):
    x=np.asarray(x,float)
    t=np.clip((x-left)/(right-left),0.,1.)
    v=t**4*(35-84*t+70*t*t-20*t**3)
    d=140*t**3*(1-t)**3/(right-left)
    dd=420*t*t*(1-t)**2*(1-2*t)/(right-left)**2
    return v,d,dd

def checked_angles(x):
    x=np.asarray(x,float)
    return np.mod(x,2*PI)

def cossin(u):
    c=np.cos(u); s=np.sin(u)
    s=np.where((u==0)|(u==PI),0.,s)
    c=np.where(u==0,1.,np.where(u==PI,-1.,c))
    return c,s

def angular_matrices(q,modes,sine):
    trig=np.sin if sine else np.cos
    return [tt(trig(q[:,None]*modes+i*PI/2)*modes**i) for i in range(3)]

def radial_carrier(u,nr,modes):
    c,s=cossin(u)
    T=cheb_matrix(c,nr)
    Tx=cheb_matrix(c,nr,1); Txx=cheb_matrix(c,nr,2)
    D=-s[:,None]*Tx
    DD=s[:,None]**2*Txx-c[:,None]*Tx
    z=s*s+.12**2
    h=s/np.sqrt(z); dh=.12**2*c/z**1.5
    ddh=-.12**2*s/z**1.5-3*.12**2*s*c*c/z**2.5
    m=modes[None,:]
    power=h[:,None]**m
    hp=m*h[:,None]**np.maximum(m-1,0)*dh[:,None]
    hpp=m*(m-1)*h[:,None]**np.maximum(m-2,0)*dh[:,None]**2 + m*h[:,None]**np.maximum(m-1,0)*ddh[:,None]
    z0,zs,zss=step2(PI-u,FREE_BEGIN,FREE_END)
    p=z0[:,None]*power
    dp=-zs[:,None]*power+z0[:,None]*hp
    ddp=zss[:,None]*power-2*zs[:,None]*hp+z0[:,None]*hpp
    return ([tt(T),tt(D),tt(DD)],[tt(p),tt(dp),tt(ddp)])

def radial_metric_data(u):
    c,s=cossin(u); south=PI-u
    unmask,_,_=step2(south,FREE_BEGIN,FREE_END)
    a,_,_=step2(south,PORTAL,BLEND_END)
    f0=s+(1-a)*(south-s)
    base=tt(unmask[:,None]*cheb_matrix(c,N_METRIC-1))
    return tt(f0),base,tt(1-c),tt(s)

def metric_descriptor(m):
    return {"schema":"run159-static-common-metric-v1","pole":"u=0 north, u=pi south",
        "coordinate":"global (u,q); exponential meridian/lateral stretch plus a connection omega",
        "formula":"e^2 du^2+f^2(dq+omega du)^2 + db_mark^2 in the rigid material chart",
        "profiles":"e=exp(E); f=f0 exp(E+(1-cos u)A); omega=sin(u)B; E,A,B use the shared masked Chebyshev in cos u",
        "marks":[list(v) for v in MARKS],"marker_radius":MARK_W,"rigid_portal_radius":FREE_BEGIN,"planar_base_end":PORTAL,"free_mask":[FREE_BEGIN,FREE_END],
        "base_south_blend":[PORTAL,BLEND_END],"north_seed_a":A0,"north_seed_R":R_CORE,
        "coeff_hex":[float(w).hex() for w in np.asarray(m,float).ravel()]}

class Layout:
    def __init__(self,stage):
        self.stage=stage; k=2*stage.nm
        self.shapes={"metric":(3*N_METRIC,),"center":(1,),
                     "cosine":(stage.nr+1,k+1,3),"sine":(stage.nr+1,k,3)}
        self.entries=list(self.shapes); self.slices={}; n=0
        for key,shape in self.shapes.items():
            size=int(np.prod(shape)); self.slices[key]=slice(n,n+size); n+=size
        self.size=n
    def split(self,x):
        return {key:x[self.slices[key]].reshape(shape) for key,shape in self.shapes.items()}
    def zeros(self):
        return {key:np.zeros(shape) for key,shape in self.shapes.items()}
    def pack(self,d):
        return np.concatenate([np.asarray(d[key],float).ravel() for key in self.entries])

def prolong(old,x,new):
    a=old.split(x); b=new.zeros()
    for k,v in a.items():
        sl=tuple(slice(0,n) for n in v.shape); b[k][sl]=v
    return new.pack(b)

def preconditioner(layout):
    a=layout.zeros(); a["center"][:]=.12
    a["metric"][:]=np.tile(.08/(1+np.arange(N_METRIC)**2),3)
    for k,skip in (("cosine",0),("sine",1)):
        j=np.arange(a[k].shape[0])[:,None]; m=np.arange(a[k].shape[1])[None,:]+skip
        a[k][:]=(.45/(1+j*j+m*m))[:,:,None]
    return layout.pack(a)

def seed_state(geom,seed):
    W,c,p=DESIGN_SEEDS[int(seed)]
    d=geom.layout.zeros(); d["center"][0]=c
    # These are twelve independent initial coefficient words on the same fixed domain.
    d["metric"][2]=.13*(W-.70)
    d["metric"][N_METRIC+1]=.18*(p-.19)
    d["cosine"][2,2,0]=.018*(W-.70)
    d["cosine"][1,1,1]=.013*(p-.19)
    return geom.layout.pack(d)

def _transform(a):
    return np.einsum("ij,...j->...i",A_WORLD,a)

def _cap(s,q,upper):
    az=checked_angles(q-PI/2 if upper else q)
    jets=core_jets(s,az,[0.])
    return {ij:(_transform(z[:,:,0,:]) if upper else z[:,:,0,:]) for ij,z in jets.items()}

def _upper(s,q):
    d=_cap(s,q,True)
    shape=(len(s),len(q),3)
    W=[np.zeros(shape) for _ in range(6)]
    vv=[np.stack((np.zeros_like(q),np.cos(q+j*PI/2),-np.sin(q+j*PI/2)),axis=-1) for j in range(3)]
    for k,(i,j) in enumerate(JET_IJ):
        if i==0: W[k]=s[:,None,None]*vv[j][None,:,:]
        elif i==1: W[k]=np.broadcast_to(vv[j],shape).copy()
        if (i,j)==(0,0): W[k][:,:,0]+=A0
    tab={ij:z for ij,z in zip(JET_IJ,W)}
    step=step2(s,PORTAL,BLEND_END)
    result={}
    for i,j in JET_IJ:
        ans=tab[i,j].copy()
        for k in range(i+1):
            ans+=math.comb(i,k)*step[k][:,None,None]*(d[i-k,j]-tab[i-k,j])
        result[i,j]=(-1)**i*ans
    return result

def _baseline(u,q):
    shape=(len(u),len(q),3)
    vals={ij:np.zeros(shape) for ij in JET_IJ}
    # center translation and its derivatives are blended in the SAME quintic.
    centers=[np.zeros(len(u)) for _ in range(3)]
    north=u<=R_CORE; south=u>=PI-R_CORE; mid=~(north|south)
    if np.any(north):
        a=_cap(u[north],q,False)
        for ij in vals: vals[ij][north]=a[ij]
        centers[0][north]=-1.
    if np.any(south):
        a=_upper(PI-u[south],q)
        for ij in vals: vals[ij][south]=a[ij]
        centers[0][south]=1.
    if np.any(mid):
        lo=_cap(np.array([R_CORE]),q,False); hi=_cap(np.array([R_CORE]),q,True)
        z=(u[mid]-R_CORE)/WIDTH
        for i in range(3):
            H=np.stack([PO.polyval(z,PO.polyder(v,i))/WIDTH**i for v in HERMITE],axis=1)
            centers[i][mid]=-H[:,0]+H[:,3]
            for j in range(3-i):
                rows=np.stack([lo[0,j][0],WIDTH*lo[1,j][0],WIDTH**2*lo[2,j][0],
                    hi[0,j][0],-WIDTH*hi[1,j][0],WIDTH**2*hi[2,j][0]])
                vals[i,j][mid]=np.einsum("uh,hqk->uqk",H,rows)
    return {k:tt(v) for k,v in vals.items()},[tt(v) for v in centers]

def marker_jets(u,q):
    shape=(len(u),len(q))
    out={ij:np.zeros(shape) for ij in JET_IJ}
    take=(PI-u)<=PORTAL
    if not np.any(take):return out
    s=(PI-u[take])[:,None]; c=np.cos(q)[None,:]; v=np.sin(q)[None,:]
    y=s*c; z=-s*v
    yy=(-c,-s*v,v,-y)
    zz=(v,-s*c,c,-z)
    for cy,cz,height,alpha in MARKS:
        dy=y-cy; dz=z-cz; h=(dy*dy+dz*dz)/MARK_W**2
        inside=h<1
        h=np.clip(h,0,1); p=1+alpha/2; b=1-h
        H=height*(1+h**p)*b**4
        d=height*(p*h**(p-1)*b**4-4*(1+h**p)*b**3)
        neg=np.zeros_like(h); np.power(h,p-2,out=neg,where=h>0)
        dd=height*(p*(p-1)*neg*b**4-8*p*h**(p-1)*b**3+12*(1+h**p)*b*b)
        fac=2/MARK_W**2
        hu=fac*(dy*yy[0]+dz*zz[0]); hq=fac*(dy*yy[1]+dz*zz[1])
        huu=fac*(yy[0]**2+zz[0]**2)
        huq=fac*(yy[0]*yy[1]+zz[0]*zz[1]+dy*yy[2]+dz*zz[2])
        hqq=fac*(yy[1]**2+zz[1]**2+dy*yy[3]+dz*zz[3])
        for ij,vv in zip(JET_IJ,(H,d*hu,d*hq,dd*hu*hu+d*huu,dd*hu*hq+d*huq,dd*hq*hq+d*hqq)):
            out[ij][take]+=np.where(inside,vv,0.)
    return out

def marker_labels():
    # Center and four radial samples inside each actual mark footprint.
    coords=[(a+dx*MARK_W,b+dy*MARK_W) for a,b,h,e in MARKS
            for dx,dy in ((0.,0.),(.5,0.),(-.5,0.),(0.,.5),(0.,-.5))]
    return (np.array([PI-math.hypot(y,z) for y,z in coords]),
            checked_angles(np.array([math.atan2(-z,y) for y,z in coords])))

def differentiated_term(rad,powr,i,mats,j,coeff):
    # Contract the polynomial degree before the angular evaluation. This avoids
    # a radial x angular x radial-degree x mode material tensor.
    out=0.
    for k in range(i+1):
        rr=torch.einsum("uj,jmc->umc",rad[k],coeff)*powr[i-k][:,:,None]
        out=out+math.comb(i,k)*torch.einsum("umc,qm->uqc",rr,mats[j])
    return out

def five_bounds(first,last):
    weights=torch.linspace(0.,.9,19,dtype=DT)
    ws=torch.cat((weights[:,None],(1-weights[:,None]).expand(-1,4)/4),dim=1)
    a=first[None,:,:]-torch.einsum("wi,ic->wc",ws,first)[:,None,:]
    b=last[None,:,:]-torch.einsum("wi,ic->wc",ws,last)[:,None,:]
    cov=torch.einsum("wi,wic,wid->wcd",ws,a,b)
    U,S,Vh=torch.linalg.svd(cov.detach(),full_matrices=False)
    sign=torch.sign(torch.linalg.det(U@Vh))
    bounds=[]
    for parity in (-1.,1.):
        diag=torch.stack((torch.ones_like(sign),torch.ones_like(sign),sign*parity),dim=1)
        rot=(U*diag[:,None,:])@Vh
        diff=a@rot-b
        err2=torch.sum(ws*torch.sum(diff*diff,dim=2),dim=1)
        bounds.append(torch.sqrt(torch.clamp(err2,min=0.)+1e-30)-1e-15)
    tab=torch.stack(bounds)
    return torch.min(torch.max(tab,dim=1).values),tab

class Geometry:
    def __init__(self,stage,frozen_metric=None):
        self.stage=stage; self.layout=Layout(stage)
        self.frozen_metric=None if frozen_metric is None else tt(frozen_metric)
        self.modes=np.arange(2*stage.nm+1)
        self._base={}; self._basis={}; self._angle={}; self._marks={}
    def fields(self,x):
        d=self.layout.split(x)
        if self.frozen_metric is not None:
            d=dict(d);d["metric"]=self.frozen_metric
        return d
    def clear(self):
        self._base.clear();self._angle.clear();self._marks.clear();self._basis.clear()
    def target(self,d,u,mark):
        f0,M,edge,sine=radial_metric_data(u)
        E,A,B=d["metric"].reshape(3,N_METRIC)
        e=torch.exp(M@E)
        f=f0*torch.exp(M@E+edge*(M@A))
        omega=sine*(M@B)
        guu=(e*e+f*f*omega*omega)[:,None]+mark[1,0]**2
        guq=(f*f*omega)[:,None]+mark[1,0]*mark[0,1]
        gqq=(f*f)[:,None]+mark[0,1]**2
        return guu,guq,gqq,e,f,omega
    def jet(self,x,u,q,shift=0.):
        u=np.ascontiguousarray(u,dtype=float);q=checked_angles(np.asarray(q,float))
        aq=checked_angles(q+shift); uk=u.tobytes();qk=q.tobytes(); ak=aq.tobytes()
        if uk not in self._basis:self._basis[uk]=radial_carrier(u,self.stage.nr,self.modes)
        if ak not in self._angle:
            self._angle[ak]=(angular_matrices(aq,self.modes,False),angular_matrices(aq,self.modes[1:],True))
        # World evaluation caches belong to one original grid/block, never to a fitted state.
        if (uk,ak) not in self._base:self._base[uk,ak]=_baseline(u,aq)
        if (uk,qk) not in self._marks:self._marks[uk,qk]={ij:tt(v) for ij,v in marker_jets(u,q).items()}
        base,centers=self._base[uk,ak];mark=self._marks[uk,qk]
        rad,pc=self._basis[uk];ps=[v[:,1:] for v in pc]
        mc,ms=self._angle[ak];d=self.fields(x); ex=torch.tensor([1.,0.,0.],dtype=DT)
        jets={}
        for name,(i,j) in zip(JET_NAMES,JET_IJ):
            z=base[i,j]+differentiated_term(rad,pc,i,mc,j,d["cosine"])
            z=z+differentiated_term(rad,ps,i,ms,j,d["sine"])
            scal=mark[i,j]+(centers[i][:,None]*d["center"][0] if j==0 else 0.)
            jets[name]=z+scal[:,:,None]*ex
        jets["mark"]=mark
        return jets
    def evaluate(self,x,u,q,shift=0.):
        u=np.asarray(u,float)
        if np.any((u<=0)|(u>=PI)):raise ValueError("Use polar_jet at the polar labels")
        J=self.jet(x,u,q,shift)
        Guu,Guq,Gqq,e,f,omega=self.target(self.fields(x),u,J["mark"])
        lq=torch.sqrt(Gqq); shear=Guq/Gqq
        lu=torch.sqrt(Guu-Guq*shear)
        U=(J["Fu"]-shear[:,:,None]*J["Fq"])/lu[:,:,None]
        T=J["Fq"]/lq[:,:,None]
        z=(torch.sum(U*U,dim=-1)-1,torch.sum(U*T,dim=-1),torch.sum(T*T,dim=-1)-1)
        E=torch.sum(J["Fu"]**2,dim=-1);B=torch.sum(J["Fu"]*J["Fq"],dim=-1);G=torch.sum(J["Fq"]**2,dim=-1)
        cross=torch.linalg.cross(J["Fu"],J["Fq"]);det=torch.sum(cross**2,dim=-1)
        guard=torch.clamp(det,min=1e-40)
        N=cross/torch.sqrt(guard)[:,:,None]
        h11=torch.sum(J["Fuu"]*N,dim=-1);h12=torch.sum(J["Fuq"]*N,dim=-1);h22=torch.sum(J["Fqq"]*N,dim=-1)
        tr=(G*h11-2*B*h12+E*h22)/guard;kg=(h11*h22-h12*h12)/guard
        disc=torch.clamp(tr*tr-4*kg,min=0.)
        op=(torch.abs(tr)+torch.sqrt(disc))/2
        analytic=((z[0]+z[2]).abs()+torch.sqrt((z[0]-z[2])**2+4*z[1]**2))/2
        J.update(gram=z,relop=analytic,normal=N,actual_area2=det,area=torch.sqrt(guard)/(lu*lq),
            curvature=op,pressure=(torch.sqrt(tr*tr+1e-12)+torch.sqrt(disc+1e-12))/2,
            K=kg,H=tr/2,h11=h11,h12=h12,h22=h22,e=e,f=f,omega=omega,
            target_det=(lu*lq)**2)
        return J
    def polar_jet(self,x,north,shift=0.):
        u=0. if north else PI
        q=np.array([0.,PI/2,PI/4])
        J=self.jet(x,np.array([u]),q,shift)
        sign=1. if north else -1.
        P=J["F"][0,0]; X=sign*J["Fu"][0,0]; Y=sign*J["Fu"][0,1]
        XX=J["Fuu"][0,0]; YY=J["Fuu"][0,1]
        XY=J["Fuu"][0,2]-(XX+YY)/2
        cross=sign*torch.linalg.cross(X,Y); l=torch.linalg.vector_norm(cross)
        N=cross/torch.clamp(l,min=1e-20); B=torch.stack((X,Y))
        gg=B@B.T
        h=torch.stack((torch.stack((XX@N,XY@N)),torch.stack((XY@N,YY@N))))
        area2=torch.linalg.det(gg)
        tr=(gg[1,1]*h[0,0]-2*gg[0,1]*h[0,1]+gg[0,0]*h[1,1])/torch.clamp(area2,min=1e-40)
        K=torch.linalg.det(h)/torch.clamp(area2,min=1e-40)
        target_scale=torch.exp(2*torch.sum(self.fields(x)["metric"][:N_METRIC])) if north else torch.ones((),dtype=DT)
        return dict(F=P,X=X,Y=Y,XX=XX,XY=XY,YY=YY,normal=N,area2=area2,
                    relgram=gg/target_scale-torch.eye(2,dtype=DT),
                    H=tr/2,K=K,curvature=(torch.abs(tr)+torch.sqrt(torch.clamp(tr*tr-4*K,min=0.)))/2)
    def labels(self,x,shift):
        pole=self.jet(x,[0.],[0.],shift)["F"][0,0]
        rim=self.jet(x,[R_CORE],np.arange(4)*PI/2,shift)["F"][0]
        return torch.cat((pole[None,:],rim),dim=0)
    def control_geometry(self,x,shift):
        w=np.linspace(0.,PI,15)[1:-1]; q=np.arange(16)*PI/8
        J=self.evaluate(x,w,q,shift)
        north=self.polar_jet(x,True,shift); south=self.polar_jet(x,False,shift)
        ms,mq=marker_labels()
        rr,ir=np.unique(ms,return_inverse=True); aa,iq=np.unique(mq,return_inverse=True)
        Z=self.evaluate(x,rr,aa,shift)
        F=torch.cat((north["F"][None,:],J["F"].reshape(-1,3),south["F"][None,:],Z["F"][ir,iq]),dim=0)
        N=torch.cat((north["normal"][None,:],J["normal"].reshape(-1,3),south["normal"][None,:],Z["normal"][ir,iq]),dim=0)
        return F,N
    @staticmethod
    def pair_pressure(F,N,D0):
        delta=F[None,:,:]-F[:,None,:]
        d2=torch.sum(delta**2,dim=2)
        twice=2*torch.abs(torch.sum(delta*N[:,None,:],dim=2))
        margin=d2-.1*D0*twice
        mask=~torch.eye(len(F),dtype=torch.bool)
        # Dividing by D0^2 only fixes units. Both signed normal centers are tested.
        pressure=torch.relu(-margin[mask])/(D0*D0+1e-24)
        return pressure,torch.min(margin[mask])
    def common(self,x,clocks):
        F0,_=self.control_geometry(x,0.)
        d0=torch.sqrt(torch.max(torch.sum((F0[:,None,:]-F0[None,:,:])**2,dim=-1))+1e-30)
        lower,tab=five_bounds(self.labels(x,0.),self.labels(x,PI/2))
        parts=[]; margins=[]
        for shift,n in clocks:
            F,N=self.control_geometry(x,shift)
            pressure,minimum=self.pair_pressure(F,N,d0)
            parts.append(pressure*math.sqrt(n/pressure.numel()))
            margins.append(minimum)
        return lower,d0,parts,torch.min(torch.stack(margins))
    def residual_block(self,x,grid,full_count,include_common):
        pieces=[]
        for shift,mul in grid["grouped_clocks"]:
            J=self.evaluate(x,grid["u"],grid["q"],shift)
            weight=math.sqrt(mul/full_count)
            for v in J["gram"]:pieces.append(v.reshape(-1)*weight)
            for v in (torch.relu(torch.linalg.vector_norm(J["F"],dim=-1)-LIMITS["radius"]),
                      torch.relu(LIMITS["area"]-J["area"]),torch.relu(J["pressure"]-LIMITS["curvature"])):
                pieces.append(v.reshape(-1)*weight)
        if include_common:
            # All five labels and the diameter pressure are derivatives of this
            # very field. Neither original spindle distance nor its II is reused.
            lower,diam,pairs,minimum=self.common(x,grid["grouped_clocks"])
            pieces.extend(row/math.sqrt(len(grid["t"])) for row in pairs)
            pieces.append(torch.relu(.201*diam-lower).reshape(1))
            pieces.append(torch.relu(.201*2.60-lower).reshape(1))
            for north in (True,False):
                p=self.polar_jet(x,north)
                pieces.append(p["relgram"].reshape(-1)/math.sqrt(len(grid["q"])))
        return torch.cat(pieces)
    def physical_summary(self,x,grid):
        if not getattr(self,"_started_holdout",False):
            self.clear(); self._started_holdout=True
        x=tt(x); rows=[]
        with torch.no_grad():
            for shift,mul in grid["grouped_clocks"]:
                J=self.evaluate(x,grid["u"],grid["q"],shift)
                def gram_for(mask):
                    return [float(v[mask].abs().max()) for v in J["gram"]] if np.any(mask) else [0.]*3
                u=grid["u"]; c=(u<R_CORE)|(u>PI-R_CORE)
                rows.append({"shoulder_gram_max":gram_for(~c),"core_gram_max":gram_for(c),
                    "max_gram":float(J["relop"].max()),"max_world_radius":float(torch.linalg.vector_norm(J["F"],dim=-1).max()),
                    "min_normalized_area":float(J["area"].min()),"max_operator_curvature":float(J["curvature"].max()),
                    "minimum_actual_area_squared":float(J["actual_area2"].min())})
            key=(x.detach().numpy().tobytes(),tuple(float(i) for i,_ in grid["grouped_clocks"]))
            if getattr(self,"_summary_key",None)!=key:
                lower,diam,pairs,minimum=self.common(x,grid["grouped_clocks"])
                self._summary=(float(lower),float(diam),float(minimum))
                self._summary_key=key
            lower,d,minimum=self._summary
            for row in rows:
                row.update(material_lower=lower,control_diameter=d,min_control_pair_margin=minimum,
                    metric_hash=sha_json(metric_descriptor(self.fields(x)["metric"].numpy())))
            for north in (True,False):
                pole=self.polar_jet(x,north)
                rows[0]["max_gram"]=max(rows[0]["max_gram"],float(torch.linalg.matrix_norm(pole["relgram"],ord=2)))
                rows[0]["max_operator_curvature"]=max(rows[0]["max_operator_curvature"],float(pole["curvature"]))
                rows[0]["minimum_actual_area_squared"]=min(rows[0]["minimum_actual_area_squared"],float(pole["area2"]))
        ans=None
        for row in rows:ans=merge_quality(ans,row)
        return ans

def merge_quality(a,b):
    if a is None:return b
    a=dict(a)
    for k in ("shoulder_gram_max","core_gram_max"):a[k]=list(map(max,zip(a[k],b[k])))
    for k in ("max_gram","max_world_radius","max_operator_curvature","control_diameter"):a[k]=max(a[k],b[k])
    for k in ("minimum_actual_area_squared","min_normalized_area","material_lower","min_control_pair_margin"):a[k]=min(a[k],b[k])
    if a["metric_hash"]!=b["metric_hash"]:raise RuntimeError("Changed radial target within a holdout")
    return a

def sampled_constraint_report(s):
    v={"world_radius":s["max_world_radius"]-LIMITS["radius"],"normalized_area":LIMITS["area"]-s["min_normalized_area"],
       "curvature":s["max_operator_curvature"]-LIMITS["curvature"],"material":.201*max(2.60,s["control_diameter"])-s["material_lower"],"ordered_normal_pressure":-s["min_control_pair_margin"]/max(s["control_diameter"]**2,1e-24)}
    w={k:max(0.,float(t)) if math.isfinite(float(t)) else None for k,t in v.items()}
    return {"finite":all(x is not None for x in w.values()),"violations":w,"all_pass":all(x==0. for x in w.values())}

def solve_grid(stage,holdout=False):
    nr=(2*stage.nr+5)*(2 if holdout else 1)
    frac=(1-np.cos(PI*(np.arange(nr)+.5)/nr))/2
    # The same original radial resolution is used on EACH of four distinct maps.
    u=np.concatenate([a+(b-a)*frac for a,b in ZONES])
    nq=(4*stage.nm+8)*(2 if holdout else 1)
    q=(np.arange(nq)+(.314159 if holdout else 0.))*2*PI/nq
    nt=2*stage.nt+5+(4 if holdout else 0)
    t=(1-np.cos(PI*np.arange(nt)/(nt-1)))/2
    clocks,counts=np.unique(material_clock(t),return_counts=True)
    return {"u":u,"q":q,"t":t,"grouped_clocks":list(zip(clocks,counts)),
            "full_radial_count":len(u)}
