#!/usr/bin/env python3
"""Run158 full world audit, original complete time prefixes, and all-pair meshes.

A sampled normal quotient is NOT a reach lower bound. Every ordered pair in
every one of the 17 declared meshes is evaluated. Every complete time slice
binds the exact source, original metric, frozen parent and current coefficient
bytes before it can be reused. No reduced-budget command exists.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
from fractions import Fraction
import time
import traceback
import numpy as np
import torch
from run158_spindle_geometry import (
    Geometry, Layout, STAGES, A0, R_CORE, MOVIE_WINDOW, A_WORLD, LIMITS,
    material_clock, time_basis, metric_descriptor, sha_json, manifest, tt,
    sampled_constraint_report, core_jets,
)
from run158_spindle_solver import (
    load_state, validate_state, atomic_json, source_identity,
    environment_identity, guards_inactive,
)

AUDIT_LEVELS=(
    {"name":"A1","ns":96,"nu":96,"nq":384,"nt":33,"nmetric":40},
    {"name":"A2","ns":160,"nu":160,"nq":640,"nt":65,"nmetric":64},
)
PAIR_BUDGET={"times":17,"core_meridian_nodes":33,"angular_nodes":192,
             "shoulder_meridian_nodes":17,"row_block":128,"target_radius":.26}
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
        self.header={"schema":"run158-original-audit-time-series-v1",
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
                raise RuntimeError("Audit resume changed source, input, stage, state , budget or time grid")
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
            expected={"lower_core_nodes":budget["ns"]*budget["nq"],
                      "lower_shoulder_nodes":budget["nu"]*budget["nq"],
                      "upper_pieces_included_by_exact_world_symmetry":True,
                      "full_circle_nodes":budget["nq"],
                      "all_requested_world_fields_evaluated":True}
            if row.get("actual_complete_grid")!=expected:
                raise RuntimeError("Audit quadrature time did not execute its full original grid")
            if len(row.get("core_gram_max",[]))!=3 or len(row.get("shoulder_gram_max",[]))!=3:
                raise RuntimeError("Audit row omits a required Gram component")
        elif self.header["kind"]=="normal_pairs":
            n=(2*budget["core_meridian_nodes"]+2*budget["shoulder_meridian_nodes"]-5)*budget["angular_nodes"]+2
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


def make_geom(state,frozen,freeze_identity):
    x,meta=load_state(state)
    stage=next(s for s in STAGES if s.name==meta["stage"])
    if stage not in STAGES[3:] or Path(state).parent.name!=stage.name:
        raise RuntimeError("Audit requires the actual selected frozen stage directory")
    m=np.array([float.fromhex(v) for v in frozen["descriptor"]["coeff_hex"]])
    x,meta=validate_state(state,stage,frozen["chosen_seed"],frozen["sha256"],m,complete=True)
    actual=x[Layout(stage).slices["metric"]]
    if (sha_json(frozen["descriptor"])!=frozen["sha256"] or
        sha_json(metric_descriptor(m))!=frozen["sha256"] or
        not np.array_equal(actual,m)):
        raise RuntimeError("Audit metric descriptor and actual coefficient bytes disagree")
    geom=Geometry(stage,frozen_metric=m)
    geom.audit_state_binding={
        "schema":"run158-actual-complete-audit-state-v1",
        "stage":stage.name,"seed":meta["seed"],
        "completed_steps":meta["completed_steps"],"declared_steps":meta["declared_steps"],
        "original_scientific_source_commit":os.environ.get("RUN158_SOURCE_COMMIT"),
        "original_root_run":os.environ.get("RUN158_ROOT_RUN"),
        "manifest_hash":sha_json(manifest()),"source_identity":source_identity(),
        "actual_complete_state_file":file_identity(state),"actual_state_x_sha256":meta["x_sha256"],
        "frozen_metric_sha256":frozen["sha256"],
        "actual_metric_vector_sha256":hashlib.sha256(np.asarray(actual,dtype="<f8").tobytes()).hexdigest(),
        "actual_frozen_input_identity":freeze_identity}
    return geom,x,meta

def full_quadrature(geom,x,lev,out):
    ns,nu,nq,nt=lev["ns"],lev["nu"],lev["nq"],lev["nt"]
    su,ws,Ds=gauss_cheb(ns); s=R_CORE*su; ws=R_CORE*ws; Ds=Ds/R_CORE
    u,wu,Du=gauss_cheb(nu)
    q=np.arange(nq)*2*math.pi/nq
    times=(1-np.cos(math.pi*np.arange(nt)/(nt-1)))/2
    gx,gw=np.polynomial.legendre.leggauss(lev["nmetric"])
    gu=(gx+1)/2; gweight=gw/2
    series=CompleteTimeSeries(out,"quadrature",geom.audit_state_binding,lev,times)
    rows=series.rows
    with torch.no_grad():
        for it,t in enumerate(times):
            if it<len(rows):continue
            actualq=q+float(material_clock([t])[0])
            co=geom.core(tt(x),s,actualq,[float(t)])
            sh=geom.shoulder(tt(x),u,actualq,[float(t)])
            cf={k:npv(co[k])[:,:,0,:] for k in ("F","Fs","Fq","Fss","Fsq","Fqq")}
            sf={k:npv(sh[k])[:,:,0,:] for k in ("F","Fu","Fq","Fuu","Fuq","Fqq")}
            cn,ca,ch,ck,cop,cII=curvature(cf["Fs"],cf["Fq"],cf["Fss"],cf["Fsq"],cf["Fqq"])
            sn,sa,shh,sk,sop,sII=curvature(sf["Fu"],sf["Fq"],sf["Fuu"],sf["Fuq"],sf["Fqq"])
            ic=lambda z:float(np.sum(ws[:,None]*z)*2*math.pi/nq)
            ish=lambda z:float(np.sum(wu[:,None]*z)*2*math.pi/nq)
            area=2*(ic(ca)+ish(sa))
            volume=2*(ic(np.sum(cf["F"]*np.cross(cf["Fs"],cf["Fq"]),axis=-1))+
                      ish(np.sum(sf["F"]*np.cross(sf["Fu"],sf["Fq"]),axis=-1)))/3
            willmore=2*(ic(ch*ch*ca)+ish(shh*shh*sa))
            moment=2*(ic(np.sum(cf["F"]**2,axis=-1)*ca)+ish(np.sum(sf["F"]**2,axis=-1)*sa))
            gauss_integral=2*(ic(ck*ca)+ish(sk*sa))
            gc=[float(torch.max(torch.abs(v))) for v in co["gram"]]
            gs=[float(torch.max(torch.abs(v))) for v in sh["gram"]]
            W=float(sh["W"]); f=npv(sh["f"]); fu=npv(sh["fu"])
            center=float(sh["center"][0]); a=A0+MOVIE_WINDOW*float(t)
            target=geom.metric(geom.fields(tt(x)),geom.radial(gu))
            metric_area=4*math.pi*(1-math.cos(R_CORE))+4*math.pi*W*float(np.sum(gweight*npv(target[1])))
            # Actual target-frame shape entries, retaining the exact full angular average.
            cL=-cII[0]; cM=-cII[1]/np.sin(s)[:,None]
            sL=-sII[0]/(W*W); sM=-sII[1]/(W*f[:,None])
            forcedM=max(float(np.max(np.abs(np.sin(s)**2*np.mean(cM,axis=1)))),
                        float(np.max(np.abs(f*f*np.mean(sM,axis=1)))))
            seam=geom.shoulder(tt(x),[0.,1.],actualq,[float(t)])
            rim=geom.core(tt(x),[R_CORE],actualq,[float(t)])
            jet_pairs=(("F","F",1.),("Fu","Fs",W),("Fq","Fq",1.),
                       ("Fuu","Fss",W*W),("Fuq","Fsq",W),("Fqq","Fqq",1.))
            seam_errors={left:float(np.max(np.abs(npv(seam[left])[0,:,0,:]/scale-
                                                     npv(rim[right])[0,:,0,:])))
                         for left,right,scale in jet_pairs}
            end={k:npv(seam[k])[1,:,0,:] for k in ("F","Fu","Fq","Fuu","Fuq","Fqq")}
            en,ea,eh,ek,eop,eII=curvature(end["Fu"],end["Fq"],end["Fuu"],end["Fuq"],end["Fqq"])
            fe=float(seam["f"][1]); ce=-eII[2]/(fe*fe)
            mixed=-eII[1]/(W*fe)
            balance=fe*float(np.mean(ce))-float(np.sum(ws*np.cos(s)*np.mean(cL,axis=1)))-float(np.sum(wu*fu*np.mean(sL,axis=1)))
            parity={}
            for key in end:
                sign=-1. if key in ("Fu","Fuq") else 1.
                parity[key]=float(np.max(np.abs(np.roll(end[key],-nq//4,axis=0)-
                                                sign*(end[key]@A_WORLD.T))))
            Cpar=float(np.max(np.abs(np.roll(ce,-nq//4)-ce)))
            Mpar=float(np.max(np.abs(np.roll(mixed,-nq//4)+mixed)))
            # The integral defining EllipticE is checked only here, on this
            # entire original audit grid, at this level's declared quadrature.
            latitude=np.arcsin(np.sin(s)[:,None]*np.sin(actualq)[None,:])
            integral=latitude*np.sum(
                np.sqrt(1-a*a*np.sin(latitude[...,None]*gu)**2)*gweight,axis=-1)
            integral_error=float(np.max(np.abs(-cf["F"][...,2]-integral)))
            # Independent grid differentiation of the SAME full world jets.
            derivative_checks={
                "core_radial_second":float(np.max(np.abs(np.einsum("ij,jqc->iqc",Ds,cf["Fs"])-cf["Fss"]))),
                "core_angular_second":float(np.max(np.abs(periodic_derivative(cf["Fq"],1)-cf["Fqq"]))),
                "shoulder_radial_second":float(np.max(np.abs(np.einsum("ij,jqc->iqc",Du,sf["Fu"])-sf["Fuu"]))),
                "shoulder_angular_second":float(np.max(np.abs(periodic_derivative(sf["Fq"],1)-sf["Fqq"])))}
            quality={
                "core_gram_max":gc,"shoulder_gram_max":gs,"max_gram":max(gc+gs),
                "max_world_radius":max(float(np.max(np.linalg.norm(cf["F"],axis=-1))),
                                       float(np.max(np.linalg.norm(sf["F"],axis=-1))),center+a),
                "min_normalized_area":float(np.min(sa/(W*f[:,None]))),
                "max_operator_curvature":max(float(np.max(cop)),float(np.max(sop)),1/a),
                "length":W,"min_radius":min(float(np.min(f)),float(torch.min(seam["f"]))),
                "max_radius":max(float(np.max(f)),float(torch.max(seam["f"]))),
                "min_center":center,"max_center":center,
                "minimum_actual_area_squared":float(np.min(sa*sa))}
            issues={
                "invalid_core_curvature_nodes":int(np.count_nonzero(~np.isfinite(cop))),
                "invalid_shoulder_curvature_nodes":int(np.count_nonzero(~np.isfinite(sop))),
                "invalid_terminal_curvature_nodes":int(np.count_nonzero(~np.isfinite(eop))),
                "invalid_core_position_nodes":int(np.count_nonzero(~np.all(np.isfinite(cf["F"]),axis=-1))),
                "invalid_shoulder_position_nodes":int(np.count_nonzero(~np.all(np.isfinite(sf["F"]),axis=-1))),
                "nonfinite_gram_components":int(np.count_nonzero(~np.isfinite(gc+gs))),
                "nonfinite_integrals":int(np.count_nonzero(~np.isfinite(
                    [area,volume,willmore,moment,gauss_integral,metric_area,balance,forcedM,integral_error])))}
            row={
                "actual_time_index":it,"t":float(t),
                "material_shift":float(material_clock([t])[0]),"actual_spindle_a":a,
                "core_gram_max":gc,"shoulder_gram_max":gs,
                "area_quadrature":area,"target_metric_area_quadrature":metric_area,
                "signed_volume_quadrature":volume,"absolute_volume_quadrature":abs(volume),
                "willmore_quadrature":willmore,"central_second_moment_quadrature":moment,
                "total_gauss_quadrature":gauss_integral,
                "core_operator_curvature_sample_max":float(np.max(cop)),
                "shoulder_operator_curvature_sample_max":float(np.max(sop)),
                "forced_f_squared_mean_M_max":forcedM,
                "forced_mean_C_terminal_balance":balance,
                "full_world_core_seam_jets":seam_errors,
                "full_world_midpoint_parity":parity,
                "midpoint_C_quarter_even_defect":Cpar,
                "midpoint_M_quarter_odd_defect":Mpar,
                "analytic_core_integral_representation_disagreement":integral_error,
                "independent_full_grid_derivative_disagreement":derivative_checks,
                "sampled_constraints":sampled_constraint_report(quality),
                "sampled_constraint_values":quality,"sample_issues":issues,
                "all_measured_quantities_defined":not any(issues.values()),
                "actual_complete_grid":{"lower_core_nodes":ns*nq,
                    "lower_shoulder_nodes":nu*nq,
                    "upper_pieces_included_by_exact_world_symmetry":True,
                    "full_circle_nodes":nq,"all_requested_world_fields_evaluated":True},
                "numerical_only":True}
            series.append(it,row)
            print(json.dumps({"event":"whole_spindle_world_quadrature","level":lev["name"],
                              "stage":geom.stage.name,"time_index":it,"time_count":nt,
                              "gram_max":finite_json(max(gc+gs))}),flush=True)
            geom._cores.clear(); geom._anchors.clear()
    allmax=[maximum_defined((r["core_gram_max"]+r["shoulder_gram_max"])[j] for r in rows)
            for j in range(6)]
    result={"level":lev,"stage":geom.stage.name,"all_time_samples":rows,
            "full_time_nodes_evaluated":len(rows),
            "all_sampled_geometry_defined":all(r["all_measured_quantities_defined"] for r in rows),
            "sampled_constraints_all_pass":all(r["sampled_constraints"]["all_pass"] for r in rows),
            "componentwise_max_over_full_grid":allmax,
            "undefined_numerical_values_are_null":True,
            "all_angle_certificate":False,"all_time_certificate":False,
            "curvature_bounds_are_samples":True}
    return series.complete(result)

def whole_mesh(geom,x,t,with_labels=False):
    n=PAIR_BUDGET["core_meridian_nodes"]
    nw=PAIR_BUDGET["shoulder_meridian_nodes"]; nq=PAIR_BUDGET["angular_nodes"]
    su=(1-np.cos(math.pi*np.arange(n)/(n-1)))/2
    ug=(1-np.cos(math.pi*np.arange(nw)/(nw-1)))/2
    sr=R_CORE*su[1:]
    lo_u=ug[1:]; hi_u=ug[-2:0:-1]
    q=np.arange(nq)*2*math.pi/nq
    aq=q+float(material_clock([t])[0])
    with torch.no_grad():
        lo_c=geom.core(tt(x),sr,aq,[float(t)])
        lo_s=geom.shoulder(tt(x),lo_u,aq,[float(t)])
        hi_s=geom.shoulder(tt(x),hi_u,aq-math.pi/2,[float(t)])
        hi_c=geom.core(tt(x),sr[::-1],aq-math.pi/2,[float(t)])
        W=float(lo_s["W"]); center=float(lo_s["center"][0])
        a=A0+MOVIE_WINDOW*float(t)
        def get_core(z):
            F=npv(z["F"])[:,:,0,:]
            N=unit_vectors(np.cross(npv(z["Fs"])[:,:,0,:],npv(z["Fq"])[:,:,0,:]))
            return F,N
        def get_shoulder(z):
            F=npv(z["F"])[:,:,0,:]
            N=unit_vectors(np.cross(npv(z["Fu"])[:,:,0,:],npv(z["Fq"])[:,:,0,:]))
            return F,N
        fc,nc=get_core(lo_c); fs,ns=get_shoulder(lo_s)
        hs,hn=get_shoulder(hi_s); hc,hcn=get_core(hi_c)
    rings=np.concatenate((fc,fs,hs@A_WORLD.T,hc@A_WORLD.T),axis=0)
    normals=np.concatenate((nc,ns,hn@A_WORLD.T,hcn@A_WORLD.T),axis=0)
    vertices=np.concatenate((np.array([[-center-a,0.,0.]]),
                             rings.reshape(-1,3),np.array([[center+a,0.,0.]])))
    normals=np.concatenate((np.array([[-1.,0.,0.]]),
                            normals.reshape(-1,3),np.array([[1.,0.,0.]])))
    sigma=np.r_[sr,R_CORE+W*lo_u,R_CORE+2*W-W*hi_u,2*(R_CORE+W)-sr[::-1]]
    labels=np.concatenate((np.array([[0.,0.]]),
                            np.stack((np.repeat(sigma,nq),np.tile(q,len(sigma))),axis=1),
                            np.array([[2*(R_CORE+W),0.]])))
    faces=[]
    def ring(j):return 1+j*nq+np.arange(nq)
    first=ring(0)
    for j in range(nq):faces.append((0,int(first[j]),int(first[(j+1)%nq])))
    for k in range(len(rings)-1):
        low,high=ring(k),ring(k+1)
        for j in range(nq):
            jj=(j+1)%nq
            faces.extend(((int(low[j]),int(high[j]),int(high[jj])),
                          (int(low[j]),int(high[jj]),int(low[jj]))))
    last=ring(len(rings)-1); pole=len(vertices)-1
    for j in range(nq):faces.append((int(last[j]),pole,int(last[(j+1)%nq])))
    geom._cores.clear(); geom._anchors.clear()
    if with_labels:return vertices,normals,np.asarray(faces,np.int64),labels
    return vertices,normals,np.asarray(faces,np.int64)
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
    axes=np.arange(4)*math.pi/2
    records=[]
    with torch.no_grad():
        d=geom.fields(tt(x))
        for t in MESH_TIMES:
            center=float(geom.phase(d["center"],tt(time_basis([t],geom.stage.nt)))[0])
            a=A0+MOVIE_WINDOW*t
            shift=float(material_clock([t])[0])
            rim=core_jets([R_CORE],axes+shift,[t])[0,0][0,:,0,:].copy()
            rim[:,0]-=center
            points=np.vstack(([-center-a,0.,0.],rim))
            late=t>=.25
            records.append({"t":t,"material_shift":shift,"actual_a":a,
                "center_translation":center,"five_actual_world_points":points.tolist(),
                "full_quarter_clock":late,
                "analytic_five_label_lower_bound":.525-2.9*MOVIE_WINDOW*t if late else None})
    return {"reference":"R1243 five-label Procrustes bound, with the complete derivation retained in the Run158 contract",
        "whole_core_parameter_derivative_bound":2.9,
        "late_phase_uniform_material_lower_bound":.525-2.9*MOVIE_WINDOW,
        "late_phase_interval":[.25,1.],"five_labels":["pole","rim q=0","rim q=pi/2","rim q=pi","rim q=3pi/2"],
        "frames":records,
        "argument":"The core changes by at most 2.9 times delta-a after removing its common translation. Triangle inequality preserves the exact quarter-shift five-label lower bound, for every ambient E(3) including reflections.",
        "defined_on_actual_samples":all(np.isfinite(r["five_actual_world_points"]).all() for r in records),
        "continuous_diameter_bound_proved_here":False,
        "actual_world_core_formula_is_part_of_the_fixed_input":True}


def continuous_core_bounds(geom,x):
    """An exact dyadic coefficient bound on all T, inside the full audit."""
    c=np.asarray(geom.layout.split(np.asarray(x))["center"],float)
    zero=Fraction(0,1)
    base=Fraction(float(c[0]))
    radius=sum((abs(Fraction(float(v))) for v in c[1:]),zero)/4096
    lower,upper=base-radius,base+radius
    inside=lower>=Fraction(19,200) and upper<=Fraction(21,50)
    gap=lower-Fraction(1809,20000)
    return {
        "definition":"c0 plus (T/4096)*sum cj*T_(j-1)(2T-1)",
        "coefficient_arithmetic":"exact Fraction of every saved IEEE-754 coefficient",
        "all_time_lower_rational":str(lower),"all_time_upper_rational":str(upper),
        "uses_abs_T_Chebyshev_at_most_one_on_the_entire_original_interval":True,
        "declared_center_range_enclosed":inside,
        "strict_each_core_halfspace_gap_greater_than_rational":str(gap) if gap>0 else None,
        "both_core_images_are_disjoint_for_all_T_by_this_enclosure":gap>0,
        "both_core_world_norms_strictly_below_1_28":inside,
        "both_core_operator_curvatures_strictly_below_2_87":True,
        "scope":"Only the two exact analytic cores. No shoulder or whole normal-tube conclusion.",
        "whole_surface_certificate":False}

def write_obj(path,F,faces):
    with Path(path).open("w") as stream:
        stream.write("# Run158 full closed C2 world candidate; material labels are in the companion NPZ.\n")
        for p in F:stream.write("v %.17g %.17g %.17g\n"%tuple(p))
        for tri in faces:stream.write("f %d %d %d\n"%tuple(tri+1))

def artifacts(geom,x,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    records=[]
    for i,t in enumerate(MESH_TIMES):
        try:
            F,N,faces,labels=whole_mesh(geom,x,t,with_labels=True)
            if not np.all(np.isfinite(F)) or not np.all(np.isfinite(N)):
                raise UndefinedMaterialGeometry("a full material frame contains an undefined position or normal")
        except UndefinedMaterialGeometry as exc:
            records.append({"t":t,"delivered":False,"reason":str(exc)})
            continue
        npz=out/f"whole-t{i}.npz"; obj=out/f"whole-t{i}.obj"
        np.savez_compressed(npz,vertices=F,normals=N,faces=faces,material_labels=labels,
                            t=np.array(t),material_shift=np.array(float(material_clock([t])[0])))
        write_obj(obj,F,faces)
        within=npz.stat().st_size<5_000_000 and obj.stat().st_size<5_000_000
        phase=np.angle(np.sum(np.exp(1j*labels[faces,1]),axis=1))%(2*math.pi)
        colors=plt.get_cmap("twilight")(phase/(2*math.pi))
        fig=plt.figure(figsize=(10,5),dpi=160)
        for j,az in enumerate((35.,125.)):
            ax=fig.add_subplot(1,2,j+1,projection="3d")
            poly=Poly3DCollection(F[faces],linewidths=0,facecolors=colors,alpha=1.)
            ax.add_collection3d(poly)
            for setter in (ax.set_xlim,ax.set_ylim,ax.set_zlim):setter(-1.35,1.35)
            ax.set_box_aspect((1,1,1)); ax.view_init(22,az)
            ax.set_title(f"T={t:.2f}; material shift={float(material_clock([t])[0]):.6f}")
        fig.suptitle("Run158 actual world candidate; complete numerical and unpaid gates are in audit.json")
        fig.tight_layout(); fig.savefig(out/f"whole-t{i}.png"); plt.close(fig)
        records.append({"t":t,"delivered":within,"vertices":len(F),"faces":len(faces),
            "npz":npz.name,"npz_bytes":npz.stat().st_size,
            "obj":obj.name,"obj_bytes":obj.stat().st_size,"png":f"whole-t{i}.png",
            "reason":None if within else "The original full mesh exceeds the declared per-file size; no nodes were removed."})
    atomic_json(out/"mesh_manifest.json",{
        "frames":records,"all_five_material_frames_delivered":all(r["delivered"] for r in records),
        "analytic_surface":"run158_spindle_geometry.Geometry.core and .shoulder, plus the stated exact quarter-A extension",
        "material_labels":"columns: full meridional arclength sigma, unshifted fixed material q",
        "material_movie":"G_T(sigma,q+tau(T)); tau(T)=pi/2 for every T>=1/4",
        "normal_orientation":"outward on both cores and continued by the actual world jets",
        "finite_mesh":"The triangulation is an artifact; it does not replace the C2 world formula.",
        "color":"fixed material q throughout all five frames"})
    return records

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--frozen",required=True);p.add_argument("--refinements",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    fd=Path(a.frozen);fp=fd/"frozen_metric.json";sp=fd/"frozen_input.npz"
    frozen=json.loads(fp.read_text())
    if frozen["manifest_hash"]!=sha_json(manifest()):raise RuntimeError("Changed original manifest")
    m=np.array([float.fromhex(v) for v in frozen["descriptor"]["coeff_hex"]])
    if (sha_json(frozen["descriptor"])!=frozen["sha256"] or
        sha_json(metric_descriptor(m))!=frozen["sha256"]):
        raise RuntimeError("Changed actual frozen metric")
    original,om=validate_state(sp,STAGES[2],frozen["chosen_seed"],frozen["sha256"],m,complete=True)
    freeze_identity={"actual_frozen_record_file":file_identity(fp),
                     "actual_frozen_input_file":file_identity(sp),
                     "actual_frozen_input_x_sha256":om["x_sha256"],
                     "frozen_metric_sha256":frozen["sha256"]}
    del original
    ref=Path(a.refinements);done=json.loads((ref/"refinement_complete.json").read_text())
    if (done.get("frozen_metric_hash")!=frozen["sha256"] or
        done.get("manifest_hash")!=sha_json(manifest()) or
        done.get("stages_complete")!=[s.name for s in STAGES[3:]]):
        raise RuntimeError("The complete original F1,F2,F3 budget is required before this audit")
    records=[];completed=[]
    for stage in STAGES[3:]:
        geom,x,meta=make_geom(ref/stage.name/"complete.npz",frozen,freeze_identity)
        records.append(full_quadrature(geom,x,AUDIT_LEVELS[0],out/f"{stage.name}-A1.json"))
        completed.append(meta)
    finalgeom,finalx,finalmeta=make_geom(ref/"F3"/"complete.npz",frozen,freeze_identity)
    dense=full_quadrature(finalgeom,finalx,AUDIT_LEVELS[1],out/"F3-A2.json")
    pairs=pair_audit(finalgeom,finalx,out/"normal_pairs.json")
    witness=finite_json(material_witness(finalgeom,finalx))
    atomic_json(out/"material_witness.json",witness)
    core_bounds=continuous_core_bounds(finalgeom,finalx)
    atomic_json(out/"continuous_core_bounds.json",core_bounds)
    mesh=artifacts(finalgeom,finalx,out)
    common=records[-1]["all_time_samples"];fine=dense["all_time_samples"]
    invariants={}
    for name in ("absolute_volume_quadrature","willmore_quadrature","central_second_moment_quadrature"):
        trials=[]
        for j,row in enumerate(common):
            if row["t"]<.25:continue
            fine_row=fine[2*j]
            vals=[common[0][name],row[name],fine[0][name],fine_row[name]]
            defined=all(v is not None for v in vals)
            delta=fine_row[name]-fine[0][name] if defined else None
            disagree=max(abs(fine[0][name]-common[0][name]),
                         abs(fine_row[name]-row[name])) if defined else None
            trials.append({"t":row["t"],"difference_from_initial":delta,
                "two_level_disagreement":disagree,
                "nonzero_separation_observed":defined and abs(delta)>20*disagree+1e-11})
        invariants[name]={"complete_common_late_time_comparisons":trials,
                         "some_observed_separation":any(v["nonzero_separation_observed"] for v in trials),
                         "validated_interval_separation":False}
    components=[r["componentwise_max_over_full_grid"] for r in records]
    errs=[max(v) if all(z is not None for z in v) else None for v in components]
    monotone=all(v is not None for v in errs) and all(errs[j]<errs[j-1] for j in range(1,3))
    dense_vals=dense["componentwise_max_over_full_grid"]
    dense_error=max(dense_vals) if all(v is not None for v in dense_vals) else None
    diam=[r["diameter_sample_max"] for r in pairs["times"]]
    dmax=max(diam) if all(v is not None for v in diam) else None
    qq=[r["minimum_sample_normal_quotient"] for r in pairs["times"]]
    qmin=min(qq) if all(v is not None for v in qq) and pairs["all_sampled_pair_geometry_defined"] else None
    mat=witness["late_phase_uniform_material_lower_bound"]
    sampled_checks={
        "final_stage_holdout_constraints":sampled_constraint_report(finalmeta["quality"])["all_pass"],
        "final_common_grid_constraints":records[-1]["sampled_constraints_all_pass"],
        "dense_grid_constraints":dense["sampled_constraints_all_pass"],
        "strict_common_grid_decrease":monotone,
        "dense_gram_at_most_1e_minus_6":dense_error is not None and dense_error<=1e-6,
        "final_sampled_quadratures_defined":records[-1]["all_sampled_geometry_defined"] and dense["all_sampled_geometry_defined"],
        "all_normal_pairs_defined":pairs["all_sampled_pair_geometry_defined"],
        "material_witness_defined":witness["defined_on_actual_samples"],
        "sample_normal_quotient_at_least_one_tenth_sample_diameter":(
            qmin is not None and dmax is not None and dmax>0 and qmin>=.1*dmax),
        "analytic_material_witness_at_least_one_fifth_sample_diameter":(
            dmax is not None and dmax>0 and mat>=.2*dmax),
        "all_five_full_material_frames_delivered":all(r["delivered"] for r in mesh)}
    image_mechanism={
        "reference":"R1251, unlabelled extrinsic curvature-gradient invariant, with the intrinsic gradient on the smooth core",
        "a_of_T":"27/40+T/4096","nonconstant_on_late_quarter_clock_interval":True,
        "local_unlabelled_invariant":"a^(-2)-1",
        "argument":"If infinitely many distinct a phases were congruent to the initial embedded image, that one finite-area surface would contain infinitely many pairwise disjoint open spindle cores of the same positive area. Distinct-a open cores cannot overlap by the unlabelled extrinsic curvature-gradient invariant, evaluated with the intrinsic gradient on the smooth core. Thus at most finitely many late phases are congruent.",
        "supremum_over_the_fixed_complete_family_is_positive_if_every_map_is_embedded":True,
        "does_not_assert_that_the_fixed_final_phase_is_noncongruent":True,
        "all_time_embedding_verified_here":False}
    audit={
        "run":158,"metric_sha256":frozen["sha256"],"manifest_hash":sha_json(manifest()),
        "source_identity":source_identity(),"environment":environment_identity(),
        "actual_frozen_input_identity":freeze_identity,
        "actual_completed_state_bindings":[r["actual_state_binding"] for r in records],
        "all_original_time_series_identities":[r["time_series_identity_sha256"] for r in records]+
            [dense["time_series_identity_sha256"],pairs["time_series_identity_sha256"]],
        "full_budget":{"designs":12,"design_stages":["D1","D2","D3"],
                       "frozen_stages":["F1","F2","F3"],"audit_levels":list(AUDIT_LEVELS),
                       "normal_pairs":PAIR_BUDGET},
        "closed_C2_world_map_is_built_into_the_finite_representation":True,
        "immersion_guards_inactive_on_final_holdout":guards_inactive(finalmeta["quality"]),
        "closure_reason":"Both exact analytic core two-jets, true quintic two-end Hermite connector, and full midpoint quarter-A jet parity.",
        "same_frozen_metric_in_all_refinements":True,
        "common_grid_refinement_errors":errs,"strict_common_grid_decrease":monotone,
        "dense_gram_component_max":dense_vals,
        "normal_chord_mesh_infimum":qmin,"whole_mesh_diameter_max":dmax,
        "analytic_late_phase_material_lower_bound":mat,
        "continuous_exact_core_subregion_bounds":core_bounds,
        "whole_image_noncongruence_mechanism":image_mechanism,
        "observed_integral_image_invariants":invariants,
        "observed_integral_separation_is_not_a_required_extra_gate":True,
        "mesh_frames":mesh,"machine_floor_established":False,
        "continuous_gram_certificate":False,"continuous_all_time_certificate":False,
        "global_reach_lower_bound":None,"delta_E_proved":False,"topic_complete":False,
        "refinement_holdout_constraints":[sampled_constraint_report(m["quality"]) for m in completed],
        "refinement_common_grid_constraints":[r["sampled_constraints_all_pass"] for r in records],
        "all_sampled_margins_nonnegative_at_radius_0_26":all(
            r["minimum_sample_signed_margin"] is not None and r["minimum_sample_signed_margin"]>=0
            for r in pairs["times"]),
        "sampled_numerical_checks":sampled_checks,
        "all_reported_sampled_checks_pass":all(sampled_checks.values()),
        "failed_sampled_checks":[k for k,v in sampled_checks.items() if not v],
        "status":"NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE" if all(sampled_checks.values())
                 else "NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE",
        "sampled_ratio_scope":"Actual full mesh diameters and actual sampled normals. Neither ratio certifies continuous diameter or reach.",
        "unpaid_acceptance_gates":[
            "Validated full-angle, full-meridian and full-time Gram bounds.",
            "Same-input refinement down to the original tolerance or a proved machine floor.",
            "Actual global embedding and a continuous whole-surface reach lower bound for every T.",
            "A continuous whole-body diameter bound for the material and tube ratios.",
            "Discharging the embedding hypothesis of the exact R1251 whole-image argument.",
        ]}
    atomic_json(out/"audit.json",finite_json(audit))
    files=[]
    for path in sorted(out.rglob("*")):
        if path.is_file() and path.name!="artifact_identity.json" and not path.name.endswith(".tmp"):
            files.append({"name":str(path.relative_to(out)),**file_identity(path)})
    atomic_json(out/"artifact_identity.json",files)
    print(json.dumps({"event":"full_run158_audit_complete","status":audit["status"],
                      "dense_gram_max":dense_error,"metric_hash":frozen["sha256"]}),flush=True)

if __name__=="__main__":
    try:main()
    except BaseException as exc:
        # Complete original time prefixes already persist. This explicit failure
        # is not an accepted audit and never erases those prefixes.
        import sys
        if "--out" in sys.argv:
            directory=Path(sys.argv[sys.argv.index("--out")+1]);directory.mkdir(parents=True,exist_ok=True)
            atomic_json(directory/"audit_failure.json",{
                "status":"FAILED_NO_COMPLETENESS_CLAIM","error_type":type(exc).__name__,
                "error":str(exc),"traceback":traceback.format_exc(),
                "source_identity":source_identity(),"manifest_hash":sha_json(manifest()),
                "environment":environment_identity()})
        raise
