"""Construct actual clamped exterior displacements from the current material tangents and frozen metric."""
import copy
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve

SITES=(.72,.75,.8,.82,.85,.8802765072765073,.9,.92,.95,.97,.9821476091476091,.99,.999,.9999,1.)


def dot(x,y):
    return np.sum(x*y,axis=-1)


def profile(S,D):
    F=D.F
    if (F.cap!=1. or F.cc>.72 or F.core[0][1]>.72
        or F.background_group[0][1]>.72 or F.nw not in (96,192)):
        raise ValueError("Need a full position above the compact physical and material groups")
    n=F.nw;K=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)]
    i=np.arange(n-1);greville=np.array([K[j+4:j+9].mean() for j in i]);left=K[i+3]
    e=np.unique(np.r_[SITES,greville[greville>=.72],np.linspace(.72,1,241),np.linspace(1-.0001,1,65),
                      np.linspace(0,1,F.seed[1]+1),np.linspace(0,1,F.frozen[1]+1),np.linspace(0,1,n+1)])
    e=e[e>=.72];gl,w=np.polynomial.legendre.leggauss(5)
    tq=((e[:-1,None]+e[1:,None])/2+np.diff(e)[:,None]*gl/2).ravel()
    weights=F.L*np.diff(e)[:,None]*w/2
    u=(np.arange(181)+.5)*(np.pi/3)/181
    br=F.br;real=copy.copy(F.ends);native=S.module("3f95_r338_closed_meshes");ep=S.module("3f95_short_exact_port")
    folder=F.o.port.parent;knots=np.asarray([x[3] for x in json.loads((folder/"d3fine.json").read_text())["rows"]])
    with np.load(folder/"d3m15.npz",allow_pickle=False) as z:
        right,_=native.exact_port(ep,knots,tuple(z[k] for k in ("delta","derivative","second")))
    real.rc=np.stack([right[:,c,k//3] for c,k in real.rm],axis=1)
    engine=F.rp.Replay(br,real,u)
    au=[br.angular(F.desc,u,b) for b in (0,1)]
    W=D.outer_current_coefficients
    V=np.empty((len(tq),len(u),3));U=np.empty_like(V);target=np.empty((len(tq),2))
    for j in range(0,len(tq),12):
        sl=slice(j,j+12);t=tq[sl]
        target[sl]=F.target(t)
        v,h=engine.jets(F.seed,t,((1,0),(0,1)))
        for dest,base,a,b in ((V,v,1,0),(U,h,0,1)):
            d=br.radial(t,n,a)@W/F.L**a
            dest[sl]=base+np.einsum("tk,uck->tuc",d,au[b],optimize=True)
    return dict(F=F,e=e,t=tq,w=weights,u=u,greville=greville,left=left,V=V,U=U,target=target,au=au)


def project(P,rate,start,width):
    F=P["F"];n=F.nw;u=P["u"]
    # rate has the two genuine horizontal components for each real material
    # angle; integrating from the exactly fixed mouth gives displacement.
    v=rate.reshape(len(P["e"])-1,5,len(u),2)
    amount=-np.einsum("nj,njuk->nuk",P["w"],v,optimize=True)
    primitive=np.concatenate((np.cumsum(amount[::-1],axis=0)[::-1],np.zeros((1,len(u),2))))
    use=np.flatnonzero(P["left"]>=start);x=P["greville"][use]
    loc=np.searchsorted(P["e"],x)
    if not np.array_equal(P["e"][loc],x):raise ValueError("Missing an actual clamped interpolation point")
    y=np.zeros((len(use),len(F.desc)))
    for h,(axis,k) in enumerate(F.desc):
        if axis==2:continue
        A=np.sin(k*u) if axis==1 else np.cos(k*u)
        y[:,h]=(2 if k else 1)*(primitive[loc,:,axis]@A)/len(u)
    ramp=np.clip((x-start)/width,0,1);ramp=ramp**3*(10+ramp*(-15+6*ramp))
    rhs=ramp[:,None]*y;B=F.br.radial(x,n,0)[:,use]
    C=np.zeros_like(F.W);C[use]=solve(B,rhs,assume_a="gen")
    if not np.isfinite(C).all() or np.max(abs(B@C[use]-rhs))>1e-12:
        raise ArithmeticError("Actual position failed its clamped projection")
    return C


def compute(S,D):
    P=profile(S,D);V,U=P["V"],P["U"];e=P["target"][:,0,None];F=P["F"]
    out={};checks=[]
    for start,width in ((.72,.055),(.82,.04),(.90,.025)):
        inside=P["t"]>=start
        vr=V[:,:,0];err=e-dot(V,V)
        for kind in ("E-first-mean","E-first-nonaxis","EF-horizontal-1","EF-horizontal-2"):
            rate=np.zeros((*vr.shape,2));prior=None
            for j in range(2 if kind.endswith("-2") else 1):
                if kind.startswith("E-first"):
                    avg=kind.endswith("mean")
                    m=vr.mean(axis=1,keepdims=True) if avg else vr
                    gap=err.mean(axis=1,keepdims=True) if avg else err
                    rad=m*m+gap
                    if np.any(m[inside]>=0) or np.any(rad[inside]<=0):break
                    a=np.zeros_like(m);a[inside]=gap[inside]/(m[inside]-np.sqrt(rad[inside]))
                    rate[:,:,0]=a
                else:
                    A=U.copy()
                    if prior is not None:
                        for k in range(0,len(A),24):
                            sl=slice(k,k+24)
                            r=F.br.radial(P["t"][sl],F.nw,0)@prior
                            A[sl]+=np.einsum("tk,uck->tuc",r,P["au"][1],optimize=True)
                    v=V[inside];a=A[inside];z=v[:,:,2];g=dot(a[:,:,:2],a[:,:,:2]);p=-z*a[:,:,2]
                    rad=e[inside]-z*z-p*p/g
                    # The inward horizontal branch is continuous from the
                    # true mouth. Check its orientation throughout this sample.
                    if (np.any(g<=0) or np.any(rad<=0) or np.any(v[:,:,0]*a[:,:,1]-v[:,:,1]*a[:,:,0]>=0)):break
                    k0=p/g;k1=np.sqrt(rad/g)
                    rate[inside, :,0]=k0*a[:,:,0]-k1*a[:,:,1]-v[:,:,0]
                    rate[inside, :,1]=k0*a[:,:,1]+k1*a[:,:,0]-v[:,:,1]
                prior=project(P,rate,start,width)
            else:
                key=(kind,start.hex(),width.hex())
                out[key]=prior
                checks.append(dict(kind=kind,cut=start,width=width,largest=float(abs(prior).max()),
                                   raw_sha256=S.green.array_sha(prior)))
    S.emit("actual-horizontal-tail-shape-controls",frozen=F.ids[2],material_chart=F.ids[-1],
           initial_fourth_tensor_sha=S.green.array_sha(D.outer_current_coefficients),
           physical_angles=181,radial_gauss_points=len(P["t"]),controls=checks)
    return out


def install(outer):
    original_choices=outer.choices;original_projection=outer.projection
    def projection(S,D,q,controls):
        if controls.get("kind")!="actual-EF-horizontal":
            return original_projection(S,D,q,controls)
        parent=S.green.array_sha(D.outer_current_coefficients)
        if controls["current_tensor"]!=parent:raise ValueError("The physical displacement belongs to another parent")
        key=tuple(controls["parameters"])
        if getattr(D,"tail_computed_for",None)!=parent:
            D.tail_shapes=compute(S,D);D.tail_computed_for=parent
        ans=D.tail_shapes[key]
        if S.green.array_sha(ans)!=controls["direction"]:raise ArithmeticError("The actual horizontal direction changed")
        return ans
    def choices(S,D,q,limit):
        out,base,ix=original_choices(S,D,q,limit)
        D.tail_shapes=compute(S,D);D.tail_computed_for=S.green.array_sha(D.outer_current_coefficients)
        for key,P in D.tail_shapes.items():
            dv,du=D.delta(P,ix)
            _,lin,quad=S.legacy.quadratics(D.V[ix],D.U[ix],dv,du)
            trials=[]
            for a in (-.25,.0625,.125,.25,.5,.75,1.,1.25,1.5):
                peak=float(S.kernel.wall(q[ix]+a*lin+a*a*quad).max())
                if peak<base[0]*(1-1e-7):trials.append((peak,a))
            if not trials:continue
            peak,a=min(trials)
            packet=dict(kind="actual-EF-horizontal",parameters=list(key),current_tensor=D.tail_computed_for,
                        direction=S.green.array_sha(P),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
            out.append((peak,a,packet,P))
        return sorted(out,key=lambda x:x[0]),base,ix
    outer.choices,outer.projection=choices,projection
