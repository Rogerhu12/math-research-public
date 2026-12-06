"""Independent exact direct-rotation checks and full-circle sign tests."""
from fractions import Fraction as F
from pathlib import Path
import json
import time
import math
from flint import arb,ctx
import r940_certify_all_phases_of_rigid_inner_and_fixed_outer_ball_pairs_with_two_quartic_charts as h


def dot(a,b): return sum((x*y for x,y in zip(a,b)),F(0))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mat(Q,a): return tuple(dot(row,a) for row in Q)
def rz(v,c,s): return (c*v[0]-s*v[1],s*v[0]+c*v[1],v[2])
def transpose(Q): return tuple(zip(*Q))


def direct_gap(x,y,Q,d,r,t,chart):
    # This path performs the original three rotations and translations,
    # without using the trigonometric or quartic coefficient identities.
    c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    if chart: c,s=-c,-s
    z=mat(transpose(Q),sub(x,d))
    z=rz(z,c,s)
    z=add(d,mat(Q,z))
    z=rz(z,c,-s)
    return dot(sub(z,y),sub(z,y))-r*r


def contains_exact(v,q):
    z=v-h.A(q)
    if z.lower()>0 or z.upper()<0:
        raise AssertionError(("exact direct rational value was excluded",str(v),str(q)))
    if h.upper(v)-h.lower(v)>1e-12:
        raise AssertionError("unexpectedly loose finite rational test enclosure")


def rational_frames():
    ident=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
    tilt=((F(3,5),F(0),F(4,5)),(F(0),F(1),F(0)),(F(-4,5),F(0),F(3,5)))
    q=h.quaternion_rotation([2,-1,3,1])
    other=tuple(tuple(F(v) for v in row) for row in q.definition["rows"])
    return ident,tilt,other


def run(out):
    ctx.prec=190;start=time.perf_counter_ns();count=0
    out.mkdir(parents=True,exist_ok=True)
    for qi,Q in enumerate(rational_frames()):
        frame=h.rational_orthogonal_matrix(Q)
        for vj in range(5):
            x=(F(2+vj,3),F(3-vj,5),F(vj-4,7))
            y=(F(5-vj,6),F(vj+1,4),F(2-vj,9))
            d=(F(0),)*3 if qi==0 else (F(2,7),F(-1,11),F(vj,5))
            r=F(3,8)
            p=h.half_angle_quartic(h.conjugate_gap_coefficients(x,y,frame,d,r))
            for ti in range(-8,9):
                t=F(ti,8)
                for chart,pp in enumerate((p,h.second_chart(p))):
                    got=h.evaluate(pp,t)/(1+h.A(t)**2)**2
                    contains_exact(got,direct_gap(x,y,Q,d,r,t,chart));count+=1
    print("PHASE_RATIONAL_ROTATIONS_PAID",count,flush=True)
    zero=(0,0,0);axis=(0,0,1)
    gap=h.one_axis_minimum_gap((3,4,2),(0,13,-1),axis,zero,2)
    contains_exact(gap,F(69))
    Q=rational_frames()[2];n=tuple(row[2] for row in Q);d=(F(2,7),F(3,8),F(-1,5))
    x=add(d,mat(Q,(F(3),F(4),F(2))));y=add(d,mat(Q,(F(0),F(13),F(-1))))
    contains_exact(h.one_axis_minimum_gap(x,y,n,d,2),F(69))
    axis_box=h.one_axis_minimum_gap(
        (dict(lower="-1/1000000",upper="1/1000000"),0,0),(0,2,0),axis,zero,F(1,2))
    if not axis_box.lower()>h.A(F(37,10)):
        raise AssertionError("the interval containing the rotation axis was not enclosed")
    (out/"completed-rational-and-axis-checks.json").write_text(json.dumps(dict(comparisons=count,axis_box_lower=h.lower(axis_box)))+"\n")
    # A tangent zero is allowed: (1-cos(theta))^2 is nonnegative everywhere.
    tangent=h.half_angle_quartic(tuple(map(h.A,(F(3,2),-2,0,F(1,2),0))))
    tangent_rows=[h.bound_chart(p,i,max_depth=12,max_boxes=1000)
                  for i,p in enumerate((tangent,h.second_chart(tangent)))]
    if any(row["status"]!="certified" for row in tangent_rows):
        raise AssertionError("the exact tangency was not certified")
    # Five equally spaced phases miss this genuinely negative narrow interval.
    eps=F(1,1000);a=F(3,10)
    if not all((c-a)**2-eps**2>0 for c in map(F,(1,0,-1,0,1))):
        raise AssertionError("the coarse-phase adversary was malformed")
    narrow=h.half_angle_quartic(tuple(map(h.A,(F(1,2)+a*a-eps*eps,-2*a,0,F(1,2),0))))
    negative=h.bound_chart(narrow,0,max_depth=22,max_boxes=10000)
    if negative["status"]!="violated":
        raise AssertionError("the full-chart test missed the negative gap")
    tw=F(negative["witness"]["half_angle"])
    cw=(1-tw*tw)/(1+tw*tw)
    exact_negative=(cw-a)**2-eps**2
    if exact_negative>=0: raise AssertionError("a reported negative witness is false")
    try:
        h.rational_orthogonal_matrix(((1,F(1,10000),0),(0,1,0),(0,0,1)))
    except ValueError: pass
    else: raise AssertionError("a near-orthogonal literal matrix was silently accepted")
    out.mkdir(parents=True,exist_ok=True)
    # Exercise both source orientations and both normal signs with exact inputs.
    batch=h.run(dict(frame=dict(kind="rational-quaternion",values=[2,-1,3,1]),
                     center=[0,0,0],radius="1/2",precision=190,
                     pairs=[dict(name="separated-rational-points",
                                 moving=["2/3","-1/4","4/7"],moving_normal=[0,0,1],
                                 fixed=[100,0,0],fixed_normal=[1,0,0])],
                     scope="Synthetic rational validation only; not a physical candidate."),
                out/"four-ordered-signs")
    if batch["status"]!="certified" or len(batch["rows"])!=4:
        raise AssertionError("the four ordered ball checks were incomplete")
    data=dict(status="complete",independent_direct_fraction_comparisons=count,
              exact_rational_frames=3,half_angle_charts=2,
              one_axis_minimum_and_tilted_copy="69",
              zero_axis_interval_lower=h.lower(axis_box),
              tangent_cover=tangent_rows,
              narrow_negative=negative,
              exact_negative_witness=str(exact_negative),
              four_ordered_source_signs=len(batch["rows"]),
              new_physical_geometry_points=0,new_pdes=0,new_optimizers=0,
              scientific_wall_ns=time.perf_counter_ns()-start)
    (out/"independent-phase-kernel-checks.json").write_text(json.dumps(data,indent=2)+"\n")
    print("EXACT_TWO_CHART_PHASE_KERNEL",json.dumps({k:v for k,v in data.items()
          if k not in ("tangent_cover","narrow_negative")}),flush=True)


if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
