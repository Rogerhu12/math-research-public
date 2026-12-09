"""Read the already enclosed phase areas and prove all rational sewing margins."""
import argparse
from fractions import Fraction as Q
import json
import re


def upper(s):
    match = re.fullmatch(r"\[([0-9.e+\-]+) \+/- ([0-9.e+\-]+)\]|([0-9.e+\-]+)", s)
    if match is None:
        raise ValueError(f"unknown Arb endpoint {s!r}")
    a,b,c = match.groups()
    return Q(c) if c else Q(a)+Q(b)


def main():
    cmd=argparse.ArgumentParser()
    cmd.add_argument("area")
    cmd.add_argument("source")
    cmd.add_argument("--out",required=True)
    args=cmd.parse_args()
    with open(args.area,encoding="utf8") as f:
        gate=json.load(f)
    with open(args.source,encoding="utf8") as f:
        semantics=json.load(f)
    if semantics["area_job"] != 147925888680:
        raise ValueError("unexpected integral input")
    assert upper(gate["max_added_height_at_initial_upper"])<Q(".416")
    assert Q(gate["unresolved_at_height_threshold"])>=0
    # The only failure in the first area stage is the rectangular D bound.
    R0=Q("3.641")
    a=Q("1.621")
    b=Q("1.871")
    u=Q(".23")
    assert Q(".708")**2>Q(1,2)
    assert Q(".18") + Q(".416") + Q(".4") + Q(".86")*Q(".708")+Q(".015")<a
    assert -Q(".02")+Q(".86")*(1-Q(".708"))>u
    assert Q(".18") + Q(".416")+Q(".4")+Q(".86")+Q(".015")<=b
    D=Q("8.088")
    sq1=Q("3.662")**2 + a*a
    sq2=R0**2-u*(2-u)+b*b
    assert 4*max(sq1,sq2)<D*D
    # The mollified quintic has derivatives enlarged by (1+2e)^j
    # in normalized depth. These are rational one-sided replacements.
    L=Q(".015")
    Z=Q(".081")
    M=Q(40010)
    J=1+L**2*Z**4/12
    Jl=L**2*Z**3/3
    beta=L**2*M*Z**3/3
    dx=L**2*M*Z**4/12
    es=J-1+J*L*Z**2/2
    speed=Q("46.875")*(1+Q(2,10000))
    acc=Q(3610)*(1+Q(2,10000))**2
    el=beta+speed*dx
    dn=2*(es+el+es*el)
    c11=J**2+J*Jl
    c12=Jl+J*L*Z+speed*es
    c22=(L*Z)**2*M+2*speed*beta+acc*dx
    kappa=(max(c11,c22)+c12)/(1-es-el)**2
    support=1-Q(".82")-dx-Q(14)*dn
    assert kappa<Q("1.011") and support>Q(".09")
    assert dn<Q(".01") and es+el+es*el<Q(".01")
    assert Q(".82")/D>Q(".10138") and Q("2.4443349")/D>Q(".30221")
    out={"earlier_area_job":semantics["area_job"],"initial_D_upper":str(D),
         "initial_added_height_upper":"0.416","max_curvature_mollified_upper":"1.011",
         "support_mollified_lower":"0.09","material_ratio_lower":"0.30221",
         "tube_ratio_lower":"0.10138","earlier_phase_area_cells_evaluated":gate["phase_cells_evaluated"]}
    with open(args.out,"w",encoding="utf8") as f:
        json.dump(out,f)
    print("R940_COUPLED_POLAR_HEIGHT",json.dumps(out),flush=True)


if __name__=="__main__":
    main()
