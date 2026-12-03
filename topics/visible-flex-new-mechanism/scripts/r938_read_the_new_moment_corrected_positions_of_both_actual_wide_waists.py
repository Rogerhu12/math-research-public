"""Read actual wide-waist moment maps on the original fixed negative meridian.

No old PDE or original cubic signed read is repeated. The two parents are
the actual three-potential fields (including H,J) and their official frozen
cubic six-jet positions. The new cubic-interior bubble data define each new
map, with precisely the same F and F_t at every native knot and the same
physical metric and waist throughout. The mean flat degeneracy and both
independent moment defects remain in the return.
"""
import argparse
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_lock_the_true_physical_shape_moments_of_stored_Codazzi_potential_circles as fit
import r938_certify_the_actual_two_wide_potential_prefixes_and_recover_their_signed_positions as prior

signed=fit.signed
bounds=prior.bounds
info=prior.info


def read_parent(folder,identity):
    sf=folder/"summary.json"
    if info(sf)!=dict(name="summary.json",bytes=identity["summary_bytes"],sha256=identity["summary_sha256"]):
        raise ValueError("Different physical parent summary")
    doc=json.loads(sf.read_bytes())
    if doc["source_sha256"]!=identity["source_sha256"]:raise ValueError("Wrong physical generator")
    return doc


def part(rows,end):
    a=rows[:end+1]
    return dict(index=end,t=a[-1]["t"],terminal=a[-1],
                maximum_sampled_Gram=max(v["relative_operator"] for v in a),
                maximum_sampled_actual_curvature=max(v["actual_principal_max"] for v in a),
                maximum_signed_potential_density=max(v["signed_scalar_Gauss_density"] for v in a),
                maximum_independent_Xu_error=max(v["independent_Xu_minus_signed_Xu"] for v in a),
                maximum_independent_Xuu_error=max(v["independent_Xuu_minus_signed_Xuu"] for v in a))


def solution(tag,definition,n,cfg,lev,grid,out,row,save):
    stored=out/f"moment-time-{lev}-{tag}.npz";row["definition"]=prior.write_npz(stored,definition);save()
    with np.load(stored,allow_pickle=False) as opened:defn={k:opened[k] for k in opened.files}
    targets=sorted(set(cfg["keep_indices"]+[len(defn["t"])-1]))
    targets=[t for t in targets if t<len(defn["t"])]
    oldjets=grid["jets"];t0=grid["t"];u0=grid["u"]
    if not np.array_equal(t0,defn["t"]):raise ValueError("Wrong previously read radial knots")
    work={};reads=[]
    for i,settings in enumerate(cfg["readings"]):
        size=n*settings["angle_multiplier"]
        if len(u0)==0 or size%len(u0):raise ValueError("Missing common material angle grid")
        ids=np.arange(0,size,size//len(u0))
        if not np.allclose(2*np.pi*ids/size,u0,rtol=0,atol=3e-15):raise ValueError("Wrong registered angles")
        ring=[];jet=[];saved=[]
        def capture(j,data,diag):
            ring.append(diag);jet.append(data["jets"][:,ids].copy())
            if i==len(cfg["readings"])-1 and j in targets:
                saved.append(dict(index=j,field=prior.write_npz(out/f"moment-physical-{lev}-{tag}-{j}.npz",data)))
        signed.recover(defn,size,settings["waist_quadrature"],settings["substeps"],on_ring=capture)
        arr=np.stack(jet);ii=min(68,len(ring)-1)
        mc=signed.norm(arr-oldjets)
        delta=mc.max(axis=(0,2)).tolist()
        entry=dict(settings=settings,through_cut=part(ring,ii),available_domain=part(ring,len(ring)-1),
                   raw_at_native_circles=ring,original_cubic_vs_new_six_jet_maxima=delta,saved_physical_circles=saved)
        if i:
            entry["same_new_definition_two_accuracy_six_jets"]=signed.norm(arr-work[0]).max(axis=(0,2)).tolist()
            entry["shared_native_cut_six_jets"]=prior.write_npz(out/f"moment-common-labels-{lev}-{tag}.npz",
                          dict(t=defn["t"],u=u0,jets=arr))
        work[i]=arr;reads.append(entry)
        row["readings"]=reads;save()
        print("NEW_FIXED_TIME_PHYSICAL",lev,tag,i,json.dumps(dict(cut_t=ring[ii]["t"],
              measured_cut_max=entry["through_cut"]["maximum_sampled_Gram"],actual_cut_Gram=ring[ii]["relative_operator"],
              all_true_Gram=entry["available_domain"]["maximum_sampled_Gram"],
              actual_curvature=entry["available_domain"]["maximum_sampled_actual_curvature"],
              true_cut_curvature=ring[ii]["actual_principal_max"],original_six=delta,
              maximum_independent_Xu=entry["available_domain"]["maximum_independent_Xu_error"],
              same_map=entry.get("same_new_definition_two_accuracy_six_jets")),allow_nan=False),flush=True)
    return work[len(cfg["readings"])-1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("config","parents","out"):parser.add_argument("--"+k,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status="entered",source_sha256=info(Path(__file__))["sha256"],
            old_PDE_steps_repeated=0,previous_cubic_reconstructions_repeated=0,
            same_external_waist=True,same_intrinsic_material=True,same_original_cubic_map=False,
            levels=[],whole_closed_surface=False,normal_tube_certified=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save();fixed=[];newdefs=[];raws=[];tags=("strong_Qt","physical_shape_moment","resolved_two_moments")
    try:
        f0=a.parents/"0";f1=a.parents/"1";raw=read_parent(f0,cfg["parents"][0]);past=read_parent(f1,cfg["parents"][1])
        if raw["external_waist"]!=[.31,.21,.15,.01] or len(raw["levels"])!=2 or len(past["levels"])!=2:
            raise ValueError("Wrong original geometries")
        for lev,(native,cubic) in enumerate(zip(raw["levels"],past["levels"],strict=True)):
            row=dict(level=lev,raw=native["checkpoint"],cubic_definition=cubic["definition"],candidates={})
            doc["levels"].append(row);save()
            if (row["raw"]!=cfg["parents"][0]["files"][lev] or cubic["definition"]!=cfg["parents"][1]["files"][lev]
                    or info(f1/cubic["definition"]["name"])!=cubic["definition"]):
                raise ValueError("Archived circle or frozen definition identity differs")
            physical=cubic["readings"][-1];oldgrid=physical["fixed_label_jets"]
            if info(f1/oldgrid["name"])!=oldgrid:raise ValueError("Wrong fixed-label actual cubic map")
            with np.load(f1/oldgrid["name"],allow_pickle=False) as opened:grid={k:opened[k] for k in ("t","u","jets")}
            with np.load(f1/cubic["definition"]["name"],allow_pickle=False) as opened:defn={k:opened[k] for k in opened.files}
            n=int(defn["native_angles"]);profile=signed.old.NegativeMaterial(defn["controls"],order=72)
            vals,mom=fit.make(f0,native,defn,profile,*cfg["moment_quadratures"])
            row["per_cell_true_physical_moments"]=mom
            baseline=physical["all_rings"];row["original_signed_cubic_at_cut"]=part(baseline,68)
            row["original_signed_cubic_at_last"]=part(baseline,len(baseline)-1);save()
            print("ACTUAL_ORIGINAL_CUT",lev,json.dumps(row["original_signed_cubic_at_cut"]),flush=True)
            grids={}
            for tag in tags:
                candidate=dict(tag=tag,readings=[]);row["candidates"][tag]=candidate;save()
                try:
                    grids[tag]=solution(tag,vals[tag],n,cfg,lev,grid,out,candidate,save)
                except Exception as exc:
                    candidate.update(error=repr(exc),traceback=traceback.format_exc());save()
                    print("MOMENT_CANDIDATE_FAILURE",lev,tag,candidate["error"],flush=True)
            fixed.append(grids);newdefs.append(vals);raws.append(defn)
        complete=[tag for tag in tags if all(tag in g for g in fixed)]
        if not complete:raise ArithmeticError("No common new time representation returned at both levels")
        same=[]
        ncommon=min(len(r["t"]) for r in raws)
        if not np.array_equal(raws[0]["t"][:ncommon],raws[1]["t"][:ncommon]):
            raise ValueError("Actual material circles are different")
        for tag in complete:
            delta=signed.norm(fixed[1][tag][:ncommon]-fixed[0][tag][:ncommon])
            same.append(dict(tag=tag,fixed_material_cross_six_jets=delta.max(axis=(0,2)).tolist(),
                        at_cut=delta[68].max(axis=1).tolist()))
        doc["cross_levels"]=same
        # Select one representation for BOTH angular levels and only for
        # the expensive enclosure. Every returned candidate and its signed
        # Cartesian reading remains present. This does not select a new g.
        def selection_score(tag):
            records=[r["candidates"][tag]["readings"][-1] for r in doc["levels"]]
            return (max(r["through_cut"]["maximum_sampled_Gram"] for r in records),
                    max(r["available_domain"]["maximum_sampled_Gram"] for r in records),tags.index(tag))
        chosen=min(complete,key=selection_score)
        doc["shared_enclosure_selection"]=dict(tag=chosen,scores={k:selection_score(k) for k in complete});save()
        for lev,vals in enumerate(newdefs):
            row=doc["levels"][lev];row["selected_continuous_enclosures"]=[]
            for spec in cfg["certificates"]:
                result=bounds.certify(vals[chosen],signed_history=True,**spec)
                row["selected_continuous_enclosures"].append(result);save()
                passed=[x for x in result["native_prefixes"] if x["prefix_pass"]]
                print("TRUE_MOMENT_GLOBAL_ENCLOSURE",lev,chosen,json.dumps(dict(settings=spec,
                     signed=result["whole_relative_Gram_operator_upper"],absolute_d=result["original_absolute_d_upper"],
                     last_certified=passed[-1] if passed else None,cut=result["native_prefixes"][67])),flush=True)
        doc["status"]="new time representations evaluated on the unchanged real material";save()
        print("SAME_PHYSICAL_TIME_MOMENTS",json.dumps(doc["cross_levels"]),flush=True)
    except Exception as exc:
        doc.update(status="partial physical moment calculation",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
