"""Evaluate the actual composed world at fresh times and material points."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
import r940_differentiate_both_harmonic_coordinate_differences_of_the_two_true_macro_landmarks_on_the_actual_periodic_torus_in_all_local_and_affine_world_directions as marked
from flint import ctx
import r940_compose_the_actual_two_anchor_material_shears_with_the_returned_recentered_worlds_and_measure_the_complete_pairwise_metric_floor as join

s=join.shear
raw=s.raw
CHILD="whole-physical-successor-of-the-two-marked-periodic-shears-and-two-real-affine-shape-steps"
OUT="all-241-true-times-and-independent-spatial-points-of-the-inverse-shear-torus"
def levels(t,field):
    return sum(float(a)*field[k] for k,a in raw.surface.real.time_weights(t,len(field)))
def additive(b,coeff):
    return np.stack([u@coeff for u in b],axis=1)
class SelectedWorld:
    def __init__(self,old,co,marks,child):
        self.raw=s.restore_world()
        self.before=old
        self.after=child
        self.coeff=co
        self.anchors=s.TwoAnchors(marks)
        self.marks=marks
    def __call__(self,t,z):
        q,J,D=self.anchors.map(z,levels(t,self.coeff))
        for m in self.marks:
            hits=np.flatnonzero(np.all(z==m,axis=1))
            q[hits]=m
        b=s.tensor.fit.spline_all(q,15,9)[:6]
        w=self.raw(t,q)
        for layer in self.before:
            a=levels(t,layer)
            w=w@(np.eye(3)+a[135:])+additive(b,a[:135])
        w=s.pullback(w,J,D)
        if self.after is not None:
            a=levels(t,self.after)
            b=s.tensor.fit.spline_all(z,15,9)[:6]
            w=w@(np.eye(3)+a[135:])+additive(b,a[:135])
        return w

def extreme(records,key,indices):
    j=max(indices,key=lambda k:records[k][key])
    return dict(value=records[j][key],phase_numerator_over_384=records[j]["phase_numerator_over_384"],
                material=records[j].get(key+"_material"))
def main():
    ctx.prec=155
    one=raw.receipt.unique
    j=np.load(one(join.OUT+".npz"))
    summary=json.loads(one(CHILD+".json").read_text())
    if not summary.get('complete') or summary.get('source')!=48233595510:
        raise ValueError("missing completed physical selection on the composed source")
    z=j['material'];old_t=j['phases']
    if summary["best"] is None:
        W=j['final_six'];H=j['final_common_two'];after=None
    else:
        c=np.load(one(CHILD+".npz"))
        W=c['final_six'];H=c['final_common_two'];after=c['physical_material_coefficients']
    if W.shape!=(121,1612,6,3) or len(j['physical_layers'])!=2:
        raise ValueError("physical field registry")
    model=SelectedWorld(j['physical_layers'],j['material_shear_coefficients'],z[:2],after)
    old_idx=np.rint(old_t*384).astype(int)
    if (old_idx%2).any() or np.max(abs(old_t-old_idx/384))>1e-15 or old_idx[0]!=0 or old_idx[-1]!=384:
        raise ValueError("incompatible time knots")
    middle=(old_idx[:-1]+old_idx[1:])//2
    if len(set(old_idx)&set(middle)) or len(set(middle))!=120:
        raise ArithmeticError("midpoint is already present")
    phase=np.sort(np.r_[middle,old_idx])
    indices={int(k):i for i,k in enumerate(old_idx)}
    grid=raw.surface.family.chart.grid(27,19,(.43317,.13951))
    original_keys={tuple(x):i for i,x in enumerate(z)}
    if len(grid)!=513 or any(tuple(x) in original_keys for x in grid):
        raise ArithmeticError("the independent material grid overlaps an original site")
    zz=np.vstack((z,grid))
    sample_ids=np.array([0,1,55,91,356,467,893,1040,1551])
    references={}
    for h in (0,37,60,117,120):
        x=model(Q(int(old_idx[h]),384),z[sample_ids])
        err=float((abs(x-W[h,sample_ids])/(1+abs(W[h,sample_ids]))).max())
        references[h]=err
        if err>1e-7:raise ArithmeticError(("saved accepted world and reconstructed physical six disagree",h,err))
    rows=[];six=[];g0=None;chosen=np.zeros(len(phase),bool)
    print("PHYSICAL SIX RECONSTRUCTION",references,flush=True)
    for h,k in enumerate(phase):
        t=Q(int(k),384)
        if int(k) in indices:
            y=np.concatenate((W[indices[int(k)]],model(t,grid)))
        else:
            y=model(t,zz);chosen[h]=True
        if g0 is None:
            assert k==0
            tang=y[len(z):,1:3]
            g0=tang@s.tr(tang)
        fixed=join.logs(join.gram(y[None,:len(z)]),H[:,0])[0]
        fd=np.unravel_index(abs(fixed).argmax(),fixed.shape)
        comp=np.vstack((H[:,0],g0))
        p=raw.metrics(y,comp)
        p.update(fixed_H=float(abs(fixed[fd])),fixed_H_material=list(map(int,fd)),
                 fixed_H_rms=float(np.sqrt(np.mean(fixed**2))),phase_numerator_over_384=int(k))
        # The extra spatial grid has no target interpolated from its neighbors.
        # Its registered initial Gram is used only for a separate two-time diagnostic.
        extra=join.logs(join.gram(y[None,len(z):]),g0)[0]
        a=np.unravel_index(abs(extra).argmax(),extra.shape)
        p.update(extra_from_initial_log=float(abs(extra[a])),extra_from_initial_log_material=[int(a[0])+len(z),int(a[1])])
        p.pop('log');p.pop('log_material');p.pop('rms')
        rows.append(p);six.append(y)
        if h%24==0:
            print("ACTUAL HELD MATERIALS AND TIME",h,int(k),p["fixed_H"],p["focal"],p["rolling"],flush=True)
            Path(OUT+"-partial.json").write_text(json.dumps(dict(count=len(rows),registry_checks=references,records=rows),separators=(",",":")))
    six=np.array(six)
    # For every material, the optimal tangent and both times are reselected.
    floor=join.pair_floor(join.gram(six),six)
    floor["phase_numerators_over_384"]=[int(phase[k]) for k in floor["phases"]]
    floor["material_coordinate"]=zz[floor["material"]].tolist()
    groups=dict(all=np.arange(len(phase)),old=np.flatnonzero(~chosen),fresh=np.flatnonzero(chosen))
    maxima={key:{tag:extreme(rows,key,ids) for tag,ids in groups.items()} for key in ("fixed_H","focal","rolling","extra_from_initial_log")}
    firstw=[r for r in rows if max(r["rolling"],r["focal"])>1]
    out=dict(source_native=48234142864,source_composite=48233595510,physical_child_selected=after is not None,
             old_phases=len(old_t),new_phases=int(chosen.sum()),extra_materials=len(grid),old_materials=len(z),
             source_jet_relative_differences=references,extrema=maxima,all_pairs_lower=floor,
             above_working_radius_phase_count=len(firstw),continued_common_H_only_on_original_materials=True,
             point_and_interval_quantifiers="finite 241 by 2125 bank, true formula, floating point",records=rows,complete=True)
    np.savez_compressed(OUT+".npz",phase_numerator_384=phase,original_phase_numerator_384=old_idx,
        material=zz,old_material_count=len(z),registered_six=six,original_shared_twojet=H,
        independent_material_initial_gram=g0,physical_child_selected=after is not None)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    print("HELD WORLD RESULT "+json.dumps({k:v for k,v in out.items() if k!="records"},separators=(",",":")),flush=True)
    primary=np.array([original_keys[tuple(x)] for x in raw.surface.family.chart.grid(49,31,(.2717,.8179))])
    extra=np.arange(len(z),len(zz))
    def basis(x):return [np.asarray(a.toarray() if hasattr(a,"toarray") else a) for a in s.tensor.fit.spline_all(x,15,9)[1:3]]
    harm=marked.audit(six,zz,(phase/384).tolist(),primary,extra,basis,OUT)
    Path(OUT+"-marked.json").write_text(json.dumps(harm,separators=(",",":")))
    print("HARMONIC LANDMARK PRICES "+json.dumps(harm,separators=(",",":")),flush=True)
if __name__=="__main__":
    main()
