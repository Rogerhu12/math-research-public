"""Reconstruct previously untested times of one saved physical field and retain its actual material registration."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import ctx
from scipy.spatial import cKDTree
import r940_recompute_the_new_material_coordinate_torus_on_all_97_real_phases_and_an_independent_grid_with_every_rolling_pair_and_one_fixed_metric as held
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as receipt

surface=held.surface
physics=held.physics
R=.955


def metrics(six,H):
    T,N,area,_,_,curv,_=physics.curvature_frame(six)
    vals=held.norms(H,T)
    k=np.unravel_index(abs(curv).argmax(),curv.shape)
    g=np.unravel_index(abs(vals).argmax(),vals.shape)
    points=six[:,0]
    pairs=cKDTree(points).query_pairs(2*R/.9,output_type="ndarray")
    rolling=0.
    contact=None
    if len(pairs):
        i,j=pairs.T;d=points[j]-points[i];dd=np.einsum("ij,ij->i",d,d)
        if dd.min()<1.e-20:raise ArithmeticError("overlapping distinct material sites")
        for p,q,v in ((i,j,d),(j,i,-d)):
            score=2*R*np.einsum("ij,ij->i",N[p],v)/dd
            w=abs(score).argmax()
            if abs(score[w])>rolling:
                rolling=float(abs(score[w]));contact=[int(p[w]),int(q[w]),int(np.sign(score[w]))]
    return dict(log=float(abs(vals[g])),rms=float(np.mean(vals*vals)**.5),focal=R*float(abs(curv[k])),
                rolling=rolling,remaining_rolling_upper=.9,log_material=list(map(int,g)),focal_material=list(map(int,k)),
                rolling_material=contact,minimum_area=float(area.min()))


def choose_intervals(price):
    g=np.array([v["log"] for v in price]);k=np.array([max(v["focal"],v["rolling"]) for v in price])
    best_g=np.maximum(g[1:],g[:-1]);best_k=np.maximum(k[1:],k[:-1])
    slope=abs(np.diff(k))+abs(np.diff(g))
    chosen=[]
    for section in range(8):
        block=np.arange(12*section,12*(section+1))
        chosen_here=[]
        for values in (best_k,best_g,slope):
            for i in block[np.argsort(-values[block],kind="stable")]:
                if int(i) not in chosen_here:
                    chosen_here.append(int(i));break
        chosen.extend(chosen_here)
    if len(set(chosen))!=24:raise ValueError("incomplete adaptive time split")
    return sorted(chosen)


def clear_source_duplicates():
    sources=sorted(Path(".").rglob("actual-centered-torus-physical-source-selection.json"))
    if not sources:raise ValueError("no authenticated raw shape")
    cert=[json.loads(p.read_text()) for p in sources]
    for k in ("attempted_root_run","attempted_head","use_returned_result","root_conclusion","verified_230_minute_receipt","selected_third_artifact_id","named_root_artifact_ids"):
        if any(a[k]!=cert[0][k] for a in cert[1:]):raise ValueError(("different source shapes",k))
    for i,p in enumerate(sources[1:]):p.rename(p.with_name("checked-duplicate-torus-registration-"+str(i)+".json"))


def main():
    ctx.prec=144
    clear_source_duplicates()
    report=json.loads(receipt.unique("post-interval-contact-torus-continuation.json").read_text())
    if report["parent"]!=48216376570 or not report["complete"] or report["accepted_count"]!=3:
        raise ValueError("unrecognized accepted physical continuation")
    src=np.load(receipt.unique("post-interval-contact-torus-continuation.npz"))
    old=np.load(receipt.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz"))
    layers=[old["reduced_controls"],old["complete_controls"],*src["extra_world_layers"]]
    if any(v.shape!=(13,135,3) for v in layers):raise ValueError("physical coefficient axes")
    W,H,z=src["final_six"],src["final_common_two"],src["material"]
    if W.shape!=(97,len(z),6,3) or H.shape[:2]!=(len(z),6):raise ValueError("material and target registry")
    prices=[metrics(w,H[:,0]) for w in W]
    intervals=choose_intervals(prices)
    model=surface.Model()
    def sample(t,labels,basis):
        raw,T,_=model.at(t,labels)
        base,_=surface.registered_six(model,t,labels,raw,T)
        for v in layers:
            C=sum(float(a)*v[k] for k,a in surface.real.time_weights(t,len(v)))
            base=base+np.stack([a@C for a in basis],axis=1)
        return base
    seed_ids=np.array([0,1,len(z)//2,len(z)-1]);ss=surface.real.fit.spline_all(z[seed_ids],15,9)[:6]
    err=[]
    for j in (0,48,96):
        got=sample(Fraction(j,96),z[seed_ids],ss)
        err.append(float(np.max(abs(got-W[j,seed_ids])/(1+abs(W[j,seed_ids])))))
    if max(err)>1.e-7:raise ArithmeticError(("saved field and raw physical evaluator disagree",err))
    basis=surface.real.fit.spline_all(z,15,9)[:6]
    extra=[];records=[];nums=[];name="adaptive-only-new-times-of-the-three-repair-torus"
    def write(done):
        out=dict(physical_run=48222779415,parent=48216376570,complete=done,verified_old_position_jet_errors=err,
                 old_phase_metrics=prices,selected_96_intervals=intervals,odd_numerators=nums,price=records)
        Path(name+".json").write_text(json.dumps(out,indent=2))
        np.savez_compressed(name+".tmp.npz",phase_numerator_192=nums,material=z,H_two=H,registered_six=np.asarray(extra))
        Path(name+".tmp.npz").replace(name+".npz")
    for i in intervals:
        n=2*i+1;w=sample(Fraction(n,192),z,basis);v=metrics(w,H[:,0])
        extra.append(w);records.append(v);nums.append(n)
        write(False)
        print("NEW INTERVAL MIDPOINT",n,v["log"],v["focal"],v["rolling"],flush=True)
    write(True)
    print("RESULT "+json.dumps(dict(new_times=len(nums),materials=len(z),reference_checks=err,
          new_max_log=max(q["log"] for q in records),new_max_focal_rate=max(q["focal"] for q in records),
          new_max_rolling_rate=max(q["rolling"] for q in records),numerators_over_192=nums)),flush=True)


if __name__=="__main__":
    main()
