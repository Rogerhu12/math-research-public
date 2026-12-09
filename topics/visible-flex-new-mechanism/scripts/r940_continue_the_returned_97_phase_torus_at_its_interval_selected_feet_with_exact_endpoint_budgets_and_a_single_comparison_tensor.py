"""Advance the complete 97-phase physical torus from its authenticated all-column state."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as marks
import r940_exchange_real_rolling_feet_and_complete_log_pencils_over_every_material_spline_coefficient_of_the_whole_periodic_torus as common


def exact(x):
    return Q(*float(x).as_integer_ratio())


def one(name,root="."):
    files=list(Path(root).rglob(name))
    if len(files)!=1:raise ValueError((name,len(files)))
    return files[0]


def merge_physical(sup,previous):
    base=previous["final_six"]
    H=previous["final_common_two"]
    z=previous["material"]
    mapped={tuple(w):j for j,w in enumerate(z)}
    keep=[]
    sx,sh=sup["registered_six"],sup["H_two"]
    for j,w in enumerate(sup["material"]):
        k=mapped.get(tuple(w))
        if k is None:
            keep.append(j)
            continue
        if np.max(abs(sx[:,j]-base[:,k])/(1+abs(base[:,k])))>2e-7 or np.max(abs(sh[j]-H[k])/(1+abs(H[k])))>1e-9:
            raise ArithmeticError(("ambiguous inherited material",j,k))
    if not keep or not np.array_equal(sup["indices"],np.arange(97)):
        raise ValueError("incomplete or unchanged material table")
    return np.concatenate((base,sx[:,keep]),axis=1),np.concatenate((H,sh[keep])),np.vstack((z,sup["material"][keep])),len(keep)


def endpoint_bounds(world_updates,weights):
    cumulative=np.zeros((2,135,3),dtype=object)
    for c in world_updates:
        for j,p,k in np.ndindex(cumulative.shape):
            cumulative[j,p,k]+=exact(c[0 if j==0 else -1,p,k])
    limits=[Q(33,20000),Q(3,25)]
    maximum=[max(map(abs,v.ravel())) for v in cumulative]
    if any(a>b for a,b in zip(maximum,limits)):
        raise ArithmeticError("exact cumulative endpoint trust failed")
    pair=cumulative[1].T@np.asarray(weights,dtype=object)
    if max(map(abs,pair))>Q(1,50):raise ArithmeticError("exact terminal material difference exceeded its budget")
    return cumulative,maximum,pair


def endpoint_cone_solver(parent_sum,weights,parent_pair):
    original=getsource(common.solve)
    before="    bounds=scale*np.r_["
    insert="""    row_weights=np.asarray(weights,dtype=float)
    row=sparse.lil_matrix((3,N))
    for xyz in range(3):
        row[xyz,12*135*3+xyz+3*np.arange(135)]=row_weights
    row=row.tocsr()
    A=sparse.vstack((A,row,-row),format="csc")
    prior=np.asarray(parent_pair,dtype=float)
    b=np.r_[b,.02-prior,.02+prior]
"""
    if original.count(before)!=1:raise ValueError("unknown parent coefficient box")
    original=original.replace(before,insert+before)
    start_names='    linear_names.append(("macro",))'
    if original.count(start_names)!=1:raise ValueError("unknown parent dual rows")
    original=original.replace(start_names,start_names+'\n    linear_names.extend(("terminal_pair",sign,ax) for sign in (1,-1) for ax in range(3))')
    hook="    b=np.r_[b,hi,-lower]"
    if original.count(hook)!=1:raise ValueError("unknown original sparse bound ordering")
    replacement="""    cumulative=np.asarray(parent_sum,dtype=float)
    for j,cap in ((0,.00165),(-1,.12)):
        knot=0 if j==0 else 12
        ids=np.arange(knot*135*3,(knot+1)*135*3)
        center=cumulative[0 if j==0 else 1].reshape(-1)
        lower[ids]=np.maximum(lower[ids],-cap-center)
        hi[ids]=np.minimum(hi[ids],cap-center)
    b=np.r_[b,hi,-lower]"""
    scope=dict(common.__dict__,parent_sum=parent_sum,weights=weights,parent_pair=parent_pair)
    exec(original.replace(hook,replacement),scope)
    solve=scope["solve"]
    def guarded(system,keys,p,scale):
        d,receipt=solve(system,keys,p,scale)
        ctl,_=system.m.parts(d)
        factors=[Q(1)]
        for j,cap in ((0,Q(33,20000)),(-1,Q(3,25))):
            for a,b in zip(parent_sum[0 if j==0 else 1].ravel(),ctl[j].ravel()):
                v=exact(b)
                if v>0:factors.append((cap-a)/v)
                elif v<0:factors.append((-cap-a)/v)
        for xyz in range(3):
            a=parent_pair[xyz]
            v=sum(w*exact(b) for w,b in zip(weights,ctl[-1,:,xyz]))
            if v>0:factors.append((Q(1,50)-a)/v)
            elif v<0:factors.append((-Q(1,50)-a)/v)
        factor=min(factors)
        if factor<0:raise ArithmeticError("the accepted endpoint is outside its exact cumulative box")
        if factor<1:
            alpha=np.nextafter(float(max(Q(0),factor))*(1-2**-38),0.)
            d=d*alpha
        else:alpha=1.
        receipt["cumulative_endpoint_ray_factor"]=alpha
        return d,receipt
    return guarded


def terminal_pair_weights(z):
    weights=[]
    for p in z[:2]:
        x,y=map(exact,p)
        v=[Q(0)]*135
        for i,a in marks.one_dimension(x,15):
            for j,b in marks.one_dimension(y,9):v[9*i+j]+=a*b
        if sum(v)!=1:raise ArithmeticError("material partition changed")
        weights.append(v)
    return [a-b for a,b in zip(*weights)]

def main():
    old_end=json.loads(one("two-actual-material-updates-directed-endpoint-motion.json","witness").read_text())
    proof=json.loads(one("supplemental-directed-curvature-materials-on-the-actual-torus.json","added-materials").read_text())
    if not old_end["both_proved"] or not proof["complete"] or proof["parent_complete_run"]!=48216376570:
        raise ValueError("wrong or incomplete physical source")
    with np.load(one("full-sparse-material-tensor-actual-97-phase-result.npz","last-full-step")) as prev, np.load(one("supplemental-directed-curvature-materials-on-the-actual-torus.npz","added-materials")) as sup:
        W,H,z,new_count=merge_physical(sup,prev)
    weights=terminal_pair_weights(z)
    if not np.array_equal(np.asarray(old_end["material_labels"]),z[:2]):raise ValueError("endpoint proof concerns different true marks")
    common.R=.955
    common.D=9.55
    initial_bound=Q(old_end["D0_upper"])
    end_bound=Q(old_end["terminal_diameter_lower"])
    (a,b),(c,d)=[[Q(x) for x in pair] for pair in old_end["exact_endpoint_chord_bounds"]]
    macro_bound=max(Q(0),c-b,a-d)/2
    radial=Q(191,200)
    shift0=Q(7,4)*Q(33,20000)
    shift1=Q(7,4)*Q(3,25)
    pair_bound=Q(7,4)*Q(1,50)
    new_d=initial_bound+2*shift0
    new_image=(end_bound-2*shift1-new_d)/2
    new_motion=macro_bound-shift0-pair_bound/2
    if new_d>10*radial or new_motion<3*radial or new_image<=0:
        raise ArithmeticError(("insufficient certified slack",float(new_d),float(new_motion),float(new_image)))
    totals=[];tensors=[];reports=[];out="post-interval-contact-torus-continuation"
    original_solve=common.solve
    def save(done):
        packet=dict(parent=48216376570,new_materials=new_count,complete=done,accepted_count=len(totals),steps=reports,
                    directed_global_endpoint_budget=dict(D0_upper=str(new_d),delta_mat_lower=str(new_motion),
                    delta_E_lower=str(new_image),required_radius_upper=str(radial)),target_radius=float(radial))
        Path(out+".json").write_text(json.dumps(packet,indent=2))
        np.savez_compressed(out+".tmp.npz",phase=np.arange(97)/96,material=z,final_six=W,final_common_two=H,
                            extra_world_layers=np.stack(totals) if totals else np.zeros((0,13,135,3)),
                            extra_common_tensor_layers=np.stack(tensors) if tensors else np.zeros((0,54,3)))
        Path(out+".tmp.npz").replace(out+".npz")
        return packet
    save(False)
    for step in range(3):
        acc,_,pair=endpoint_bounds(totals,weights)
        common.solve=original_solve
        controlled=endpoint_cone_solver(acc,weights,pair)
        common.solve=controlled
        common.load_input=lambda:(W,H,z)
        common.main()
        raw="full-sparse-material-tensor-actual-97-phase-result"
        report=json.loads(Path(raw+".json").read_text())
        if not report["complete"]:raise RuntimeError("partial physical exchange")
        reports.append(dict(index=step,origin=report["origin"],best=report["best"],
                            attempts=report["attempts"],target_K_derivative=report["target_curvature_differential"]))
        if report["best"]:
            with np.load(raw+".npz") as new:
                totals.append(new["physical_material_coefficients"])
                tensors.append(new["shared_metric_coefficients"])
                W,H=new["final_six"],new["final_common_two"]
            _,actual,used_pair=endpoint_bounds(totals,weights)
            reports[-1]["exact_max_terminal_pair_component"]=str(max(map(abs,used_pair)))
            reports[-1]["exact_max_endpoint_components"]=list(map(str,actual))
        save(False)
        print("ACTUAL CONTINUATION",step,report["origin"]["geometry_deficit"],report["best"],flush=True)
        if not report["best"]:break
    final=save(True)
    print("RESULT "+json.dumps(dict(accepted=final["accepted_count"],whole_shape_points=len(z),
        added_stations=new_count,initial=reports[0]["origin"],last=reports[-1]["best"] or reports[-1]["origin"],
        guaranteed_endpoint_budgets=final["directed_global_endpoint_budget"]),separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
