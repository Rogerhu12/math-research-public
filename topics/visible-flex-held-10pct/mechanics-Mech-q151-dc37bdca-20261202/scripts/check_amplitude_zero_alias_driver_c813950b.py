"""Exercise optional strict-boundary reuse through the full native cycle driver."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy import sparse

import amplitude_native_cycle_c813950b as cycle
import amplitude_cycle_segment_c813950b as segment
import amplitude_strict_zero_alias_c813950b as strict
import check_amplitude_native_cycle_c813950b as toy


class Model(toy.Model):
    def record(self,x,alpha,f):
        return dict(super().record(x,alpha,f),frame="polar_caps",rigid_orbit_rank=6,frame_proper=True)


def main():
    original_raw=toy.raw
    def raw(model,x,ctrl,peak):
        return dict(original_raw(model,x,ctrl,peak),control_kind=ctrl["kind"],
                    control_alpha_deg=ctrl["alpha_deg"])
    calls=[]
    def polish(model,states,controls,**kwargs):
        calls.append(controls[0]["alpha_deg"])
        xs,rr,aa,hh=toy.polish(model,states,controls,**kwargs)
        active=aa[0]["controls"]["active_zero"] and rr[0]["radial_force_N"]>rr[0]["radial_force_tolerance_N"]
        aa[0]["critical_tangent_inertia"]["positive"]=model.n-(8 if active else 7)
        aa[0]["critical_tangent_inertia"]["full_inertia_checked"]=True
        return xs,rr,aa,hh
    def prov(par,cache):
        return dict(run_id="toy",source_commit="1"*40,script_sha256={},
                    input_sha256={},parameter_sha256={"toy":cycle.sha(par)})
    with TemporaryDirectory() as temp:
        root=Path(temp)
        mesh=dict(name="toy",order=1,frame="polar_caps",n_meridian=8,n_angular=8)
        config=dict(cases=[dict(id="H150-h060",size="H150",h_mm=.6)],
                    levels=[mesh],native_quadrature={"toy":1})
        par=root/"config.json"
        par.write_text(json.dumps(config))
        opt=SimpleNamespace(cache=root,parameters=par,case="H150-h060",level="toy",
            compact_predictor=False,energy_tie_J=1e-12,native_newton_after=2,step=15.,min_step=7.5,
            window=[],direction="cycle",end_angle=None,refine_jump_fraction=None,
            start_receipt=None,start_states=None,start_index=0,max_new_steps=None,
            peak_search=False,max_seconds=None,expect_fingerprint=None)
        journals=[]
        counts=[]
        def load():
            path,=opt.out.glob("*_checkpoint.json")
            return json.loads(path.read_text())
        with (patch.object(cycle,"FreeShell",Model),patch.object(cycle,"NativeQuadrature",toy.Quad),
              patch.object(cycle,"readback_many",toy.read),patch.object(cycle,"polish_many",polish),
              patch.object(toy,"raw",raw),patch.object(cycle,"provenance",prov),
              patch.object(strict,"native_hessian_many",return_value=[sparse.eye(9,format="csc")])):
            for enabled in (False,True):
                opt.out=root/("with" if enabled else "without")
                opt.states=opt.out/"states"
                opt.strict_zero_alias=enabled
                opt.max_new_steps=None
                calls.clear()
                if enabled:
                    opt.max_new_steps=8
                    cycle.run(opt)
                    old=load()
                    assert len(old["steps"])==8
                    opt.max_new_steps=None
                cycle.run(opt)
                journal=load()
                if enabled:
                    assert old["steps"]==journal["steps"][:8]
                    assert journal["recipe"]["strict_zero_alias"] is True
                    assert "scripts/amplitude_strict_zero_alias_c813950b.py" in journal["recipe"]["script_sha256"]
                journals.append(journal)
                counts.append(len(calls))
        off,on=journals
        assert off["status"]==on["status"]=="complete_native_predecessor_sequence"
        assert off["fingerprint"]!=on["fingerprint"] and counts[1]<counts[0]
        assert len(off["steps"])==len(on["steps"])
        aliases=[]
        for i,(old,new) in enumerate(zip(off["steps"],on["steps"])):
            a,b=old["record"],new["record"]
            assert (old["branch"],a["alpha_deg"])==(new["branch"],b["alpha_deg"])
            np.testing.assert_allclose([a["C_mm"],a["U_J"],a["torque_Nmm"]],
                                       [b["C_mm"],b["U_J"],b["torque_Nmm"]],atol=2e-14)
            assert b["accepted_step"] and b["native_polish"]["state_sha256"]==b["state"]["sha256"]==b["native_readback"]["state_sha256"]
            if i:
                assert b["parent_native_state_sha256"]==on["steps"][i-1]["record"]["state"]["sha256"]
            if b["predictor_kind"]=="same_native_strict_zero_state":
                aliases.append((new["branch"],b["alpha_deg"]))
                cert=b["step_selection"]["strict_zero_alias"]
                assert cert["arc"]["strict"] and cert["state_sha256"]==b["state"]["sha256"]==b["parent_native_state_sha256"]
                assert 45<b["alpha_deg"]<135 and cert["arc"]["minimum_strict_margin_N"]>0
        assert aliases and any(branch=="forward" for branch,a in aliases) and any(branch=="reverse" for branch,a in aliases)
        assert all(not b["record"].get("turnaround_alias") for b in on["steps"] if b["record"]["step_selection"].get("strict_zero_alias"))
        base=dict(CYCLE_CASE="H150-h060",CYCLE_LEVEL="toy",CYCLE_STEP="7.5",CYCLE_OPTIONS="{}")
        with patch.dict(os.environ,base):
            assert "strict_zero_alias" not in segment.settings()
            os.environ["CYCLE_OPTIONS"]='{"strict_zero_alias":false}'
            assert "strict_zero_alias" not in segment.settings()
            os.environ["CYCLE_OPTIONS"]='{"strict_zero_alias":true}'
            assert segment.settings()["strict_zero_alias"] is True
    print("PASS strict-zero driver full cycle, same physical trajectory, resumed parent chain, weak-angle fallback, distinct source fingerprint and preserved old segment settings")


if __name__=="__main__":
    main()
