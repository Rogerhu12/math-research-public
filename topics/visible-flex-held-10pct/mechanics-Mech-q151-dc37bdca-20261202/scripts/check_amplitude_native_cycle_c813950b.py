"""Exercise native-step ancestry and bifurcation handling on a polynomial toy shell."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy import sparse
import amplitude_native_cycle_c813950b as c
import amplitude_cycle_segment_c813950b as segment


class Model:
    def __init__(self,*args,**kwargs):
        self.n=9;self.G=np.eye(9)[:6];self.A=np.eye(9)[6:8];self.constraints=np.vstack((self.G,self.A))
        self.q0=np.array([1.,0.]);self.C0=1.;self.w=np.ones(3);self.position_basis=sparse.eye(9,format="csr")
        self.reference_hessian=sparse.eye(9,format="csc");self.geometry=None
        self.size="H150";self.h_mm=.6;self.basis_signature="toy";self.control_signature="toy-G"

    def polar_frame_record(self,x):
        return {"frame_proper":True}

    def record(self,x,alpha,f):
        return dict(alpha_deg=alpha,fraction=f,C_mm=f,S_mm=0.,C0_mm=1.,size=self.size,h_mm=self.h_mm,
            basis_signature=self.basis_signature,control_signature=self.control_signature,
            **dict.fromkeys(("U_J","Um_J","Ub_J","torque_Nmm","dU_dC_N","projected_gradient_dual_norm"),0.))


class Quad:
    def __init__(self,*unused):
        pass

    def metadata(self):
        return {"integration_sha256":"toyquad","peak_rule_sha256":"toypeak"}


double_well=False


def energy(x):
    return .5*np.dot(x[:8],x[:8])+((x[-1]**2-.02**2)**2 if double_well else .5*x[-1]**2)


def raw(m,x,ctrl,peak):
    e,s=c.axes(ctrl["alpha_deg"]);q=m.q0+m.A@x;amp=float(e@q)
    return dict(control_C_mm=amp,control_S_mm=float(s@q),native_quadrature_identity="toyquad",
        native_peak_grid_identity="toypeak" if peak else None,native_peak_search_performed=peak,
        U_J=energy(x),Um_J=energy(x),Ub_J=0.,torque_Nmm=0.,radial_force_N=float(e@x[6:8]),radial_force_tolerance_N=1e-6,
        dU_dqx_N=x[6],dU_dqy_N=x[7],min_area_ratio=1.,projected_gradient_dual_norm=0.,orientation_dual_residual=0.,
        orientation_kkt_pass=True,orientation_kkt_dual_residual=0.,ray_feasible=amp>=-1e-10,active_zero=bool(ctrl["active_zero"]))


def read(m,xx,cache,controls,peak_search=False,**options):
    return [raw(m,x,ctrl,peak_search) for x,ctrl in zip(xx,controls)]


def polish(m,xx,cc,**kwargs):
    x=xx[0].copy();ctrl=dict(cc[0]);e,_=c.axes(ctrl["alpha_deg"])
    amp=max(0.,float(e@m.q0));x[:6]=0.;x[6:8]=amp*e-m.q0
    x[-1]=float(np.sign(x[-1])*.02) if double_well else 0.
    ctrl["active_zero"]=amp<=1e-10
    h=np.ones(9);h[-1]=(12*x[-1]**2-.0016) if double_well else 1.
    a=dict(controls=ctrl,native_stationarity_pass=True,stable_computed_tangent=bool(h[-1]>0),
        critical_tangent_inertia=dict(negative=int(h[-1]<0),near_zero=0),hessian_quadrature_identity="toyquad")
    return [x],[raw(m,x,ctrl,False)],[a],[sparse.diags(h,format="csc")]


def must_fail(call,phrase):
    try:
        call()
    except ValueError as err:
        assert phrase in str(err),str(err)
    else:
        raise AssertionError("Expected rejection: "+phrase)


def main():
    global double_well
    c.FreeShell=Model;c.NativeQuadrature=Quad;c.readback_many=read;c.polish_many=polish
    c.provenance=lambda par,cache:dict(run_id="toy-run",source_commit="toy-source",script_sha256={},
                                       input_sha256={},parameter_sha256={"config":c.sha(par)})
    mesh=dict(name="toy",order=1,frame="polar_caps",n_meridian=8,n_angular=8)
    cfg=dict(cases=[dict(id="H150-h060",size="H150",h_mm=.6)],levels=[mesh],native_quadrature={"toy":1})
    with TemporaryDirectory() as tmp:
        root=Path(tmp);par=root/"cfg.json";par.write_text(json.dumps(cfg))
        args=SimpleNamespace(cache=root,parameters=par,out=root/"out",states=root/"states",case="H150-h060",level="toy",
            compact_predictor=False,energy_tie_J=1e-12,native_newton_after=2,step=30.,min_step=15.,
            window=[],direction="cycle",end_angle=None,refine_jump_fraction=None,start_receipt=None,start_states=None,
            start_index=0,max_new_steps=3,peak_search=False,max_seconds=None,expect_fingerprint=None)
        c.run(args)
        checkpoint=next(args.out.glob("*_checkpoint.json"));old=json.loads(checkpoint.read_text())
        assert len(old["steps"])==3
        args.max_new_steps=None;c.run(args);full=json.loads(checkpoint.read_text())
        assert full["status"]=="complete_native_predecessor_sequence" and full["steps"][:3]==old["steps"]
        assert not any(k["record"]["native_polish"]["final_peak_search"] for k in full["steps"])
        pairs=[(k["branch"],k["record"]["alpha_deg"]) for k in full["steps"]]
        assert ("forward",45.) in pairs and ("reverse",135.) in pairs
        i=next(i for i,k in enumerate(full["steps"]) if k["record"]["turnaround_alias"])
        assert full["steps"][i]["record"]["state"]==full["steps"][i-1]["record"]["state"]
        for i,k in enumerate(full["steps"]):
            r=k["record"]
            assert abs(r["C_mm"]-max(0.,np.cos(2*np.deg2rad(r["alpha_deg"]))))<1e-12
            if i:
                assert r["parent_native_state_sha256"]==full["steps"][i-1]["record"]["state"]["sha256"]
        assert c.segment(30.,45.,7.5,[(33.75,41.25,3.75)])==[33.75,37.5,41.25,45.]
        source=next(args.out.glob("*_forward.json"));doc=json.loads(source.read_text())
        seed_i=next(i for i,r in enumerate(doc["records"]) if r["alpha_deg"]==30.)
        args.out=root/"window";args.start_receipt=source;args.start_index=seed_i;args.start_states=args.states
        args.states=root/"window_states";args.direction="reverse";args.end_angle=15.;args.step=7.5;args.min_step=3.75
        args.peak_search=True;args.max_seconds=1e-9;c.run(args)
        win_file=next(args.out.glob("*_checkpoint.json"))
        assert json.loads(win_file.read_text())["status"]=="paused_at_complete_native_step_wallclock"
        args.max_seconds=None;c.run(args);win=json.loads(win_file.read_text())
        assert [k["record"]["alpha_deg"] for k in win["steps"]]==[30.,22.5,15.]
        assert all(k["record"]["native_polish"]["final_peak_search"] for k in win["steps"])
        assert win["steps"][0]["record"]["state"]["sha256"]==doc["records"][seed_i]["state"]["sha256"]
        win["steps"][-1]["record"]["torque_Nmm"]+=.1;win_file.write_text(json.dumps(win))
        must_fail(lambda:c.run(args),"step metadata")
        engine=c.NativeCycle(Model(),root,cfg);double_well=True
        winner,pool,stage=engine.step(np.zeros(9),0.)
        assert winner is not None and stage["multiple_distinct_stable_candidates"]
        assert sorted(q["x"][-1] for q in pool)==[-.02,0.,.02]
        assert {q["sign"] for q in stage["negative_mode_event"]["probes"] if q["feasible_native_descent"]}=={-1,1}
        bundle=root/"segment"/"bundle"
        env=dict(CYCLE_CASE="H150-h060",CYCLE_LEVEL="toy",CYCLE_STEP="7.5",CYCLE_OPTIONS="{}",
                 RESUME_ID="",SOURCE_REF="",GITHUB_SHA="1"*40,GITHUB_RUN_ID="901",GITHUB_ENV="")
        with patch.dict(os.environ,env):
            segment.prepare(bundle)
            from amplitude_exact_axes_bridge_c813950b import prepare_witness
            import amplitude_restore_cap_axes_c813950b as cap_restore
            from amplitude_native_quadrature import NativeQuadrature
            from q151_ritz import L,R
            geo=SimpleNamespace(R=R,data=dict(knots=np.linspace(0.,L,7),lift_width=.018))
            rule=dict(angular_rule="cell_gauss",angular_cells=64,angular_order=4,radial_common_n=48,peak_n_angle=512)
            grid=NativeQuadrature(geo,4,256,rule)
            meta=grid.metadata()
            prepare_witness(grid,meta,bundle/"quadrature",cap_restore)
            entry=c.save_state(bundle/"states","w",np.zeros(9))
            r=dict(state=entry,solver_state_before_native_polish=entry,accepted_step=True,
                   native_readback=dict(state_sha256=entry["sha256"],native_quadrature=meta,
                                        native_quadrature_identity=meta["integration_sha256"]),
                   native_polish=dict(state_sha256=entry["sha256"],hessian_quadrature_identity=meta["integration_sha256"]))
            val=dict(fingerprint="verified-toy",status="paused_at_complete_native_step_count",steps=[c.stamp_step("forward",r,None)])
            (bundle/"out"/"test_checkpoint.json").write_text(json.dumps(val));segment.finish(bundle)
            os.environ.update(RESUME_ID="901",GITHUB_RUN_ID="902",GITHUB_SHA="2"*40);segment.prepare(bundle)
            req=json.loads((bundle.parent/"segment_request.json").read_text())
            assert req["numerical_source"]=="1"*40 and req["prior_accepted"]==1
            assert "--expect-fingerprint" in segment.command(bundle,root,root)
            os.environ["SOURCE_REF"]="3"*40;must_fail(lambda:segment.prepare(bundle),"different numerical revision")
            os.environ["SOURCE_REF"]="";(bundle/"states"/entry["file"]).write_bytes(b"invalid")
            must_fail(lambda:segment.prepare(bundle),"file hashes")
    print("PASS native parent chain, turnaround, active cone, two native descent branches, local restart, wall-clock, archive source/field hashes")


if __name__=="__main__":
    main()
