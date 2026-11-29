"""Three independent dynamic shoulder searches with an on-runner reconstruction of the fixed normal-budget input."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import numpy as np

import r1028_run125_two_height_finite_static_spheres as original
from r1028_two_frame_static_measurements import grid
from r1028_two_chart_gram_inverse import physical
from r1057_phase_cartesian_annulus import Donor, Spatial, Field
from r1057_fixed_metric_physical_variation import Metric, solve
from r1057_whole_normal_ball_variation import Cloud
from r1057_two_rim_material_routes import compare as routes
from r1057_dynamic_field_measurements import measure
from r1057_dynamic_closed_sphere_terminal import terminal


def train(donor,space,previous,seed,settings,cfg,phase_knots,limit,history_dir,jitter):
    history_dir.mkdir(parents=True,exist_ok=True)
    m=grid(donor.d,cfg["training_radial"],cfg["training_angular"])
    tile=space.grid(m.r,m.q)
    j0=donor.jets(m.r,m.q,0.)
    metric=Metric(j0)
    times=np.linspace(0.,np.pi,phase_knots)
    words=np.zeros((len(times),)+space.shape)
    summaries=[]
    rank=np.arange(space.nr)[:,None,None]
    freq=((np.arange(2*space.freq+1)+1)//2)[None,:,None]
    for i,t in enumerate(times):
        if previous is not None:
            words[i]=space.lift(previous.space,previous.at(float(t)))
        if i>0 and jitter:
            rng=np.random.default_rng(np.random.SeedSequence([seed,i]))
            words[i]+=np.sin(t/2)*settings["starting_amplitude"]*rng.normal(size=space.shape)/(1+rank**2+freq**2)
    def one(i):
        a=float(times[i])
        err=[]
        base=donor.jets(m.r,m.q,a)
        cloud=Cloud(donor,m.q,a,cfg.get("cap_level",0))
        physical_limit=limit*settings["training_radius_reserve"]
        got=original.attempt(err,"physical three-Gram/II/normal-ball corrector",lambda:
                             solve(base,tile,words[i],metric,cloud,physical_limit,cfg,settings))
        if got is None:
            z,steps=words[i],[]
        else:
            z,steps=got
        summary=dict(index=i,phase=a,requested_iterations=cfg["iterations"],returned_iterations=len(steps),
                     accepted_iterations=sum(x["scale"]>0 for x in steps),
                     all_ordered_ball_limit=physical_limit,first=None if not steps else steps[0]["before"],
                     last=None if not steps else (steps[-1]["after"] or steps[-1]["before"]),errors=err)
        raw=original.write(history_dir/("phase-%03d.json"%i),dict(summary=summary,steps=steps))
        return i,z,dict(**summary,history_file=raw)
    # Each positive phase owns disjoint coefficient memory and one history path. Only the main thread assembles them.
    poolsize=min(3,len(times)-1,len(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else 1)
    def robust(i):
        try:
            return one(i)
        except Exception as exc:
            return i,words[i],dict(index=i,phase=float(times[i]),returned_iterations=0,accepted_iterations=0,
                                   errors=[dict(where="phase preparation",type=type(exc).__name__,message=str(exc))])
    with ThreadPoolExecutor(max_workers=poolsize) as pool:
        for i,z,summary in pool.map(robust,range(1,len(times))):
            words[i]=z
            summaries.append(summary)
    return Field(donor,space,times,words),dict(fixed_phase_zero=True,requested_phase_knots=len(times),workers=poolsize,
                 independent_positive_phase_fits=summaries,returned_without_errors=sum(not s["errors"] for s in summaries),
                 accepted_iterations=sum(s["accepted_iterations"] for s in summaries))


def run(family,params,params_path,root):
    root.mkdir(parents=True,exist_ok=True)
    settings=params["settings"]
    fi=params["families"].index(family)
    controls=params["physical_family_controls"][family]
    def log(**kw):
        print(json.dumps(dict(family=family,**kw),allow_nan=False,default=str),flush=True)
    donor_path=root/"reconstructed-normal-budget"
    source=params_path.with_name(params["original_parameter_basename"])
    log(began_complete_original_normal_budget=True)
    original.run("normal-budget",json.loads(source.read_text()),donor_path)
    donor=Donor(donor_path)
    cfgterm=settings["terminal"]
    template=grid(donor.d,cfgterm["radial"],cfgterm["angular"])
    j0=donor.jets(template.r,template.q,0.)
    n0=physical(j0)[0]
    metric_cloud=Cloud(donor,template.q,0.,cfgterm["cap_level"])
    diam=metric_cloud.diameter(j0,n0)
    mesh_limit=1./(.03*diam["value"])
    diameter_for_training=(max(diam["value"],donor.macro["initial_whole_diameter_upper"])
                           if controls["use_continuous_initial_diameter_upper_for_training"] else diam["value"])
    limit=1./(.03*diameter_for_training)
    original.write(root/"fixed-donor.json",dict(physical=donor.identity,initial_mesh_diameter=diam,
             finite_curvature_and_inverse_chord_limit=mesh_limit,training_base_inverse_limit=limit,
             diameter_for_training=diameter_for_training,continuous_initial_and_rigid_tip=donor.macro,
             original_parameter_source=original.archive(source),donor_return=original.archive(donor_path/"family-summary.json"),
             input_definition="This job's actual reconstructed terminal Cartesian word fixes F0 and its full generally non-axisymmetric three-component metric at every material point."))
    def evaluate(name,field,previous,cfg):
        pp=np.linspace(0.,np.pi,cfg["validation_phases"])
        return measure(root/name,field,cfg,pp,previous)
    def fit(id,cfg,nclock,seed,previous,name,jitter):
        sp=Spatial(cfg["nrad"],cfg["modes"])
        errors=[]
        got=original.attempt(errors,"full positive phase solve",lambda:train(donor,sp,previous,seed,controls,cfg,nclock,limit,root/name/"fit-history",jitter))
        if got is None:
            times=np.linspace(0.,np.pi,nclock)
            words=np.stack([sp.lift(previous.space,previous.at(t)) if previous is not None else np.zeros(sp.shape) for t in times])
            field,hist=Field(donor,sp,times,words),None
        else:
            field,hist=got
        identity=original.attempt(errors,"same physical phase field archive",lambda:field.archive(root/(name+"-field.npz")))
        replay=original.attempt(errors,"full native and doubled evaluation",lambda:evaluate(name,field,previous,cfg))
        score=None
        if replay:
            dense=replay["doubled"]
            form=dense.get("forms")
            world=dense.get("world")
            if form and form.get("worst_gram") and world:
                gg=form["worst_gram"]["metric_operator"]
                ex=world.get("extrema",{})
                if "principal_absmax" in ex and "inverse_normal_chord" in ex:
                    score=gg+controls["selection_reach_weight"]*(max(0.,ex["principal_absmax"]["maximum"]-limit)+max(0.,ex["inverse_normal_chord"]["maximum"]-limit))
        complete=bool(hist) and hist["returned_without_errors"]==nclock-1 and bool(replay)
        if replay:
            for rec in replay.values():
                complete=complete and bool(rec["forms"]) and rec["forms"]["returned"]==rec["requested"]
                complete=complete and bool(rec["world"]) and rec["world"]["completed_phases"]==rec["requested"]
        record=dict(id=id,family=family,status="complete" if complete else "numerical_failure",seed=seed,
                    field=identity,donor_word=donor.identity["actual_initial_word"],
                    parent_field=None if previous is None else previous.identity(),history=hist,measurements=replay,score=score,errors=errors)
        ident=original.write(root/(name+"-return.json"),record)
        log(return_name=name,record=ident,status=record["status"],score=score)
        return field,score,ident
    stages=[]
    branch=[]
    for i,seed in enumerate(settings["coarse_seeds"]):
        idx=3*fi+i
        field,score,ident=fit(idx,settings["levels"][0],settings["stage_phase_knots"][0],seed,None,"stage-%02d"%idx,True)
        stages.append(ident)
        branch.append((score is None,math.inf if score is None else score,i,field))
    _,_,i,field=min(branch,key=lambda x:x[:3])
    seed=settings["coarse_seeds"][i]
    for lev in (1,2,3):
        idx=9+3*(lev-1)+fi
        field,score,ident=fit(idx,settings["levels"][lev],settings["stage_phase_knots"][lev],seed,field,"stage-%02d"%idx,False)
        stages.append(ident)
    frozen=field
    refits=[]
    for k,cfg in enumerate(settings["fixed"]):
        errors=[]
        rec=original.attempt(errors,"same chosen physical input with no coefficient update",lambda:
                             evaluate("frozen-level-%02d"%k,frozen,None,cfg))
        original.write(root/("frozen-level-%02d-return.json"%k),dict(id=k,family=family,field_sha256=frozen.identity(),
                       donor_word=donor.identity["actual_initial_word"],measurements=rec,errors=errors))
        field,_,ident=fit(k,cfg,settings["fixed_phase_knots"][k],seed,field,"fixed-metric-refit-%02d"%k,False)
        refits.append(ident)
    errs=[]
    phases=np.pi*np.unique(np.r_[np.linspace(0.,1.,cfgterm["regular_phase_count"]),cfgterm["additional_phase_fractions"]])
    meshes=np.pi*np.asarray(cfgterm["mesh_phase_fractions"])
    final=original.attempt(errs,"complete terminal sphere",lambda:terminal(root/"terminal"/"closed-body-mesh",field,phases,meshes,
                     lambda a:log(terminal_phase=a),nr=cfgterm["radial"],nq=cfgterm["angular"],cap_level=cfgterm["cap_level"]))
    # This independent sampled necessary condition uses the actual frozen metric and all boundary labels.
    edge=original.attempt(errs,"all rigid boundary pairs through the frozen initial surface",lambda:
                          routes(donor,cfgterm["radial"],cfgterm["angular"],phases))
    route_id=original.write(root/"fixed-initial-material-routes.json",dict(result=edge,errors=[e for e in errs if "boundary" in e.get("where","")]))
    point=original.attempt(errs,"exact final physical word",lambda:field.archive(root/"terminal-field.npz"))
    original.write(root/"family-return.json",dict(schema="run132-dynamic-closed-sphere-v1",family=family,
            stage_identities=stages,refit_identities=refits,frozen_field_sha256=frozen.identity(),
            donor=donor.identity,terminal_field=point,terminal_errors=errs,initial_material_routes=route_id,
            requested_phases=len(phases),requested_meshes=len(meshes),returned_phases=None if final is None else final["completed_phases"],
            returned_meshes=None if final is None else len(final["meshes"])))
    log(family_finished=True,terminal_field=point)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--parameters",type=Path,required=True)
    cli.add_argument("--family",required=True,choices=("metric-interior","spectral-peak","normal-reserve"))
    cli.add_argument("--out",type=Path,required=True)
    args=cli.parse_args()
    run(args.family,json.loads(args.parameters.read_text()),args.parameters,args.out)
