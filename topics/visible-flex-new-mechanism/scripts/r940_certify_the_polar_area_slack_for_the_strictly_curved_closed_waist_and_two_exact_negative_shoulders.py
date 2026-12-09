"""Enclose the change of the complete caps' area and price a moving cylinder."""
import argparse
import json
import math
from fractions import Fraction
from flint import arb, ctx
from r940_certify_the_strictly_curved_closed_waist_and_its_synchronized_negative_gauss_shoulders import build_chart, hull, radius, rat, read_value


def prepare(n, bound):
    grid = build_chart(n)
    intervals = []
    total = arb(0)
    c = (arb.pi() - rat("1/40")) / 4
    for j in range(2):
        arc = []
        for aa, bb in zip(grid[:-1], grid[1:]):
            u = hull(aa[j], bb[j])
            v = hull(aa[1-j], bb[1-j])
            measure = c*(bb[j]-aa[j])
            length = measure*radius(u,v,bound if j==0 else -bound)
            total += length
            arc.append((u,v,measure,length))
        intervals.append(arc)
    P_ideal = 2*(total+rat("5/2"))
    P = P_ideal+4*(1-rat("1/100"))*rat("1/500")
    return intervals, P_ideal, P


def phase_area(cells, t0, t1):
    # Integral of X wedge dX along half the oval equals the whole area.
    # For an arclength cell of length b, the omitted within-cell moment
    # lies in [-b^2/2,b^2/2] (in fact it is nonnegative).
    x, y, angle, area = [arb(0) for _ in range(4)]
    omega, link = rat("1/100"), rat("5/4")
    for j, arc in enumerate(cells):
        for u,v,measure,b in arc:
            lo = radius(u,v,t0 if j==0 else t1)
            hi = radius(u,v,t1 if j==0 else t0)
            turn = measure*hull(lo,hi)
            a = hull(angle,angle+turn)
            dx,dy = b*a.cos(),b*a.sin()
            area += x*dy-y*dx+arb(0,(b*b/2).abs_upper())
            x,y,angle = x+dx,y+dy,angle+turn
        turn = omega*link
        chord = 2*(turn/2).sin()/omega
        dx,dy = chord*(angle+turn/2).cos(),chord*(angle+turn/2).sin()
        area += x*dy-y*dx+(turn-turn.sin())/omega**2
        x,y,angle = x+dx,y+dy,angle+turn
    return area


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--out",required=True)
    args=parser.parse_args()
    with open(args.config,encoding="utf8") as inp:
        cfg=json.load(inp)
    ctx.prec=cfg["precision_bits"]
    n=cfg["cells_each_bend"]
    extent=rat("399/401")
    cells,P0,P=prepare(n,extent)
    eta=rat("1/500")
    # Counterpart at fixed nominal clock, translated to the half-turn
    # center, moves at most 3 eta: at most two ideal arc insertions,
    # and half of that accumulated endpoint shift. Bound area by convex
    # parallel expansion, in either direction.
    smooth_error=3*eta*P+(3*eta)**2*arb.pi()
    # The norm of both first-jet perturbations and their cross product
    # on the entire mixed .04 band is < .01 in the strict shoulder proof.
    mix_error=rat("1/25")*rat("1/100")*P
    start=phase_area(cells,-extent,-extent)
    L=(start-smooth_error-mix_error).lower()
    catch=P.lower()*rat(cfg["allow_inserted_height"])
    globalupper=None
    # First use the isoperimetric ceiling. If it is too large, divide
    # only phase intervals whose area exceeds the requested H0 budget.
    iso=(P0**2/(4*arb.pi())+smooth_error+mix_error).upper()
    nwork=0
    frontier=[(-Fraction(399,401),Fraction(49,50),0)]
    unclosed=0
    lower_sample_peak=arb(0)
    worst=[]
    while frontier:
        left,right,dep=frontier.pop()
        if iso < L+catch:
            U=iso
        else:
            da=phase_area(cells,rat(left),rat(right))
            nwork+=1
            U=min(iso,(da+smooth_error+mix_error).upper())
            lower_sample_peak=max(lower_sample_peak,(da-smooth_error-mix_error).lower())
        if U < L+catch or dep>=cfg["maximum_time_bisections"]:
            unclosed+=int(not U < L+catch)
            if globalupper is None or U>globalupper:
                globalupper=U
                worst=[str(left),str(right)]
        else:
            mid=(left+right)/2
            frontier.append((left,mid,dep+1))
            frontier.append((mid,right,dep+1))
    gap=(globalupper-L).upper()/P.lower()
    height = rat("291/100")+2*(gap+rat("1/1000"))
    D=((rat("7281825/1000000")+rat("41/1000"))**2+height**2).sqrt()
    Pmax=(4*arb.pi()+5+8*eta).upper()
    # A_t >= P/2 for the centrally symmetric positive-curvature waist.
    all_h=(Pmax/(4*arb.pi())-rat("1/2")+rat("2/2500")+rat("1/1000"))
    reserve=(rat("1/10").cos()-(rat("58/100")+all_h)*rat("1/10").sin()-rat("41/50"))
    out={"initial_effective_area_lower":read_value(L,False),"phase_area_plus_mixing_upper":read_value(globalupper,True),
         "waist_perimeter_lower":read_value(P,False),"waist_perimeter_upper":read_value(P,True),
         "max_added_height_at_initial_upper":read_value(gap+rat("1/1000"),True),"max_D_upper":read_value(D,True),
         "macroscopic_ratio_lower":read_value(rat("24443349/10000000")/D,False),
         "isoperimetric_area_max_upper":read_value(iso,True),
         "whole_negative_return_support_reserve":read_value(reserve,False),"phase_cells_evaluated":nwork,
         "unresolved_at_height_threshold":unclosed,"largest_upper_interval":worst,
         "tube_ratio_lower":read_value(rat("41/50")/D,False)}
    print("R940_COMPLETE_RELATIVE_AREA",json.dumps(out),flush=True)
    with open(args.out,"w",encoding="utf8") as target:
        json.dump(out,target)
    if D*rat("3/10")>=rat("24443349/10000000") or D/10>=rat("41/50") or not reserve>0:
        raise ArithmeticError("height adjustment not proved compatible with the two actual motions and tube")


if __name__=="__main__":
    main()
