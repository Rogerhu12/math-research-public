"""Run the F90 fixed-field self-test, independent returned-case figures and budgeted source-span readback."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parents[1]
READER = BASE / "scripts/amplitude_feasible_source_spans_4f20805d.py"
PLOT = BASE / "scripts/free_paths_returned_small_plots_4f20805d.py"
LEVELS = ("G3-n128", "G5-n128")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def report(path, data):
    tmp = path.with_suffix(".pending")
    with tmp.open("w") as output:
        json.dump(data, output, indent=2, allow_nan=False)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())
    tmp.replace(path)


def progress(folder):
    from amplitude_feasible_source_spans_4f20805d import empty, receipt, sealed
    levels = {}
    for name in LEVELS:
        root = folder / name
        info = {"published_blocks": 0, "all_blocks": None, "complete": False}
        if (root/"identity.json").exists():
            ident, identity = receipt(root/"identity.json")
            if ident["level"]!=name:
                raise ValueError("Unexpected rule identity")
            info.update(all_blocks=ident["all_blocks"], identity_sha256=identity)
            shape=empty(25,len(ident["common"]["t"]))
            _,last,parent=sealed(root,identity,ident["all_blocks"],ident["seal_each"],shape)
            info.update(published_blocks=last, last_prefix_sha256=parent)
            if (root/"complete.json").exists():
                final, digest = receipt(root/"complete.json")
                if (info["published_blocks"]!=info["all_blocks"] or final["terminal_prefix"]!=parent
                        or final["identity"]!=identity):
                    raise ValueError("Incomplete source-span terminal receipt")
                info.update(complete=True, complete_sha256=digest)
        levels[name] = info
    comparison = folder/f"compare-{LEVELS[0]}-{LEVELS[1]}.json"
    comparison_sha = None
    if comparison.exists():
        comp, comparison_sha = receipt(comparison)
        if (not all(levels[k]["complete"] for k in LEVELS) or (comp["coarse"],comp["fine"])!=LEVELS
                or comp["sealed_prefix_sha256"]!=[levels[k]["last_prefix_sha256"] for k in LEVELS]):
            raise ValueError("Comparison does not match the two published terminal prefixes")
    return {"levels":levels, "radial_comparison_sha256":comparison_sha}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("cache","grid-dir","out"):
        parser.add_argument("--"+name, type=Path, required=True)
    source=parser.add_mutually_exclusive_group()
    source.add_argument("--resume-archive", type=Path)
    source.add_argument("--resume-artifact-id", type=int)
    parser.add_argument("--resume-archive-sha256")
    args=parser.parse_args()
    if bool(args.resume_archive is not None or args.resume_artifact_id is not None) != bool(args.resume_archive_sha256):
        parser.error("A resume source and its official ZIP SHA-256 must be supplied together")
    args.out.mkdir(parents=True,exist_ok=True)
    folder=args.out/"F90_source_span_blocks"
    stages=args.out/"F90_source_span_five_figures_status_4f20805d.json"
    state={"physical_equilibrium_solves":0,"requested_rules":list(LEVELS),"minutes":245,
           "self_test":"pending","figures":"pending","fixed_readback":"pending",
           "angular_levels_requested":[],"physical_path_convergence_accepted":False}
    report(stages,state)
    env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
    def run(script, argv):
        return subprocess.run([sys.executable,str(script),*map(str,argv)],cwd=BASE,env=env).returncode
    state["self_test"]="running"
    report(stages,state)
    test_rc=run(READER,["--self-test"])
    state.update(self_test="passed" if test_rc==0 else "failed",self_test_returncode=test_rc,figures="running")
    report(stages,state)
    plot_dir=args.out/"returned_figures"
    plot_rc=run(PLOT,["--energy","H150-h080","--out",plot_dir])
    state.update(figures_returncode=plot_rc,figures="complete" if plot_rc==0 else "failed")
    plot_receipt=plot_dir/"q151_returned_small_tables_plot_receipt_4f20805d.json"
    if plot_rc==0:
        try:
            figures=json.loads(plot_receipt.read_bytes())
            if len(figures["files"])!=2 or any(sha(plot_dir/n)!=v["sha256"] for n,v in figures["files"].items()):
                raise ValueError("Incomplete returned figure hashes")
            state["figure_receipt_sha256"]=sha(plot_receipt)
        except (OSError, ValueError, KeyError) as exc:
            state.update(figures="invalid_figure_receipt",figures_error=str(exc))
            plot_rc=1
    if test_rc:
        state["fixed_readback"]="skipped_failed_self_test"
        report(stages,state)
        return 1
    state["fixed_readback"]="running"
    report(stages,state)
    argv=["--levels",",".join(LEVELS),"--minutes","245","--cache",args.cache,
          "--grid-dir",args.grid_dir,"--work",folder]
    if args.resume_archive_sha256:
        option,value=(("--resume-archive",args.resume_archive) if args.resume_archive is not None else
                      ("--resume-artifact-id",args.resume_artifact_id))
        argv.extend([option,value,"--resume-archive-sha256",args.resume_archive_sha256])
    rc=run(READER,argv)
    state["fixed_readback_returncode"]=rc
    try:
        state["progress"]=progress(folder)
        done=bool(state["progress"]["radial_comparison_sha256"])
        state["fixed_readback"]="failed" if rc else "both_rules_complete" if done else "partial_needs_resume"
    except (ValueError,KeyError,OSError,ImportError) as exc:
        state.update(fixed_readback="invalid_progress_receipt",progress_error=str(exc))
        rc=1
        done=False
    report(stages,state)
    if rc or plot_rc:
        return 1
    return 0 if done else 75


if __name__=="__main__":
    sys.exit(main())
