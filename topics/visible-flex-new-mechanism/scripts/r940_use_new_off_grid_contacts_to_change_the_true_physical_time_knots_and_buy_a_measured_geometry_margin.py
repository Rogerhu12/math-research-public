"""Use the actual off-grid contacts to choose physical time knots and an independently measured rolling reserve."""
from inspect import getsource
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
import r940_search_both_rigid_parities_for_material_macro_slack_on_the_actual_returned_world_positions as dual_macro
import r940_change_the_actual_two_time_physical_gram_rays_while_fixing_both_landmark_positions_and_releasing_their_tangent_jets as marked

radius=marked.radius;finite=marked.finite;base=marked.base;critical=marked.critical;joint=marked.joint
def knot_selection(t,lr,fc,cap,maximum=4):
    old=np.linspace(0,1,13);chosen=list(old);records=[]
    indices=np.array([int(np.argmin(abs(t-v))) for v in old])
    if np.max(abs(t[indices]-old))>2e-12:raise ArithmeticError("an inherited temporal basis knot was lost")
    err=np.concatenate((-lr[:,:,:1],lr[:,:,1:],fc),axis=2)
    for _ in range(maximum):
        best=None
        for it,tt in enumerate(t):
            k=np.searchsorted(chosen,tt)-1
            if k<0 or k==len(chosen)-1:continue
            x,y=chosen[k:k+2]
            if min(tt-x,y-tt)<.014:continue
            l=int(np.argmin(abs(t-x)));r=int(np.argmin(abs(t-y)))
            u=(tt-x)/(y-x)
            ref=(1-u)*err[l]+u*err[r];delta=err[it]-ref
            # Compare actual phase-local curvature and tensor values at the same material.
            scale=np.array([1.,1.,3.,3.]);score=delta*scale
            relevant=(err[it]>=np.array([cap-.04,cap-.04,.967,.967]))
            if not relevant.any():continue
            score=np.where(relevant,score,-np.inf);i,j=np.unravel_index(np.argmax(score),score.shape)
            candidate=(float(score[i,j]),int(it),int(i),int(j),float(delta[i,j]))
            if best is None or candidate[0]>best[0]:best=candidate
        if best is None or best[0]<1e-4:break
        _,it,point,kind,delta=best;chosen.append(float(t[it]));chosen.sort()
        records.append(dict(time=float(t[it]),material=point,kind=kind,above_linear_same_site=delta))
    return np.asarray(chosen),records
def stage_with_reserve(target):
    original=getsource(radius.build_stage)
    marker="    scope=dict(finite.__dict__"
    before='max(s[k] for k in ("focal","rolling","opposite"))-1'
    after=before.rsplit("1",1)[0]+"RESERVE_TARGET"
    inject="    sub("+repr(before)+","+repr(after)+")\n"
    if original.count(marker)!=1:raise ValueError("fixed radius builder changed")
    spec=dict(radius.__dict__);exec(original.replace(marker,inject+marker),spec)
    stage=spec["build_stage"]();scope=stage.__globals__;scope["RESERVE_TARGET"]=target
    scope["add_principal_columns"]=marked.add_columns
    audit=scope["check_radius_differential"]
    def install(w,H,F,t,q,R,bank,work,ep):
        marked.BANDS["full"]=q;marked.BANDS["time_argument"]=t
        aa,b=marked.install(w,H,F,t,q,R,bank,work,ep);old=work.__globals__["linprog"]
        def solve(c,**kw):
            active=np.asarray(kw["A_ub"].getcol(-1).todense()).ravel()<-.5
            rhs=kw["b_ub"].copy();rhs[active]-=(1-target);kw["b_ub"]=rhs
            return old(c,**kw)
        work.__globals__["linprog"]=solve
        return aa,b
    def check(w,world,a,s,mag,ep,o,x):
        fields=audit(w,world,a,s,mag,ep,o,x)
        fields.update(marked.audit_ray(w,marked.BANDS["time_argument"],marked.BANDS["full"],world,a,s))
        return fields
    scope.update(install=install,check_radius_differential=check)
    return stage

def certified_two_time_ray(w,h,z,t):
    """Use integer material coefficients and exact binary world tangents on the observed grid."""
    gap,lo,hi,ray,_=marked.pair_rays(w,h,z)
    j=int(np.argmax(gap));v0=ray[j]
    v=np.rint(v0*(2**24/max(abs(v0)))).astype(int)
    def length_squared(i):
        return sum(sum(int(d)*Fraction.from_float(float(x)) for d,x in zip(v,col))**2
                   for col in w[i,j,1:3].T)
    small=length_squared(lo[j]);large=length_squared(hi[j])
    if not 0<small<=large:raise ArithmeticError("invalid selected common material ray")
    floor=(large-small)/(large+small)
    return dict(material=j,phases=[float(t[lo[j]]),float(t[hi[j]])],
                ray=list(map(int,v)),floor=str(floor),display=float(floor))
def main():
    out="true-time-knot-and-working-geometry-reserve-on-the-entire-expanded-torus"
    parent=json.loads(base.file("parent",".json").read_text())
    if not parent["complete"] or len(parent["adaptive_history"])!=4:
        raise ValueError("the full new contact search must have returned")
    with np.load(base.file("parent",".npz")) as f:
        w,h,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
    ep=parent["inherited_endpoint"]
    radius.set_radius(joint.Q(ep["D0_upper"])/10)
    base.geometric_pairs=critical.critical_pairs
    base.pair_grad=critical.derivative
    base.template=joint.template=marked.marked_template
    lr,fc,o,x=base.extrema(w,h)
    measured=base.stats(lr,fc,o,x)
    predicted=parent["complete_measured_focal_log_ordinary_opposite"]
    observed=[measured[k] for k in ("focal","peak","rolling","opposite")]
    if max(abs(a-b) for a,b in zip(observed,predicted))>2e-7:
        raise ArithmeticError(("inconsistent restored actual contact bank",observed,predicted))
    knots,choice=knot_selection(t,lr,fc,measured["peak"])
    base.KNOTS=len(knots)
    computational_knots=np.linspace(0.,1.,len(knots))
    clock=np.interp(t,knots,computational_knots)
    knot_rows=[int(np.argmin(abs(t-k))) for k in knots]
    if np.max(abs(clock[knot_rows]-computational_knots))>2e-12:
        raise ArithmeticError("time knot failed at an actual physical stage")
    miss=max(0.,measured["focal"]-parent["parent_focal_log"][0])
    reserve=min(.006,max(.00065,2*miss+.0004))
    evolve=stage_with_reserve(1-reserve)
    result=dict(complete=False,accepted=0,initial=measured,history=[],
        parent_rational_pair=certified_two_time_ray(w,h,z,t),parent_many_mark_table=dual_macro.price(w,z,ep),
        new_real_knots=knots.tolist(),insertions=choice,working_reserve=reserve,
        true_phases=len(t),true_materials=len(z),
        physical_requirement="all actual rolling ratios <= 1 at r=D_upper/10",
        comparison_target="one freely changing registered common tensor")
    print("ACTUAL CLOCK AND PHYSICAL RESERVE",json.dumps({k:v for k,v in result.items() if k!="history"}),flush=True)
    layers={}
    def save():
        Path(out+".json").write_text(json.dumps(result,indent=2))
        if result["accepted"]:
            tmp=Path(out+".partial.npz");np.savez_compressed(tmp,final_six=w,final_common_two=h,material=z,phases=t,**layers);tmp.replace(out+".npz")
    for j in range(2):
        trace,win=evolve(w,h,z,clock,joint.data(ep),lr,fc,o,x)
        result["history"].append(dict(trace=trace,selected=None))
        if win is None:save();break
        rec,w,h,lr,fc,o,x,aux=win;ep=rec["endpoint_certificate"]
        for k,v in aux.items():layers["stage_"+str(j)+"_"+k]=v
        layers["stage_"+str(j)+"_real_knot_times"]=knots.copy()
        result["history"][-1]["selected"]=rec;result["accepted"]+=1;save()
    result.update(complete=True,final=base.stats(lr,fc,o,x),endpoint_certificate=ep);save()
    result["returned_many_mark_table"]=dual_macro.price(w,z,ep)
    result["returned_rational_pair"]=certified_two_time_ray(w,h,z,t)
    gap,lo,hi,_,_=marked.pair_rays(w,h,z);k=int(gap.argmax())
    result["independent_post_pair_price"]=dict(material=k,phase=[float(t[lo[k]]),float(t[hi[k]])],log_floor=float(gap[k]),
        ordinary_relative_floor=float(np.tanh(gap[k])),two_mark_log_floor=gap[:2].tolist())
    Path(out+".json").write_text(json.dumps(result,indent=2))
    print("ENDPOINT DIAMETER AND IMAGE BUDGETS WITH PROVISIONAL MARKED MOTION",json.dumps({k:ep[k] for k in ("D0_upper","material_lower","image_lower","terminal_diameter_lower","ambient_Lip_upper") if k in ep}),flush=True)
    print("RETURNED TWO-PARITY TABLE MOTION",result["returned_many_mark_table"]["display"],"ORDINARY PAIR FLOOR",result["returned_rational_pair"]["display"],flush=True)
    print("ACTUAL NONUNIFORM CLOCK AND GEOMETRY-RESERVE WORLD",result["accepted"],result["final"],result["independent_post_pair_price"],flush=True)
if __name__=="__main__":
    main()
