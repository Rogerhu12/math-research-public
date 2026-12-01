#!/usr/bin/env python3
"""Run157 entire-world audit and complete finite artifacts.

This performs the FULL predeclared numerical audit, including every ordered
normal-chord pair in each of its 17 whole-body meshes. It does not turn finite
sampling into an all-point or all-time certificate. JSON keeps that distinction
explicit. A positive sampled reach is an upper test on the true infimum, never
a reported lower bound on reach. No --quick option exists.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import time
import numpy as np
import torch
from r1233_world_geometry import (
    Geometry, Layout, STAGES, F0, L_BAND, MOVIE_WINDOW, A_WORLD,
    time_basis, metric_descriptor, sha_json, manifest, tt, anchor_banks,
    sampled_constraint_report,
)
from r1233_joint_solver import (load_state, load_anchor_state, validate_state, atomic_json,
                                 source_identity, environment_identity)

AUDIT_LEVELS=(
    {"name":"A1","nu":96,"nv":384,"nt":33,"nw":40},
    {"name":"A2","nu":160,"nv":640,"nt":65,"nw":64},
)
PAIR_BUDGET={"times":17,"cap_meridian_nodes":33,"angular_nodes":192,
             "band_meridian_nodes":17,"row_block":128,"target_radius":0.398}
MESH_TIMES=(0.,.25,.5,.75,1.)

def npv(t):
    return t.detach().cpu().numpy()

class UndefinedMaterialGeometry(ValueError):
    """A requested material position or normal is undefined at a sampled label."""


def finite_json(value):
    if isinstance(value,dict):
        return {key:finite_json(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):
        return [finite_json(item) for item in value]
    if isinstance(value,(float,np.floating)) and not np.isfinite(value):
        return None
    return value


def unit_vectors(vectors):
    lengths=np.linalg.norm(vectors,axis=-1,keepdims=True)
    valid=np.isfinite(lengths)&(lengths>0)
    return np.divide(vectors,lengths,out=np.full_like(vectors,np.nan),where=valid)



def file_identity(path):
    path=Path(path); digest=hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block=stream.read(1024*1024)
            if not block:break
            digest.update(block)
    return {"bytes":path.stat().st_size,"sha256":digest.hexdigest()}


def maximum_defined(values):
    values=list(values)
    return max(values) if values and all(v is not None and math.isfinite(float(v)) for v in values) else None


class CompleteTimeSeries:
    """Only complete, immutable, consecutively indexed original time slices."""
    def __init__(self,out,kind,state_binding,budget,times):
        self.out=Path(out)
        self.directory=self.out.with_name(self.out.stem+".times")
        self.times=[float(t) for t in times]
        self.header={"schema":"run157-original-audit-time-series-v1",
                     "kind":kind,"actual_state_binding":state_binding,
                     "original_budget":budget,
                     "original_time_hex":[t.hex() for t in self.times]}
        self.digest=sha_json(self.header)
        self.rows=[]
        self.directory.mkdir(parents=True,exist_ok=True)
        header=self.directory/"series-identity.json"
        files=sorted(self.directory.glob("time-*.json"))
        if header.exists():
            if json.loads(header.read_text())!=self.header:
                raise RuntimeError("Audit resume changed source, input, stage, state, anchor, budget or time grid")
        else:
            if files or self.out.exists():
                raise RuntimeError("Existing audit data lack the original complete time-series identity")
            atomic_json(header,self.header)
        for index,path in enumerate(files):
            if index>=len(self.times) or path.name!=f"time-{index:05d}.json":
                raise RuntimeError("Audit time slices are not a continuous original prefix")
            record=json.loads(path.read_text())
            if (record.get("time_series_identity_sha256")!=self.digest or
                type(record.get("time_index")) is not int or record["time_index"]!=index or
                record.get("original_time_hex")!=self.times[index].hex() or
                record.get("complete_original_time") is not True):
                raise RuntimeError("Completed audit time has a different identity or incomplete budget")
            row=record["row"]
            if record.get("row_sha256")!=sha_json(row):
                raise RuntimeError("Completed original audit row bytes changed")
            self.validate_row(index,row)
            self.rows.append(row)
        if self.out.exists() and len(self.rows)!=len(self.times):
            raise RuntimeError("A completed audit-level report is missing original time slices")
        print(json.dumps({"event":"restore_original_audit_times","kind":kind,
                          "time_series_identity_sha256":self.digest,
                          "completed_original_prefix":len(self.rows),
                          "declared_original_times":len(self.times)}),flush=True)

    def validate_row(self,index,row):
        if (type(row.get("actual_time_index")) is not int or row["actual_time_index"]!=index or
            not isinstance(row.get("t"),(int,float)) or
            float(row["t"]).hex()!=self.times[index].hex()):
            raise RuntimeError("Audit row has a different original time label")
        budget=self.header["original_budget"]
        if self.header["kind"]=="quadrature":
            expected={"cap_nodes":budget["nu"]*budget["nv"],
                      "band_nodes":budget["nw"]*budget["nv"],
                      "full_circle_nodes":budget["nv"],
                      "all_requested_world_fields_evaluated":True}
            if row.get("actual_complete_grid")!=expected:
                raise RuntimeError("Audit quadrature time did not execute its full original grid")
            if len(row.get("cap_gram_max",[]))!=3 or len(row.get("band_gram_max",[]))!=3:
                raise RuntimeError("Audit row omits a required Gram component")
        elif self.header["kind"]=="normal_pairs":
            n=(budget["band_meridian_nodes"]+2*(budget["cap_meridian_nodes"]-2))*budget["angular_nodes"]+2
            if row.get("vertices")!=n or row.get("ordered_pairs_evaluated")!=n*(n-1):
                raise RuntimeError("Audit normal-pair time did not execute every original ordered pair")
        else:
            raise RuntimeError("Unknown original audit time-series kind")

    def append(self,index,row):
        if index!=len(self.rows) or index>=len(self.times):
            raise RuntimeError("Audit cannot skip, duplicate or rewrite an original time slice")
        row=finite_json(row)
        self.validate_row(index,row)
        path=self.directory/f"time-{index:05d}.json"
        if path.exists():
            raise RuntimeError("Completed audit times are immutable")
        record={"time_series_identity_sha256":self.digest,"time_index":index,
                "original_time_hex":self.times[index].hex(),"complete_original_time":True,
                "row_sha256":sha_json(row),"row":row,
                "actual_completion_environment":environment_identity(),
                "actual_completed_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
        atomic_json(path,record)
        self.rows.append(row)

    def complete(self,result):
        if len(self.rows)!=len(self.times):
            raise RuntimeError("A partial audit time series cannot become a completed level")
        result=finite_json({**result,
            "time_series_identity_sha256":self.digest,
            "actual_state_binding":self.header["actual_state_binding"],
            "original_time_checkpoint_directory":self.directory.name,
            "complete_original_time_slices":len(self.rows)})
        if self.out.exists():
            saved=json.loads(self.out.read_text())
            if saved!=result:
                raise RuntimeError("Completed audit-level report differs from its actual original time slices")
            return saved
        atomic_json(self.out,result)
        return result

def gauss_cheb(n):
    th=math.pi*(np.arange(n)+.5)/n
    u=(1-np.cos(th))/2
    # Barycentric differentiation on these actual u nodes.
    b=(-1.)**np.arange(n)*np.sin(th)
    dif=u[:,None]-u[None,:]
    np.fill_diagonal(dif,1.)
    D=(b[None,:]/b[:,None])/dif
    np.fill_diagonal(D,0.)
    np.fill_diagonal(D,-np.sum(D,axis=1))
    k=np.arange(2,n,2)
    w=(1+2*np.sum(np.cos(th[:,None]*k)/(1-k*k),axis=1))/n
    return u,w,D

def periodic_derivative(a,axis=1):
    n=a.shape[axis]
    freq=np.fft.fftfreq(n,1/n)
    shape=[1]*a.ndim; shape[axis]=n
    return np.fft.ifft(np.fft.fft(a,axis=axis)*(1j*freq).reshape(shape),axis=axis).real

def curvature(Fu,Fv,Fuu,Fuv,Fvv):
    cr=np.cross(Fu,Fv); area=np.linalg.norm(cr,axis=-1)
    normal=unit_vectors(cr)
    E=np.sum(Fu*Fu,axis=-1); B=np.sum(Fu*Fv,axis=-1); G=np.sum(Fv*Fv,axis=-1)
    det=area*area
    e=np.sum(normal*Fuu,axis=-1); b=np.sum(normal*Fuv,axis=-1); g=np.sum(normal*Fvv,axis=-1)
    valid=np.isfinite(det)&(det>0)
    H=np.divide(G*e-2*B*b+E*g,2*det,out=np.full_like(det,np.nan),where=valid)
    K=np.divide(e*g-b*b,det,out=np.full_like(det,np.nan),where=valid)
    op=np.abs(H)+np.sqrt(np.maximum(H*H-K,0.))
    return normal,area,H,K,op,(e,b,g)

def make_geom(state,freeze_record,freeze_identity):
    x,meta=load_state(state)
    stage=next(s for s in STAGES if s.name==meta["stage"])
    if stage not in STAGES[3:] or Path(state).parent.name!=stage.name:
        raise RuntimeError("Audit directory and frozen-stage identity disagree")
    if meta["frozen_metric_hash"]!=freeze_record["sha256"]:
        raise RuntimeError("Audit state changed frozen metric")
    if meta.get("source_identity")!=source_identity():
        raise RuntimeError("Audit source differs from the scientific run")
    if (meta.get("status")!="complete" or meta.get("completed_steps")!=stage.outer_steps or
        meta.get("declared_steps")!=stage.outer_steps or
        meta.get("manifest_hash")!=sha_json(manifest()) or meta.get("seed")!=freeze_record["chosen_seed"]):
        raise RuntimeError("Audit requires the completed frozen stage for the selected seed")
    anchor,binding=load_anchor_state(Path(state).parent,stage)
    if meta.get("anchor_identity")!=binding:
        raise RuntimeError("Audit state refers to a different numerical anchor")
    m=np.array([float.fromhex(h) for h in freeze_record["descriptor"]["coeff_hex"]])
    actual_m=x[Layout(stage).slices["metric"]]
    if (sha_json(metric_descriptor(actual_m))!=freeze_record["sha256"] or
        sha_json(freeze_record["descriptor"])!=freeze_record["sha256"] or
        sha_json(metric_descriptor(m))!=freeze_record["sha256"] or
        not np.array_equal(actual_m,m)):
        raise RuntimeError("Invalid frozen metric descriptor or coefficient vector")
    geom=Geometry(stage,anchor,m)
    geom.audit_state_binding={"schema":"run157-actual-complete-audit-state-v1",
        "stage":stage.name,"seed":meta["seed"],"completed_steps":meta["completed_steps"],
        "original_scientific_source_commit":os.environ.get("RUN157_SOURCE_COMMIT"),
        "original_root_run":os.environ.get("RUN157_ROOT_RUN"),
        "declared_steps":meta["declared_steps"],"manifest_hash":sha_json(manifest()),
        "source_identity":source_identity(),"actual_complete_state_file":file_identity(state),
        "actual_state_x_sha256":meta["x_sha256"],"actual_original_anchor":binding,
        "frozen_metric_sha256":freeze_record["sha256"],
        "actual_metric_vector_sha256":hashlib.sha256(np.asarray(actual_m,dtype="<f8").tobytes()).hexdigest(),
        "actual_frozen_input_identity":freeze_identity}
    return geom,x,meta

def full_quadrature(geom,x,lev,out):
    nu,nv,nt,nw=lev["nu"],lev["nv"],lev["nt"],lev["nw"]
    u,wu,D=gauss_cheb(nu); v=np.arange(nv)*2*math.pi/nv
    tl=(1-np.cos(math.pi*np.arange(nt)/(nt-1)))/2
    gx,gw=np.polynomial.legendre.leggauss(nw)
    w=(gx+1)*L_BAND/2; ww=gw*L_BAND/2
    series=CompleteTimeSeries(out,"quadrature",geom.audit_state_binding,lev,tl)
    rows=series.rows; allmax=np.zeros(6); meanmax=0.; meanbalance=0.
    with torch.no_grad():
        for it,t in enumerate(tl):
            if it<len(series.rows):continue
            cap=geom.cap(tt(x),u,v,[float(t)])
            F=npv(cap["F"])[:,:,0,:]
            Fu=npv(cap["Fu"])[:,:,0,:]; Fv=npv(cap["Fv"])[:,:,0,:]
            Fuu=np.einsum("ij,jvc->ivc",D,Fu)
            Fuv=periodic_derivative(Fu,1); Fvv=periodic_derivative(Fv,1)
            normal,area,H,K,op,II=curvature(Fu,Fv,Fuu,Fuv,Fvv)
            bd=cap["band"]
            cc=[npv(z)[:,0,:] for z in bd["C"]]
            rr=[npv(z)[:,0,:] for z in bd["R"]]
            a=w[:,None,None]-L_BAND/2
            BF=cc[0][None,...]+a*rr[0][None,...]
            BU=np.broadcast_to(rr[0][None,...],BF.shape)
            BV=cc[1][None,...]+a*rr[1][None,...]
            BUU=np.zeros_like(BF)
            BUV=np.broadcast_to(rr[1][None,...],BF.shape)
            BVV=cc[2][None,...]+a*rr[2][None,...]
            bn,ba,bh,bk,bop,bII=curvature(BU,BV,BUU,BUV,BVV)
            iq=lambda z:float(np.sum(wu[:,None]*z)*2*math.pi/nv)
            ib=lambda z:float(np.sum(ww[:,None]*z)*2*math.pi/nv)
            A=2*iq(area)+ib(ba)
            V=-(2*iq(np.sum(F*np.cross(Fu,Fv),axis=-1))+
                   ib(np.sum(BF*np.cross(BU,BV),axis=-1)))/3
            W=2*iq(H*H*area)+ib(bh*bh*ba)
            # The order-four world symmetry fixes just the origin, so the full area centroid is there.
            I=2*iq(np.sum(F*F,axis=-1)*area)+ib(np.sum(BF*BF,axis=-1)*ba)
            gcap=[float(torch.max(torch.abs(z))) for z in cap["gram"]]
            gband=[float(torch.max(torch.abs(z))) for z in geom.band_gram(bd,w)]
            allmax=np.maximum(allmax,gcap+gband)
            # In the exact fixed-g limit these are the two polar forced means.
            # We calculate them from the ACTUAL world second derivatives.
            alpha=npv(cap["alpha"]); f=F0*(1-u**4); fu=-4*F0*u**3
            dq=npv(bd["dq"])[:,0]
            ell2=II[0]/alpha[:,None]**2
            mix=II[1]/(alpha[:,None]*f[:,None]*dq[None,:])
            ang=II[2]/(f[:,None]**2*dq[None,:]**2)
            mbar=np.mean(mix*dq[None,:],axis=1)
            lbar=np.mean(ell2*dq[None,:],axis=1)
            cbar=np.mean(ang*dq[None,:],axis=1)
            # Mouth angular form is computed from actual band boundary geometry.
            GN=npv(bd["G"][0])[:,0,:]
            GNv=npv(bd["G"][1])[:,0,:]
            GNvv=npv(bd["G"][2])[:,0,:]
            mouth_energy=float(np.sum(np.sum(np.cross(GNv,GNvv)**2,axis=-1)/
                                      np.linalg.norm(GNv,axis=-1)**5)*2*math.pi/nv)
            WX=npv(bd["Fw"])[:,0,:]
            nn=unit_vectors(np.cross(WX,GNv))
            cm=np.sum(nn*GNvv,axis=-1)/(F0*F0*dq*dq)
            cmbar=float(np.mean(cm*dq))
            bal=F0*cmbar+float(np.sum(wu*fu*lbar))
            maxmean=float(np.max(np.abs(f*f*mbar)))
            meanmax=float(np.maximum(meanmax,maxmean))
            meanbalance=float(np.maximum(meanbalance,abs(bal)))
            quality={"min_q0_prime":float(torch.min(1+bd["k"][1]-L_BAND*bd["p"][1]/(2*F0))),
                     "min_q1_prime":float(torch.min(bd["dq"])),
                     "max_abs_theta_prime":float(torch.max(torch.abs(bd["theta"][1]))),
                     "kappa":float(cap["kappa"]),
                     "max_cap_radius":float(np.max(np.linalg.norm(F,axis=-1))),
                     "min_cap_vertical_speed":float(np.min(Fu[...,2]/alpha[:,None])),
                     "max_pole_curvature":float(torch.max(cap["kappa"]*(
                         torch.sqrt(1+cap["eta"]**2)+torch.abs(cap["eta"])))),
                     "pole_height_range":[float(cap["pole_z"][0]),float(cap["pole_z"][0])]}
            issues={"cap_invalid_curvature_nodes":int(np.count_nonzero(~np.isfinite(op))),
                    "band_invalid_curvature_nodes":int(np.count_nonzero(~np.isfinite(bop))),
                    "mouth_invalid_normal_nodes":int(np.count_nonzero(~np.isfinite(cm))),
                    "nonfinite_gram_components":int(np.count_nonzero(~np.isfinite(gcap+gband))),
                    "nonfinite_integrals":int(np.count_nonzero(~np.isfinite([A,V,W,I,mouth_energy,bal,maxmean]))),
                    "invalid_cap_position_nodes":int(np.count_nonzero(~np.all(np.isfinite(F),axis=-1))),
                    "invalid_band_position_nodes":int(np.count_nonzero(~np.all(np.isfinite(BF),axis=-1)))}
            row={
                "t":float(t),"cap_gram_max":gcap,"band_gram_max":gband,
                "area_quadrature":A,"signed_volume_quadrature":V,
                "willmore_quadrature":W,"central_second_moment_quadrature":I,
                "actual_mouth_bending_energy_quadrature":mouth_energy,
                "cap_operator_curvature_sample_max":float(np.max(op)),
                "band_operator_curvature_sample_max":float(np.max(bop)),
                "min_area_density":float(np.minimum(np.min(area),np.min(ba))),
                "max_cap_radius_sample":float(np.max(np.linalg.norm(F,axis=-1))),
                "forced_f_squared_mean_M_max":maxmean,
                "forced_mean_C_mouth_balance":bal,
                "pole_eta":float(cap["eta"][0]),
                "pole_height":float(cap["pole_z"][0]),
                "sample_issues":issues,"all_measured_quantities_defined":not any(issues.values()),
                "sampled_constraints":sampled_constraint_report(quality),
                "sampled_constraint_values":quality,"numerical_only":True,
            }
            row["actual_time_index"]=it
            row["actual_complete_grid"]={
                "cap_nodes":F.shape[0]*F.shape[1],"band_nodes":BF.shape[0]*BF.shape[1],
                "full_circle_nodes":len(v),"all_requested_world_fields_evaluated":True}
            series.append(it,row)
            print(json.dumps({"event":"whole_world_quadrature","level":lev["name"],
                              "time_index":it,"time_count":nt,"t":float(t),
                              "gram_max":finite_json(float(np.max(gcap+gband)))}),flush=True)
    allmax=[maximum_defined((r["cap_gram_max"]+r["band_gram_max"])[j] for r in rows) for j in range(6)]
    meanmax=maximum_defined(r["forced_f_squared_mean_M_max"] for r in rows)
    meanbalance=maximum_defined(abs(r["forced_mean_C_mouth_balance"])
                               if r["forced_mean_C_mouth_balance"] is not None else None for r in rows)
    result={"level":lev,"stage":geom.stage.name,"all_time_samples":rows,
            "full_time_nodes_evaluated":len(rows),"all_sampled_geometry_defined":all(
                r["all_measured_quantities_defined"] for r in rows),
            "sampled_constraints_all_pass":all(r["sampled_constraints"]["all_pass"] for r in rows),
            "undefined_numerical_values_are_null":True,
            "componentwise_max_over_full_grid":allmax,
            "forced_mean_M_max":meanmax,"forced_mean_C_balance_max":meanbalance,
            "all_angle_certificate":False,"all_time_certificate":False,
            "curvature_bounds_are_samples":True}
    return series.complete(result)

def whole_mesh(geom,x,t):
    n=PAIR_BUDGET["cap_meridian_nodes"]; nv=PAIR_BUDGET["angular_nodes"]
    nw=PAIR_BUDGET["band_meridian_nodes"]
    u=(1-np.cos(math.pi*np.arange(n)/(n-1)))/2
    ui=u[1:-1]; v=np.arange(nv)*2*math.pi/nv
    w=np.linspace(0,L_BAND,nw)
    with torch.no_grad():
        cap=geom.cap(tt(x),ui,v,[float(t)])
        CF=npv(cap["F"])[:,:,0,:]
        CU=npv(cap["Fu"])[:,:,0,:]; CV=npv(cap["Fv"])[:,:,0,:]
        cn=unit_vectors(-np.cross(CU,CV))
        bd=cap["band"]
        C=npv(bd["C"][0])[:,0,:]; Cp=npv(bd["C"][1])[:,0,:]
        R=npv(bd["R"][0])[:,0,:]; Rp=npv(bd["R"][1])[:,0,:]
        BF=C[None,...]+(w[:,None,None]-L_BAND/2)*R[None,...]
        BV=Cp[None,...]+(w[:,None,None]-L_BAND/2)*Rp[None,...]
        bn=unit_vectors(-np.cross(R[None,...],BV))
        pole=float(cap["pole_z"][0])
    lower=CF@A_WORLD.T; ln=cn@A_WORLD.T
    vertices=np.concatenate((BF.reshape(-1,3),CF.reshape(-1,3),lower.reshape(-1,3),
                              np.array([[0,0,pole],[0,0,-pole]])),axis=0)
    normals=np.concatenate((bn.reshape(-1,3),cn.reshape(-1,3),ln.reshape(-1,3),
                             np.array([[0,0,1.],[0,0,-1.]])),axis=0)
    faces=[]; band_end=nw*nv; cap_count=(n-2)*nv
    def ann(a,b,reverse):
        for j in range(nv):
            jj=(j+1)%nv
            if reverse:
                faces.extend(((a[j],b[jj],b[j]),(a[j],a[jj],b[jj])))
            else:
                faces.extend(((a[j],b[j],b[jj]),(a[j],b[jj],a[jj])))
    for j in range(nw-1):
        ann(np.arange(j*nv,(j+1)*nv),np.arange((j+1)*nv,(j+2)*nv),True)
    last=np.arange((nw-1)*nv,nw*nv)
    for j in range(n-2):
        cur=np.arange(band_end+j*nv,band_end+(j+1)*nv)
        ann(last,cur,True); last=cur
    top=len(vertices)-2
    for j in range(nv):
        faces.append((last[j],last[(j+1)%nv],top))
    last=(np.arange(nv)+nv//4)%nv
    start=band_end+cap_count
    for j in range(n-2):
        cur=np.arange(start+j*nv,start+(j+1)*nv)
        ann(last,cur,False); last=cur
    bot=len(vertices)-1
    for j in range(nv):
        faces.append((last[j],bot,last[(j+1)%nv]))
    faces=np.asarray(faces,dtype=np.int64)
    return vertices,normals,faces

def pair_audit(geom,x,out):
    nt=PAIR_BUDGET["times"]; block=PAIR_BUDGET["row_block"]
    target=PAIR_BUDGET["target_radius"]; times=np.linspace(0,1,nt)
    series=CompleteTimeSeries(out,"normal_pairs",geom.audit_state_binding,PAIR_BUDGET,times)
    rows=series.rows
    for ti,t in enumerate(times):
        if ti<len(series.rows):continue
        F,N,faces=whole_mesh(geom,x,float(t))
        n=len(F)
        best=float("inf"); bestij=None; maxd2=-1.; maxij=None
        minmargin=float("inf"); evaluated=0; valid_positions=0; valid_normals=0
        coincident=0; near_count=0; near_min=float("inf"); near_collision=None
        for begin in range(0,n,block):
            end=min(n,begin+block)
            d2=np.zeros((end-begin,n))
            normaldot=np.zeros_like(d2)
            for axis in range(3):
                delta=F[None,:,axis]-F[begin:end,None,axis]
                d2+=delta*delta
                normaldot+=N[begin:end,None,axis]*delta
            offdiag=np.ones(d2.shape,dtype=bool)
            offdiag[np.arange(end-begin),np.arange(begin,end)]=False
            pd=offdiag&np.isfinite(d2)
            nd=pd&np.isfinite(normaldot)&(d2>0)
            valid_positions+=int(np.count_nonzero(pd))
            valid_normals+=int(np.count_nonzero(nd))
            coincident+=int(np.count_nonzero(pd&(d2==0)))
            near=pd&(d2<1e-20)
            near_count+=int(np.count_nonzero(near))
            if np.any(near):
                small=np.where(near,d2,np.inf)
                ij=np.unravel_index(np.argmin(small),small.shape)
                if small[ij]<near_min:
                    near_min=float(small[ij]); near_collision=[begin+int(ij[0]),int(ij[1]),near_min]
            denom=2*np.abs(normaldot)
            quo=np.full_like(d2,np.inf)
            with np.errstate(over="ignore"):
                np.divide(d2,denom,out=quo,where=nd&(denom>0))
            if np.any(nd):
                ij=np.unravel_index(np.argmin(quo),quo.shape)
                if quo[ij]<best:
                    best=float(quo[ij]); bestij=[begin+int(ij[0]),int(ij[1])]
                minmargin=min(minmargin,float(np.min((d2-target*denom)[nd])))
            if np.any(pd):
                finite_d2=np.where(pd,d2,-np.inf)
                ij=np.unravel_index(np.argmax(finite_d2),finite_d2.shape)
                if finite_d2[ij]>maxd2:
                    maxd2=float(finite_d2[ij]); maxij=[begin+int(ij[0]),int(ij[1])]
            evaluated+=(end-begin)*(n-1)
        if evaluated!=n*(n-1):
            raise RuntimeError("The full ordered-pair budget was not executed")
        valid_diameter=valid_positions==evaluated
        valid_quotients=valid_normals==evaluated
        row={
            "actual_time_index":ti,"t":float(t),"vertices":n,"faces":len(faces),
            "ordered_pairs_evaluated":evaluated,"finite_position_pairs":valid_positions,
            "defined_normal_chord_pairs":valid_normals,"coincident_ordered_pairs":coincident,
            "nonfinite_position_vertices":int(np.count_nonzero(~np.all(np.isfinite(F),axis=1))),
            "invalid_normal_vertices":int(np.count_nonzero(~np.all(np.isfinite(N),axis=1))),
            "diameter_sample_max":math.sqrt(maxd2) if valid_diameter else None,
            "diameter_pair":maxij if valid_diameter else None,
            "minimum_sample_normal_quotient":best if valid_quotients and math.isfinite(best) else None,
            "normal_quotient_pair":bestij if valid_quotients else None,
            "all_defined_quotients_infinite":valid_quotients and math.isinf(best),
            "minimum_finite_quotient_on_defined_subset":best if math.isfinite(best) else None,
            "target_radius":target,"minimum_sample_signed_margin":minmargin if valid_quotients else None,
            "near_collision_threshold_squared":1e-20,"near_collision_count":near_count,
            "near_collision_candidate":near_collision,"all_pair_quantities_defined":valid_quotients,
            "reach_lower_bound":None,"continuous_certificate":False}
        series.append(ti,row)
        print(json.dumps({"event":"all_ordered_normal_pairs_complete","time":float(t),
                          "pairs":evaluated,"sample_quotient":rows[-1]["minimum_sample_normal_quotient"],
                          "diameter_sample":rows[-1]["diameter_sample_max"]}),flush=True)
    result={"budget":PAIR_BUDGET,"times":rows,
            "all_sampled_pair_geometry_defined":all(r["all_pair_quantities_defined"] for r in rows),
            "all_ordered_pairs_in_declared_meshes":True,
            "all_points_of_surface":False,"all_times":False,
            "reason":"A sampled infimum does not give a reach lower bound."}
    return series.complete(result)

def material_witness(geom,x):
    v=np.array([0.,math.pi,math.pi/2,3*math.pi/2])
    with torch.no_grad():
        b=geom.band(geom.fields(tt(x)),v,[0.,1.])
        f=npv(b["C"][0])-L_BAND*npv(b["R"][0])/2
        d0=np.linalg.norm(f[0,0]-f[1,0])
        d1=np.linalg.norm(f[2,1]-f[3,1])
        q0=npv(b["q1"])-L_BAND*npv(b["p"][0])/F0
    return {"labels":{"first_pair":[[0.,0.],[0.,math.pi]],
                      "final_material_shift":math.pi/2},
            "initial_actual_chord":float(d0),"final_actual_chord":float(d1),
            "half_chord_difference":float(abs(d0-d1)/2),
            "actual_q0_at_axes":q0.tolist(),
            "max_axis_clock_roundoff":float(np.max(np.abs(q0-v[:,None]))),
            "argument":"Triangle inequality: every ambient Euclidean alignment moves at least one endpoint by half the chord-length change.",
            "actual_material_world_requires_accepted_clock":True,
            "defined_on_axis_samples":bool(np.isfinite([d0,d1]).all() and np.isfinite(q0).all() and
                                          np.max(np.abs(q0-v[:,None]))<=2e-12),
            "roundoff_enclosure":False}

def inverse_clock(geom,d,w,qtarget,t):
    """Actual fixed-material inverse, all 64 declared safeguarded Newton steps."""
    q=np.mod(np.asarray(qtarget,float),2*math.pi)
    v=q.copy(); lo=np.zeros_like(v); hi=np.full_like(v,2*math.pi)
    tb=time_basis([float(t)],geom.stage.nt)[0,1:]
    pc=np.asarray(d["p"])@tb
    kc=np.asarray(d["k"])@tb
    mp=2*geom.pind; mk=2*geom.kind
    coeff=MOVIE_WINDOW*geom.anchor["ap"]*float(t)
    for iteration in range(64):
        p0,k0=anchor_banks(v)
        p=p0[0]+np.sin(v[:,None]*mp)@pc-coeff*np.sin(2*v)
        pd=p0[1]+(np.cos(v[:,None]*mp)*mp)@pc-2*coeff*np.cos(2*v)
        k=k0[0]+np.sin(v[:,None]*mk)@kc
        kd=k0[1]+(np.cos(v[:,None]*mk)*mk)@kc
        error=v+k+(w-L_BAND/2)*p/F0-q
        derivative=1+kd+(w-L_BAND/2)*pd/F0
        if not np.all(np.isfinite(derivative)) or np.min(derivative)<=.05:
            raise UndefinedMaterialGeometry(f"material clock derivative at w={w}, t={t}, Newton step={iteration+1} fails the .05 guard")
        done=np.abs(error)<=3e-15
        lo=np.where((error<0)&~done,v,lo)
        hi=np.where((error>0)&~done,v,hi)
        proposal=v-error/derivative
        proposal=np.where((proposal>lo)&(proposal<hi),proposal,(lo+hi)/2)
        v=np.where(done,v,proposal)
    p0,k0=anchor_banks(v)
    p=p0[0]+np.sin(v[:,None]*mp)@pc-coeff*np.sin(2*v)
    k=k0[0]+np.sin(v[:,None]*mk)@kc
    last=v+k+(w-L_BAND/2)*p/F0-q
    pd=p0[1]+(np.cos(v[:,None]*mp)*mp)@pc-2*coeff*np.cos(2*v)
    kd=k0[1]+(np.cos(v[:,None]*mk)*mk)@kc
    derivative=1+kd+(w-L_BAND/2)*pd/F0
    if not np.all(np.isfinite(derivative)) or np.min(derivative)<=.05:
        raise UndefinedMaterialGeometry(f"returned material clock at w={w}, t={t} fails the .05 derivative guard")
    if not np.all(np.isfinite(last)) or np.max(np.abs(last))>2e-12:
        raise UndefinedMaterialGeometry(f"material clock at w={w}, t={t} did not invert after 64 Newton steps")
    return v,float(np.max(np.abs(last)))

def material_mesh(geom,x,t):
    """One common material triangulation, evaluated at q+pi*T/2 in the movie."""
    n=PAIR_BUDGET["cap_meridian_nodes"]; nv=PAIR_BUDGET["angular_nodes"]
    nw=PAIR_BUDGET["band_meridian_nodes"]
    u=(1-np.cos(math.pi*np.arange(n)/(n-1)))/2
    ui=u[1:-1]; q=np.arange(nv)*2*math.pi/nv
    actualq=q+math.pi*float(t)/2
    w=np.linspace(0,L_BAND,nw)
    d0=geom.layout.split(np.asarray(x)); dt=geom.fields(tt(x))
    band=[]; bn=[]; errors=[]
    with torch.no_grad():
        for ww in w:
            v,err=inverse_clock(geom,d0,float(ww),actualq,t); errors.append(err)
            bd=geom.band(dt,v,[float(t)])
            C=npv(bd["C"][0])[:,0,:]; Cp=npv(bd["C"][1])[:,0,:]
            R=npv(bd["R"][0])[:,0,:]; Rp=npv(bd["R"][1])[:,0,:]
            F=C+(ww-L_BAND/2)*R
            Fv=Cp+(ww-L_BAND/2)*Rp
            nn=unit_vectors(-np.cross(R,Fv))
            band.append(F); bn.append(nn)
        vu,err=inverse_clock(geom,d0,L_BAND,actualq,t); errors.append(err)
        vl,err=inverse_clock(geom,d0,L_BAND,actualq-math.pi/2,t); errors.append(err)
        cu=geom.cap(tt(x),ui,vu,[float(t)])
        cl=geom.cap(tt(x),ui,vl,[float(t)])
        U=npv(cu["F"])[:,:,0,:]; LF=npv(cl["F"])[:,:,0,:]@A_WORLD.T
        UN=unit_vectors(-np.cross(npv(cu["Fu"])[:,:,0,:],npv(cu["Fv"])[:,:,0,:]))
        LN=unit_vectors(-np.cross(npv(cl["Fu"])[:,:,0,:],npv(cl["Fv"])[:,:,0,:]))@A_WORLD.T
        pole=float(cu["pole_z"][0])
    BF=np.stack(band); BN=np.stack(bn)
    F=np.concatenate((BF.reshape(-1,3),U.reshape(-1,3),LF.reshape(-1,3),
                      np.array([[0,0,pole],[0,0,-pole]])))
    N=np.concatenate((BN.reshape(-1,3),UN.reshape(-1,3),LN.reshape(-1,3),
                      np.array([[0,0,1.],[0,0,-1.]])))
    labels=[]
    for ww in w: labels.extend([[0,float(ww),float(qq)] for qq in q])
    for uu in ui: labels.extend([[1,float(uu),float(qq)] for qq in q])
    for uu in ui: labels.extend([[-1,float(uu),float(qq)] for qq in q])
    labels.extend([[2,1,0],[-2,1,0]])
    faces=[]
    def ann(a,b,reverse):
        for j in range(nv):
            jj=(j+1)%nv
            if reverse: faces.extend(((a[j],b[jj],b[j]),(a[j],a[jj],b[jj])))
            else: faces.extend(((a[j],b[j],b[jj]),(a[j],b[jj],a[jj])))
    for j in range(nw-1):
        ann(np.arange(j*nv,(j+1)*nv),np.arange((j+1)*nv,(j+2)*nv),True)
    off=nw*nv; last=np.arange((nw-1)*nv,nw*nv)
    for j in range(n-2):
        cur=np.arange(off+j*nv,off+(j+1)*nv); ann(last,cur,True); last=cur
    top=len(F)-2
    for j in range(nv): faces.append((last[j],last[(j+1)%nv],top))
    off+=len(ui)*nv; last=np.arange(nv)
    for j in range(n-2):
        cur=np.arange(off+j*nv,off+(j+1)*nv); ann(last,cur,False); last=cur
    bot=len(F)-1
    for j in range(nv): faces.append((last[j],bot,last[(j+1)%nv]))
    return F,N,np.asarray(faces,np.int64),np.asarray(labels,float),max(errors)

def write_obj(path,F,faces):
    with Path(path).open("w") as out:
        out.write("# Run157 complete closed candidate mesh; material domain is in metadata.\n")
        for p in F: out.write("v %.17g %.17g %.17g\n"%tuple(p))
        for tri in faces: out.write("f %d %d %d\n"%tuple(tri+1))

def artifacts(geom,x,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    records=[]
    for i,t in enumerate(MESH_TIMES):
        try:
            F,N,faces,labels,clock_error=material_mesh(geom,x,t)
            if not np.all(np.isfinite(F)) or not np.all(np.isfinite(N)):
                raise UndefinedMaterialGeometry("nonfinite world position or undefined vertex normal on the material mesh")
        except UndefinedMaterialGeometry as exc:
            records.append({"t":t,"delivered":False,"reason":str(exc)})
            continue
        np.savez_compressed(out/f"whole-t{i}.npz",vertices=F,normals=N,faces=faces,
                            material_labels=labels,t=np.array(t),
                            material_shift=np.array(math.pi*t/2))
        write_obj(out/f"whole-t{i}.obj",F,faces)
        phase=np.angle(np.sum(np.exp(1j*labels[faces,2]),axis=1))%(2*math.pi)
        colors=plt.get_cmap("twilight")(phase/(2*math.pi))
        fig=plt.figure(figsize=(10,5),dpi=160)
        for j,az in enumerate((35.,125.)):
            ax=fig.add_subplot(1,2,j+1,projection="3d")
            poly=Poly3DCollection(F[faces],linewidths=0,
                                 facecolors=colors,alpha=1.)
            ax.add_collection3d(poly)
            ax.set_xlim(-2.05,2.05); ax.set_ylim(-2.05,2.05); ax.set_zlim(-2.05,2.05)
            ax.set_box_aspect((1,1,1)); ax.view_init(22,az)
            ax.set_title(f"T={t:.2f}, material shift={t:.2f} pi/2")
        fig.suptitle("Run157 actual closed world candidate; metric/reach gates are in audit.json")
        fig.tight_layout(); fig.savefig(out/f"whole-t{i}.png"); plt.close(fig)
        records.append({"t":t,"delivered":True,"vertices":len(F),"faces":len(faces),
                        "npz":f"whole-t{i}.npz","obj":f"whole-t{i}.obj",
                        "png":f"whole-t{i}.png","material_clock_max_error":clock_error})
    atomic_json(out/"mesh_manifest.json",{
        "frames":records,"all_five_material_frames_delivered":all(r["delivered"] for r in records),
        "analytic_surface":"r1233_world_geometry.Geometry.cap and .band with the saved coefficient state",
        "finite_mesh":"The triangle mesh is an artifact, not the definition of the C2 immersion.",
        "normal_orientation":"outward; lower chart is the reflected upper chart",
        "material_movie":"T -> actual world F_T(s,q+pi*T/2); every vertex uses an actual inverse clock",
        "material_labels":"Columns: chart (0 band, +1 upper, -1 lower, +/-2 poles), w or cap u, unshifted material q",
        "color":"Fixed material q, constant across the five frames"})
    return records

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--frozen",required=True); p.add_argument("--refinements",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    frozen_directory=Path(a.frozen)
    frozen_record_path=frozen_directory/"frozen_metric.json"
    frozen_input_path=frozen_directory/"frozen_input.npz"
    frozen=json.loads(frozen_record_path.read_text())
    if frozen["manifest_hash"]!=sha_json(manifest()): raise RuntimeError("Changed manifest")
    original_metric=np.array([float.fromhex(v) for v in frozen["descriptor"]["coeff_hex"]])
    if (sha_json(frozen["descriptor"])!=frozen["sha256"] or
        sha_json(metric_descriptor(original_metric))!=frozen["sha256"]):
        raise RuntimeError("Actual frozen descriptor changed before the audit")
    original_x,original_meta=validate_state(frozen_input_path,STAGES[2],frozen["chosen_seed"],
                                          frozen["sha256"],original_metric,complete=True)
    freeze_identity={"actual_frozen_record_file":file_identity(frozen_record_path),
                     "actual_frozen_input_file":file_identity(frozen_input_path),
                     "actual_frozen_input_x_sha256":original_meta["x_sha256"],
                     "actual_frozen_input_anchor":original_meta["anchor_identity"],
                     "frozen_metric_sha256":frozen["sha256"]}
    del original_x
    ref=Path(a.refinements)
    done=json.loads((ref/"refinement_complete.json").read_text())
    if (done.get("frozen_metric_hash")!=frozen["sha256"] or
        done.get("manifest_hash")!=sha_json(manifest()) or done.get("stages_complete")!=[s.name for s in STAGES[3:]]):
        raise RuntimeError("Audit requires all three completed stages of the current fixed input")
    records=[]; completed_meta=[]
    for stage in STAGES[3:]:
        geom,x,meta=make_geom(ref/stage.name/"complete.npz",frozen,freeze_identity)
        rec=full_quadrature(geom,x,AUDIT_LEVELS[0],out/f"{stage.name}-A1.json")
        records.append(rec); completed_meta.append(meta)
    finalgeom,finalx,finalmeta=make_geom(ref/"F3"/"complete.npz",frozen,freeze_identity)
    dense=full_quadrature(finalgeom,finalx,AUDIT_LEVELS[1],out/"F3-A2.json")
    pairs=pair_audit(finalgeom,finalx,out/"normal_pairs.json")
    witness=finite_json(material_witness(finalgeom,finalx))
    atomic_json(out/"material_witness.json",witness)
    mesh=artifacts(finalgeom,finalx,out)
    old=records[-1]["all_time_samples"]; new=dense["all_time_samples"]
    invariants={}
    for name in ("signed_volume_quadrature","willmore_quadrature",
                 "central_second_moment_quadrature","actual_mouth_bending_energy_quadrature"):
        endpoint_values=[old[0][name],old[-1][name],new[0][name],new[-1][name]]
        defined=all(z is not None for z in endpoint_values)
        delta=new[-1][name]-new[0][name] if defined else None
        disagreement=(max(abs(new[0][name]-old[0][name]),
                          abs(new[-1][name]-old[-1][name])) if defined else None)
        invariants[name]={"endpoint_difference":delta,
                          "two_resolution_endpoint_disagreement":disagreement,
                          "nonzero_separation_observed":defined and abs(delta)>20*disagreement+1e-11,
                          "all_endpoint_quadratures_defined":defined,
                          "validated_interval_separation":False,
                          "mouth_energy_requires_intrinsic_rim_identification":name=="actual_mouth_bending_energy_quadrature"}
    common_components=[r["componentwise_max_over_full_grid"] for r in records]
    errs=[max(v) if all(z is not None for z in v) else None for v in common_components]
    monotone=all(z is not None for z in errs) and all(errs[j]<errs[j-1] for j in range(1,3))
    dense_vals=dense["componentwise_max_over_full_grid"]
    dense_gram_max=max(dense_vals) if all(z is not None for z in dense_vals) else None
    diameters=[r["diameter_sample_max"] for r in pairs["times"]]
    dmax=max(diameters) if all(d is not None for d in diameters) else None
    quotients=[r["minimum_sample_normal_quotient"] for r in pairs["times"]]
    defined_quotients=[z for z in quotients if z is not None]
    qmin=(min(defined_quotients) if defined_quotients and
          pairs["all_sampled_pair_geometry_defined"] else None)
    sampled_checks={
        "final_stage_holdout_constraints":sampled_constraint_report(finalmeta["quality"])["all_pass"],
        "final_common_grid_constraints":records[-1]["sampled_constraints_all_pass"],
        "dense_grid_constraints":dense["sampled_constraints_all_pass"],
        "strict_common_grid_decrease":monotone,
        "dense_gram_at_most_1e_minus_6":dense_gram_max is not None and dense_gram_max<=1e-6,
        "final_sampled_quadratures_defined":records[-1]["all_sampled_geometry_defined"] and dense["all_sampled_geometry_defined"],
        "all_normal_pairs_defined":pairs["all_sampled_pair_geometry_defined"],
        "material_witness_defined":witness["defined_on_axis_samples"],
        "sample_normal_quotient_at_least_one_tenth_sampled_diameter":(
            qmin is not None and dmax is not None and dmax>0. and qmin>=.1*dmax),
        "material_half_chord_witness_at_least_one_fifth_sampled_diameter":(
            witness["defined_on_axis_samples"] and dmax is not None and dmax>0. and
            witness["half_chord_difference"]>=.2*dmax),
        "nonzero_image_invariant_observed":any(v["nonzero_separation_observed"] for v in invariants.values()),
        "all_five_material_frames_delivered":all(r["delivered"] for r in mesh)}
    audit={
        "run":157,"metric_sha256":frozen["sha256"],"manifest_hash":sha_json(manifest()),
        "source_identity":source_identity(),"environment":environment_identity(),
        "actual_frozen_input_identity":freeze_identity,
        "actual_completed_state_bindings":[r["actual_state_binding"] for r in records],
        "all_original_time_series_identities":[r["time_series_identity_sha256"] for r in records]+[
            dense["time_series_identity_sha256"],pairs["time_series_identity_sha256"]],
        "full_budget":{"designs":12,"design_stages":["D1","D2","D3"],
                       "frozen_stages":["F1","F2","F3"],"audits":list(AUDIT_LEVELS),
                       "normal_pairs":PAIR_BUDGET},
        "actual_closed_C2_world_map_when_guards_inactive":True,
        "clock_and_frame_guards_inactive_at_stage_holdout":(
            finalmeta["quality"]["min_q0_prime"]>.05 and
            finalmeta["quality"]["min_q1_prime"]>.05 and
            finalmeta["quality"]["max_abs_theta_prime"]<.98),
        "closure_reason":"Hard actual mouth two-jets, two regular Cartesian poles, and the exact A quarter relation.",
        "same_frozen_metric_in_all_refinements":True,
        "common_grid_refinement_errors":errs,
        "strict_common_grid_decrease":monotone,
        "dense_gram_component_max":dense["componentwise_max_over_full_grid"],
        "normal_chord_mesh_infimum":qmin,"whole_mesh_diameter_max":dmax,
        "material_half_chord_witness":witness["half_chord_difference"],
        "image_invariants":invariants,"mesh_frames":mesh,
        "machine_floor_established":False,
        "continuous_gram_certificate":False,
        "continuous_all_time_certificate":False,
        "global_reach_lower_bound":None,
        "delta_E_proved":False,"topic_complete":False,
        "refinement_holdout_constraints":[sampled_constraint_report(m["quality"]) for m in completed_meta],
        "refinement_common_grid_constraints":[r["sampled_constraints_all_pass"] for r in records],
        "all_sampled_margins_nonnegative_at_radius_0_398":all(
            r["minimum_sample_signed_margin"] is not None and
            r["minimum_sample_signed_margin"]>=0. for r in pairs["times"]),
        "sampled_numerical_checks":sampled_checks,
        "all_reported_sampled_checks_pass":all(sampled_checks.values()),
        "failed_sampled_checks":[key for key,val in sampled_checks.items() if not val],
        "status":("NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE" if all(sampled_checks.values())
                  else "NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE"),
        "sampled_ratio_scope":"These use an actual mesh diameter and sampled normals; neither ratio certifies a continuous diameter or reach. Failure of the chosen material witness is not a nonexistence theorem.",
        "unpaid_acceptance_gates":[
            "A validated all-angle/all-time bound for the three Gram components.",
            "A proved same-input refinement or machine-floor conclusion, not just decreasing sampled errors.",
            "A continuous whole-body diameter bound and global normal-chord/reach lower bound at every time.",
            "A validated nonzero whole-image invariant or other true noncongruence proof.",
            "The material witness divided by a true whole-body diameter bound.",
        ],
    }
    atomic_json(out/"audit.json",finite_json(audit))
    files=[]
    for fp in sorted(out.rglob("*")):
        if fp.is_file() and fp.name!="artifact_identity.json" and not fp.name.endswith(".tmp"):
            files.append({"name":str(fp.relative_to(out)),"bytes":fp.stat().st_size,
                          "sha256":hashlib.sha256(fp.read_bytes()).hexdigest()})
    atomic_json(out/"artifact_identity.json",files)
    print(json.dumps({"event":"full_audit_complete","status":audit["status"],
                      "dense_gram_max":dense_gram_max,
                      "metric_hash":frozen["sha256"]}),flush=True)

if __name__=="__main__":
    main()
