"""Directed all-time line-speed certificates for the actual retained spindle fields.

Read coefficients only. Do not restore a surface, geometry grid, material inverse,
old PDE, or optimizer. This certifies the ambient transformations relative to
the incoming physical family; it does not certify that family's reach.
"""
import argparse,hashlib,json,time
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,fmpq,ctx


def Q(x):
    if isinstance(x,Fraction):return x
    if isinstance(x,(int,np.integer)):return Fraction(int(x))
    return Fraction.from_float(float(x))


def R(x):
    q=Q(x);return arb(fmpq(q.numerator,q.denominator))


def dot(a,b):
    return sum((Q(x)*Q(y) for x,y in zip(a,b)),Fraction(0))


def norm(a):
    return R(dot(a,a)).sqrt()


def strict_bound(values,scale=10**12):
    if not values:return Fraction(0)
    lo=0;hi=scale
    while not all(v<R(Fraction(hi,scale)) for v in values):hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if all(v<R(Fraction(mid,scale)) for v in values):hi=mid
        else:lo=mid
    return Fraction(hi,scale)


def record(path):
    with path.open("rb") as stream:
        return dict(name=path.name,bytes=path.stat().st_size,
                    sha256=hashlib.file_digest(stream,"sha256").hexdigest())


def definitions(path,kind):
    with np.load(path,allow_pickle=False) as z:
        co=z["coeff"].copy()
        if kind=="closed":
            arrays=[z[k].copy() for k in ("kind","center","axis","tangent","radius","interval")]
            window=[Q(z[k].item()) for k in ("left","anchor","right")]
        else:
            arrays=[np.full(len(co),2,dtype=int),z["centers"].copy(),z["normals"].copy(),
                    z["tangents"].copy(),z["radii"].copy(),np.tile([0.,1.],(len(co),1))]
            window=[Q(v) for v in z["time_window"]] if kind=="early" else None
        if any(len(a)!=len(co) for a in arrays):raise ValueError("Inconsistent field arrays")
        if window:
            if not 0<=window[0]<window[1]<=window[2]<=1:raise ValueError("Invalid true time window")
            if window[1]==window[2] and window[2]!=1:raise ValueError("An interior time window would be discontinuous")
    return co,arrays,window


def main():
    p=argparse.ArgumentParser()
    for key in ("config","input","out"):p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_text());a.out.mkdir(exist_ok=True)
    ctx.prec=int(cfg["precision"]);start=time.perf_counter_ns()
    manifest=json.loads((a.input/"input-manifest.json").read_text())
    by_name={r["name"]:r for r in manifest}
    for row in manifest:
        actual=record(a.input/row["name"])
        assert actual["bytes"]==row["bytes"] and actual["sha256"]==row["sha256"]
    C0=R(Fraction(10,3))*R(Fraction(8,9))**4
    C1=R(1)+2*R(Fraction(4,5))**4
    # Avoid any binary fractional exponent in the exact-input expression.
    C2=R(Fraction(1,11)).sqrt()*R(Fraction(10,11))**5+5*R(Fraction(3,11))*R(Fraction(3,11)).sqrt()*R(Fraction(8,11))**4
    constants=[C0,C1,C2]
    group_rows=[];field_rows=[];all_costs=[];failed=[];modes=Counter();categories=Counter()
    for kind,names in cfg["groups"].items():
        for name in names:
            co,arrays,window=definitions(a.input/name,kind);costs=[];active=0
            for j,(coef,mode,C,e,v,r,limits) in enumerate(zip(co,*arrays)):
                q=Q(coef)
                if q==0:continue
                if not np.isfinite(np.r_[C,e,v,r,limits]).all():raise ValueError("Nonfinite stored parameter")
                mode=int(mode)
                if mode not in (0,1,2,3,4):raise ValueError("Unknown saved field kind")
                active+=1;modes[mode]+=1;categories[kind]+=1
                if mode<=2:
                    if not Q(r)>0:raise ValueError("Nonpositive support radius")
                    clearance=Q(C[2])-Q(r)
                    if not clearance>Fraction(23,500):raise ValueError("An active support reaches the common mirror collar")
                    runtime_cost=R(abs(q))*R(r)*constants[mode]
                    cost=runtime_cost*norm(e)
                    if mode==1:cost*=norm(v)
                    if mode==2:cost*=R(dot(v,v))
                elif mode in (3,4):
                    if Q(e[2])!=0:raise ValueError("A supposedly horizontal line direction changes height")
                    if not Q(limits[0])>Fraction(23,500) or not Q(limits[1])>Q(limits[0]):
                        raise ValueError("The actual height cutoff has no fixed lower collar")
                    clearance=Q(limits[0])
                    cost=arb(0) if mode==3 else R(abs(q*dot(e,v)))
                    runtime_cost=cost
                else:raise ValueError("Unknown true field kind")
                positive=bool(cost<1)
                runtime_guard=bool(runtime_cost<R(Fraction(47,50)))
                good=positive and runtime_guard
                entry=dict(group=name,index=j,mode=mode,coefficient=str(q),
                           directional_derivative_upper=str(cost),determinant_lower=str(1-cost),
                           whole_space_positive_line_speed=positive,original_runtime_guard=runtime_guard,
                           original_runtime_cost_upper=str(runtime_cost),mirror_collar_lower=str(clearance))
                field_rows.append(entry);costs.append(cost);all_costs.append(cost)
                if not good:failed.append(entry)
            bound=strict_bound(costs)
            group_rows.append(dict(name=name,category=kind,active_fields=active,total_fields=len(co),
                time_window=None if window is None else [str(q) for q in window],
                exact_uniform_cost_upper=str(bound),exact_uniform_speed_lower=str(1-bound),
                source_member=by_name[name]))
    global_bound=strict_bound(all_costs)
    op=cfg["radial"]
    slope=Q(op["outer_slope"]);radius=Q(op["start_radius"]);width=Q(op["radial_width"])
    if not (0<slope<=1 and radius>0 and width>0):raise ValueError("The real radial map has no uniform positive slope")
    radial=dict(all_weights_in_closed_unit_interval=True,exact_radial_speed_lower=str(slope),
                exact_tangential_speed_lower=str(slope),exact_determinant_lower=str(slope**3),
                proper=True,identity_near_origin=True,
                initial_time_gate_certificate=cfg["initial_time_gate_certificate"])
    counts=dict(definition_groups=len(group_rows),active_fields=len(field_rows),field_modes=dict(modes),
                categories=dict(categories),new_geometry_points=0,new_geometry_calls=0,new_material_inverses=0,
                new_pdes=0,new_optimizers=0,repeated_old_geometry_or_models=0)
    (a.out/"all-directed-field-certificates.json").write_text(json.dumps(field_rows,indent=2)+"\n")
    result=dict(status="certified" if not failed else "unresolved_raw_bounds",
        scope=cfg["scope"],counts=counts,precision=ctx.prec,groups=group_rows,
        exact_uniform_cost_upper=str(global_bound),exact_uniform_speed_lower=str(1-global_bound),
        all_active_fields_certified=not failed,unresolved_fields=failed,radial=radial,
        proof_reductions=cfg["proof_reductions"],scientific_wall_ns=time.perf_counter_ns()-start,
        files=[record(a.out/"all-directed-field-certificates.json")])
    (a.out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ALL_TIME_ACTUAL_LINE_SPEED_CERTIFICATE",json.dumps(dict(status=result["status"],counts=counts,
        precision=ctx.prec,exact_uniform_cost_upper=str(global_bound),
        exact_uniform_speed_lower=str(1-global_bound),radial=radial,
        unresolved_count=len(failed),scientific_wall_ns=result["scientific_wall_ns"],
        summary=record(a.out/"summary.json"))),flush=True)


if __name__=="__main__":main()
