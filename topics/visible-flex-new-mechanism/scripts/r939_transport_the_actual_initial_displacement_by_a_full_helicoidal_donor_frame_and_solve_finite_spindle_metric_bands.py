"""Move the actual initial discrepancy by full donor frames and fit the complete relative metric."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import clarabel
import numpy as np
from scipy import sparse

import r939_transport_the_whole_initial_material_sleeve_with_the_exact_two_jet_frames_of_both_moving_helicoidal_caps as rim
import r939_place_true_material_slope_and_curvature_fields_at_the_remaining_spindle_extrema_and_measure_their_actual_control_at_every_failed_station as material


screw=rim.screw
wide=rim.wide
Jet=rim.Jet
tr=lambda x:np.swapaxes(x,-1,-2)


def product(A,B,operator):
    p=operator
    return np.stack((p(A[0],B[0]),
        p(A[1],B[0])+p(A[0],B[1]),
        p(A[2],B[0])+p(A[0],B[2]),
        p(A[3],B[0])+2*p(A[1],B[1])+p(A[0],B[3]),
        p(A[4],B[0])+p(A[1],B[2])+p(A[2],B[1])+p(A[0],B[4]),
        p(A[5],B[0])+2*p(A[2],B[2])+p(A[0],B[5])))


def restore_southern(z,index,donor,cfg):
    inv=np.unique(z["u"],return_inverse=True)[1]
    frames=[]
    for end in (0,1):
        with np.load(f"rims/real-rim-fields-{index}-{end}.npz") as f:
            if not np.array_equal(f["angles"],np.unique(z["u"])) or not np.array_equal(f["times"],z["times"][1:]):
                raise ArithmeticError("saved rim labels or times differ")
            records=[None]+list(zip(f["moving"],f["rotations"],f["acceleration_difference"]))
            side=2*end-1
            b=side*(donor.cap.pole-donor.cap.S*donor.verified)
            frames.append((z["s"]-b,f["initial"].copy(),records))
    delta,_=rim.finite_correction(z,(inv,frames),cfg["collar_widths"][0])
    return {**z,"jets":z["jets"]+delta*np.where(z["s"]<0,.25,0.)[None,None,:,None]}


def strip_field(z,donor,coef,config,opening):
    fields=np.zeros_like(z["jets"])
    signatures=[]
    for end in (0,1):
        side=2*end-1
        S=donor.cap.S
        theta=(donor.cap.pole-side*z["s"])/S
        distance=S*(theta-donor.verified)
        width,keep,straight,limit=opening[end]
        ids=np.flatnonzero((distance>=0)&(distance<width))
        old=z["jets"][0][:,ids]
        th=theta[ids]
        threshold=donor.verified+straight
        y=np.tanh(np.maximum(0.,th-threshold)/limit)
        eff=Jet(np.minimum(th,threshold)+limit*y,(-side/S)*(1-y*y),0.,
                -2*y*(1-y*y)/(limit*S*S))
        az=Jet(side*z["u"][ids]-donor.cap.phase[end],0.,side)
        gate=wide.smooth_cut(Jet(distance[ids],-side,0.),keep,width).a
        args=(donor,config["h_targets"][0],coef,config["screw_plans"][3],end)
        H0,A,_=rim.analytic_donor_fields(*args,0.,eff,az,z["poles"][0,end])
        residual=old-H0
        check=0.
        recovery=0.
        max_first=0.
        max_displacement=float(np.linalg.norm(residual[0],axis=1).max())
        for it,t in enumerate(z["times"]):
            if t==0:
                continue
            H,B,_=rim.analytic_donor_fields(*args,t,eff,az,z["poles"][it,end])
            L=product(B,tr(A),np.matmul)
            Y=H+product(L,residual,rim.apply_matrix)
            V=np.stack([rim.apply_matrix(L[k],residual[0]) for k in (1,2)])
            true=np.stack([Y[k]-rim.apply_matrix(L[0],old[k]) for k in (1,2)])
            check=max(check,float(abs(true-V).max()))
            recovery=max(recovery,max(float(abs(H[k]-rim.apply_matrix(L[0],H0[k])).max()) for k in (1,2)))
            P=old[1:3].transpose(1,2,0)
            P1=Y[1:3].transpose(1,2,0)
            W=z["whiten"][ids]
            G=tr(P1@W)@(P1@W)
            max_first=max(max_first,float(abs(np.linalg.eigvalsh(G)-1).max()))
            fields[it][:,ids]=screw.caps.polar.multiply(gate,Y-z["jets"][it][:,ids])
        signatures.append(dict(end=end,n=len(ids),donor_gradient_defect=recovery,
                               transported_gradient_identity=check,ungated_metric_error=max_first,
                               initial_displacement_to_donor=max_displacement))
    return fields,signatures


def tangent_fields(z,it,marks,edge):
    B=material.fields(z,it,SimpleNamespace(marks=marks),edge)
    return (B[:,:,:,None,None]*np.eye(3)).reshape(6,len(z["s"]),3*len(marks),3)


def columns(z,it,strip,marks,edge):
    south=z["s"]<0
    base=[v[it]*sign[None,:,None] for v in strip for sign in (south,~south)]
    return np.concatenate((np.stack(base,axis=2),tangent_fields(z,it,marks,edge)),axis=2)


def fit(worlds,allstrip,marks,edge,cfg,out):
    ndim=2*len(allstrip[0])+3*len(marks)
    variables=ndim+3
    m,k,b=ndim,ndim+1,ndim+2
    blocks=[]
    rhs=[]
    cones=[]
    linear=[]
    limits=[]
    recorded=[]
    def append(A,h,cs):
        blocks.append(sparse.csc_matrix(A))
        rhs.append(np.asarray(h).ravel())
        cones.extend(cs)
    for iz in cfg["domain_layouts"]:
        z=worlds[iz]
        for it in wide.lie.select_times(z,cfg["domain_times"]):
            f=material.repair.frame(z,it,cfg)
            J=columns(z,it,allstrip[iz],marks,edge)
            n=len(z["s"])
            rate=np.max(abs(f["rate"]),axis=1)
            ids=np.unique(np.r_[np.arange((it+iz)%cfg["domain_stride"],n,cfg["domain_stride"]),
                                np.argsort(rate)[-cfg["domain_hot"]:],
                                np.argsort(f["rate"][:,0])[:cfg["domain_hot"]//2]])
            ns=len(ids)
            P=f["P"][ids]@z["whiten"][ids]
            dP=np.einsum("snjc,nsk->nckj",J[1:3,ids],z["whiten"][ids],optimize=True)
            # Indices for dP are site, physical coordinate, material column, unknown.
            H=tr(P)@P
            dH=np.einsum("nci,nckj->nikj",P,dP)
            dH=dH+np.swapaxes(dH,1,2)
            lo=H-np.eye(2)
            rr=np.stack((lo[:,0,0]+lo[:,1,1],lo[:,0,0]-lo[:,1,1],2*lo[:,0,1]),axis=1)
            lower=np.zeros((ns,3,variables))
            lower[:,:,0:ndim]=-np.stack((dH[:,0,0]+dH[:,1,1],dH[:,0,0]-dH[:,1,1],2*dH[:,0,1]),axis=1)
            lower[:,0,m]=-2
            append(lower.reshape(-1,variables),rr,[clarabel.SecondOrderConeT(3) for _ in ids])
            upper=np.zeros((ns,15,variables))
            rr=np.zeros((ns,15))
            idx=0
            for col in range(5):
                for row in range(col+1):
                    if col==row:
                        rr[:,idx]=1.
                        if col<2:
                            upper[:,idx,m]=-1.
                    if row<2 and col>=2:
                        rr[:,idx]=np.sqrt(2.)*P[:,col-2,row]
                        upper[:,idx,:ndim]=-np.sqrt(2.)*dP[:,col-2,row]
                    idx+=1
            append(upper.reshape(-1,variables),rr,[clarabel.PSDTriangleConeT(5) for _ in ids])
            for j in range(2):
                chosen=np.argsort(abs(f["K"][:,j]))[-cfg["domain_bend"]:]
                v=f["V"][chosen,:,j]
                a,beta=v.T
                ks=f["K"][chosen,j]
                pv=np.einsum("nck,nk->nc",f["P"][chosen],v)
                dv=J[1,chosen]*a[:,None,None]+J[2,chosen]*beta[:,None,None]
                Y=f["Y"]
                acc=Y[3,chosen]*a[:,None]**2+2*Y[4,chosen]*(a*beta)[:,None]+Y[5,chosen]*beta[:,None]**2
                tang=np.linalg.solve(f["I"][chosen],tr(f["P"][chosen])@acc[:,:,None])[:,:,0]
                d2=(J[3,chosen]*a[:,None,None]**2+2*J[4,chosen]*(a*beta)[:,None,None]
                    +J[5,chosen]*beta[:,None,None]**2-J[1,chosen]*tang[:,0,None,None]
                    -J[2,chosen]*tang[:,1,None,None])
                g=np.einsum("njc,nc->nj",d2,f["N"][chosen])-2*ks[:,None]*np.einsum("njc,nc->nj",dv,pv)
                rows=np.zeros((len(chosen),variables))
                rows[:,:ndim]=np.sign(ks)[:,None]*g
                rows[:,k]=-1
                linear.append(rows)
                limits.append(-abs(ks))
            sel=np.argsort(f["gap"])[-cfg["domain_contact"]:]
            sel=sel[(f["dist"][sel]>1e-8)&(f["opp"][sel]!=sel)]
            if len(sel):
                other=f["opp"][sel]
                v=(f["plus"][sel]-f["minus"][other])/f["dist"][sel,None]
                rows=np.zeros((len(sel),variables))
                for src,sg in ((sel,-1.),(other,1.)):
                    ok=np.flatnonzero(src<n)
                    ix=src[ok]
                    tangent=np.linalg.solve(f["I"][ix],tr(f["P"][ix])@v[ok,:,None])[:,:,0]
                    change=J[1,ix]*tangent[:,0,None,None]+J[2,ix]*tangent[:,1,None,None]
                    rows[ok,:ndim]+=sg*np.einsum("njc,nc->nj",J[0,ix],v[ok])
                    rows[ok,:ndim]+=cfg["radius"]*np.einsum("njc,nc->nj",change,f["N"][ix])
                rows[:,b]=-1
                linear.append(rows)
                limits.append(-f["gap"][sel])
            recorded.append((iz,int(it),int(ns)))
    bound=np.r_[np.full(2*len(allstrip[0]),cfg["domain_frame_trust"]),np.full(3*len(marks),cfg["domain_spatial_trust"])]
    eye=np.eye(variables)
    linear.extend([eye[:ndim],-eye[:ndim],-eye[ndim:]])
    limits.extend([bound,bound,np.zeros(3)])
    eq=np.vstack(linear)
    append(eq,np.concatenate(limits),[clarabel.NonnegativeConeT(len(eq))])
    A=sparse.vstack(blocks,format="csc")
    h=np.concatenate(rhs)
    objective=np.r_[np.zeros(ndim),1.,cfg["domain_bend_weight"],cfg["domain_ball_weight"]]
    sparse.save_npz(out/"frame-domain-constraints.npz",A)
    np.savez_compressed(out/"frame-domain-spectra.npz",rhs=h,objective=objective,locations=recorded)
    settings=clarabel.DefaultSettings()
    settings.verbose=False
    settings.max_threads=2
    settings.max_iter=100
    settings.tol_feas=5.e-8
    settings.tol_gap_abs=5.e-8
    settings.tol_gap_rel=5.e-8
    settings.chordal_decomposition_enable=False
    ans=clarabel.DefaultSolver(sparse.csc_matrix((variables,variables)),objective,A,h,cones,settings).solve()
    x=np.asarray(ans.x)
    np.savez_compressed(out/"frame-domain-return.npz",x=x,z=ans.z,slack=ans.s)
    stats=dict(status=str(ans.status),iterations=int(ans.iterations),solver_seconds=float(ans.solve_time),
               rows=A.shape[0],unknowns=ndim,complete_metric_points=sum(v[2] for v in recorded),
               metric_bend_ball=x[-3:].tolist(),strip_weights=x[:2*len(allstrip[0])].tolist())
    return x[:ndim],stats


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load("before/offset-world-1/new-spindle-0.npz") as f:
        coef=f["coef"].copy()
    src=[screw.space.des.arrays(cfg["moving_frame_template"].format(i=i)) for i in range(5)]
    worlds=[]
    report=dict(parent=47554745960,southern_trial_from=47559536892,strip=[],trials=[])
    def save():
        (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    for i,z in enumerate(src):
        z["whiten"]=screw.space.des.whiten(z["jets"][0])
        worlds.append(restore_southern(z,i,donor,cfg))
    del src
    report["restored"]=[wide.geometry(z,cfg) for z in worlds]
    save()
    if abs(max(v["e"] for v in report["restored"])-.19993464416300732)>2.e-10:
        raise ValueError("the previously measured southern quarter-step was not exactly restored")
    allstrip=[]
    for i,z in enumerate(worlds):
        fields=[]
        layout=[]
        for j,opening in enumerate(cfg["domain_clocks"]):
            direction,info=strip_field(z,donor,coef,cfg,opening)
            fields.append(direction)
            layout.append(info)
            np.savez_compressed(out/f"full-strip-field-{i}-{j}.npz",delta=direction)
            report["strip"].append(dict(layout=i,clock=j,values=info))
            save()
            if max(max(v["donor_gradient_defect"],v["transported_gradient_identity"]) for v in info)>2.e-8:
                raise ArithmeticError("full-domain moving-frame derivative failed its independent identity")
        allstrip.append(fields)
        print("DOMAIN_FRAME_LAYOUT",i,json.dumps(layout),flush=True)
    edge=donor.cap.pole-donor.cap.S*(donor.verified+.0004)
    marks,_=material.locate(worlds,edge,cfg)
    report["marks"]=marks
    save()
    direction,model=fit(worlds,allstrip,marks,edge,cfg,out)
    report["model"]=model
    save()
    print("FULL_DOMAIN_MODEL",json.dumps(model),flush=True)
    if model["status"] not in ("Solved","AlmostSolved"):
        return
    def score(vals):
        return (max(v["e"] for v in vals)+cfg["domain_bend_weight"]*max(v["k"] for v in vals)
                +cfg["domain_ball_weight"]*max(v["ball"] for v in vals))
    motions=[]
    for iz,z in enumerate(worlds):
        moves=[]
        for it,t in enumerate(z["times"]):
            JS=columns(z,it,allstrip[iz],marks,edge)
            moves.append(np.einsum("knjc,j->knc",JS,direction))
        motions.append(np.stack(moves))
    base=score(report["restored"])
    best=np.inf
    for scale in cfg["domain_scales"]:
        trial=[{**z,"jets":z["jets"]+scale*move} for z,move in zip(worlds,motions)]
        vals=[wide.geometry(z,cfg) for z in trial]
        report["trials"].append(dict(scale=scale,geometry=vals))
        value=score(vals)
        if value<best:
            best=value
            peaks={key:max(v[key] for v in vals) for key in ("e","k","ball")}
            meets=(peaks["e"]<=.19986227024 and peaks["k"]<=1.74286028 and peaks["ball"]<=.02332557)
            report["best_finite"]=dict(scale=scale,geometry=vals,improves_joint_objective=bool(value<base),
                                       recovers_original_metric_peak_and_southern_geometry=bool(meets))
            for i,z in enumerate(trial):
                np.savez_compressed(out/f"full-frame-domain-spindle-{i}.npz",
                    **{key:z[key] for key in ("s","u","times","jets","G","poles","pole_normals")})
        save()
        print("FULL_DOMAIN_TRIAL",scale,json.dumps({key:max(v[key] for v in vals) for key in ("e","k","ball")}),flush=True)
    print("FULL_DOMAIN_FINAL",json.dumps(report["best_finite"]),flush=True)


if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
