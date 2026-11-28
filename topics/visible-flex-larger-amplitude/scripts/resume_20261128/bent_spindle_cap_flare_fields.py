"""R796 fixed material charts, two real cuffs, spindle cap and full 3D corrections."""
import numpy as np
import r796_spindle_cap_complete_lever as g
from r742_tilted_disk_two_jets import J,trig,cap_s7
from collections import OrderedDict

_cache=OrderedDict()
_bytes=0

def target(chart,u,v,order):
    return g.chart_jet(chart,u,v,0.,order)

def grid(ns,nv,order,ind=False):
    rb=g.R-g.end_limits(order)[1]
    off=.3183 if ind else 0.
    angle=np.unique(np.r_[g.P*((np.arange(ns)+off)/ns)%g.P,g.P*np.arange(8)/8])
    def product(u,v):
        a,b=np.meshgrid(u,v,indexing="ij");return a.ravel(),b.ravel()
    y=np.unique(np.r_[g.axial_marks(),2*g.HALF_WIDTH*((np.arange(nv)+off)/nv)-g.HALF_WIDTH,
        g.HALF_WIDTH,g.LEFT-g.SHIFT+.30*np.arange(9)/8,
        -g.SHIFT-g.old.FLARE*np.arange(9)/8,
        g.old.BEND-g.SHIFT+g.old.FLARE*np.arange(9)/8])
    out=[("cylinder",*product(angle,y))]
    # Independent full-chart coverage and exact turn/collar seam labels.
    b=np.unique(np.r_[g.L*(np.arange(nv)+off)/nv,0.,g.SM/2,g.SM,g.old.L-g.SM,
                       g.old.L-g.SM/2,g.old.L,g.old.L+g.COLLAR/2,g.L])
    rr=np.unique(np.r_[.001,.025,.1,(np.arange(1,nv)+off)/nv,1.])
    q=np.linspace(-.32,.32,max(7,nv//2))*rb
    x,z=product(q,q)
    for sign in ("+","-"):
        out.append(("end"+sign,*product(angle,b)))
        out.append(("cap"+sign,*product(angle,rr)))
        out.append(("cap-normal"+sign,*product(angle,np.array([0.,.00025,.001,.003,.006]))))
        out.append(("cap-cartesian"+sign,np.r_[x,0.],np.r_[z,0.]))
    return out

def configure(d,c):return dict(d)
def floor(t,order):return 0.
def local(F,t):return F
def world(F,t):return F

def base(chart,u,v,t,order,d):
    F=g.chart_jet(chart,u,v,t,order,d["stretch"])
    if d.get("waist_seed",0) and t and chart=="cylinder":
        # This coefficient field is compactly supported on the complete waist.
        # The periodic axial cos2/cos3 deformation changes each physical ring.
        s=J(v+g.SHIFT,a=1.);theta=J(u/g.R,s=1/g.R)
        mask=(s.v>0)&(s.v<g.old.BEND);h=s/g.old.BEND
        p=4*h*(1-h);fac=p*p*p*(d["waist_seed"]*np.sin(t)**2)
        c2=trig(2*theta)[0];s3=trig(3*theta)[1]
        for j,b in enumerate((fac*s3,fac*c2,.5*fac*(c2-s3))):
            F[mask,:,j]+=stack(b,u)[mask]
    return F

def stack(q,u):
    return np.stack([x+np.zeros_like(u) for x in q.parts()],axis=1)

def cheb(x,d):
    p=[x*0+1]
    if d:p.append(x)
    for j in range(2,d+1):p.append(2*x*p[-1]-p[-2])
    return p

def names(level,d):
    n=level+2
    out=[("ambient",i,j,k) for i in range(n+1) for j in range(n+1-i) for k in range(n+1-i-j)]
    for region in ("left-roll","right-roll","left-flare","right-flare","waist","sleeve"):
        for m in range(n+2):
            for tr in range(2 if m else 1):
                for j in range(n+2-m):out.append((region,m,tr,j))
    if d["space"]=="spatial":
        for m in range(2,n+4):
            for tr in (0,1):
                for j in range(3):out.append(("wide-ring",m,tr,j))
    return out

def region_data(chart,v):
    if chart=="cylinder":
        s=J(v+g.SHIFT,a=1.)
        return {"left-flare":(-s/g.old.FLARE),"right-flare":((s-g.old.BEND)/g.old.FLARE),
                "waist":s/g.old.BEND,"sleeve":(s-g.LEFT)/.30,
                "wide-ring":(s+g.old.FLARE)/(g.old.BEND+2*g.old.FLARE)}
    if chart.startswith("end"):
        return {("right-roll" if chart.endswith("+") else "left-roll"):J(v,a=1.)/g.old.L}
    return {}

def basis(chart,u,v,F,keys,d,order=20):
    # All shared material ambient coordinates are always defined at order 20.
    x,y,z=[J(*F[:,:,j].T) for j in range(3)]
    gate=1-cap_s7((y-1.82)/.10)*(1-cap_s7((x*x-.035**2)/(.09**2-.035**2)))
    oldrim=target("end-",np.array([np.pi*g.R]),np.array([g.old.L]),order)[0,0]
    dx=x-oldrim[0];dy=y-oldrim[1];dz=z-oldrim[2]
    gate=gate*cap_s7((dx*dx+dy*dy+dz*dz)/.055**2)
    if d["space"]=="hard":
        if chart.startswith("cap"):gate=gate*0
        elif chart.startswith("end"):
            gate=gate*cap_s7((g.old.L-J(v,a=1.))/.035)
    size=len(keys);B=np.zeros((len(u),6,size))
    degree=max(max(k[1:]) for k in keys if k[0]=="ambient")
    a,b,c=cheb(x/.65,degree),cheb((y-.55)/1.65,degree),cheb(z/.45,degree)
    regions=region_data(chart,v)
    theta=J(u/g.R,s=1/g.R)
    for j,(kind,m,tr,k) in enumerate(keys):
        if kind=="ambient":
            B[:,:,j]=stack(gate*a[m]*b[tr]*c[k],u)
        elif kind in regions:
            h=regions[kind];sel=(h.v>0)&(h.v<1)
            if np.any(sel):
                yy=J(*(q+np.zeros_like(u) for q in h.parts()))
                yy=J(*(q[sel] for q in yy.parts()))
                q=4*yy*(1-yy);win=q*q*q
                ee=J((u[sel]/g.R),s=1/g.R)
                w=win*cheb(2*yy-1,k)[k]*trig(m*ee)[tr]
                gg=J(*stack(gate,u)[sel].T)
                B[sel,:,j]=stack(gg*w,u[sel])
    return np.broadcast_to(B[:,:,:,None],B.shape+(3,))

def apply(F,B,coef,unused,linear):
    return F+np.einsum("nrkd,kd->nrd",B,coef),(B if linear else None)

def image(chart,u,v,t,d,order,keys,coef):
    u=np.asarray(u);v=np.asarray(v);F=base(chart,u,v,t,order,d)
    if not t:return F
    tag=(chart,u.shape,u.tobytes(),v.tobytes(),d["space"],tuple(keys))
    global _bytes
    if tag in _cache:
        B=_cache[tag];_cache.move_to_end(tag)
    else:
        B=basis(chart,u,v,target(chart,u,v,20),keys,d,20)
        resident=B.nbytes//3
        if resident<180000000:
            while _cache and _bytes+resident>180000000:
                _,old=_cache.popitem(last=False);_bytes-=old.nbytes//3
            _cache[tag]=B;_bytes+=resident
    return apply(F,B,coef,0.,False)[0]
