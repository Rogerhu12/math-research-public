"""Small checks for the original-span natural metric and conditional third-level gate."""
import argparse
import copy
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy import sparse

import amplitude_native_reference_c813950b as native
from amplitude_fold_level_gate_c813950b import RULE,comparable_native_events


def audit():
    model=SimpleNamespace(h_mm=.2,n=4,geometry=None,basis_signature="test-basis",
        control_signature="polar_caps/cap1024/ring1024",constraints=np.array([[1.,0.,0.,0.]]),cm=1.,cb=1.)
    rm=np.diag([0.,3.,2.,2.])
    rb=np.diag([0.,2.,3.,4.])
    identity="a"*64
    def assemble(m,states,**kwargs):
        if len(states)!=1 or np.any(states[0]):
            raise ValueError("H_A must be evaluated at the natural state")
        return [sparse.csc_matrix(m.cm*rm+m.cb*rb)]
    with patch.object(native,"NativeQuadrature",lambda *args:SimpleNamespace(metadata=lambda:{"integration_sha256":identity})),patch.object(native,"native_hessian_many",assemble):
        metric=native.NativeFixedMetric(model,4,256,RULE)
    r=np.array([1.23,2e-6,-1.5e-6,.5e-6]);x=np.zeros(4)
    dual_errors=[]
    for h in (.09,.13,.2):
        m=copy.copy(model);m.h_mm=h
        obs=metric.audit(m,x,r,{"native_quadrature_identity":identity})
        matrix=rm*(h/.2)+rb*(h/.2)**3
        answer=np.sqrt(r[1:]@np.linalg.solve(matrix[1:,1:],r[1:]))
        dual_errors.append(abs(obs["dual"]-answer)/answer)
    try:
        metric.audit(m,x,r,{"native_quadrature_identity":"wrong"})
    except ValueError:
        pass
    else:
        raise AssertionError("mismatched physical quadrature accepted")
    assert max(dual_errors)<1e-12
    def event(mesh):
        rows=[];states=[]
        for j in range(3):
            state=np.zeros(4);state[1]=j*.01
            ref=metric.audit(model,state,r,{"native_quadrature_identity":identity})
            hs=native.state_sha(state)
            states.append({"sha256":hs})
            rows.append(dict(native_reference_audit=ref,native_tangent_state_sha256=hs,native_stationarity_pass=True,
                h_mm=.2,energy_and_tangent="original_span",native_quadrature_identity=identity,
                projected_residual=1e-6,section_inertia=dict(full_inertia_checked=True,negative=0,near_zero=0)))
        return dict(mesh=mesh,frame="polar_caps",native_quadrature=RULE,state=states[0],
              verified_pair=[{"state":s} for s in states[1:]],conditioned_evaluations=rows,
              provenance=dict(control_signature=model.control_signature,input_sha256={"tensor":"b"*64},
                              native_fixed_reference=metric.receipt),
              fold_final_readback=dict(native_quadrature_identity=identity))
    coarse=event([24,32,4,4,1,24]);fine=event([48,64,4,16,1,24]);cfg={"stationarity_tolerance":2e-6}
    assert not comparable_native_events(coarse,fine,cfg)[0]
    # Isolate metric/schema checks from the independent physical space comparison.
    fine=event([24,32,4,16,1,24])
    assert comparable_native_events(coarse,fine,cfg)[0]
    failures=1
    for mutation in ("state","residual","tangent","nested","quadrature"):
        a=copy.deepcopy(fine)
        if mutation=="state":
            a["conditioned_evaluations"][0]["native_tangent_state_sha256"]="0"*64
        if mutation=="residual":
            a["conditioned_evaluations"][0]["native_reference_audit"]["dual"]=3e-6
        if mutation=="tangent":
            a["conditioned_evaluations"][0]["section_inertia"]["full_inertia_checked"]=False
        if mutation=="nested":
            a["mesh"][0]=47
        if mutation=="quadrature":
            a["fold_final_readback"]["native_quadrature_identity"]="0"*64
        assert not comparable_native_events(coarse,a,cfg)[0]
        failures+=1
    return dict(status="passed",scope="manufactured sparse metric and event schema only",
                maximum_dual_relative_error=max(dual_errors),refused_invalid_cases=failures)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path)
    args=p.parse_args()
    result=audit()
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))
