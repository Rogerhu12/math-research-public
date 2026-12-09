"""Supplement the genuine 97-phase shape update at new material stations selected by interval geometry."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_recompute_the_new_material_coordinate_torus_on_all_97_real_phases_and_an_independent_grid_with_every_rolling_pair_and_one_fixed_metric as held
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as markers

surface=held.surface
physics=held.physics


def at_certified_middle_patch(model, witness):
    t=Fraction(1,2)
    p0=np.array([float(Fraction(x)) for x in witness["raw_material"]])
    shift=np.array([(i,j) for i,j in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1))])
    raw_labels=(p0+shift*np.array((1/3072,1/1024)))%1.
    f=model.first
    raw=f.m.phase(t)
    if raw.sign!=-1 or model.fourth is not None:
        raise ValueError("different torus orientation or physical source")
    original=raw(raw_labels)
    n=np.cross(original[:,1],original[:,2])
    goal=original[:,0]-float(Fraction(17,625))*n/np.linalg.norm(n,axis=1)[:,None]
    chart=surface.CenteredGuide(raw,None)
    p=raw_labels.copy()
    for _ in range(12):
        w,_=chart.evaluate(p)
        delta=w[:,0]-goal
        if np.linalg.norm(delta,axis=1).max()<3e-12:
            break
        T=w[:,1:3]
        change=np.linalg.solve(T@held.tr(T),np.einsum("nij,nj->ni",T,delta)[:,:,None])[:,:,0]
        p=(p-change)%1.
    else:
        raise ArithmeticError("normal-ray material did not inverse-map to the proved centered registration")
    coef=surface.family.ph.linear(f.m.co,t)
    org=surface.family.ph.linear(f.m.origins,t)
    B=surface.real.fit.spline_all(p,surface.family.chart.NX,surface.family.chart.NY)[0]
    moving=(p+B@coef-org)%1.
    source=surface.phase.undo(moving,float(t),f.pars)
    prior=surface.family.transport(source,float(t)*float(f.prior["shear_amplitude"]),*f.pars)[0]
    y=(prior+float(t)*f.prior["translation"])%1.
    controls=sum(a*f.current["material_controls"][k] for k,a in surface.real.time_weights(t,9))
    z=f.mat.apply(y,controls)[0]%1.
    w,T,_=model.at(t,z)
    radius=1/np.max(abs(physics.curvature_frame(w)[5][0]))
    upper=float(Fraction(witness["point_radius_upper"]))
    if radius>upper+2e-7 or upper-radius>1.2e-5:
        raise ArithmeticError(("numeric material lookup does not reproduce the interval-certified curvature",radius,upper))
    return z,dict(source_labels=raw_labels.tolist(),centered_raw=p.tolist(),material=z.tolist(),
                  offset_position_max_error=float(np.linalg.norm(delta,axis=1).max()),
                  true_radius_upper=witness["point_radius_upper"],base_numeric_radius=float(radius))


def main():
    ctx.prec=144
    transferred=json.loads(markers.unique("registered-material-spline-endpoint-motion.json").read_text())
    if not transferred["both_proved"] or not transferred["reconstructed_physical_update"]:
        raise ValueError("the actual registered endpoint proof was not restored")
    first=Path("centered-world/actual-centered-torus-physical-source-selection.json")
    second=Path("verified-initial-cover/actual-centered-torus-physical-source-selection.json")
    a,b=json.loads(first.read_text()),json.loads(second.read_text())
    for key in ("attempted_root_run","attempted_head","use_returned_result","root_conclusion","verified_230_minute_receipt",
                "selected_third_artifact_id","named_root_artifact_ids"):
        if a[key]!=b[key]:
            raise ValueError(("conflicting physical source identities",key))
    second.rename(second.with_name("original-initial-cover-physical-source-decision.json"))
    centered=np.load(markers.unique("genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz"))
    receipt=json.loads(markers.unique("full-matrix-normal-equation-material-coordinate-torus-step.json").read_text())
    saved=np.load(markers.unique("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz"))
    witness=json.loads(markers.unique("middle-phase-third-torus-certified-focal-witness.json").read_text())
    controls,shared,prior,accepted=held.payload(saved,receipt,centered)
    sparse=np.load(markers.unique("full-sparse-material-tensor-actual-97-phase-result.npz"))
    end=json.loads(markers.unique("full-sparse-material-tensor-actual-97-phase-result.json").read_text())
    if not end["complete"] or not end["best"] or "final_six" not in sparse:
        raise ValueError("the completed all-column update is missing")
    if not accepted or not witness["strict_physical_exclusion"] or witness["phase"]!="1/2":
        raise ValueError("missing required physical parent or witness")
    model=surface.Model()
    net=markers.unique("directed-initial-position-normal-and-material-grid.npz")
    initial,irec=held.geometrically_selected_materials(model,centered,net)
    mid,mrec=at_certified_middle_patch(model,witness)
    original_focal=np.max(abs(centered["curvatures"][24]),axis=-1)
    published=np.argsort(-original_focal)[:12]
    z=np.vstack((initial,mid,centered["material"][published]))
    if len(np.unique(z,axis=0))!=len(z):raise ValueError("new witness labels repeat")
    h=surface.complete_target_jet(model,z)
    h=surface.metric_correction(h,z,shared.reshape(9,6,3),True)
    hbase=h
    h=surface.metric_correction(h,z,sparse["shared_metric_coefficients"].reshape(9,6,3),True)
    dco=sparse["physical_material_coefficients"]
    if dco.shape!=controls.shape:raise ValueError("changed physical material basis")
    common={tuple(row):k for k,row in enumerate(sparse["material"])}
    pairs=[(j,common[tuple(row)]) for j,row in enumerate(z) if tuple(row) in common]
    if pairs:
        vi,vo=map(np.asarray,zip(*pairs))
        reference=sparse["final_common_two"][vo]
        if np.max(abs(h[vi]-reference)/(1+abs(reference)))>1e-9:raise ArithmeticError("common target reproduction")
        reference_world=sparse["final_six"][:,vo]
    basis=surface.real.fit.spline_all(z,15,9)[:6]
    world=[];records=[];indices=[];name="supplemental-directed-curvature-materials-on-the-actual-torus"
    for j in range(97):
        t=Fraction(j,96)
        W,T,_=model.at(t,z)
        Y,_=surface.registered_six(model,t,z,W,T)
        co=sum(float(a)*controls[k] for k,a in surface.real.time_weights(t,len(controls)))
        YC=Y+np.stack([b@co for b in basis],axis=1)
        w_D=sum(float(a)*dco[k] for k,a in surface.real.time_weights(t,len(dco)))
        Y=YC+np.stack([b@w_D for b in basis],axis=1)
        if pairs and np.max(abs(Y[vi]-reference_world[j])/(1+abs(reference_world[j])))>2e-7:
            raise ArithmeticError(("the saved all-column shape was not reproduced",j))
        kC=physics.curvature_frame(YC)[5]
        rC=1/np.max(abs(kC),axis=1)
        rates=physics.curvature_frame(Y)[5]
        logs=held.norms(h[None,:,0],Y[None,:,1:3])
        entry=dict(j=j,reduced_min_focal=float(rC.min()),reduced_at_directed_label=float(rC[len(initial)]),min_focal=float(1/abs(rates).max()),world_witness_middle_label_focal=float(1/max(abs(rates[len(initial)]))),
                   log_peak=float(abs(logs).max()))
        world.append(Y);indices.append(j);records.append(entry)
        if j%8==0 or j==96:
            np.savez_compressed(name+".tmp.npz",material=z,H_two=h,registered_six=world,indices=indices,
                                reduced_controls=controls,complete_controls=dco,source_stage=3)
            Path(name+".tmp.npz").replace(name+".npz")
            print("SUPPLEMENT",j,entry["min_focal"],entry["log_peak"],flush=True)
    result=dict(parent_complete_run=48216376570,registered_common_label_checks=len(pairs),parent_reduced_run=48216183280,strict_witness_parent_run=48217319585,
                certified_initial_stations=irec,known_middle_station=mrec,base_middle_grid_labels=published.tolist(),
                minimum_new_focal=min(x["min_focal"] for x in records),worst_new_log=max(x["log_peak"] for x in records),
                on_prior_strict_middle_witness=records[48],whole_material_count=len(z),held=97,complete=True)
    Path(name+".json").write_text(json.dumps(result,indent=2))
    print("RESULT "+json.dumps(result,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
