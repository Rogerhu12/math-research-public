"""Jointly solve all finite time coefficients of a rational rotation path.

The quaternion (D(r),N(r)) is spatially variable, with polynomial degree d
in normalized load r. The exact closing numerator has degree at most 2d.
The objective contains each coefficient of this numerator, with a single
common reference immersion and a genuine material loading derivative.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns
from types import SimpleNamespace

import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr

from r935_longdouble_refined_meridian_and_rotation_fields import _fraction, _json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis, dots, mesh, reference, moments, symmetric_cloud,
)
from r935_continue_the_received_full_cayley_fields_to_larger_fixed_loads import minimax_material, restore


def cartesian_design(z,count):
    z=np.asarray(z,dtype=float)
    u=1/np.cosh(np.arctanh(z))
    S=u*u
    t=z*z
    w=2*t-1
    tx=2*z*S
    txx=2*S*(1-3*t)
    one,zero=np.ones_like(z),np.zeros_like(z)
    prev,curr=(zero,zero,zero),(one,zero,zero)
    out=[]
    for j in range(count):
        T,Tw,Tww=curr
        ht=-T+2*S*Tw
        htt=-4*Tw+4*S*Tww
        f=S*T/(j+1)**2
        fx=ht*tx/(j+1)**2
        fxx=(htt*tx*tx+ht*txx)/(j+1)**2
        out.append((f,u*f,u*(fx-z*f),u*(fxx-2*z*fx+(2*z*z-1)*f)))
        nxt=(w,one,zero) if j==0 else (2*w*T-prev[0],2*T+2*w*Tw-prev[1],
                                        4*Tw+2*w*Tww-prev[2])
        prev,curr=curr,nxt
    return out


class Shape:
    def __init__(self,original,coeff):
        self.g=original
        self.c=np.asarray(coeff,dtype=float)

    def shape_at(self,x):
        base=self.g.shape_at(x)
        out={key:np.asarray(getattr(base,key),dtype=float).copy() for key in ("V","rho","rhox","rxx")}
        for a,row in zip(self.c,cartesian_design(np.tanh(x),len(self.c)),strict=True):
            for key,v in zip(out,row,strict=True):
                out[key]+=a*v
        return SimpleNamespace(**out)


class Spec:
    def __init__(self,base,P,z,wt,p,L,d,nshape):
        self.base,self.P,self.z,self.wt,self.p=base,P,z,wt,p
        self.L,self.d,self.nc=L,d,nshape
        self.ax=Basis(z,p,L,"axial")
        self.polar=Basis(z,p,L,"polar")
        self.X,self.E0,self.H0=reference(base,P,z,p)
        self.area0=np.sqrt(dots(np.cross(self.E0,self.H0),np.cross(self.E0,self.H0)))
        self.weight=np.sqrt(wt[:,None,None]/len(p))/self.area0[:,:,None]
        # X varies linearly in every common profile coefficient. Compute
        # its tangent directions directly from the shape basis, subtracting
        # the same physical base columns once.
        self.dE,self.dH=[],[]
        for j in range(nshape):
            v=np.zeros(nshape)
            v[j]=1.
            _,E,H=reference(Shape(base,v),P,z,p)
            self.dE.append(E-self.E0)
            self.dH.append(H-self.H0)
        self.rows=[]
        start=0
        degrees=[]
        for j in range(1,d+1):
            v=np.array([((m+(k<2))%2)==(j%2) for k,l,m in self.ax.keys])
            h=np.array([k==0 and l>0 and m%2==j%2 for k,l,m in self.polar.keys])
            a=slice(start,start+int(sum(v)))
            b=slice(a.stop,a.stop+int(sum(h)))
            self.rows.append((a,b,v,h))
            start=b.stop
            degrees.extend(self.ax.degrees[v])
            degrees.extend(self.polar.degrees[h])
        self.cs=slice(start,start+nshape)
        self.size=self.cs.stop
        self.degrees=np.r_[degrees,np.zeros(nshape)]
        self.pin=np.zeros(self.size)
        a,b,v,h=self.rows[0]
        self.pin[a]=self.ax.pin()[v]

    def fields(self,x):
        out=[]
        for a,b,v,h in self.rows:
            ac=np.zeros(self.ax.size)
            ac[v]=x[a]
            hc=np.zeros(self.polar.size)
            hc[h]=x[b]
            N,Nt,Np=self.ax.apply(ac)
            H,Ht,Hp=(q[:,:,0] for q in self.polar.apply(hc))
            out.append((N,Nt,Np,H,Ht,Hp))
        return out

    def tangents(self,c):
        E,H=self.E0.copy(),self.H0.copy()
        for i,a in enumerate(c):
            E+=a*self.dE[i]
            H+=a*self.dH[i]
        return E,H

    def tangential_increment(self,c):
        E,H=np.zeros_like(self.E0),np.zeros_like(self.H0)
        for i,a in enumerate(c):
            E+=a*self.dE[i]
            H+=a*self.dH[i]
        return E,H

    def columns(self,fields,v=None):
        U=[np.zeros_like(self.E0) for _ in range(2*self.d)]
        V=[np.zeros_like(self.H0) for _ in range(2*self.d)]
        selected=fields if v is None else v
        for i,(_,nt,np_,_,_,_) in enumerate(selected):
            U[i]+=nt
            V[i]+=np_
        for i,(a,at,ap,h,ht,hp) in enumerate(fields):
            for j,(b,bt,bp,g,gt,gp) in enumerate(fields):
                k=i+j+1
                if v is None:
                    U[k]+=h[:,:,None]*bt-b*ht[:,:,None]-np.cross(a,bt)
                    V[k]+=h[:,:,None]*bp-b*hp[:,:,None]-np.cross(a,bp)
                else:
                    da,dat,dap,dh,dht,dhp=v[i]
                    db,dbt,dbp,_,_,_=v[j]
                    U[k]+=(dh[:,:,None]*bt+h[:,:,None]*dbt-db*ht[:,:,None]-b*dht[:,:,None]
                           -np.cross(da,bt)-np.cross(a,dbt))
                    V[k]+=(dh[:,:,None]*bp+h[:,:,None]*dbp-db*hp[:,:,None]-b*dhp[:,:,None]
                           -np.cross(da,bp)-np.cross(a,dbp))
        return U,V

    def residual(self,x):
        f=self.fields(x)
        E,H=self.tangents(x[self.cs])
        U,V=self.columns(f)
        K=np.array([np.cross(a,H)-np.cross(b,E) for a,b in zip(U,V,strict=True)])
        return K,(f,E,H,U,V)

    def jac(self,state,x):
        f,E,H,U,V=state
        v=self.fields(x)
        ds,dt=self.tangential_increment(x[self.cs])
        du,dv=self.columns(f,v)
        return np.array([np.cross(a,H)-np.cross(b,E)+np.cross(c,dt)-np.cross(e,ds)
                         for a,b,c,e in zip(du,dv,U,V,strict=True)])

    def adj(self,state,y):
        f,E,H,U,V=state
        A=[np.cross(H,t) for t in y]
        B=[-np.cross(E,t) for t in y]
        adj=[]
        for i in range(self.d):
            adj.append([np.zeros_like(E),A[i].copy(),B[i].copy(),
                        np.zeros_like(E[:,:,0]),np.zeros_like(E[:,:,0]),np.zeros_like(E[:,:,0])])
        for i,(a,at,ap,h,ht,hp) in enumerate(f):
            for j,(b,bt,bp,g,gt,gp) in enumerate(f):
                k=i+j+1
                s,r=A[k],B[k]
                adj[i][0]+=np.cross(s,bt)+np.cross(r,bp)
                adj[j][0]-=ht[:,:,None]*s+hp[:,:,None]*r
                adj[j][1]+=h[:,:,None]*s+np.cross(a,s)
                adj[j][2]+=h[:,:,None]*r+np.cross(a,r)
                adj[i][3]+=dots(s,bt)+dots(r,bp)
                adj[i][4]-=dots(b,s)
                adj[i][5]-=dots(b,r)
        result=np.empty(self.size)
        for u,(a,b,v,h) in zip(adj,self.rows,strict=True):
            result[a]=self.ax.adjoint(*u[:3])[v]
            full=[np.zeros_like(E) for _ in range(3)]
            for k in range(3):
                full[k][:,:,0]=u[3+k]
            result[b]=self.polar.adjoint(*full)[h]
        cs=[]
        for ds,dt in zip(self.dE,self.dH,strict=True):
            cs.append(sum(float(np.sum(yk*(np.cross(uk,dt)-np.cross(vk,ds))))
                          for yk,uk,vk in zip(y,U,V,strict=True)))
        result[self.cs]=cs
        return result

    def pad(self,x):
        keys=[]
        for j,(a,b,v,h) in enumerate(self.rows,start=1):
            keys.extend((j,"N",*self.ax.keys[i]) for i in np.flatnonzero(v))
            keys.extend((j,"D",*self.polar.keys[i]) for i in np.flatnonzero(h))
        keys.extend((0,"shape",k,0,0) for k in range(self.nc))
        return dict(zip(keys,x,strict=True))

    def scores(self,x):
        K,state=self.residual(x)
        f,E,H,U,V=state
        area=np.sqrt(dots(np.cross(E,H),np.cross(E,H)))
        coeff=np.sqrt(dots(K,K))/area[None,:,:]
        # For every r in [-1,1] and these material samples the numerator is
        # bounded by sum |K_n|. The same denominator estimate holds on the
        # whole time interval at each sample and is not a time-node test.
        d_lower=1-sum(abs(v[3]) for v in f)
        estimate=None
        if np.min(d_lower)>0:
            estimate=float(np.max(2*np.sum(coeff,axis=0)/(d_lower*d_lower)))
        # Spherical addition theorem supplies a global material/time
        # denominator bound, conservative for many high harmonics.
        global_d=1.
        for a,b,v,h in self.rows:
            global_d-=float(np.sum(np.sqrt(2*(2*self.polar.degrees[h]+1))*abs(x[b])))
        return dict(coefficient_maxima=np.max(coeff,axis=(1,2)).tolist(),
                    coefficient_rms=np.sqrt(np.sum(coeff*coeff*self.wt[None,:,None]/len(self.p),
                                                   axis=(1,2))).tolist(),
                    sampled_all_time_D_lower=float(np.min(d_lower)),global_all_time_D_lower=global_d,
                    sampled_all_time_body_curl_upper=estimate,
                    minimum_sampled_reference_radius_factor=float(np.min(Shape(self.base,x[self.cs]).shape_at(
                        np.arctanh(self.z)).V)))

def fit_source(start,archive,pin):
    x=np.zeros(start.size)
    loads=np.array(sorted(archive))
    # Use the actual stored positive-time states; the material half-turn
    # determines the negative-time states exactly for the reflected ansatz.
    for parity in (0,1):
        powers=[j for j in range(1,start.d+1) if j%2==parity]
        if not powers:
            continue
        js=start.rows[powers[0]-1][2]
        keys=[start.ax.keys[i] for i in np.flatnonzero(js)]
        rhs=np.array([[archive[t].get(k,0.) for k in keys] for t in loads])
        A=np.array([(loads/pin)**j for j in powers]).T
        vals,_,rank,_=np.linalg.lstsq(A,rhs,rcond=1.e-12)
        if rank!=len(powers):
            raise ValueError("not enough distinct source loads for this rational degree")
        for row,j in zip(vals,powers,strict=True):
            x[start.rows[j-1][0]]=row
    return x


def nonlinear(spec,x,target,opt,shape_free):
    scale=1/(1+spec.degrees)
    scale[spec.cs]=float(opt.get("shape_preconditioner",1.))
    p=spec.pin*scale
    pivot=int(np.argmax(abs(p)))
    allow=np.ones(spec.size,dtype=bool)
    allow[pivot]=False
    if not shape_free:
        allow[spec.cs]=False
    def enforce(y):
        z=y.copy()
        z[pivot]+=(target-spec.pin@z)/spec.pin[pivot]
        return z
    def expand(y):
        z=np.zeros(spec.size)
        z[allow]=np.asarray(y).ravel()
        z[pivot]=-p[allow]@z[allow]/p[pivot]
        return scale*z
    def restrict(y):
        z=scale*y
        return z[allow]-p[allow]*z[pivot]/p[pivot]
    x=enforce(x)
    hist=[]
    for step in range(int(opt.get("newton",5))+1):
        raw,st=spec.residual(x)
        residual=raw*spec.weight
        score=float(np.linalg.norm(residual))
        rec=dict(iteration=step,coefficient_joint_rms=score,shape=x[spec.cs].tolist())
        hist.append(rec)
        if score<float(opt.get("stop",1.e-12)) or step==int(opt.get("newton",5)):
            break
        def mv(v):
            return (spec.jac(st,expand(v))*spec.weight).ravel()
        def rmv(y):
            return restrict(spec.adj(st,np.asarray(y).reshape(raw.shape)*spec.weight))
        A=LinearOperator((residual.size,int(sum(allow))),matvec=mv,rmatvec=rmv,dtype=float)
        if step==0:
            v=np.sin(.37*np.arange(A.shape[1]))
            u=np.cos(.731*np.arange(A.shape[0]))
            x1,x2=float(u@mv(v)),float(v@rmv(u))
            rec["adjoint_check"]=abs(x1-x2)/max(1.,abs(x1),abs(x2))
            if rec["adjoint_check"]>2.e-10:
                raise ArithmeticError("rational all-coefficient differential and adjoint disagree")
        ls=lsmr(A,-residual.ravel(),damp=float(opt.get("damping",1.e-9)),
                atol=2.e-10,btol=2.e-10,conlim=1.e12,maxiter=int(opt.get("linear_iterations",110)))
        dx=expand(ls[0])
        rec["linear"]=[int(ls[1]),int(ls[2]),float(ls[3]),float(ls[4]),float(ls[6])]
        limit=float(opt.get("shape_box",.12))
        alpha=1.
        if shape_free:
            for a,da in zip(x[spec.cs],dx[spec.cs],strict=True):
                if da:
                    alpha=min(alpha,max(0.,(np.copysign(limit,da)-a)/da))
        accepted=0.
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625):
            h=alpha*factor
            if h<=1.e-8:
                break
            trial=enforce(x+h*dx)
            rr,ss=spec.residual(trial)
            if np.min(1-sum(abs(a[3]) for a in ss[0]))<.15:
                continue
            if np.linalg.norm(rr*spec.weight)<score:
                x=trial
                accepted=h
                break
        rec["step"]=accepted
        if not accepted:
            break
    return x,dict(history=hist,pinned_first_derivative=float(spec.pin@x),shape_free=shape_free)


def rotation_delta(N,D,V):
    den=D*D+dots(N,N)
    a=np.cross(N,V)
    return 2*(D[:,:,None]*a+np.cross(N,a))/den[:,:,None]


def at_time(fields,t):
    N=sum(t**i*v[0] for i,v in enumerate(fields,start=1))
    D=1+sum(t**i*v[3] for i,v in enumerate(fields,start=1))
    return N,D


def all_time_positions(base,P,L,degree,c,material,opt,times):
    nshape=len(material)
    g=Shape(base,material)
    J=L+int(opt.get("position_extra",12))
    nz=int(1.65*J)+8
    z,wt,p=mesh(nz,4*J+12,.19)
    grid=Spec(base,P,z,wt,p,L,degree,nshape)
    coef=c
    fields=grid.fields(coef)
    bp=grid.polar if J==L else Basis(z,p,J,"polar")
    X,E,H=reference(g,P,z,p)
    weights=wt[:,None,None]/len(p)
    zz,ww,pp=mesh(nz+5,len(p)+11,.39)
    bh=Basis(zz,pp,J,"polar")
    Xh,Eh,Hh=reference(g,P,zz,pp)
    equator=Spec(base,P,np.array([0.]),np.ones(1),pp,L,degree,nshape)
    ef=equator.fields(coef)
    rad_upper=2.2+2*sum(abs(v)/(i+1)**2 for i,v in enumerate(material))/np.sqrt(min(P[:2]))
    def row(t):
        N,D=at_time(fields,t)
        grad=bp.adjoint(None,weights*rotation_delta(N,D,E),weights*rotation_delta(N,D,H))
        eig=bp.degrees*(bp.degrees+1)
        dev=np.divide(grad,eig,out=np.zeros_like(grad),where=eig>0)
        F,T,V=bh.apply(dev)
        F+=Xh
        T+=Eh
        V+=Hh
        E0,G0=dots(Eh,Eh),dots(Hh,Hh)
        gram=[(dots(T,T)-E0)/E0,(dots(T,V)-dots(Eh,Hh))/np.sqrt(E0*G0),
              (dots(V,V)-G0)/G0]
        aa,dd=at_time(ef,t)
        received=None if min(abs(dd[0]))<1.e-8 else float(2*np.mean(aa[0,:,2]/dd[0]*np.sin(3*pp)))
        ix=np.unique(np.linspace(0,len(zz)-1,min(19,len(zz)),dtype=int))
        iy=np.unique(np.linspace(0,len(pp)-1,min(43,len(pp)),dtype=int))
        XS=symmetric_cloud(Xh[ix[:,None],iy])
        FS=symmetric_cloud(F[ix[:,None],iy])
        dist=minimax_material(XS,FS,25)
        dist.pop("lower_over_D_upper_2p2",None)
        dist["lower_over_designed_diameter_upper"]=dist["lower"]/rad_upper
        radius_normal=np.cross(T,V)
        radius_normal/=np.sqrt(dots(radius_normal,radius_normal))[:,:,None]
        NN=symmetric_cloud(radius_normal[ix[:,None],iy])
        ball=float("inf")
        for a,n in zip(FS,NN,strict=True):
            d=FS-a
            ds=dots(d,d)
            nl=2*abs(d@n)
            good=(ds>1.e-19)&(nl>1.e-18)
            if np.any(good):
                ball=min(ball,float(min(ds[good]/nl[good])))
        return dict(r=float(t),actual_equatorial_sine3=received,
                    gram_component_max=[float(np.max(abs(v))) for v in gram],
                    material=dist,sampled_tangent_ball_radius=ball,
                    moment=moments(F,T,V,ww[:,None]/len(pp)))
    return dict(designed_diameter_upper=float(rad_upper),readings=[row(t) for t in times])


def main(old,cfg,previous,out,group):
    begin=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("common_rational",{}))
    d=int(opt.get("time_degree",2))
    if d<1 or d>4:
        raise ValueError("time degree must be between one and four")
    if previous["group"]!=group:
        raise ValueError("source belongs to another material ray")
    mid=lambda v:sum(map(Fraction,v))/2
    q2=mid(old["mixed_roots"][group]["q_squared"])
    phys=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
              sigma=str(old["sigma"]),q_squared=str(q2),canonical_seed_ratio=str(mid(old["mixed_roots"][group]["mixed_ratio"])))
    if phys!=previous["metric"]:
        raise ValueError("source material does not match the actual H106 shape")
    orig,archive=restore(previous)
    target=float(opt.get("first_derivative_pin",max(archive)))
    if not target>0:
        raise ValueError("nonzero positive initial loading coefficient required")
    use=sorted(t for t in archive if t<=target+1.e-14)
    archive={t:archive[t] for t in use}
    report=dict(identity=cfg["identity"],group=group,static=cfg["static"],metric_before=phys,
                source_degree=orig,source_loads=use,time_degree=d,first_derivative_pin=target,levels=[])
    def emit(label,v):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_COMMON_RATIONAL",label,json.dumps(_json_numbers(v),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-begin-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        q=np.sqrt(_fraction(q2))
        P=np.array([float(_fraction(old["sigma"])+q),float(_fraction(old["sigma"])-q),1.])
        g=PoleGreenGrid(old,cfg,128,7)
        nc=int(opt.get("shape_coordinates",9))
        last=None
        fixed_shape=None
        for i,L in enumerate(opt.get("degrees",[22,32,42])):
            z,wt,p=mesh(int(1.5*L)+5,4*L+10,.031)
            spec=Spec(g,P,z,wt,p,L,d,nc)
            zz,ww,pp=mesh(len(z)+7,len(p)+9,.377)
            check=Spec(g,P,zz,ww,pp,L,d,nc)
            x=fit_source(spec,archive,target)
            if last is not None:
                template=spec.pad(x)
                x=np.array([last.get(k,v) for k,v in template.items()])
            if fixed_shape is not None:
                x[spec.cs]=fixed_shape
            entry=dict(degree=L,initial_full_coefficients=check.scores(x))
            report["levels"].append(entry)
            shape_free=(i<int(opt.get("design_levels",1)))
            x,entry["solver"]=nonlinear(spec,x,target,opt,shape_free)
            if i+1>=int(opt.get("design_levels",1)) and fixed_shape is None:
                fixed_shape=x[spec.cs].copy()
            entry["material_coefficients"]=x[spec.cs].tolist()
            entry["holdout"]=check.scores(x)
            entry["positions"]=all_time_positions(g,P,L,d,x,x[spec.cs],opt,
                opt.get("time_samples",[0.,.25,.5,.75,1.]))
            entry["coefficients"]=x.tolist()
            last=spec.pad(x)
            emit("level",dict(degree=L,time_degree=d,shape_free=shape_free,
                 shape=entry["material_coefficients"],holdout=entry["holdout"],
                 largest_time=entry["positions"]["readings"][-1]))
            save()
        report["status"]="all time coefficients solved jointly and one designed material frozen on refinement"
    except (ValueError,ArithmeticError,OverflowError,np.linalg.LinAlgError) as e:
        report.update(status="rational path reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),completed_levels=sum("holdout" in row for row in report["levels"])))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                       summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--group",required=True,type=int)
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","previous")),a.out,a.group)
