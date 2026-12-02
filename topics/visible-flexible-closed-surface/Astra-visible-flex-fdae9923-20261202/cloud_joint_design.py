"""Design a new complete radial metric, then freeze it for true XYZ refinement.

Only source, parameters and scalar receipts are durable. Regenerable arrays and
logs remain in RUNNER_TEMP and are neither committed nor uploaded as artifacts.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

SOURCE_COMMIT = "4ceb0a5d2070bc7b3352780d797f506f4acaae02"
TOPIC = "topics/visible-flexible-closed-surface"
SOURCE = TOPIC + "/Astra-visible-flex-fdae9923-20261202/resonant-torus"
RULES = {"README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
         TOPIC + "/README.md": "0fcd0958b4c11d310601a8add083087d6c038b90"}

def git(repo, *args):
    last = None
    for attempt in range(6):
        last = subprocess.run(["git", "-C", str(repo), *args],
                              text=True, capture_output=True)
        if not last.returncode:
            return last.stdout.strip()
        if attempt < 5:
            time.sleep(min(30, 2**attempt))
    raise RuntimeError("Public git operation failed: " + last.stderr[-2000:])

def main(args):
    repo = args.checkout.resolve()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    last_pull = [0.]
    def sync_rules():
        previous = git(repo, "rev-parse", "HEAD")
        git(repo, "pull", "--rebase", "origin", "main")
        current = git(repo, "rev-parse", "HEAD")
        values = {p: git(repo, "rev-parse", "HEAD:" + p) for p in RULES}
        print(json.dumps(dict(actual_public_pull=current, previous=previous,
              utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
              rule_blobs=values, rules_unchanged=(values == RULES))), flush=True)
        if values != RULES:
            print(git(repo, "diff", SOURCE_COMMIT, current, "--", *RULES), flush=True)
            raise RuntimeError("Actual README change requires review before further calculation")
        token=os.environ.get("VF_SYNC_TOKEN","")
        private=Path(os.environ["RUNNER_TEMP"])/"fdae-private-rule-check"
        if token and (private/".git").exists():
            import base64
            header="Authorization: Basic "+base64.b64encode(("x-access-token:"+token).encode()).decode()
            def pg(*params):
                result=subprocess.run(["git","-C",str(private),"-c","http.extraHeader="+header,*params],
                                      capture_output=True,text=True)
                if result.returncode:raise RuntimeError("Private git operation failed; no command or secret printed")
                return result.stdout.strip()
            try:
                pg("pull","--rebase","origin","main")
                root=pg("rev-parse","HEAD:README.md")
                active="并行进行中（Astra-visible-flex-fdae9923-20261202 / 2026-12-02）" in (private/"QUEUE.md").read_text()
                print(json.dumps(dict(actual_private_pull=True,head=pg("rev-parse","HEAD"),
                    root_readme_blob=root,root_rule_unchanged=root=="ed9da425aff9f33396e31bb43abfdf086c20f3f7",
                    own_queue_still_active=active,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())),flush=True)
                if root!="ed9da425aff9f33396e31bb43abfdf086c20f3f7" or not active:
                    raise ArithmeticError("Private rules or queue changed")
            except ArithmeticError:
                raise
            except Exception:
                print(json.dumps(dict(actual_private_pull=False,reason="temporary git failure; retry at next sync")),flush=True)
        last_pull[0] = time.monotonic()
    sync_rules()
    # Sparse checkout does not alter the immutable scientific source selection.
    git(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", SOURCE_COMMIT)
    names = git(repo, "ls-tree", "--name-only", SOURCE_COMMIT + ":" + SOURCE).splitlines()
    src = work / "exact-geometry-work"
    opt = work / "resonant-nonlinear-work"
    src.mkdir(exist_ok=True)
    opt.mkdir(exist_ok=True)
    source_hashes = {}
    for name in names:
        if not name.endswith(".py"):
            continue
        data = subprocess.check_output(["git", "-C", str(repo), "show",
                                        SOURCE_COMMIT + ":" + SOURCE + "/" + name])
        for folder in (src, opt):
            (folder / name).write_bytes(data)
        source_hashes[name] = hashlib.sha256(data).hexdigest()
    event = os.environ["GITHUB_SHA"]
    joint_data = subprocess.check_output(["git", "-C", str(repo), "show",
        event + ":" + TOPIC + "/Astra-visible-flex-fdae9923-20261202/joint_metric_design.py"])
    compile(joint_data, "joint_metric_design.py", "exec")
    (opt / "joint_metric_design.py").write_bytes(joint_data)
    print(json.dumps(dict(joint_design_source_sha=hashlib.sha256(joint_data).hexdigest())),flush=True)
    env = os.environ.copy()
    env.update(PYTHONPATH=str(src) + os.pathsep + str(opt),
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", MALLOC_ARENA_MAX="2")
    env.pop("VF_PRIVATE_TOKEN", None)
    env.pop("VF_SYNC_TOKEN", None)
    if not os.environ.get("VF_FIXED_CPU_READY"):
        flags = Path("/proc/cpuinfo").read_text() if Path("/proc/cpuinfo").exists() else ""
        variants = [("native", {})]
        if "avx512f" in flags:
            variants += [("SkylakeX", {"OPENBLAS_CORETYPE":"SkylakeX"})]
        variants += [(name, {"OPENBLAS_CORETYPE":name})
                     for name in ("Haswell","Sandybridge","Nehalem","Prescott")]
        variants += [("glibc-no-fma", {"GLIBC_TUNABLES":"glibc.cpu.hwcaps=-FMA"}),
                     ("glibc-baseline", {"GLIBC_TUNABLES":"glibc.cpu.hwcaps=-AVX2,-FMA,-AVX"})]
        code = ("from finite_twojet import splines;from hashlib import sha256;"
                "print(sha256(splines(256).c.astype('<f8').tobytes()).hexdigest())")
        expected = "bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411"
        for label, settings in variants:
            trial_env = dict(env, **settings)
            trial = subprocess.run([sys.executable,"-c",code],cwd=src,
                                   env=trial_env,text=True,capture_output=True)
            lines = trial.stdout.strip().splitlines()
            actual = lines[-1] if lines else ""
            print(json.dumps(dict(fixed_reference_cpu_probe=label,
                  returncode=trial.returncode,coefficient_sha=actual,
                  matches_original_reference=(actual==expected))),flush=True)
            if trial.returncode==0 and actual==expected:
                trial_env["VF_FIXED_CPU_READY"]="1"
                if os.environ.get("VF_SYNC_TOKEN"):
                    trial_env["VF_SYNC_TOKEN"]=os.environ["VF_SYNC_TOKEN"]
                print(json.dumps(dict(selected_runtime=label,
                      original_reference_identity_verified=True)),flush=True)
                os.execvpe(sys.executable,[sys.executable,str(Path(__file__).resolve()),
                    "--checkout",str(repo),"--work",str(work)],trial_env)
        raise RuntimeError("Original fixed reference not regenerated on this runner; no foreign g is substituted")
    import numpy as np
    import scipy
    import mpmath
    print(json.dumps(dict(source_commit=SOURCE_COMMIT,
          source_hashes=source_hashes, python=sys.version,
          numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)), flush=True)
    def run(label, arguments, cwd=opt):
        log = work / (label + ".log")
        print(json.dumps(dict(start=label, command=list(map(str, arguments)))), flush=True)
        with log.open("w") as handle:
            child = subprocess.Popen([sys.executable, "-u", *map(str, arguments)],
                                     cwd=cwd, env=env, stdout=handle, stderr=subprocess.STDOUT)
            while child.poll() is None:
                if time.monotonic() - last_pull[0] >= 2400:
                    sync_rules()
                time.sleep(2)
        for line in log.read_text().splitlines():
            if line.startswith("{") or "digest" in line:
                try:
                    item = json.loads(line)
                except ValueError:
                    print(line, flush=True)
                    continue
                if "grids" in item:
                    item["peaks"] = {key: max(q[key] for q in item["grids"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if item["grids"] and all(key in q for q in item["grids"])}
                    del item["grids"]
                if "initial" in item and isinstance(item["initial"], list) and all(isinstance(q, dict) for q in item["initial"]):
                    item["initial_peaks"] = {key: max(q[key] for q in item["initial"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if all(key in q for q in item["initial"])}
                    del item["initial"]
                if "final" in item and isinstance(item["final"], list) and all(isinstance(q, dict) for q in item["final"]):
                    item["final_peaks"] = {key: max(q[key] for q in item["final"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if all(key in q for q in item["final"])}
                    del item["final"]
                print(json.dumps(dict(item, stage=label)), flush=True)
        print(json.dumps(dict(finished=label, returncode=child.returncode,
              log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())), flush=True)
        if child.returncode:
            print("\n".join(log.read_text().splitlines()[-30:]), flush=True)
            raise RuntimeError("Scientific subprocess failed: " + label)
    def snapshot(path):
        with np.load(path) as table:
            actual = hashlib.sha256(table["coeff"].astype("<f8").tobytes()).hexdigest()
        print(json.dumps(dict(physical_archive=path.name, coefficient_sha=actual,
              archive_sha=hashlib.sha256(path.read_bytes()).hexdigest(),
              inherited_old_certificates=False)), flush=True)
        return actual

    print(json.dumps(dict(fresh_physical_lineage=True,
          fixed_metric="original R9009 true integral target; evaluator order 768",
          old_2533_reach_inherited=False)), flush=True)
    np.show_runtime()
    run("fresh_four", [opt/"window_fixed_fit.py", "--source", src,
         "--output", "cloud-window01.npz", "--spans", 24, "--modes", 5,
         "--steps", 4, "--iterations", 160, "--small"])
    parent = opt/"cloud-window01-4.npz"
    parent_sha = snapshot(parent)

    # Refit the actual five position bands from THIS physical parent.
    # No old faf0 array or certificate is read or selected.
    sys.path[:0] = [str(src), str(opt)]
    from window_fixed_fit import WindowField, FixedReference
    from released_field_provider import ReleasedField
    from parabolic_ring_fit import fit_band
    from replay_five_parabolic_fields import CENTERS, INTERVALS
    original = WindowField(src)
    reference = FixedReference(original, 768)
    with np.load(parent) as table:
        raw = {k: table[k] for k in table.files}
    assert hashlib.sha256(raw["coeff"].astype("<f8").tobytes()).hexdigest() == parent_sha
    released = ReleasedField(original, raw, "n:.88/.966/.015")
    fields = []
    for i, (center, (left, right)) in enumerate(zip(CENTERS, INTERVALS)):
        if i == 3:
            band = fit_band(original, reference, released, center, left, right,
                            10, 72, 75, ((0,0), (3,0), (3,1)))
        else:
            band = fit_band(original, reference, released, center, left, right,
                            9, 84, 81, curvature_cuts=False)
            band["radial"], band["vertical"] = [x["coefficients"] for x in band.pop("terms")]
        fields.append(band)
    bands = src/"cloud-five-bands.json"
    bands.write_text(json.dumps(fields, indent=2)+"\n")
    band_sha = hashlib.sha256(bands.read_bytes()).hexdigest()
    print(json.dumps(dict(fresh_five_band_sha=band_sha, parent_sha=parent_sha,
          inherited_old_certificates=False)), flush=True)
    del original, reference, released, raw, fields
    import gc
    gc.collect()

    # Explicit new consumers retain physical identity guards. Their new required
    # arguments name the two fresh inputs; they do not relabel them as old inputs.
    def fresh_solver(name):
        text = (opt/name).read_text()
        old_parent = "=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'"
        old_bands = "=='faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f'"
        marker = "    p.add_argument('--source',type=Path,required=True);"
        assert text.count(old_parent) == text.count(old_bands) == text.count(marker) == 1
        text = text.replace(old_parent, "==args.expected_parent")
        text = text.replace(old_bands, "==args.expected_parabolic")
        text = text.replace(marker,
            "    p.add_argument('--expected-parent',required=True)\n"
            "    p.add_argument('--expected-parabolic',required=True)\n"+marker)
        text = "# Fresh physical lineage; fixed original metric, no inherited old certificate.\n"+text
        out = opt/("cloud_"+name)
        out.write_text(text)
        print(json.dumps(dict(fresh_solver=out.name,
              source_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
              patch="only two immutable-input selectors become required explicit SHA arguments")), flush=True)
        return out

    coarse = fresh_solver("window_released_contact_v2.py")
    fine = fresh_solver("window_released_refine_v3.py")
    common = ["--source",src,"--parent",parent,"--parabolic",bands,
              "--expected-parent",parent_sha,"--expected-parabolic",band_sha,
              "--minimal-contact","--curvature",7.75]
    def latest(prefix):
        items = list(opt.glob(prefix+"-*.npz"))
        if not items:
            return None
        selected = max(items, key=lambda p:int(p.stem.rsplit("-",1)[1]))
        snapshot(selected)
        return selected

    run("fresh_coarse_eight", [coarse,*common,"--output","cloud-coarse.npz",
         "--spans",48,"--modes",8,"--steps",8,"--contacts",48,
         "--active",600,"--trust",.00001])
    old = latest("cloud-coarse")
    resume = ["--resume",old] if old is not None else []
    run("fresh_nested_eight", [fine,*common,*resume,"--output","cloud-nested.npz",
         "--spans",96,"--modes",12,"--steps",8,"--contacts",60,
         "--active",1000,"--trust",.000008])
    refined = latest("cloud-nested")
    if refined is None:
        refined = old
    resume = ["--resume",refined] if refined is not None else []
    run("fresh_fixed_metric_continuation", [fine,*common,*resume,
         "--output","cloud-gram.npz","--spans",96,"--modes",12,
         "--steps",12,"--contacts",80,"--active",1200,
         "--trust",.000004,"--gram-only"])
    anchor = latest("cloud-gram")
    if anchor is None:
        raise RuntimeError("No actual accepted seed")
    joint = opt/"joint_metric_design.py"
    jcommon = ["--source",src,"--parent",parent,"--parabolic",bands,
               "--expected-parent",parent_sha,"--expected-parabolic",band_sha]
    print(json.dumps(dict(new_metric_design_starts=True,
          not_old_fixed_metric_descent=True,seed_sha=snapshot(anchor))),flush=True)
    design = opt/"joint-designed.npz"
    run("new_complete_metric_design", [joint,*jcommon,"--resume",anchor,
         "--output",design,"--spans",96,"--modes",12,"--steps",24,
         "--contacts",100,"--active",1800,"--trust",.000003,
         "--metric-spans",24,"--metric-trust",.0002,"--metric-limit",.03,
         "--curvature",7.75])
    fixed = opt/"joint-frozen.npz"
    run("frozen_complete_metric_same_space", [joint,*jcommon,"--resume",design,
         "--output",fixed,"--freeze-metric","--spans",96,"--modes",12,
         "--steps",8,"--contacts",120,"--active",2400,"--trust",.000002,
         "--metric-limit",.03,"--curvature",7.75])
    wide = opt/"joint-frozen-wide.npz"
    run("frozen_complete_metric_actual_space_refinement", [joint,*jcommon,
         "--resume",fixed,"--output",wide,"--freeze-metric","--extra-grid",
         "--spans",192,"--modes",24,"--steps",12,"--contacts",140,
         "--active",3400,"--trust",.0000007,"--metric-limit",.03,
         "--curvature",7.75])
    snapshot(wide)
    sync_rules()
    print(json.dumps(dict(planned_joint_and_fixed_refinement_completed=True,
          topic_complete=False, own_reach_proof_paid=False,
          retained_arrays="runner temporary only")), flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkout", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    main(parser.parse_args())
