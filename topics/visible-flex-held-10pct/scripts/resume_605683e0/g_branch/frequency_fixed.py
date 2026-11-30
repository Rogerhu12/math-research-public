"""Solve a higher-frequency fixed-metric gauge problem from an accepted full design DN return."""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
FAMILY = SCRIPTS / "resume_f9f458c8_gauge"
TARGET = 1422 / 10000
PORT_DIGESTS = {
    48: "4d61825a57e16c090353c56bfcce4b149cdbafb562d34b79e02d84b2c15ea65d",
    64: "2df63b001ea1a48e9bade209d1a4662f1fa600c1ef71d3148d724bf7a21f3d81",
}


def load(path):
    return json.loads(Path(path).read_text())


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")


def refine_config(original, modes):
    old = original["modes"]
    if not old < modes <= 64 or modes not in PORT_DIGESTS or original["spacing"] != 3:
        raise ValueError("Use a strictly higher M48 or M64 target within the original ABI")
    n = original["quadrature"]
    if type(n) is not int or n <= 12*old or n & (n-1):
        raise ValueError("Invalid lower-mode quadrature")
    while n <= 12*modes:
        n *= 2
    return dict(original, modes=modes, quadrature=n)


def checked_port(original, target, cfgfile):
    old, new, cfg = load(original), load(target), load(cfgfile)
    modes = cfg["modes"]
    parent_modes = len(old["modes"])
    if (old["parameters"] != new["parameters"] or old["cut"] != new["cut"]
            or new["source"]["config_sha256"] != digest(cfgfile)
            or new["modes"] != [3*j for j in range(1,modes+1)]
            or len(new["linearSlope"]) != modes or not all(map(math.isfinite,new["linearSlope"]))
            or new["modes"][:parent_modes] != old["modes"]
            or new["linearSlope"][:parent_modes] != old["linearSlope"]):
        raise ValueError("The complete new port must preserve the physical target and every retained slope")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--family", choices=("slow36","mixed15"), required=True)
    for key in ("work","coupling-summary","outdir","returned-port"):
        cli.add_argument("--"+key, type=Path,required=True)
    cli.add_argument("--modes", type=int,choices=(48,64),required=True)
    cli.add_argument("--tol", type=float,required=True)
    cli.add_argument("--radial-refine", type=int,default=2)
    cli.add_argument("--max-nodes", type=int)
    args = cli.parse_args()
    work,summary_path,out = [p.resolve() for p in (args.work,args.coupling_summary,args.outdir)]
    if work.is_relative_to(REPO) or not all(p.is_relative_to(work) for p in (summary_path,out)):
        raise ValueError("Use the original external design work tree")
    sys.path.insert(0,str(FAMILY))
    import continue_plain_actual_dn as design
    design.TARGET = TARGET
    import first_fixed_actual as fixed
    fixed.TARGET = TARGET
    for name,wanted in fixed.PINS.items():
        if digest(fixed.ANALYTIC/name) != wanted:
            raise ValueError("Pinned full fixed solver changed: "+name)
    summary = load(summary_path)
    result = summary["result"]
    runpath = fixed.model.checked(dict(path=result["run"],sha256=result["run_sha256"]))
    ctx = fixed.anchor(runpath,repo=REPO,coupling_summary=summary_path)
    run = ctx["record"]
    profile = (SCRIPTS/"geometry_f9f458c8_cap_slow36_profile.json" if args.family=="slow36"
               else FAMILY/"mixed15-profile.json")
    receipt = summary["slow36_input" if args.family=="slow36" else "fixed_mixed15_input"]
    claimed = receipt["profile" if args.family=="slow36" else "actual_profile"]
    if (fixed.model.checked(claimed) != profile or run["physical_profile"] != load(profile)
            or run["core_settings"]["gauge_design"] != TARGET or receipt["target_gauge"] != TARGET):
        raise ValueError("The true design DN does not belong to the supplied family and physical profile")
    original = load(fixed.model.checked(ctx["base_tail_settings"]))
    parent_runtime = load(fixed.model.checked(ctx["tail_settings"]))
    native = load(fixed.model.checked(summary["native"]["manifest"]))
    full_packet = fixed.model.checked(ctx["final_packet"])
    original_port = fixed.model.checked(ctx["port"])
    chord = Path(native["original_source_topic"]).resolve(strict=True)
    executable = fixed.model.checked(native["native_files"]["executable"])
    gates = ctx["gates"]
    if ({k:v for k,v in parent_runtime.items() if k not in fixed.model.RUNTIME_CONFIG_KEYS} != original
            or original["modes"] != run["modes"] or not 0 < args.tol <= 1e-6 or args.tol >= gates["tol"]
            or args.radial_refine < 1 or not chord.is_relative_to(work)
            or load(original_port)["source"]["config_sha256"] != ctx["base_tail_settings"]["sha256"]):
        raise ValueError("Invalid lower baseline, radial tolerance, or original physical source")
    target = refine_config(original,args.modes)
    original_nodes = run["raw_return"]["nodes"]
    if args.max_nodes is not None and args.max_nodes < args.radial_refine*(original_nodes-1)+1:
        raise ValueError("The node budget must preserve all original nodes")
    if digest(args.returned_port) != PORT_DIGESTS[args.modes]:
        raise ValueError("The complete original target port must match the archived SHA")
    out.mkdir(parents=True,exist_ok=False)
    base_path,runtime_path = out/"higher-baseline.json",out/"higher-runtime.json"
    write(base_path,target)
    write(runtime_path,dict(target,initialCheckpoint=str(full_packet),traceFile=str(out/"native-trace.jsonl"),
                            chordMaxCorrections=3))
    new_port = out/"linear-port.json"
    shutil.copyfile(args.returned_port,new_port)
    if digest(new_port) != PORT_DIGESTS[args.modes]:
        raise ValueError("The archived target port did not transfer intact")
    checked_port(original_port,new_port,base_path)
    native_out = out/"native-source"
    installer = SCRIPTS/"resume_n4_tail/native_extended/prepare_recovered_native.py"
    subprocess.run([sys.executable,str(installer),"--source-topic",str(chord),"--dest",str(native_out),
                    "--native-cli",str(executable),"--modes",str(args.modes),"--spacing","3",
                    "--quadrature",str(target["quadrature"]),"--steps",str(target["steps"]),
                    "--workers",str(native["execution_provider"]["workers"])],check=True)
    upper = load(native_out/"native-manifest.json")
    if (upper["fixed_scope"] != dict(native["fixed_scope"],M=args.modes,quadrature=target["quadrature"])
            or upper["native_files"]["executable"] != native["native_files"]["executable"]):
        raise ValueError("The original full native kernel or expected numerical scope changed")
    with gzip.open(full_packet,"rt") as stream:
        parent_packet = json.load(stream)
    for name,wanted in parent_packet["source_sha256"].items():
        if digest(native_out/"scripts"/name) != wanted:
            raise ValueError("Original full-H worker source changed: "+name)
    owner = FAMILY/(args.family+"_actual.py")
    fixed_dir = out/"fixed-actual"
    command = [sys.executable,"-u",str(owner),"--repo",str(REPO),"--origin-repo",str(REPO),
               "--work",str(work),"--source-run",str(runpath),"--coupling-summary",str(summary_path),
               "--native-source",str(native_out),"--base-tail-config",str(base_path),"--tail-config",str(runtime_path),
               "--port",str(new_port),"--outdir",str(fixed_dir),"--modes",str(args.modes),
               "--angular",str(max(run["angular"],32*args.modes)),"--tol",str(args.tol),
               "--bc-tol",str(gates["bc_tol"]),"--physical-bc-tol",str(gates["physical_bc_tol"]),
               "--radial-refine",str(args.radial_refine),"--max-nodes",str(args.max_nodes or
               max(6500,(args.radial_refine+1)*original_nodes))]
    write(out/"frozen-input.json",dict(original_design=ctx["raw"],original_frozen_profile=run["frozen_profile"],
          original_final_packet=ctx["final_packet"],actual_finite_mean=ctx["mean_nodes"],modes=args.modes,
          native_manifest_sha256=digest(native_out/"native-manifest.json"),verified_port_sha256=digest(new_port),
          command=command))
    subprocess.run(command,check=True)
    got = load(fixed_dir/"run.json")
    if (got.get("finite_actual_dn_candidate_pass") is not True or got["modes"] != args.modes
            or got["fixed_problem"]["actual_anchor"] != fixed.model.ref(runpath)
            or got["fixed_problem"]["frozen_profile"] != run["frozen_profile"]
            or got["fixed_problem"]["physical_delta_is_solution_unknown"] is not False
            or got["mean_nodes"] != ctx["mean_nodes"] or not got["actual_outer_checks"]):
        raise ValueError("The original owner did not return a fully read-back frozen-metric solve")
    encoded = json.dumps(got["fixed_problem"],sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    write(out/"accepted-fixed.json",dict(checked_run=fixed.model.ref(fixed_dir/"run.json"),
          physical_sha256=got["physical_sha256"],raw=got["raw_return"]["sha256"],
          full_physical_H_packet_sha256=got["result"]["full_height_record_sha256"],
          frozen_problem_sha256=hashlib.sha256(encoded).hexdigest(),
          numerical_input_sha256=digest(out/"frozen-input.json"),complete_surface=False))


if __name__ == "__main__":
    main()
