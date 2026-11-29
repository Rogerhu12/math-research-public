"""Whole physical and registered area, marked shear and both genuine Cartesian input records."""
import argparse
from functools import lru_cache
from pathlib import Path
import observe_controlled_cartesian_responses as parent

base=parent.base
take=base.select


def reduced(source):
    if not isinstance(source,dict):return source
    out=take(source,("actual_F0_includes_its_own_physical_area_actuator","scope","error","requested_phases"))
    for side in ("outer","inner"):
        if side not in source:continue
        s=source[side]
        if not isinstance(s,dict):
            out[side]=s
            continue
        record=take(s,("requested","physical_roots_returned","registered_Gram_phases_returned","extrema",
                       "unchanged_weighted_area_target","continuum_proxy_relative_error","continuum_Gram_upper_bound"))
        if "target_setting" in s:
            setting=s["target_setting"]
            record["target_setting"]=take(setting,("requested","returned","smallest","largest","frozen_target")) if isinstance(setting,dict) else setting
        if isinstance(s.get("failures"),list):
            fail={}
            for e in s["failures"]:
                fail.setdefault((e.get("where"),e.get("message")),[]).append(e.get("phase"))
            record["failures"]=[dict(where=k[0],message=k[1],count=len(ts),first_phase=ts[0],last_phase=ts[-1])
                                for k,ts in fail.items()]
        elif "failures" in s:record["failures"]=s["failures"]
        rows=s.get("rows")
        if isinstance(rows,list):
            cols={}
            def keep(name,source,fields,phase):
                for field in fields:
                    if field not in source:continue
                    val=source[field]
                    col=cols.setdefault(name+field,dict(present=0,nulls=0,finite=0))
                    col["present"]+=1
                    if val is None:
                        col["nulls"]+=1
                        continue
                    if not isinstance(val,(int,float)) or isinstance(val,bool):continue
                    col["finite"]+=1
                    for key,better in (("minimum",lambda a,b:a<b),("maximum",lambda a,b:a>b)):
                        if key not in col or better(val,col[key]["value"]):
                            col[key]=dict(value=val,phase=phase)
            for row in rows:
                t=row.get("phase")
                keep("",row,("independent_physical_weighted_area","independent_signed_error_to_fixed_target",
                     "independent_physical_scale_to_own_initial","whole_registered_Gram","maximum_true_relative_area_error",
                     "maximum_true_log_anisotropy","integrated_registered_area","eigen_factorization_check",
                     "independent_maximum_relative_proxy_error","independent_maximum_relative_target_proxy_error"),t)
                root=row.get("finite_physical_root")
                if isinstance(root,dict):
                    keep("root_",root,("target","prior_weighted_area","amplitude","physical_weighted_area","signed_area_residual",
                       "weighted_area_derivative","weighted_cross_cost","minimum_sampled_projected_normal_absolute",
                       "minimum_corrected_sampled_density"),t)
                mapping=row.get("genuine_marked_map")
                if isinstance(mapping,dict):
                    keep("map_",mapping,("corrected_final_normalized_Gram_RMS","initial_actual_normalized_Gram_RMS",
                       "upper_lift_f_prime","collar_generator_width","equal_proxy_area_total_difference"),t)
            record["phase_extrema"]=cols
        elif "rows" in s:record["rows"]=rows
        out[side]=record
    return out


@lru_cache(maxsize=80)
def stage(path,whole):
    s=parent.selected(Path(path),{"actual","independent_weighted_area_and_shear","frozen_physical_weighted_area_targets"})
    r=take(s,("frozen_physical_weighted_area_targets",))
    if "independent_weighted_area_and_shear" in s:
        r["independent"]=reduced(s["independent_weighted_area_and_shear"])
    if isinstance(s.get("actual"),dict) and "weighted_area_and_shear" in s["actual"]:
        observation=reduced(s["actual"]["weighted_area_and_shear"])
        if "independent" in r and r["independent"]==observation:r["actual_equals_independent"]=True
        else:r["actual"]=observation
    return r


def documents(value,note):
    out,files=parent.documents(value,note)
    root=Path(value["command"][-1]);stages={};fixed={};ends={}
    for p in sorted(root.rglob("stage-*-return.json")):
        ref=parent.identity(p,root);rec=stage(str(p),ref["sha256"])
        if value.get("terminal"):stages[ref["path"]]=rec
        else:
            item=take(rec,("frozen_physical_weighted_area_targets",))
            s=rec.get("independent")
            if isinstance(s,dict):
                for side in ("outer","inner"):
                    v=s.get(side)
                    if isinstance(v,dict):
                        item[side]=take(v,("requested","physical_roots_returned","registered_Gram_phases_returned"))
                        ex=v.get("extrema",{})
                        item[side].update(take(ex,("whole_Gram_operator","whole_area_error","whole_log_anisotropy")))
            stages[ref["path"]]=item
    for p in sorted(root.rglob("fixed-field-refinement.json")):
        ref=parent.identity(p,root);s=parent.selected(p,{"evaluations","weighted_area_targets"})
        rec=take(s,("weighted_area_targets",));levels={}
        for entry in s.get("evaluations",[]):
            a={}
            if "weighted_area_and_shear" in entry:a["primary"]=reduced(entry["weighted_area_and_shear"])
            for kind in ("original_complete_rediscretization","fixed_physical_base_material_evaluation"):
                b=entry.get(kind)
                if isinstance(b,dict) and "weighted_area_and_shear" in b:a[kind]=reduced(b["weighted_area_and_shear"])
            levels[str(entry["level"])]=a
        rec["levels"]=levels;fixed[ref["path"]]=rec
    for p in sorted(root.rglob("full-area-and-shear-terminal.json")):
        ref=parent.identity(p,root)
        data=parent.selected(p,{"outer","inner","scope","error","actual_F0_includes_its_own_physical_area_actuator","requested_phases"})
        ends[ref["path"]]=dict(original=ref,whole_true_area_and_shear=reduced(data))
    for key,v in (("whole_weighted_area_stage_responses",stages),("whole_weighted_area_fixed_comparisons",fixed),
                  ("whole_weighted_area_terminal_responses",ends)):
        if v:out[key]=base.density.summaries.table(v)
    return out,files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args=parser.parse_args()
    runner=base.density.macro.original.runner
    base.density.macro.original.documents=base.physical_files
    base.receipt.durable_measurements=base.compact_durable
    base.receipt.install(runner,base.density.macro.original.identities,documents)
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
