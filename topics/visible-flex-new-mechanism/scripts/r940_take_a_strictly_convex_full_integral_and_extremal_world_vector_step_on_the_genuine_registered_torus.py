"""Apply the full integrated pressure and a smoothness-controlled true world step at the returned torus."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
from textwrap import dedent
import json
import numpy as np
from flint import ctx
import r940_pull_the_whole_spectral_and_two_global_integral_pressures_back_to_each_independent_physical_torus_vector_with_a_strictly_convex_smoothing_cost as pressure

field=pressure.field;base=field.base;joint=field.joint;critical=field.critical
OUT="whole-integrated-and-active-world-vector-step-with-true-returned-torus-geometry"
def file(folder,suffix):
    hits=list(Path(folder).glob("*"+suffix))
    if suffix==".npz":hits=[p for p in hits if "-proposal-" not in p.name]
    if len(hits)!=1:raise ValueError((folder,suffix,hits))
    return hits[0]
def source():
    r=json.loads(file("vector-parent",".json").read_text())
    if not r["complete"]:raise ValueError("prior full vector solve is incomplete")
    if r["accepted"]:
        with np.load(file("vector-parent",".npz")) as f:
            w,h,z,t,knots=[f[k] for k in ("final_six","final_common_two","material","phases","real_knot_times")]
        c=r["endpoint_certificate"];ep=dict(diameter_upper=c["D0_upper"],material_lower=c["material_lower"],image_lower=c["image_lower"])
    else:
        er=json.loads(next(Path("true-endpoint").glob("directed-endpoint-positions*")).read_text())
        with np.load(file("fallback-world",".npz")) as f:
            w,h,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
        old=json.loads(file("fallback-world",".json").read_text());knots=np.array(old["new_real_knots"]);ep=er
    return r,w,h,z,t,knots,ep
def main():
    ctx.prec=160
    parent,W,H,z,t,knots,ep=source()
    initial_r=float(Q(ep["diameter_upper"])/10);base.geometric_pairs=critical.critical_pairs
    model=field.FullWorld(W,H,z,t,knots,initial_r)
    base.RADIUS=critical.R=initial_r
    lr,fc,ordinary,opposite=base.extrema(W,H)
    baseline=base.stats(lr,fc,ordinary,opposite)
    objective=pressure.IntegralPressure(model)
    scope=dict(field.__dict__,linprog=objective.solve)
    exec(dedent(getsource(field.FullWorld.solve)),scope);solve=scope["solve"]
    result=dict(complete=False,accepted=0,parent_accepted=parent["accepted"],baseline=baseline,
       initial_radius=initial_r,global_quadrature_jacobian=objective.report,history=[])
    def save():Path(OUT+".json").write_text(json.dumps(result,separators=(",",":")))
    print("COMPLETE PHYSICAL QUADRATURE AND INDEPENDENT FINITE DIFFERENCES",objective.report,flush=True)
    save();extra={};choice=None
    for attempt in range(2):
        co,info=solve(model,ordinary,opposite,extra,attempt)
        rec=dict(proposal=info,prices=[]);result["history"].append(rec);save()
        print("STRICTLY CONVEX ACTUAL-WORLD DIRECTION",info,flush=True)
        if co is None:break
        v,q=co
        np.savez_compressed(OUT+"-proposal-"+str(attempt)+".npz",world_vectors=v,shared=q,time_knots=knots,
            centers=model.centers,material_sites=model.centers_idx,metric_basis_material=model.metric_idx,
            width=model.width,source_world_run=parent["true_parent"],parent_vector_accepted=parent["accepted"])
        dw=model.direction(v);dh=joint.delta_metric(model.basis,q)
        enclose=field.directed_budget(ep,model.centers,v,model.width)
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            cert=enclose(alpha)
            if not cert["certified"] or joint.positive(alpha*q)<=0:
                rec["prices"].append(dict(alpha=alpha,certified=False));continue
            rr=float(Q(cert["D0_upper"])/10);base.RADIUS=critical.R=rr
            y=W+alpha*dw;h=H+alpha*dh
            ll,ff,oo,xx=base.extrema(y,h);val=base.stats(ll,ff,oo,xx)
            rec["prices"].append(dict(alpha=alpha,held=val,world_bounds=cert["display"]));save()
            print("ACTUAL ENTIRE WORLD AND SHARED-TENSOR TRIAL",alpha,val,cert["display"],flush=True)
            field.exchange_rows(extra,model,ll,ff,oo,xx,baseline["peak"],rr)
            if max(val[g] for g in ("focal","rolling","opposite"))<=1 and val["peak"]<baseline["peak"]-2e-7:
                if choice is None or val["peak"]<choice[0]:choice=(val["peak"],alpha,v,q,val,cert)
        if choice is not None:break
    if choice is not None:
        _,a,v,q,val,cert=choice
        w=W+a*model.direction(v);h=H+joint.delta_metric(model.basis,a*q)
        result.update(accepted=1,selected=val,endpoint_certificate=cert,selected_alpha=a)
        np.savez_compressed(OUT+".npz",final_six=w,final_common_two=h,material=z,phases=t,
            world_centers=model.centers,complete_vectors=a*v,gaussian_width=model.width,real_knot_times=knots,
            shared_basis_material=model.metric_idx,shared_coefficients=a*q)
    result["complete"]=True;save()
    print("FINAL INTEGRATED AND EXTREMAL PHYSICAL FIELD",result["accepted"],result.get("selected"),flush=True)
if __name__=="__main__":main()
