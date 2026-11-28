"""Three-dimensional half-turn-paired flares and fully released R793 alternatives."""
from collections import OrderedDict
import numpy as np
import bent_prebent_waist_fields as parent
import r793_prebent_transfer_and_shared_heads as geom
from r742_tilted_disk_two_jets import J,trig,gather,cap_s7
target=parent.target
floor=parent.floor
_cache=OrderedDict();_bytes=0

def grid(ns,nv,order,ind=False):
    base=parent.grid(ns,nv,order,ind);name,e,v=base[0]
    off=.314159 if ind else 0.
    h=np.unique(np.r_[0.,1.,.5,.5-3**(-.5)/2,.5+3**(-.5)/2,
                       (np.arange(nv)+off)/nv])
    vv=np.unique(np.r_[v,-geom.FLARE*h-geom.SHIFT,
                       geom.BEND+geom.FLARE*h-geom.SHIFT])
    a,b=np.meshgrid(np.unique(e),vv,indexing="ij")
    return [(name,a.ravel(),b.ravel()),*base[1:]]

def configure(d,c):
    return dict(d,modes=c["transfer_modes"],substeps=c["transfer_substeps"],
        rtol=c["transfer_rtol"],atol=c["transfer_atol"],viscosity=c["transfer_viscosity"])

def local(F,t):
    return geom.rotate(F,-geom.target.participation(t)/2)

def world(F,t):
    return geom.rotate(F,geom.target.participation(t)/2)

def base(chart,u,v,t,order,d):
    F=geom.chart_jet(chart,u,v,float(t),order,d)
    if d["flap"] and t:
        s,xi,z,th=parent.encoded(chart,u,v,order)
        x,y,zz=[J(*F[:,:,i].T) for i in range(3)]
        gate=cap_s7((s-geom.BEND)/.32)
        a=d["flap"]*np.sin(t)**2
        dm,hm,_,_=parent.flap.turn_jet(-x,.045,a,order)
        dp,hp,_,_=parent.flap.turn_jet(x,.045,a,order)
        F=gather((x+gate*(dp-dm),y+gate*(hp-hm),zz),len(u))
    return F

def names(level,d):
    n=level+2
    paired=[("flare",m,tr,j) for m in range(n+4)
            for tr in (range(1) if not m else range(2))
            for j in range(n+4) if m+j<=n+5]
    if d["space"]=="paired":return paired
    return paired+parent.names(level)

def basis(chart,u,v,F,keys,d,order=20):
    n=len(u);nf=sum(k[0]=="flare" for k in keys)
    B=np.zeros((n,6,len(keys),3))
    if chart=="cylinder" and not d.get("lock_transferred",False):
        s=v+geom.SHIFT
        ids=np.flatnonzero(((s>geom.BEND)&(s<geom.RIGHT))|((s>-geom.FLARE)&(s<0.)))
        if len(ids):
            left=s[ids]<0.;sg=np.where(left,-1.,1.)
            h=J(np.where(left,-s[ids],s[ids]-geom.BEND)/geom.FLARE,a=sg/geom.FLARE)
            a=J(sg*u[ids]/geom.R,s=sg/geom.R)
            f=4*h*(1-h);gate=f*f*f
            pars=parent.cheb(2*h-1,max(k[3] for k in keys[:nf]))
            angles={m:trig(m*a) for _,m,_,_ in keys[:nf]}
            signs=np.stack((np.ones(len(sg)),sg,sg),axis=1)
            for k,(_,m,tr,j) in enumerate(keys[:nf]):
                val=parent.jetstack(gate*pars[j]*angles[m][tr],u[ids])
                B[ids,:,k,:]=val[:,:,None]*signs[:,None,:]
    if len(keys)>nf:
        cols=parent.basis(chart,u,v,F,keys[nf:],d,order)
        if d["space"]=="free-heads" and chart=="cylinder":
            s=J(v+geom.SHIFT,a=1.)
            z=cap_s7(-s/.22)+cap_s7((s-geom.BEND)/.22)
            for k in range(cols.shape[2]):
                arr=J(*cols[:,:,k].T)*z
                cols[:,:,k]=parent.jetstack(arr,u)
        if d.get("lock_transferred",False):
            if chart=="cylinder":cols.fill(0.)
            elif chart.startswith("end"):
                z=cap_s7(J(v,a=1.)/.035)
                for k in range(cols.shape[2]):cols[:,:,k]=parent.jetstack(J(*cols[:,:,k].T)*z,u)
        B[:,:,nf:,:]=cols[:,:,:,None]
    return B

def apply(F,B,coef,unused,linear):
    return F+np.einsum("nrkd,kd->nrd",B,coef),(B if linear else None)

def image(chart,u,v,t,d,order,keys,coef):
    F=base(chart,u,v,t,order,d)
    if not t:return F
    tag=(chart,u.shape,v.shape,u.tobytes(),v.tobytes(),d["grip"],d["space"],d.get("lock_transferred",False),tuple(keys))
    global _bytes
    if tag in _cache:B=_cache[tag];_cache.move_to_end(tag)
    else:
        B=basis(chart,u,v,target(chart,u,v,20),keys,d,20)
        if B.nbytes<200000000:
            while _cache and _bytes+B.nbytes>200000000:
                _,a=_cache.popitem(last=False);_bytes-=a.nbytes
            _cache[tag]=B;_bytes+=B.nbytes
    return world(apply(local(F,t),B,coef,0.,False)[0],t)
