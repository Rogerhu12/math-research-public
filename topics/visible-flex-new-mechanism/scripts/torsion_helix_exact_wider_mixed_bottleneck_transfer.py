"""Certify true whole-surface mixed-normal separation from prior exact ruling and entropy data."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import argparse
import json
import time

LOCAL="036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff"
GRAFT="8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8"
WIDE="517004079aee15755037173ae70ce08dd0bf201e58ca57f0bf62c594d27c6c0e"
NEW_BLOB="937801ef37827af769e4bd28a66c8dc3250ae4d7"


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def rat(row,k):
    return Q(row[k]["exact"])


def ideal(t):
    if t<=0:return Q(0)
    if t<=Q(1,2):return 2*t*t
    if t<=1:return 1-2*(1-t)**2
    return Q(1)


def certify(local,graft,wide):
    i,=[z for z in local["rows"] if Q(z["width"])==Q(3,200)]
    a=graft["whole_entropic_analytic_skin"];w=wide["wider_existence"]
    if (graft["input_addresses"]["local"]!=LOCAL or w["source"]["graft"]!=GRAFT or
        not a["entropic_analytic_closed_torus_proved"] or Q(local["K_upper"])>4 or Q(local["radius"])>=Q(28,100)):
        raise ValueError("Wrong analytic or genuine ruling theorem inputs")
    ei=rat(i,"all_label_abs_S")+Q(a["softening_value_error_upper"])
    gi=rat(i,"all_label_grad_deviation");mi=rat(i,"uniform_vertical_increase")-rat(a,"gradient_change_upper")
    ge=gi+rat(a,"gradient_change_upper")
    if not (ei<Q(".000164") and gi<Q(".031") and mi>Q(".487") and ge<Q(".032")):
        raise ArithmeticError("Actual protected values do not imply the stored coarse inequalities")
    R=rat(a,"entire_analytic_entropy_skin_reach_lower");D=Q(w["whole_D_upper"]["exact"]);rho=D/10
    width=Q(".095");scale=Q("1.04");Z=Q(".045")
    en=lambda t:Q(".000164")+Q(".002945")*t+Q(".009025")*t*t
    vert=lambda t:Q(".437")-Q(".19")*t
    gd=lambda t:Q(".032")+Q(".244")*t
    c=lambda t:1-ideal(scale*t-Q(".04"))
    nodes=[Q(q) for q in ("0",".375",".5",".5625",".625",".75",".875","1")]
    distance=[]
    for l,r in zip(nodes[:-1],nodes[1:],strict=True):
        value=c(l)*en(r)/vert(r)
        distance.append(dict(unit_interval=[str(l),str(r)],directed_displacement_upper=str(value)))
    delta=max(Q(x["directed_displacement_upper"]) for x in distance)
    rows=[]
    knots=[Q(v) for v in ("0",".25",".5",".625",".75","1")]
    for l,r in zip(knots[:-1],knots[1:],strict=True):
        C=c(l);C1=scale/width*min(2,4*scale*r,4*scale*(1-l))
        E,m,g=en(r),vert(r),gd(r)
        hb=C*g+C1*E;ht=(Q("1.007")*C*g+Z*hb)/(1-4*Z)
        h2=ht*ht+hb*hb
        rows.append(dict(unit_interval=[str(l),str(r)],chi_upper=str(C),physical_chi_derivative_upper=str(C1),
                      low_vertical=str(m),h_squared_upper=str(h2),gradient_dot_normal_squared_lower=str(m*m-h2)))
    alignment2=min(Q(q["gradient_dot_normal_squared_lower"]) for q in rows)
    if not (delta<Q(".00862")<2*(R-rho) and delta<R and alignment2>Q(".14")**2>4*delta**2):
        raise ArithmeticError("The directed 0.11 full projection or mixed-chord margin did not close")
    olddelta=Q(w["E"])/Q(w["m"])
    quint,=[v for v in wide["profiles"] if v["profile"]=="quintic"]
    oldalign=Q(quint["normal_ray_bound"]["directed_global_gradient_alignment_lower"])
    single=Q(".045");z0=Q(".02")
    gj=ge+(2+2*Q(local["radius"]))*single
    hb=gj+2*Q(w["E"])/single
    ht=(Q("1.002")*gj+z0*hb)/(1-4*z0)
    flat2=Q(w["m"])**2-hb*hb-ht*ht
    if not (olddelta<2*(R-rho) and olddelta<R and oldalign>2*olddelta and flat2>4*olddelta**2):
        raise ArithmeticError("Returned true 0.06 profile failed mixed-normal transfer")
    return dict(actual_R=str(R),all_diameter_upper=str(D),target_rho=str(rho),required_delta_ceiling=str(2*(R-rho)),
        near_minimum_acceleration_011=dict(distance_rows=distance,alignment_rows=rows,displacement_upper=str(delta),
         mixed_displacement_slack=str(2*(R-rho)-delta),gradient_alignment_square_lower=str(alignment2),
         global_projection_degree_one_proved=True,mixed_short_double_normals_excluded=True),
        both_006=dict(displacement_upper=str(olddelta),quintic_gradient_alignment_lower=str(oldalign),
         all_flat_gradient_alignment_square_lower=str(flat2),global_projection_degree_one_proved=True,
         mixed_short_double_normals_excluded=True),
        free_height_trials_inherit=False,entire_post_graft_reach_proved=False,
        remaining="All changed-point curvatures and all short doubly normal chords with two changed endpoints.")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("local","graft","wide","new-source","output"):p.add_argument("--"+k,required=True,type=Path)
    a=p.parse_args();start=time.perf_counter_ns()
    if (sha(a.local),sha(a.graft),sha(a.wide))!=(LOCAL,GRAFT,WIDE):
        raise ValueError("Changed one of the three certified actual parent reports")
    raw=a.new_source.read_bytes()
    import hashlib
    if hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!=NEW_BLOB:
        raise ValueError("The shape definition is not the proved analytic convolution profile")
    out=certify(*(json.loads(f.read_bytes()) for f in (a.local,a.graft,a.wide)))
    out["input_sha256"]=dict(local=LOCAL,graft=GRAFT,wide=WIDE,near_minimum_source=sha(a.new_source))
    a.output.mkdir(parents=True,exist_ok=True);out["science_ns"]=time.perf_counter_ns()-start
    (a.output/"return.json").write_text(json.dumps(out,sort_keys=True,separators=(",",":"))+"\n")
    print("EXACT_WIDER_MIXED_RETURN "+json.dumps(out,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
