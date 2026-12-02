"""Manufactured finite-fold and zero-thickness degeneracy checks, without shell data."""
import argparse
import json
from pathlib import Path

import numpy as np
from amplitude_fold_scale_c813950b import normalized_system,positive_window


def synthetic(c,h,zero_only=False):
    t=.73+.1*(h-.5)
    d=c-t
    if zero_only:
        # F and K both vanish at h=0, while the interior force valley is
        # strictly positive at every physical thickness.
        f=h**3*(d*d+.04)
        k=2*h**3*d
        u=h**3*(d**3/3+.04*d)
    else:
        f=h*(d*d+h-.5)
        k=2*h*d
        u=h*(d**3/3+(h-.5)*d)
    return dict(C_mm=float(c),h_mm=float(h),force_N=f,k_N_per_mm=k,U_J=u/1000)


def check():
    args=dict(href=.5,force_resolution=1e-8,curvature_resolution=1e-8)
    grid=[.40,.56,.69,.79,.88,.94]
    finite=positive_window(synthetic,grid,.48,.54,**args)
    assert finite["status"]=="preliminary_positive_h_bracket" and finite["thin_barrier_J"]>0
    c,h=finite["seed_for_independent_fold"]
    assert abs(c-.73)<1e-8 and abs(h-.5)<1e-8
    zero=positive_window(lambda c,h:synthetic(c,h,True),grid,.02,.04,**args)
    assert zero["status"]=="no_resolved_positive_h_bracket" and "seed_for_independent_fold" not in zero
    weak=positive_window(lambda c,h:synthetic(c,h,True),grid,.0001,.0002,**args)
    assert weak["status"]=="no_resolved_positive_h_bracket" and "seed_for_independent_fold" not in weak
    bad_link=positive_window(synthetic,grid,.48,.54,check_high_lobe=lambda h,c:{"passed":False},**args)
    assert bad_link["status"]=="no_resolved_positive_h_bracket"
    # Direct independent derivatives verify the non-root -F/h and -K/h terms.
    c,h=.833,.47
    d=c-(.73+.1*(h-.5))
    base=synthetic(c,h)
    raw_jac=np.array([[2*h*d,d*d+h-.5+h*(1-.2*d)],[2*h,2*d-.2*h]])
    span=.60
    val,jac=normalized_system(base["force_N"],base["k_N_per_mm"],h,args["href"],span,raw_jac)
    def actual(c,h):
        r=synthetic(c,h)
        return normalized_system(r["force_N"],r["k_N_per_mm"],h,args["href"],span)
    eps=2e-6
    direct=np.column_stack(((actual(c+eps,h)-actual(c-eps,h))/(2*eps),
                            (actual(c,h+eps)-actual(c,h-eps))/(2*eps)))
    change=float(np.max(np.abs(direct-jac)))
    assert change<1e-8 and np.max(np.abs(val-actual(c,h)))==0
    return dict(status="passed",scope="manufactured functions only",finite_fold_C_mm=finite["seed_for_independent_fold"][0],
                finite_fold_h_mm=finite["seed_for_independent_fold"][1],finite_root_interval_mm=finite["h_interval_mm"],
                zero_only_rejected=zero["reason"],below_resolution_rejected=weak["reason"],
                disconnected_well_rejected=bad_link["reason"],scaled_jacobian_max_absolute_error=change)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--out",type=Path)
    p=ap.parse_args();v=json.dumps(check(),indent=2)+"\n"
    if p.out:
        p.out.parent.mkdir(parents=True,exist_ok=True);p.out.write_text(v)
    print(v,end="")
