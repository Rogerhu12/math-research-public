"""Check the segment work budget on an existing archive and on the analytic native-cycle fixture."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch


def read(path):
    return json.loads(path.read_bytes())


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def toy_prefix(root, frozen):
    sys.path.insert(0, str(frozen/"scripts"))
    import check_amplitude_native_cycle_c813950b as toy
    c = toy.c
    par=root/"toy.json"
    cfg={"cases":[{"id":"H150-h060","size":"H150","h_mm":.6}],
         "levels":[{"name":"toy","order":1,"frame":"polar_caps","n_meridian":8,"n_angular":8}],
         "native_quadrature":{"toy":1}}
    par.write_text(json.dumps(cfg))
    args=SimpleNamespace(cache=root, parameters=par, case="H150-h060", level="toy", compact_predictor=False,
        energy_tie_J=1e-12, native_newton_after=2, step=30., min_step=15., window=[], direction="cycle",
        end_angle=None, refine_jump_fraction=None, start_receipt=None, start_states=None, start_index=0,
        peak_search=False, max_seconds=15000, expect_fingerprint=None)
    def origin(par,cache):
        return dict(run_id="budget-test",source_commit="frozen-fixture",script_sha256={},
                    input_sha256={},parameter_sha256={"config":c.sha(par)})
    def run(label, limit):
        args.max_new_steps=limit;args.out=root/label/"out";args.states=root/label/"states"
        c.run(args)
        return read(next(args.out.glob("*_checkpoint.json")))
    with patch.multiple(c,FreeShell=toy.Model,NativeQuadrature=toy.Quad,readback_many=toy.read,
                        polish_many=toy.polish,provenance=origin), patch.object(c.time,"monotonic",return_value=73.):
        first=run("split",10); extended=run("split",40); single=run("single",40)
    assert len(first["steps"])==10 and first["status"]=="paused_at_complete_native_step_count"
    assert extended["status"]==single["status"]=="complete_native_predecessor_sequence"
    assert len(single["steps"])>10 and single["steps"][:10]==first["steps"]
    assert single["steps"]==extended["steps"] and single["events"]==extended["events"]
    assert first["fingerprint"]==extended["fingerprint"]==single["fingerprint"]
    return {"budget_10_prefix_entries":len(first["steps"]), "all_entries":len(single["steps"]),
            "fingerprint":single["fingerprint"], "last_entry_sha256":single["steps"][-1]["entry_sha256"]}


def real_archive(root,project,controller,guard,archive,meta,request):
    base=read(request)
    commands=[]; info=[]
    for work,limit in (("default",None),("expanded",40)):
        opts=dict(base);opts.pop("max_new_steps_per_segment",None)
        if limit is not None:
            opts["max_new_steps_per_segment"]=limit
        dest=root/work;dest.mkdir()
        path=dest/"request.json";path.write_text(json.dumps(opts))
        bundle=dest/"bundle"
        verdict=guard.verify_extract(archive,meta,opts,project,bundle)
        parent_files=controller.files(bundle)
        env=dict(TASK=str(project),Q151_LAUNCH_PARAMETER_PATH=str(path),GITHUB_ENV="",
             SOURCE_REF=opts["source_ref"],RESUME_ID=str(opts["resume_run_id"]),CYCLE_CASE=opts["case_id"],
             CYCLE_LEVEL=opts["level"],CYCLE_STEP=str(opts["step_deg"]),CYCLE_OPTIONS=json.dumps(opts["options"]))
        with patch.dict(os.environ,env):
            controller.prepare(bundle)
            command=controller.command(bundle,project,root/"cache")
        origin=dest/"phase-parent" if base.get("phase_migration_path") else bundle
        assert controller.files(origin)==parent_files
        assert controller.sha(origin/"segment.json")==verdict["segment_sha256"]
        record=read(dest/"segment_request.json")
        assert record.pop("max_new_steps_per_segment",10)==(limit or 10)
        info.append(record);commands.append([k.replace(str(dest)+"/","@/") for k in command])
    i=commands[0].index("--max-new-steps")+1
    assert commands[0][i]=="10" and commands[1][i]=="40"
    assert [j for j,(a,b) in enumerate(zip(*commands)) if a!=b]==[i] and len(commands[0])==len(commands[1])
    assert info[0]==info[1] and commands[0][commands[0].index("--max-seconds")+1]=="15000"
    return dict(parent_artifact_id=base["parent_artifact_id"],source=base["source_ref"],
                segment_sha256=verdict["segment_sha256"],verified_members=verdict["verified_members"],
                parent_fingerprint=info[0]["parent_fingerprint"], last_entry_sha256=verdict["last_entry_sha256"],
                accepted_entries=verdict["accepted_entries"], only_changed_argument="--max-new-steps 10 -> 40",
                complete_step_budget_seconds=15000)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("project","frozen","parent-zip","artifact-metadata","request","out"):
        p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args()
    project=a.project.resolve()
    controller=load("work_controller",project/"scripts/amplitude_cycle_segment_c813950b.py")
    guard=load("archive_guard",project/"scripts/amplitude_cycle_parent_artifact_c813950b.py")
    meta=read(a.artifact_metadata);meta=meta.get("artifact",meta)
    with TemporaryDirectory() as temp:
        root=Path(temp)
        result={"status":"passed","real_archive":real_archive(root,project,controller,guard,a.parent_zip,meta,a.request),
                "toy_prefix":toy_prefix(root,a.frozen.resolve()),"physical_equilibria_computed":0}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
