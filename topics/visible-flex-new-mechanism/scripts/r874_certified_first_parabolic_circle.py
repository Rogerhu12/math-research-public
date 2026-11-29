"""Signed first change of intrinsic curvature and certified initial R874 coverage.

Supply once(kind,key,compute) with the request and both kernel SHA in its identity.
No published R851/R858 pixel, curvature, operator, ray, or shell is replayed.
"""
from fractions import Fraction as F
from r871_enneper_interval_equations import DEN,I,val,union
from r874_original_shoulder_coefficients import (
    TEN,original_ten,structural,read_range,exp_i
)


def raw(row):
    return I(int(row[0]), int(row[1]))


def amp(row):
    return max(abs(row.lo),abs(row.hi))


def certify_width(integral,op,logk):
    """C0 and clipped-gradient collar sufficient condition, always rounded down."""
    t=val(F(3,4))
    rho=t*exp_i(integral)
    ball=val(F(3,100))
    epsilon=val(F(1,200))
    # All operator-bound arithmetic is interval/outward, taking upper endpoints.
    omega=val(F(op,DEN))/t
    grad=val(F(logk,DEN))/t
    loc=val(F(103,100))
    trace=val(F(61,1000))
    f=trace*(1+loc)*omega+loc*(1+loc)*grad
    c=trace*omega+val(F(103,100))*grad
    C0=val(F(max((val(F(53,100))*f).hi,(val(F(53,100)).sq()*c).hi,DEN),DEN))
    budget=(ball-epsilon)/C0
    # Rationalized positive root avoids cancellation at the base radius.
    quadratic=budget.sq()/2
    root=quadratic/(t+(t.sq()+quadratic).sqrt())
    # A factor of 3 guarantees the real chart evaluation stays inside the
    # physical interval on which these source gradients were bounded.
    lower=min((rho-t).lo//3,root.lo)
    if lower<=0:
        return {"d_lower":0,"C0":C0.pack()}
    # An extra lattice factor makes all sufficient inequalities strict.
    d=I(lower*99//100,lower*99//100)
    return {"d_lower":d.pack(),"physical_radius_gain_lower":(d/2).pack(),
            "C0":C0.pack(),"physical_interval_outer_radius":rho.pack()}


def solve(original,once,max_depth=34,target=F(1,2**28),first_band=F(1,8)):
    ten=original_ten(original)
    if not 0<first_band<F.from_float(.82) or not 4<=max_depth<=60 or target<=0:
        raise ValueError("invalid first-band interval or refinement")
    # The old bytes identify the ten numbers. Structural setup is a newly paid
    # computation; serialize the interval coefficients for every resumed run.
    def mk():
        t0,L,a,h,d,anti,amp0=structural()
        return {"literals":[str(z) for z in (t0,L,a)],
                "h":[x.pack() for x in h],"d":[x.pack() for x in d],
                "anti":[x.pack() for x in anti],"amplitude":amp0.pack()}
    ss=once("true_fixed_structural_controls",[TEN],mk)
    kernel=(*[F(z) for z in ss["literals"]],*[list(map(raw,ss[k])) for k in ("h","d","anti")],raw(ss["amplitude"]))
    def read(l,r):
        key=[TEN,str(l),str(r)]
        def build():
            try:
                return {"ok":True,"values":read_range(l,r,ten,kernel)}
            except ArithmeticError as exc:
                # An unresolved interval operation is a recoverable paid cell.
                return {"ok":False,"unresolved":str(exc)}
        return once("real_original_coefficient_cell",key,build)
    todo=[(F(0),first_band,0)]
    before=[]
    blocked=[]
    crossing=None
    total=val(0)
    po=pg=0
    best=None
    while todo:
        lo,hi,depth=todo.pop()
        row=read(lo,hi)
        if row["ok"]:
            z=row["values"]
            if z["negative_K"]:
                # A very large interval with positive prepooled D and m may
                # have a loose conformal primitive. Split until at least 64
                # disjoint prefix operands are available on the declared band.
                if hi-lo<=first_band/64:
                    if not blocked:
                        total+=raw(z["conformal_speed"])*val(hi-lo)
                        po=max(po,amp(raw(z["r_omega_r"])))
                        pg=max(pg,amp(raw(z["r_logk_r"])))
                        def width():
                            return certify_width(total,po,pg)
                        w=once("true_uniform_width_from_prefix",[TEN,str(lo),str(hi),total.pack(),po,pg],width)
                        if isinstance(w["d_lower"],list):
                            if best is None or int(w["d_lower"][0])>int(best["d_lower"][0]):
                                best=dict(w,physical_clock_upper_label=str(hi))
                    before.append([str(lo),str(hi)])
                    continue
            elif raw(z["A_t"]).hi<0:
                a,b=read(lo,lo),read(hi,hi)
                if a["ok"] and b["ok"] and a["values"]["negative_K"] and b["values"]["positive_K"]:
                    if hi-lo<=target or depth>=max_depth:
                        if not blocked:
                            d0=raw(z["m_D_and_four_ell_derivatives"][2])
                            d3=raw(z["m_D_and_four_ell_derivatives"][4])
                            mark=(-d3/d0).pack() if d0.lo>0 else None
                            crossing={"bracket":[str(lo),str(hi)],
                                      "strict_A_t":z["A_t"],"R872_regular_parabolic_mark_Kx_over_Dell":mark,"left":a["values"],"right":b["values"],
                                      "conformal_x":(total+union(0,hi-lo)*raw(z["conformal_speed"])).pack()}
                        else:
                            blocked.append([str(lo),str(hi),"earlier unresolved prefix"])
                        break
        if depth>=max_depth:
            blocked.append([str(lo),str(hi),row.get("unresolved","sign or derivative unresolved")])
            break
        mid=(lo+hi)/2
        todo.extend([(mid,hi,depth+1),(lo,mid,depth+1)])
    return {"native_ten":TEN,"fixed_real_target":"R858 binary_source_lift",
            "strict_negative_prefix":before,"unique_first_zero":crossing,
            "remaining_stack":[[str(l),str(r),n] for l,r,n in reversed(todo)],
            "unresolved":blocked,"best_sufficient_collar":best,
            "position_on_the_positive_side_constructed":False}
