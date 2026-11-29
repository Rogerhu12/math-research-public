"""R836. Trace-matched height continuation with all horizontal coordinates eliminated. Public Actions only."""
import argparse,hashlib,json,os,time
from pathlib import Path

import numpy as np
from r726_closed_spinor_fourier import public
from r785_actual_nonlinear_cap_continuation_20261128 import Pause,pack
from r785_actual_matched_pose_search import arrays,finite_json
from r825_actual_design_and_full_material_solve_20261129 import grids,unpack
from r825_expanded_strip_radial_index_resume import RadialIndexBase,check_patch
from r825_full_physical_householder import complete_model
from r825_paid_cap_and_material_carrier import token
from r836_material_parent_and_full_height_space import ParentBand,TrialSpace,MaterialGrid
from r836_actual_whole_material_physical_observer import PhysicalObservation,qualifies
from r836_paid_horizontal_shape_and_complete_responses import StoredHorizontal,Evaluation
from r836_restore_natural_fixed_target_material import CombinedBook,exact_parent


def better(old,new,cfg):
    if not new["regular"]:return False
    for label in ("work","independent"):
        a,b=old[label],new[label]
        if not b["rms_plus_shape"]<a["rms_plus_shape"]:return False
        if b["curvature"]>max(100/3,a["curvature"])+cfg["curvature_roundoff"]:return False
        if a["registered_entire_deep_physical_pass"] and not b["registered_entire_deep_physical_pass"]:return False
        if a["shell_pass"] and not b["shell_pass"]:return False
        for k in ("macro_margin","both_true_outer_cap_support_margin_estimate"):
            if a[k]>0 and b[k]<=0:return False
        if b["radial_geodesic_is_target_row"] and a["true_pose_length_margin_estimate"]>=0 and b["true_pose_length_margin_estimate"]<0:return False
    return True


def transfer(book,key,ev,x):
    field=ev.state(x)
    data={}
    for label,grid in (("work",ev.work),("independent",ev.independent)):
        def compare(grid=grid):
            six=grid.position(x,field.coeff)
            return dict(r=grid.r,phi=grid.phi,old=grid.parent,new=six,diff=six-grid.parent,
                all_six_peaks=np.max(np.linalg.norm(six-grid.parent,axis=-1),axis=(1,2)))
        obj=arrays(book,key+"_same_material_transfer_"+label,compare)
        data[label]=obj["all_six_peaks"].tolist()
    return data


def solve(book,old,info,native,source,cfg):
    parent=old;history=[];frozen=None
    for stage,opt in enumerate(cfg["stages"]):
        depth=source["depth"]+opt["deepen"]
        # Extend the two real collars. The whole former active band remains available on the original field.
        base=RadialIndexBase(book,native,parent,info["theta"],info["center"],0.,
                            parent.r[[0,-1]],depth-2,parent)
        base.parentsig="R836_marked_parent_"+source["x_f64le"]+"_"+str(stage)+"_"+base.parentsig
        band=ParentBand(base,depth)
        rad,phi,_=grids(info,native,opt,depth)
        a,b=rad[0][[0,-1]]
        # Every true internal old cap edge has free position, slope and curvature; no clamped internal seams.
        old_edges=parent.r[[0,-1]];seams=[float(r) for r in old_edges if a<r<b]
        prevknots=[] if stage==0 else list(parent.space.knots[6:-6])
        breaks=np.unique(np.r_[np.linspace(a,b,opt["spans"]+1),prevknots,seams])
        space=TrialSpace(breaks,seams,opt["degree"])
        refs=(2*np.pi*np.arange(opt["mother_phi"])/opt["mother_phi"],*phi)
        band.calibrate(space,rad,refs,cfg["physical_length_scale"])
        x=np.zeros(space.dimension);latest=None;cal0=None
        for j,level in enumerate(opt["levels"]):
            tag=f"r836_s{stage}_d{depth}_l{j}_{float(level).hex()}"
            modelgrids=tuple(MaterialGrid(space,band,r,p,level) for r,p in zip(rad,refs,strict=True))
            obs=PhysicalObservation(book,info,cfg,depth,None)
            if level==0:
                zero=StoredHorizontal(book,tag+"_state_"+hashlib.sha256(x.astype("<f8").tobytes()).hexdigest(),
                      modelgrids[0],x,cfg["horizontal_radial_block"])
                cal0=zero.solver.original_flux
            calibration=None if level==1 else (1-level)*cal0
            ev=Evaluation(book,tag,space,band,*modelgrids,obs,cfg,level,calibration)
            pair=ev.pair(x);current=unpack(pair)
            station=dict(stage=stage,depth=depth,level=level,height_dimension=space.dimension,
                       horizontal_columns_per_coordinate=space.nc,cap_coordinate_scales=space.cap_scales.tolist(),accepted=[],status="iteration_limit")
            history.append(station)
            if not current["regular"]:
                station.update(status="actual_source_outside_positive_chart",reason=current["reason"])
                return dict(history=history,frozen=frozen,selected_parent=source)
            station["initial"]=current
            if j==0:
                tr=transfer(book,tag,ev,x);station["transfer"]=tr
                if level==0 and any(max(tr[t])!=0 for t in tr):
                    raise ValueError("the calibrated material-source anchor did not recover its real six jets")
            if level==0:
                station.update(status="exact_actual_parent_anchor",last=current)
                latest=ev.state(x);continue
            trust=opt["trust"]
            for it in range(opt["iterations"]):
                if level==1 and qualifies(current,cfg["solver_tolerance"],cfg):
                    station["status"]="actual_solver_tolerance";break
                key=tag+f"_it{it}_"+token(x)[:24]
                if key+"_accepted" in book.data:
                    q=book.data[key+"_accepted"];x=np.asarray(q["x"]);pair=ev.pair(x)
                    current=unpack(pair);trust=q["trust"];station["accepted"].append(q["brief"]);continue
                if key+"_exhausted" in book.data:
                    station["status"]="all_real_steps_exhausted";break
                ev.begin_model(x)
                model,err=complete_model(book,key,x,ev,pair,cfg,cfg["column_steps"])
                if model is None:
                    station.update(status="actual_complete_differential_not_verified",detail=err);break
                found=False
                for group,factors in enumerate((cfg["fractions"],cfg["recovery_fractions"])):
                    for hnum,h in enumerate(factors):
                        for jridge,direction in enumerate(model["directions"]):
                            dy=direction*model["scale"]*min(1.,trust/max(np.linalg.norm(direction),1e-290))
                            y=x+h*dy;trial=ev.pair(y);v=unpack(trial)
                            if not better(current,v,cfg):continue
                            trust=min(cfg["max_trust"],1.25*trust);current=v;pair=trial;x=y
                            brief=dict(stage=stage,level=level,iteration=it,group=group,h=hnum,ridge=jridge,
                               eta=v["independent"]["eta"],curvature=v["independent"]["curvature"],
                               merit=v["independent"]["rms_plus_shape"],center=v["independent"]["center"])
                            book.once(key+"_accepted",lambda:dict(x=x.tolist(),trust=trust,brief=brief,
                                      true_state=ev.name(x),actual_observation=v))
                            station["accepted"].append(brief);found=True;break
                        if found:break
                    if found:break
                if not found:
                    book.once(key+"_exhausted",lambda:dict(x=x.tolist(),all_model_ridges=list(cfg["ridges"]),
                              fractions=[cfg["fractions"],cfg["recovery_fractions"]]))
                    station["status"]="all_real_steps_exhausted";break
            station["last"]=current
            station["target_goal"]=level==1 and qualifies(current,cfg["metric_goal"],cfg)
            station["solver_goal"]=level==1 and qualifies(current,cfg["solver_tolerance"],cfg)
            if station["target_goal"] and frozen is None:
                frozen=book.once(tag+"_actual_fixed_target",lambda:dict(material_parameters=native.eta.tolist(),
                      parent=source["position"],actual=ev.name(x),observation=current))
            latest=ev.state(x)
        if latest is None or latest.level!=1:raise ValueError("incomplete fixed-target stage")
        parent=latest
    return dict(history=history,frozen=frozen,selected_parent=source,final_height=x.tolist(),
                final_horizontal=parent.coeff.tolist(),continuous_all_ordinary=None,global_exact_phase_path=None)


def main():
    public();check_patch()
    p=argparse.ArgumentParser();p.add_argument("--configuration",type=Path,required=True)
    p.add_argument("--source-dir",type=Path,required=True);p.add_argument("--max-seconds",type=float,required=True)
    a=p.parse_args();cfg=json.loads(a.configuration.read_bytes());rq=json.loads(Path(os.environ["R836_REQUEST"]).read_bytes())
    oldcfg=json.loads(Path(rq["original_configuration"]).read_bytes())
    oldrq=json.loads(Path(rq["original_R825_request"]).read_bytes())
    pins=json.loads(Path(rq["completed_parent_provider"]).read_bytes())["original"]
    fp=hashlib.sha256(pack(dict(sources=rq["source_sha256"],configuration=cfg,parent=rq["selected_parent"],
                               material=pins["documents"],full_original_request=rq["original_R825_request"]))).hexdigest()
    root=Path(os.environ["RUNNER_TEMP"])/"r836-paid"
    b=CombinedBook(root,a.source_dir/"r825",fp,pins,a.max_seconds)
    kind="terminal";error=None;actual=None
    try:
        s,info,native,rec=exact_parent(b,a.source_dir/"r809-source",oldrq,oldcfg,rq["selected_parent"])
        actual=solve(b,s,info,native,rec,cfg)
    except Pause:kind="paid_partial"
    except Exception as ex:kind="scientific_error";error=type(ex).__name__+": "+str(ex);raise
    finally:
        b.file.close();accept=[k for k in b.costs if k.endswith("_accepted")]
        out=dict(kind=kind,error=error,next=b.next,fingerprint=b.identity,actual=actual,selected_parent=rq["selected_parent"],
                 inherited_science_seconds=sum(b.inherited.values()),inherited_units=len(b.inherited),
                 old_output=b.parent_final.get("kind"),accepted=len(accept),last_accepted=b.data[accept[-1]] if accept else None,
                 new_science_seconds=sum(b.costs.values()),paid_units=len(b.costs),new_units=len(b.costs)-b.opening,
                 all_columns=sum(isinstance(b.data[k],dict) and b.data[k].get("kind")=="accepted_column" for k in b.costs),
                 full_outer_spectra=sum(k.endswith("_full_spectrum") and "_horizontal_" not in k for k in b.costs),
                 cooperative_pause_reason=getattr(b,"pause_reason",None),
                 full_horizontal_spectra=sum(k.endswith("_horizontal_full_spectrum") for k in b.costs),
                 complete_continuous_physical_qualification=None,wall_seconds=time.monotonic()-b.start)
        (b.root/"final.json").write_bytes(pack(out));print("R836_FINAL",pack(out).decode(),flush=True)


if __name__=="__main__":main()
