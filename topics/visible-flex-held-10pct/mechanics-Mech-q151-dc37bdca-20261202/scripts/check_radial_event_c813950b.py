"""Manufactured-fold regression for amplitude_critical_c813950b; no shell data."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
import amplitude_critical_c813950b as critical


def sample(c,h):
    f=(c-.7)**2 + h-.5
    k=2*(c-.7)
    U=((c-.7)**3/3+(h-.5)*c)/1000
    return dict(force_N=f,k_N_per_mm=k,U_J=U,section_inertia=dict(negative=0,near_zero=0,positive=1))


class Manufactured(critical.Corrector):
    def __init__(self,args,cfg,window,profile):
        self.args,self.cfg=args,cfg
        self.h0,self.h1=args.h_bracket
        self.c0,self.c1=args.C_bracket
        self.records=[]
        self.prov=dict(scope="analytic cubic potential in C, parametric in h")

    def model(self,h):
        return SimpleNamespace(h=h)

    def section(self,c,h):
        return np.array([c]),sample(c,h)


def receipts(path):
    for h in (.46,.54):
        rec=[]
        for c in (1.,.9,.8,.7,.6,.5,.4):
            v=sample(c,h)
            rec.append(dict(C_mm=c,fraction=c,alpha_deg=60.,dU_dC_N=v["force_N"],U_J=v["U_J"],
                          converged=True,stable_fixed_C=True,projected_gradient_dual_norm=0,
                          section_inertia=v["section_inertia"]))
        doc=dict(branch="fixed",h_mm=h,size="H150",level="L0",level_order=0,continuation_direction="from_A",
                 mesh=dict(n_meridian=4,n_angular=8,quad=3,source_stride=0),records=rec)
        (path/f"h{h}_from_A.json").write_text(json.dumps(doc))


def run(out):
    import sys
    cfg=json.loads(critical.DEFAULT.read_text())
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        receipts(p)
        inputs=SimpleNamespace(receipts=[p],out=p/"event.json",cache=p,states=p,alpha=60.,size="H150",
                              mesh=(4,8,3,0,1),h_bracket=[.46,.54],C_bracket=[.4,1.],
                              parameters=critical.DEFAULT,direction="from_A",native=True)
        files=critical.catalog([p],cfg)
        assert len(files["possible_radial_fold_windows"])==1
        # The shell/native integration is replaced only in this manufactured
        # potential test. Real physical fold correction uses actual readback_many.
        def native(m,states,**kwargs):
            c=states[0][0]
            f=sample(c,m.h)["force_N"]
            a=np.deg2rad(2*inputs.alpha)
            return [dict(dU_dqx_N=f*np.cos(a),dU_dqy_N=f*np.sin(a),
                         projected_gradient_dual_norm=0,U_J=sample(c,m.h)["U_J"])]
        fake={"amplitude_readback":SimpleNamespace(readback_many=native),
              "run_amplitude":SimpleNamespace(save=lambda *args:dict(manufactured_state=True))}
        with patch.dict(sys.modules,fake),patch.object(critical,"Corrector",Manufactured):
            r=critical.refine(inputs,cfg)
        assert r["status"]=="mesh_local_radial_fold",r
        assert abs(r["h_mm"]-.5)<1e-9 and abs(r["C_mm"]-.7)<1e-9
        assert r["larger_C_root_is_minimum"] and r["pair_disappears_as_h_increases"]
        assert r["local_barrier_J"]>0
        assert abs(r["dk_dC_N_per_mm2"]-2)<1e-7
        assert abs(r["dforce_dh_N_per_mm"]-1)<1e-7
        twin=dict(r,mesh=[8,16,4,2,1],level="L1",level_order=1)
        assert critical.compare(r,twin,cfg)["pass_gate"]
        assert not critical.compare(r,dict(twin,level_order=2),cfg)["pass_gate"]
        assert not critical.compare(r,dict(twin,h_mm=r["h_mm"]*1.04),cfg)["pass_gate"]
        inputs.alpha=30.
        assert critical.refine(inputs,cfg)["status"]=="no_sampled_pair_count_change_in_supplied_receipts"
        inputs.alpha=0.
        assert critical.refine(inputs,cfg)["status"]=="natural_A_has_no_finite_collapse_thickness"
        result=dict(scope="manufactured analytic fold only",status="passed",C_mm=r["C_mm"],h_mm=r["h_mm"],
                    dk_dC=r["dk_dC_N_per_mm2"],dforce_dh=r["dforce_dh_N_per_mm"],
                    min_saddle_barrier_J=r["local_barrier_J"],test_angle_deg=60.)
        critical.dump(out,result)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out",required=True,type=Path)
    run(ap.parse_args().out)
