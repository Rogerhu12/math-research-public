"""Solve the independently frozen R130 meridian/prefix against the actual R130 finite DN."""
import argparse
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
sys.path.insert(0, str(SCRIPTS/"resume_605683e0/q20"))
from resume import COUPLING, COUPLER_HASH, FIXED, TERMINAL, digest, matching_node_path, once, read, verified, write
from couple_spatial import worker_for
from physical_worker import PREFIX, materialize


def native_port(worker, config, seed, env, work, port_shape):
    out=work/"actual-first-DN.jsonl.gz"
    with gzip.open(out,"wt") as saved, subprocess.Popen(["node",worker,config],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=env) as proc:
        proc.stdin.write(json.dumps(dict(height=seed["H"],jacobian=True,audit=True))+"\n")
        proc.stdin.close()
        ready=json.loads(proc.stdout.readline());saved.write(json.dumps(ready)+"\n")
        if ready.get("event")!="ready":raise ValueError("Physical tail startup failed")
        r=json.loads(proc.stdout.readline());saved.write(json.dumps(r)+"\n")
        if proc.wait()!=0:raise RuntimeError("Actual nonlinear worker failed")
    if not (r.get("converged") and r["residual"]==seed["normalizedResidual"] and r["physicalSpans"]==seed["depth"]
            and r["audit"] and len(r["heightJetJacobian"])==74*24):
        raise ValueError("Missing complete finite nonlinear DN, true first residual, or metric audit")
    parameters={key:ready["parameters"][key] for key in port_shape["parameters"]}
    parameters["constructor"]=ready["parameters"]["constructor"]
    cut={key:ready["cut"][key] for key in ("radius","backgroundSlope","backgroundSecond","E","Ep")}
    if parameters["constructor"]!="cone_605683e0_v1" or cut["backgroundSecond"]!=0 or cut["Ep"]!=0:
        raise ValueError("Different tail physically materialized at the cut")
    port=dict(scope="R130 finite physical DN on its own spatial domain and restricted inner Robin condition.",
              parameters=parameters,cut=cut,modes=list(range(2,49,2)),linearSlope=ready["linearSlope"],
              spatial_depth=seed["depth"],full_depth=1152,preflight_sha256=digest(out))
    write(work/"physical-port.json",port)
    write(work/"preflight-summary.json",dict(depth=seed["depth"],full_depth=1152,norm=r["residual"],
          linearSlope=port["linearSlope"],audit=r["audit"],cut=cut,jets=r["jets"],
          jacobian_entries=len(r["heightJetJacobian"]),packet_sha256=digest(out),source_sha256=env["Q20_SPATIAL_SHA"]))


def make_runner(path):
    old=COUPLING/"couple_smallcut.py"
    if digest(old)!=COUPLER_HASH:raise ValueError("Different nonlinear prefix driver")
    code=old.read_text()
    code=once(code,"short.install()", "import recut_prefix\n        recut_prefix.install(short)")
    code=once(code,"x,y,par=obj.restart(a.restart)", """height=json.loads(Path(os.environ['Q20_FULL_HEIGHT']).read_text())
    x,y,par,warm=recut_prefix.warm(obj,a.restart,Path(os.environ['CONE_TENSOR']),Path(os.environ['CONE_CAUCHY']),height,a.nodes)
    (a.out/'physical-warm.json').write_text(json.dumps(warm,indent=2)+'\\n')
    print(json.dumps(dict(event='true_recut_warm',**warm)),flush=True)
    if os.environ.get('CONE_WARM_ONLY')=='1':return""")
    code=once(code,"target=H*scale if a.warmup_kind=='full-vector' else H*scale**np.arange(1,obj.M+1)",
              "assert scale==1 and a.warmup_kind=='full-vector'\n            target=np.asarray(height)")
    code=once(code,"result=tail.solve(target,jacobian=False,audit=False)","result=tail.solve(target,jacobian=True,audit=True)")
    code=once(code,"tail=client.WeightedTailPort", """original_client_solve=client.WeightedTailPort.solve
        def observed_solve(self,*args,**kwargs):
            before=self.calls
            try:return original_client_solve(self,*args,**kwargs)
            finally:
                if self.calls>before:
                    name='response_'+str(self.calls).zfill(4)+'.json.gz'
                    if (a.out/name).exists():print(json.dumps(dict(event='recut_dn_packet',file=name,call=self.calls,sha256=sha(a.out/name))),flush=True)
        client.WeightedTailPort.solve=observed_solve
        tail=client.WeightedTailPort""")
    code=once(code,"coupling.solve_bvp=lambda *args,**kwargs:original_solve_bvp(*args,**{**kwargs,'verbose':a.inner_verbose})",
              """inner_count=0
    def observed_bvp(*args,**kwargs):
        nonlocal inner_count
        z=original_solve_bvp(*args,**{**kwargs,'verbose':a.inner_verbose})
        inner_count+=1
        name=f'inner-{inner_count:04d}.npz'
        np.savez_compressed(a.out/name,x=z.x,y=z.y,p=z.p,rms=z.rms_residuals,success=z.success)
        print(json.dumps(dict(event='recut_inner_return',file=name,success=bool(z.success),sha256=sha(a.out/name))),flush=True)
        return z
    coupling.solve_bvp=observed_bvp""")
    path.write_text(code);compile(code,str(path),"exec")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("repo","archive","transport","tensor","cauchy","work","recovered"):
        p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--stage",choices=["dn","couple","warm"],required=True)
    a=p.parse_args()
    repo,archive,transport,tensor,report,work,recovered=[getattr(a,k).resolve() for k in ("repo","archive","transport","tensor","cauchy","work","recovered")]
    summary,_=verified(archive);seedfile=transport/"seed.json.gz";row=read(transport/"return.json");cfg=read(transport/"config.json")
    cp=read(seedfile);H=read(transport/"H.json");receipt=read(transport/"source.json")
    if not (row["sha256"]==digest(seedfile) and row["depth"]==cp["depth"] and cp["full_depth"]==1152
            and cp["source_height_scale"]==1 and len(cp["states"])==cp["depth"]+1
            and all(len(v)==48 for v in cp["states"]) and cp["H"]==H and cp["normalizedResidual"]==row["normalizedResidual"]<1e-9
            and receipt["tensor_sha256"]==digest(tensor) and receipt["fixed_sha256"]==digest(archive/FIXED)
            and receipt["config_sha256"]==digest(transport/"config.json") and receipt["H_json_sha256"]==digest(transport/"H.json")):
        raise ValueError("Different signed complete physical state")
    port_report=read(report)
    if port_report["sections"]["0p24"]["worker_H"]!=H:raise ValueError("Original cone port and transported height differ")
    if work.is_relative_to(repo) or work.is_relative_to(archive):raise ValueError("Independent output required")
    work.mkdir(parents=True,exist_ok=True)
    source=recovered/"bundle/topics/visible-flexible-closed-surface";comp=recovered/"bundle/topics/visible-flex-larger-amplitude/computations"
    scripts=source/"scripts";port_shape=read(comp/"numerical-m2-tail-smallcut-30-port32-r2048.json")
    old=read(archive/TERMINAL)
    materialize(scripts,transport/"config.json",work/"rematerialized",[.24])
    if read(work/"rematerialized/config-0p24.json")!=cfg or digest(scripts/(PREFIX+"weighted.mjs"))!=receipt["weighted_sha256"] or digest(scripts/(PREFIX+"base.mjs"))!=receipt["base_sha256"]:
        raise ValueError("Native constructor or frozen physical metric changed")
    worker=worker_for(source)
    if "await import('./q20-metric-384.mjs')" not in (scripts/"q20-local-coupled-core.mjs").read_text():
        raise ValueError("The physical audit must use the original 384 angular nodes")
    code=once(worker.read_text(),"./closing_weighted_tail.mjs","./"+PREFIX+"weighted.mjs")
    worker=scripts/(PREFIX+"coupled-worker.mjs");worker.write_text(code)
    subprocess.run(["node","--check",worker],check=True)
    cfg.update(initialCheckpoint=str(seedfile),maxIterations=32)
    physical=work/"config.json";write(physical,cfg)
    workenv=work/("native-"+a.stage);workenv.mkdir()
    root=source/"repro/source-root";gate=workenv/"first-FJ.json"
    env=dict(os.environ,PATH=matching_node_path(workenv,old["response"]["checkpoint"]["parameters"]),
             Q20_LITERAL_GATE=str(gate),Q20_FULL_HEIGHT=str(transport/"H.json"),Q20_SPATIAL_DEPTH=str(cp["depth"]),
             Q20_SPATIAL_SHA=digest(seedfile),VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="tangent",
             CONE_TENSOR=str(tensor),CONE_CAUCHY=str(report),PYTHONPATH=str(HERE)+os.pathsep+os.environ.get("PYTHONPATH",""))
    if a.stage=="dn":
        native_port(worker,physical,cp,env,work,port_shape)
        if not gate.exists():raise ValueError("Missing literal full F/J gate")
        print((work/"preflight-summary.json").read_text(),flush=True);return
    port=work/"physical-port.json"
    if not port.exists() or not (work/"native-dn/first-FJ.json").exists():
        raise ValueError("Missing actual native DN prior to coupling")
    fixed=read(archive/FIXED);profile=dict(fixed["frozen_profile"],prefix_bridge=dict(kind="cone_605683e0_v1",curvature=4.))
    write(work/"profile.json",profile);write(work/"chart.json",fixed["chart"])
    runner=work/"couple-prefix.py";make_runner(runner)
    actual=work/("actual" if a.stage=="couple" else "warm")
    env["CONE_WARM_ONLY"]="1" if a.stage=="warm" else "0"
    cmd=[sys.executable,"-u",runner,"--source-topic",source,"--prefix-driver",comp/"numerical-m2-prefix.py",
         "--coupler-source",COUPLING/"db6f-prefix-coupled.py","--worker",worker,"--profile",work/"profile.json","--chart",work/"chart.json",
         "--port",port,"--tail-config",physical,"--restart",archive/FIXED,"--out",actual,"--fixed"]
    for k in ("amplitude","warp_reference","modes","angular","audit_angular","nodes","max_nodes","tol","bc_tol","physical_bc_tol","inner_verbose","node_heap"):
        cmd.extend(["--"+k.replace("_","-"),str(161 if k=="nodes" else summary["arguments"][k])])
    cmd.extend(["--warmup-kind","full-vector","--warmup-scales","1"])
    subprocess.run(cmd,env=env,check=True)
    if a.stage=="warm":return
    s=read(actual/"summary.json");seam=s.get("tail_seam") or {}
    if not (gate.exists() and s.get("solver_success") and s.get("frozen_profile")==profile and seam.get("tail_converged")):
        raise SystemExit(2)
    r=read(actual/seam["tail_record"])["response"]
    if not (r["physicalSpans"]==cp["depth"] and r["converged"] and r["residual"]<1e-9 and r["audit"] and len(r["heightJetJacobian"])==74*24):
        raise ValueError("Missing actual terminal DN or physical audit")
    write(work/"return.json",dict(depth=cp["depth"],full_depth=1152,source_sha256=digest(seedfile),prefix_sha256=digest(actual/"prefix.json.gz"),
                                  physical_profile=profile,outer=s["actual_outer_checks"],seam=seam,tail_sha256=digest(actual/seam["tail_record"])))


if __name__=="__main__":main()
