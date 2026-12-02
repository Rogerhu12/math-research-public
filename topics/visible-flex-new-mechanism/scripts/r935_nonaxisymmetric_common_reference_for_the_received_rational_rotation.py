"""Reread a received complete-time rotation and design a nonaxisymmetric material.

All time coefficients have the same reference. For fixed rotations their
meridian and nonaxisymmetric normal shape coefficients are solved by one
bounded linear least-squares problem. A six-column local rank reading also
tests whether any two independent tangent columns could close these rotations.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.optimize import lsq_linear

from r935_one_material_for_the_full_rational_rotation_polynomial import (
    Shape, Spec, at_time, nonlinear, rotation_delta,
)
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import (
    Basis, dots, mesh, moments, reference, symmetric_cloud,
)
from r935_continue_the_received_full_cayley_fields_to_larger_fixed_loads import (
    position_hessians, minimax_material,
)
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction, _json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


class General(Spec):
    def __init__(self,base,P,z,wt,p,L,d,mer_degree,shape_degree):
        super().__init__(base,P,z,wt,p,L,d,mer_degree)
        self.mer=mer_degree
        self.shape_basis=Basis(z,p,shape_degree,"polar")
        self.inds=[i for i,(k,l,m) in enumerate(self.shape_basis.keys) if k==0 and m>=2 and m%2==0]
        self.ell=[self.shape_basis.keys[i][1] for i in self.inds]
        zr=z[:,None]
        us=np.sqrt(1-zr*zr)
        cp,sp=np.cos(p)[None,:],np.sin(p)[None,:]
        self.round,self.Rt,self.Rp=(np.empty_like(self.E0) for _ in range(3))
        self.round[:,:,0],self.round[:,:,1],self.round[:,:,2]=us*cp,us*sp,zr
        self.Rt[:,:,0],self.Rt[:,:,1],self.Rt[:,:,2]=zr*cp,zr*sp,-us
        self.Rp[:,:,0],self.Rp[:,:,1],self.Rp[:,:,2]=-sp,cp,0.
        for i,l in zip(self.inds,self.ell,strict=True):
            cc=np.zeros(self.shape_basis.size)
            cc[i]=1/(l+1)**2
            v,t,h=(a[:,:,0,None] for a in self.shape_basis.apply(cc))
            self.dE.append(t*self.round+v*self.Rt)
            self.dH.append(h*self.round+v*self.Rp)
        self.nc=mer_degree+len(self.inds)
        self.cs=slice(self.cs.start,self.cs.start+self.nc)
        self.size=self.cs.stop
        self.degrees=np.r_[self.degrees,np.zeros(len(self.inds))]
        self.pin=np.r_[self.pin,np.zeros(len(self.inds))]

    def normal_coeff(self,c):
        cc=np.zeros(self.shape_basis.size)
        cc[self.inds]=c[self.mer:]/(1+np.asarray(self.ell))**2
        return cc

    def geometry(self,c,second=False):
        central=Shape(self.base,c[:self.mer])
        X,E,H=reference(central,self.P,self.z,self.p)
        cc=self.normal_coeff(c)
        phi,pt,pp=(a[:,:,0,None] for a in self.shape_basis.apply(cc))
        X+=phi*self.round
        E+=pt*self.round+phi*self.Rt
        H+=pp*self.round+phi*self.Rp
        if not second:
            return X,E,H
        sh=central.shape_at(np.arctanh(self.z))
        z=self.z[:,None]
        u=np.sqrt(1-z*z)
        co,si=np.cos(self.p)[None,:],np.sin(self.p)[None,:]
        sc=np.sqrt(self.P)
        rx,rxx,rho=(np.asarray(v,dtype=float)[:,None] for v in (sh.rhox,sh.rxx,sh.rho))
        rt=-rx/u
        rtt=(rxx+z*rx)/u**2
        a,b,e=(np.empty_like(X) for _ in range(3))
        a[:,:,0],a[:,:,1],a[:,:,2]=rtt*co/sc[0],rtt*si/sc[1],-z
        b[:,:,0],b[:,:,1],b[:,:,2]=(-rt/u+z*rho/u**2)*si/sc[0],(rt/u-z*rho/u**2)*co/sc[1],0.
        e[:,:,0],e[:,:,1],e[:,:,2]=(-rho/u**2+z*rt/u)*co/sc[0],(-rho/u**2+z*rt/u)*si/sc[1],-z
        tt,mp,aa=(v[:,:,0,None] for v in position_hessians(self.shape_basis,cc))
        a+=(tt-phi)*self.round+2*pt*self.Rt
        b+=mp*self.round+pt*self.Rp+pp*self.Rt
        e+=(aa-phi)*self.round+2*pp*self.Rp
        return X,E,H,a,b,e

    def scores(self,x):
        K,state=self.residual(x)
        _,E,H,_,_=state
        area=np.sqrt(dots(np.cross(E,H),np.cross(E,H)))
        fields=state[0]
        norms=np.sqrt(dots(K,K))/area[None]
        dl=1-sum(abs(f[3]) for f in fields)
        global_lower=1.
        for a,b,v,h in self.rows:
            global_lower-=float(np.sum(np.sqrt(2*(2*self.polar.degrees[h]+1))*abs(x[b])))
        return dict(coefficient_rms=np.sqrt(np.sum(norms**2*self.wt[None,:,None]/len(self.p),axis=(1,2))).tolist(),
                    coefficient_maxima=np.max(norms,axis=(1,2)).tolist(),
                    material_min_sampled_area=float(np.min(area)),sampled_all_time_D_lower=float(np.min(dl)),
                    global_all_time_D_lower=global_lower,
                    sampled_all_time_body_curl_upper=(float(np.max(2*np.sum(norms,axis=0)/dl**2)) if np.min(dl)>0 else None))


def skew(a):
    out=np.zeros((*a.shape[:-1],3,3))
    out[...,0,1]=-a[...,2]
    out[...,0,2]=a[...,1]
    out[...,1,0]=a[...,2]
    out[...,1,2]=-a[...,0]
    out[...,2,0]=-a[...,1]
    out[...,2,1]=a[...,0]
    return out


def local_rank(spec,x):
    _,(_,E,H,U,V)=spec.residual(x)
    blocks=[]
    scales=[]
    for a,b in zip(U,V,strict=True):
        scale=float(np.sqrt(np.mean(dots(a,a)+dots(b,b))))
        if scale:
            blocks.append(np.concatenate((-skew(b),skew(a)),axis=-1)/scale)
            scales.append(scale)
    M=np.concatenate(blocks,axis=-2)
    _,s,v=np.linalg.svd(M,full_matrices=False)
    if s.shape[-1]<6:
        return dict(rows=M.shape[-2],unconstrained_local_rank=True,per_coefficient_scales=scales)
    ratio=s[...,-1]/np.maximum(s[...,0],1.e-30)
    tangent=v[...,-1,:]
    actual=np.concatenate((E,H),axis=-1)
    align=abs(np.sum(tangent*actual,axis=-1))/np.linalg.norm(actual,axis=-1)
    area=2*np.linalg.norm(np.cross(tangent[...,:3],tangent[...,3:]),axis=-1)
    witness=np.unravel_index(np.argmax(ratio),ratio.shape)
    return dict(rows=M.shape[-2],per_coefficient_scales=scales,quantiles=[0,.25,.5,.75,1],
                smallest_over_largest=np.quantile(ratio,[0,.25,.5,.75,1]).tolist(),
                alignment_with_actual_material=np.quantile(align,[0,.25,.5,.75,1]).tolist(),
                normalized_tangent_pair_area=np.quantile(area,[0,.25,.5,.75,1]).tolist(),
                greatest_ratio_material=[float(spec.z[witness[0]]),float(spec.p[witness[1]])],
                witness_singular_values=s[witness].tolist())


def variable_projection(spec,x,box):
    # Stream the tall common-reference fit through exact QR algebra, rather
    # than squaring its condition by forming A^T A. The baseline with c=0
    # is the original material, while the input can carry a prior design.
    baseline=x.copy()
    baseline[spec.cs]=0.
    raw,(_,E,H,U,V)=spec.residual(baseline)
    R=None
    for k,(a,b) in enumerate(zip(U,V,strict=True)):
        A=np.column_stack([((np.cross(a,dh)-np.cross(b,de))*spec.weight).ravel()
                           for de,dh in zip(spec.dE,spec.dH,strict=True)])
        leaf=np.column_stack((A,-(raw[k]*spec.weight).ravel()))
        if R is not None:
            leaf=np.vstack((R,leaf))
        R=np.linalg.qr(leaf,mode="r")
    mat,rhs=R[:,:spec.nc],R[:,spec.nc]
    before=float(np.linalg.norm(mat@x[spec.cs]-rhs))
    fit=lsq_linear(mat,rhs,bounds=(-box,box),tol=1.e-13,lsmr_tol=1.e-13,max_iter=500)
    after=float(np.linalg.norm(mat@fit.x-rhs))
    best=x.copy()
    if after<before:
        best[spec.cs]=fit.x
    return best,dict(initial_residual=before,linear_minimum=after,accepted=after<before,
                    rank=int(np.linalg.matrix_rank(mat)),singular_values=np.linalg.svd(mat,compute_uv=False).tolist(),
                    active_bounds=fit.active_mask.tolist(),optimality=float(fit.optimality),iterations=fit.nit)

def positions(g,P,L,d,m,c,nsh,opt):
    extra=int(opt.get("position_extra",12))
    J=max(L+extra,nsh+2)
    nz=int(1.5*J)+7
    zz,wt,p=mesh(nz,4*J+12,.13)
    grid=General(g,P,zz,wt,p,L,d,m,nsh)
    cp=c[grid.cs]
    X,E,H=grid.geometry(cp)
    f=grid.fields(c)
    pos=Basis(zz,p,J,"polar")
    z,w,pp=mesh(nz+4,len(p)+13,.319)
    hold=General(g,P,z,w,pp,L,d,m,nsh)
    orig,Et,Hp,TT,MP,PP=hold.geometry(cp,True)
    bh=Basis(z,pp,J,"polar")
    refgram=dots(Et,Et),dots(Et,Hp),dots(Hp,Hp)
    radius_extra=sum(abs(v)*np.sqrt(2*l+1)/(l+1)**2 for v,l in zip(cp[m:],grid.ell,strict=True))
    diam=2.2+2*sum(abs(v)/(i+1)**2 for i,v in enumerate(cp[:m]))/np.sqrt(min(P[:2]))+2*radius_extra
    ix=np.unique(np.linspace(0,len(z)-1,min(21,len(z)),dtype=int))
    iy=np.unique(np.linspace(0,len(pp)-1,min(45,len(pp)),dtype=int))
    base=symmetric_cloud(orig[ix[:,None],iy])
    wgt=wt[:,None,None]/len(p)
    prob=[]
    for t in opt.get("time_samples",[0.,.25,.5,.75,1.]):
        a,b=at_time(f,t)
        grad=pos.adjoint(None,wgt*rotation_delta(a,b,E),wgt*rotation_delta(a,b,H))
        lap=pos.degrees*(pos.degrees+1)
        u=np.divide(grad,lap,out=np.zeros_like(grad),where=lap>0)
        dev,dt,dp=bh.apply(u)
        F,T,V=orig+dev,Et+dt,Hp+dp
        tt,mp,aa=position_hessians(bh,u)
        n=np.cross(T,V)
        n/=np.sqrt(dots(n,n))[:,:,None]
        e,ff,gg=dots(T,T),dots(T,V),dots(V,V)
        l,mi,nu=dots(n,TT+tt),dots(n,MP+mp),dots(n,PP+aa)
        det=e*gg-ff**2
        tr=(gg*l-2*ff*mi+e*nu)/det
        gauss=(l*nu-mi**2)/det
        k=(abs(tr)+np.sqrt(np.maximum(0.,tr**2-4*gauss)))/2
        ee,f0,g0=refgram
        err=[(e-ee)/ee,(ff-f0)/np.sqrt(ee*g0),(gg-g0)/g0]
        fc=symmetric_cloud(F[ix[:,None],iy])
        normals=symmetric_cloud(n[ix[:,None],iy])
        mm=minimax_material(base,fc,35)
        mm.pop("lower_over_D_upper_2p2",None)
        mm["lower_over_designed_diameter_upper"]=mm["lower"]/diam
        rad=float("inf")
        for pt,no in zip(fc,normals,strict=True):
            v=fc-pt
            size=dots(v,v)
            proj=2*abs(v@no)
            good=(size>1.e-20)&(proj>1.e-18)
            if np.any(good):
                rad=min(rad,float(np.min(size[good]/proj[good])))
        prob.append(dict(time=float(t),gram_component_max=[float(np.max(abs(a))) for a in err],
                         minimum_sampled_material_area=float(np.min(np.sqrt(det))),
                         sampled_curvature_radius=float(1/max(k.ravel())),sampled_pair_radius=rad,
                         material=mm,moment=moments(F,T,V,w[:,None]/len(pp))))
    return dict(diameter_upper=diam,readings=prob)


def main(old,cfg,previous,out):
    begin=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("general_common_material",{}))
    opt.setdefault("shape_box",.35)
    base=previous["metric_before"]
    group=int(previous["group"])
    q=np.sqrt(_fraction(base["q_squared"]))
    P=np.array([float(_fraction(base["sigma"])+q),float(_fraction(base["sigma"])-q),1.])
    mid=lambda v:sum(map(Fraction,v))/2
    expected=dict(a=str(old["profile_a"]),bd=[str(mid(v)) for v in old["static_proof"]["rectangle"]],
                  sigma=str(old["sigma"]),q_squared=str(mid(old["mixed_roots"][group]["q_squared"])),
                  canonical_seed_ratio=str(mid(old["mixed_roots"][group]["mixed_ratio"])))
    if expected!=base:
        raise ValueError("received material does not belong to this octic center")
    nmer=len(next(v for v in previous["levels"] if v.get("material_coefficients"))["material_coefficients"])
    nsh=int(opt.get("shape_degree",10))
    d=int(previous["time_degree"])
    target=float(previous["first_derivative_pin"])
    source=max((v for v in previous["levels"] if "coefficients" in v),key=lambda v:v["degree"])
    report=dict(identity=cfg["identity"],static=cfg["static"],group=group,metric_before=base,
        source_identity=previous["identity"],time_degree=d,first_derivative_pin=target,
        received_spatial_degree=source["degree"],levels=[])
    def emit(label,obj):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_GENERAL_MATERIAL",label,json.dumps(_json_numbers(obj),separators=(",",":"),allow_nan=False),flush=True)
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
        g=PoleGreenGrid(old,cfg,128,7)
        mini=Spec(g,P,np.array([.36]),np.array([1.]),np.array([.29]),source["degree"],d,nmer)
        seeded=mini.pad(np.asarray(source["coefficients"],dtype=float))
        degrees=opt.get("degrees",[source["degree"],source["degree"]+10])
        fixed=None
        for layer,L in enumerate(degrees):
            z,wt,p=mesh(int(1.5*L)+5,4*L+10,.023)
            grid=General(g,P,z,wt,p,L,d,nmer,nsh)
            zz,ww,pp=mesh(len(z)+6,len(p)+9,.271)
            hold=General(g,P,zz,ww,pp,L,d,nmer,nsh)
            x=np.array([seeded.get(k,0.) for k in grid.pad(np.zeros(grid.size))])
            if fixed is not None:
                x[grid.cs]=fixed
            row=dict(degree=L,initial=hold.scores(x),initial_local_rank=local_rank(hold,x))
            report["levels"].append(row)
            free=layer<int(opt.get("design_levels",1))
            if free:
                x,qr=variable_projection(grid,x,float(opt.get("shape_box",.35)))
                row["fixed_rotations_linear_design"]=qr
                row["after_linear_shape"]=hold.scores(x)
            x,row["solver"]=nonlinear(grid,x,target,opt,free)
            if free:
                x,qr=variable_projection(grid,x,float(opt.get("shape_box",.35)))
                row["final_linear_design"]=qr
            if layer+1>=int(opt.get("design_levels",1)) and fixed is None:
                fixed=x[grid.cs].copy()
            row["holdout"]=hold.scores(x)
            row["final_local_rank"]=local_rank(hold,x)
            row["meridian_shape"]=x[grid.cs][:nmer].tolist()
            row["normal_shape_modes"]=[grid.shape_basis.keys[i] for i in grid.inds]
            row["nonaxisymmetric_shape"]=x[grid.cs][nmer:].tolist()
            row["positions"]=positions(g,P,L,d,nmer,x,nsh,opt)
            row["coefficients"]=x.tolist()
            seeded=grid.pad(x)
            emit("joint_material",dict(L=L,design=free,rank=row["final_local_rank"],holdout=row["holdout"],
                    final_time=row["positions"]["readings"][-1]))
            save()
        report["status"]="one general reference fitted jointly for every time coefficient and frozen for refinement"
    except (ArithmeticError,ValueError,OverflowError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="general design reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),complete=sum("coefficients" in v for v in report["levels"])))
    raw=save()
    emit("receipt",dict(bytes=len(raw),summary_sha256=hashlib.sha256(raw).hexdigest(),
                        exclusive_science_ns=report["exclusive_science_ns"]))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","previous","out"):
        p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args()
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","previous")),a.out)
