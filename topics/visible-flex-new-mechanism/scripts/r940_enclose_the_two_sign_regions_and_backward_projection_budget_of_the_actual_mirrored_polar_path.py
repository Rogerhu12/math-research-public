"""New curvature-sign regions and three intrinsic distances for the two axial paths."""
import json
import sys
from pathlib import Path
import r940_enclose_a_free_cylindrical_waist_and_its_inverse_designed_polar_height_mode as base
import r940_enclose_the_whole_oval_waist_flux_and_both_axial_polar_paths_of_the_free_cylinder_reference as oval

Q=base.Q
PI=base.PI
hull=base.hull


def certify(n):
    yA,yB,yC=(Q(k,4096) for k in (3922,3560,3536))
    ai,bi,ci=(n*k//4096 for k in (3922,3560,3536))
    j=Q(0)
    arc=Q(0)
    cert={}
    negative=positive=0
    for i in reversed(range(n)):
        y0,y1=Q(i,n),Q(i+1,n)
        y=hull(y0,y1)
        sl,su=1-y1**4,1-y0**4
        s=hull(sl,su)
        g,gs,_,js,c=base.functions(s,"pole" if sl < Q(1,2) else "waist")
        sign_factor=y**4*(1+2*s*(gs+js-6/c))+Q(3,2)*s
        if y0>=yB and y1<=yA:
            if not sign_factor < 0:
                raise ArithmeticError(f"undecided middle sign at {i}: {sign_factor}")
            negative+=1
        if y1<=yC:
            if not sign_factor > 0:
                raise ArithmeticError(f"undecided outer sign at {i}: {sign_factor}")
            positive+=1
        if i>=ci:
            z=j+hull(Q(0),su-sl)*js
            m=base.MU*(g+z).exp()/c**8
            arc+=(su.sqrt()-sl.sqrt())*(1+m*m*s/y**6).sqrt()
            j+=(su-sl)*js
            if i in (ai,bi,ci):
                cert[i]=arc
    A,B,C=cert[ai],cert[bi],cert[ci]
    r=Q(269,1000)
    Lhi=Q(1565,1000)
    Hhi=Q(626,1000)
    b=Q(497,1000)
    if not (A<Q(49,100) and B>Q(80,100) and C<Q(83,100) and C>Q(81,100)):
        raise ArithmeticError(str((A,B,C)))
    D0=Q(49,100)/r
    if not (PI/2+(C-B)/r<D0 and -PI/2+(Lhi-C+C-B)/r<D0
            and -PI/2+(Lhi-C)/r<PI/2 and C/r<3*PI/2):
        raise ArithmeticError("endpoint lift enclosure")
    N=(C-PI*r/2)*(-D0.cos())
    width=b+2*N
    S=(width/r-1)/2
    if not 0<S<1:
        raise ArithmeticError(str(S))
    budget=r*(1+PI/2+2*(S.asin()-(1-S*S).sqrt()))
    if not Hhi+budget<Q(1562,1000):
        raise ArithmeticError(str((N,S,budget)))
    return {"negative_sign_leaves":negative,"positive_sign_leaves":positive,
            "polar_lengths_to_A_B_C":[str(x) for x in (A,B,C)],
            "backward_horizontal_projection_upper":str(N.upper()),
            "total_horizontal_variation_upper":str(width.upper()),
            "maximum_short_path_length":str((Hhi+budget).upper()),
            "required_length_lower":1.562,"enforced_reach_lower":".269"}


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    ans=certify(cfg["dyadic_leaves"])
    out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
    (out/"mirror-path-bound.json").write_text(json.dumps(ans,indent=2)+"\n")
    print(json.dumps(ans))
