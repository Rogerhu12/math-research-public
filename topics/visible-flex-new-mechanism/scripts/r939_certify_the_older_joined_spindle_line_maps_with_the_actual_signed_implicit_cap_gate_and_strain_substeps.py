"""Certify all retained older joined spatial substeps on the whole time interval.

The moving implicit cap gate may be signed. Its full absolute derivative bound is
used, with the actual saved direction norms and every retained strain substep.
Only parameter definitions are read. No surface or old optimizer is evaluated.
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


def dot(x,y):
    return sum((Q(a)*Q(b) for a,b in zip(x,y)),Fraction(0))


def norm(x):
    return R(dot(x,x)).sqrt()


def record(path):
    with path.open("rb") as stream:
        return dict(name=path.name,bytes=path.stat().st_size,
                    sha256=hashlib.file_digest(stream,"sha256").hexdigest())


def strict_upper(values,scale=10**12):
    lo=0;hi=scale
    while not all(v<R(Fraction(hi,scale)) for v in values):hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if all(v<R(Fraction(mid,scale)) for v in values):hi=mid
        else:lo=mid
    return Fraction(hi,scale)


def main():
    p=argparse.ArgumentParser()
    for name in ("config","input","out"):p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_text());a.out.mkdir(exist_ok=True)
    ctx.prec=int(cfg["precision"]);started=time.perf_counter_ns()
    manifest=json.loads((a.input/"input-manifest.json").read_text())
    for row in manifest:
        got=record(a.input/row["name"])
        assert got["bytes"]==row["bytes"] and got["sha256"]==row["sha256"]
    with np.load(a.input/cfg["terminal_polar_definition"],allow_pickle=False) as z:
        h1=Q(z["h"].item())
    h0=Q(cfg["initial_h"]);upper=Fraction(cfg["cap_shape_upper"])
    if not 0<=min(h0,h1)<=max(h0,h1)<=upper<1:raise ValueError("Actual cap leaves the proved shape range")
    if not Q(cfg["cap_radius"])>0:raise ValueError("Nonpositive true cap radius")
    shape=R(upper);base_slope=1+shape/(1-shape*shape).sqrt()
    runtime_shape=R(.944);runtime_slope=1+runtime_shape/(1-runtime_shape*runtime_shape).sqrt()
    c1=R(Fraction(1,11)).sqrt()*R(Fraction(10,11))**5
    c2=5*R(Fraction(3,11))*R(Fraction(3,11)).sqrt()*R(Fraction(8,11))**4
    c0=R(Fraction(1,12))*R(Fraction(5,6))**5
    rows=[];groups=[];costs=[];bad=[];kinds=Counter();substeps=0
    for name in cfg["joined_groups"]:
        with np.load(a.input/name,allow_pickle=False) as z:
            co=z["coeff"].copy()
            centers=z["centers"].copy();normal=z["normals"].copy()
            tangent=z["tangents"].copy();radii=z["radii"].copy()
            sc=z["strain_center"].copy();se=z["strain_axis"].copy()
            sr=z["strain_radius"].copy();steps=z["strain_steps"].copy()
            op=json.loads(str(z["op_json"].item()))
            times=[Q(z[k].item()) for k in ("left","anchor","right")]
        if not 0<=times[0]<times[1]<=times[2]<=1:raise ValueError("Invalid saved actual time window")
        if times[1]==times[2] and times[2]!=1:raise ValueError("Interior time discontinuity")
        if len(co)!=len(centers)+len(sc):raise ValueError("Wrong actual joined coefficient count")
        if not len(centers)==len(normal)==len(tangent)==len(radii):raise ValueError("Wrong bending arrays")
        if not len(sc)==len(se)==len(sr)==len(steps):raise ValueError("Wrong strain arrays")
        delta=Q(op["delta"]);width=Q(op["external_width"]);soft=Q(op["soft_radius"])
        if min(delta,width,soft)<=0:raise ValueError("Implicit cap gate not globally regular")
        gate=base_slope/R(delta)+R(Fraction(15,4))/R(width)
        runtime_gate=runtime_slope/R(delta)+R(Fraction(15,4))/R(width)
        local=[];active=0
        for j,c in enumerate(co):
            if not Q(c):continue
            if j<len(centers):
                kind="normal_quadratic";C=centers[j];e=normal[j];v=tangent[j];r=Q(radii[j]);count=1
            else:
                k=j-len(centers);kind="tangent_strain";C=sc[k];e=se[k];v=e;r=Q(sr[k])
                count=int(steps[k])
                if count<1 or Q(steps[k])!=count:raise ValueError("Invalid actual strain subdivision")
            if not np.isfinite(np.r_[C,e,v,float(r),float(c)]).all():raise ValueError("Nonfinite real definition")
            if r<=0 or Q(C[2])-r<=Fraction(61,1000):raise ValueError("An active support reaches the mirror collar")
            factor=R(abs(Q(c))/count);e2=R(dot(e,e));v2=R(dot(v,v))
            en=norm(e);vn=norm(v)
            if kind=="normal_quadratic":
                amplitude=R(r*r)*c0
                true=factor*(amplitude*v2*en*gate+R(r)*c2*v2*en+R(r)*c1*vn*R(abs(dot(e,v))))
                original=factor*(amplitude*runtime_gate+R(r)*c2+R(r)*c1*R(abs(dot(e,v))))
            else:
                amplitude=R(r)*c1
                # The signed derivative of y(1-|d|^2/r^2)^5 along its own axis
                # has absolute maximum1 for an exact unit vector; keep |e|^2.
                true=factor*e2*(1+amplitude*gate)
                original=factor*(1+amplitude*runtime_gate)
            okay=bool(true<1);old_gate=bool(original<R(.94))
            row=dict(group=name,index=j,kind=kind,actual_substeps=count,coefficient=str(Q(c)),
                directional_cost=str(true),speed_lower=str(1-true),original_cost=str(original),
                whole_space_positive_speed=okay,original_runtime_guard=old_gate,
                mirror_collar_lower=str(Q(C[2])-r))
            rows.append(row);local.append(true);costs.append(true)
            active+=1;kinds[kind]+=1;substeps+=count
            if not okay or not old_gate:bad.append(row)
        q=strict_upper(local)
        groups.append(dict(name=name,active_fields=active,time_window=[str(t) for t in times],
            exact_directional_cost_upper=str(q),exact_speed_lower=str(1-q),
            delta=str(delta),external_width=str(width),soft_radius=str(soft)))
    q=strict_upper(costs)
    (a.out/"all-joined-directed-field-certificates.json").write_text(json.dumps(rows,indent=2)+"\n")
    counts=dict(definition_groups=len(groups),active_fields=len(rows),actual_substeps=substeps,kinds=dict(kinds),
        new_geometry_points=0,new_geometry_calls=0,new_material_inverses=0,new_pdes=0,new_optimizers=0,
        repeated_old_geometry_or_models=0)
    result=dict(status="certified" if not bad else "unresolved_raw_bounds",scope=cfg["scope"],
        precision=ctx.prec,counts=counts,groups=groups,exact_uniform_cost_upper=str(q),
        exact_uniform_speed_lower=str(1-q),unresolved_fields=bad,
        cap=dict(initial_h=str(h0),terminal_h=str(h1),exact_shape_upper=str(upper),
            convex_time_weight="t^3*(10-15t+6t^2) on[0,1]",signed_gate_absolute_value_at_most_one=True),
        scientific_wall_ns=time.perf_counter_ns()-started,
        files=[record(a.out/"all-joined-directed-field-certificates.json")])
    (a.out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ALL_TIME_JOINED_LINE_SPEED_CERTIFICATE",json.dumps(dict(
        status=result["status"],counts=counts,precision=ctx.prec,
        exact_uniform_cost_upper=str(q),exact_uniform_speed_lower=str(1-q),
        unresolved_count=len(bad),cap=result["cap"],scientific_wall_ns=result["scientific_wall_ns"],
        summary=record(a.out/"summary.json"))),flush=True)


if __name__=="__main__":main()
