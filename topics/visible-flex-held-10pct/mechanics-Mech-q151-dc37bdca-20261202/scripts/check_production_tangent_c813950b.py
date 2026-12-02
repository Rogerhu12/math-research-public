"""Check only the two formerly unresolved L24/stride-4 full amplitude tangents."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy import linalg as la
from amplitude_free_spline import FreeShell
from amplitude_orientation import check_fixed_minimum
from amplitude_stability import projected_inertia,lowest_mode
from run_amplitude import save


def run(h,cache,out):
    m=FreeShell(cache,"H150",h,24,32,4,source_stride=4)
    x,r=m.solve(90.,1.,tolerance=2e-5)
    d=out.parent
    d.mkdir(exist_ok=True,parents=True)
    state_dir=cache/"tangent_probe_states"
    pre=save(state_dir,f"h{h:g}_pre",x)
    H=m.hessian(x)
    W=m.reference_hessian
    counts=projected_inertia(H,m.constraints)
    lam,v=lowest_mode(H,m.constraints,W)
    # Independent check: project the eigenpair residual off the external
    # reactions, use the native reference metric as in the original gate.
    residual=H@v-lam*(W@v)
    rr,_=m._residual(residual)
    assert rr<=2e-4*max(1.,abs(lam)),(rr,lam)
    assert np.max(np.abs(m.constraints@v))<1e-7
    rayleigh=float((v@(H@v))/(v@(W@v)))
    assert abs(rayleigh-lam)<1e-7*max(1.,abs(lam))
    assert (counts["negative"]>0)==(lam<0.) and counts["near_zero"]==0
    final,fr=check_fixed_minimum(m,x,90.,1.,tolerance=2e-5)
    post=save(state_dir,f"h{h:g}_post",final)
    data=dict(source=os.environ.get("GITHUB_SHA"),run_id=os.environ.get("GITHUB_RUN_ID"),
              earlier_failed_run=46922258110,h_mm=h,alpha_deg=90,C_fraction=1.,
              mesh=[24,32,4,4],unknowns=m.n,quadrature_points=m.n_points,initial_U_J=r["U_J"],
              initial_dual_norm=r["projected_gradient_dual_norm"],initial_state=pre,
              section_inertia=counts,lambda_min=lam,verified_rayleigh=rayleigh,eigen_dual_residual=float(rr),
              final_state=post,final_U_J=fr["U_J"],final_section_inertia=fr.get("section_inertia"),
              final_dual_norm=fr["projected_gradient_dual_norm"],stable=fr["stable_fixed_C"],escapes=fr["escapes"],
              script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out.write_text(json.dumps(data,indent=2)+"\n")
    assert fr["stable_fixed_C"] and fr["projected_gradient_dual_norm"]<=2e-5
    from amplitude_native_polish import polish_many
    corrected,native,audit,Hnative=polish_many(m,[final],
        [dict(kind='fixed',alpha_deg=90.,fraction=1.)],cache=cache,order=4,n_angle=128,
        tolerance=2e-5,max_steps=5,return_tangents=True)
    data.update(native_readback=native[0],native_polish=audit[0],
                corrected_state=save(state_dir,f'h{h:g}_native',corrected[0]))
    if Hnative[0] is not None:
        nlam,nvec=lowest_mode(Hnative[0],m.constraints,W)
        nr,_=m._residual(Hnative[0]@nvec-nlam*(W@nvec))
        data.update(native_lambda_min=nlam,native_eigen_dual_residual=float(nr))
        assert nr<=2e-4*max(1.,abs(nlam))
    data['dependency_sha256']={name:hashlib.sha256((Path(__file__).parent/name).read_bytes()).hexdigest()
        for name in ('amplitude_free_spline.py','amplitude_readback.py','amplitude_orientation.py',
                     'amplitude_stability.py','amplitude_native_polish.py','amplitude_native_tangent.py')}
    out.write_text(json.dumps(data,indent=2)+"\n")
    assert audit[0]['native_stationarity_pass'] and audit[0]['stable_computed_tangent']


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--h",type=float,required=True)
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.h,a.cache,a.out)
