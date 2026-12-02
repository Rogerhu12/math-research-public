"""Check the positive-thickness fixed-section gate on one manufactured gradient."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import amplitude_native_polish as polish
from amplitude_native_reference_c813950b import state_sha


def check():
    x=np.zeros(2)
    model=SimpleNamespace(constraints=np.ones((1,2)))
    tol=2e-6*(.04/.08)**1.5
    def read(model,xs,**kwargs):
        return ([dict(U_J=.5,projected_gradient_dual_norm=.4e-6) for _ in xs],
                [np.array([0.,.9e-6]) for _ in xs])
    metric=SimpleNamespace(audit=lambda m,v,g,r:dict(dual=float(np.linalg.norm(g)),state_sha256=state_sha(v)))
    def evaluated(t,mode):
        _,rows,audits=polish.polish_many(model,[x],[dict(kind="fixed")],cache=None,tolerance=t,max_steps=0,
                            stability=False,return_tangents=False,final_peak_search=False,fixed_native_metric=mode)
        return rows[0],audits[0]
    with patch.object(polish,"EqualitySystem",lambda m,rows:None),patch.object(polish,"readback_many",read):
        default,old=evaluated(tol,None)
        second,rejected=evaluated(tol,metric)
        _,accepted=evaluated(2e-6,metric)
    assert old["native_stationarity_pass"] and "native_reference_audit" not in default
    assert not rejected["native_stationarity_pass"] and rejected["final_native_dual"]==.9e-6
    assert accepted["native_stationarity_pass"] and second["native_reference_audit"]["state_sha256"]==state_sha(x)
    return dict(status="passed",scope="manufactured fixed section",thin_inner_tolerance=tol,
                compact_dual=.4e-6,canonical_dual=.9e-6,actual_thin_dual_gate_pass=rejected["native_stationarity_pass"],
                baseline_default_pass=old["native_stationarity_pass"],unscaled_two_norm_pass=accepted["native_stationarity_pass"])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--out",required=True,type=Path)
    result=check();parser.parse_args().out.write_text(json.dumps(result,indent=2)+"\n")
