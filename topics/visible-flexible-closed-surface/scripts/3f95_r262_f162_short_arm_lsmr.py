#!/usr/bin/env python3
"""Search actual nonaxisymmetric positions at the f162 shortened-arm metric."""
import argparse
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
TARGET = "62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5"
FIELD = "f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352"
COEFFICIENT = "5564ed20b06d856577d886676c6c5309ab1ab6515f27c41bced61f04443b2f85"
COMPLETE = "5725e8540481828f1d02a133f7005b02986370bf6e5ea36a0b7b02b9f2e3b418"
SEED_FAMILY = "5b82eafbc9fac5fe881197c55f3af1ab308c89a875a0f1f55b7cb73162de3478"
PREFIX = "3f95_short_toroidal_"
SCREEN = PREFIX + "return_screen.py"
SCREEN_SHA = "f12c6d9f20600911d780e9a8d898e8ab29f0b7962c1f03108073f220cc9a9dd5"
# These are proposal and final numerical acceptance modules. The actual frozen
# target constructor, its measured germs and the donor interpolation stay byte-identical.
RULES = {
    "peak_stress": ("8881d1f1f880cc90e05e637271b8706667277ae18e4836bfc868a87d2bbf8f02",
                    (("8.615", "9.41", 2), ("max(8.56,old[2]+1e-7)", "9.41", 1))),
    "full_metric_lsmr": ("694bc75c58e8d2fbeba995c878d5292c554f28d41589a7d5f8825d63173abe4b",
                         (("8.615", "9.41", 1),)),
    "chart_measure_six": ("fee9f031f1aa0ba4ff2dc7bc9e707bfa1a649d04673435f79698015758c0fe09",
                          (("8.615", "9.41", 3),)),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def emit(stage, **values):
    print(json.dumps(dict(stage=stage, **values), separators=(",", ":"), allow_nan=False), flush=True)


def install_observer(scripts):
    """Keep the original position/target program on disk and rescore its real jets."""
    expected = (scripts/SCREEN).resolve()
    if sha(expected) != SCREEN_SHA:
        raise ValueError("Different physical two-jet evaluator")
    old_loader = importlib.machinery.SourceFileLoader.exec_module
    count = [0]

    def attach(loader, obj):
        old_loader(loader, obj)
        if Path(loader.path).resolve() != expected:
            return
        original = obj.observe_field
        def mounted(ports, check, x, g, reach=None):
            obs = original(ports, check, x, g, .1062)
            v = obs["geometry_violations"]
            for key, value in (("curvature", obs["k"]/9.41-1),
                               ("initial_size", obs["norm"]/1.707571-1),
                               ("mixed_diameter", obs["mixed"]/3.634859-1),
                               ("upper_half_height", .348-obs["zmin"]),
                               ("normal_axis", .1062-obs["minimum_radius"])):
                v[key] = max(v[key], max(0., value)) if key == "normal_axis" else max(0., value)
            count[0] += 1
            return obs
        obj.observe_field = mounted
        obj.original_long_arm_observer = original
    importlib.machinery.SourceFileLoader.exec_module = attach
    return count


def fixture(scripts):
    import numpy as np
    calls = install_observer(scripts)
    parent = module(scripts/SCREEN)
    class Sample:
        t, u, shape = np.array([.5]), np.array([0.]), (1, 1)
        def jets(self, x, keys):
            return [self.data[k].reshape(1, 3) for k in keys]
    data = Sample()
    port = SimpleNamespace(length=1., center=.6)
    rows = []
    for k in (9., 9.45):
        values = ((.45, 0., .8), (0., 0., -1.), (0., .45, 0.),
                  (k, 0., 0.), (0., 0., 0.), (-.45, 0., 0.))
        data.data = dict(zip(parent.KEYS, map(np.asarray, values), strict=True))
        target = np.array([[1., .45**2]])
        old = parent.original_long_arm_observer(port, data, None, target, .115)
        new = parent.observe_field(port, data, None, target, .115)
        assert abs(new["k"]-k) < 1e-12 and old["gram"] == new["gram"]
        rows.append([old["geometry_violations"]["curvature"], max(new["geometry_violations"].values())])
    if not (calls[0] == 2 and rows[0][0] > 0 and rows[0][1] == 0 and rows[1][1] > 0):
        raise ArithmeticError(("The mounted observer failed on true physical two-jets", rows))
    emit("short_arm_actual_nonzero_jet_budget_fixture", metric=COMPLETE, values=rows)


def tree(src, dest):
    def link(a, b):
        try:
            os.link(a, b)
        except OSError:
            shutil.copy2(a, b)
    dest.mkdir(parents=True)
    for f in src.parent.iterdir():
        if f.name != "scripts":
            (dest.parent/f.name).symlink_to(f, target_is_directory=f.is_dir())
    for f in src.iterdir():
        if f.name == "__pycache__":
            continue
        if f.is_dir():
            (dest/f.name).symlink_to(f, target_is_directory=True)
        elif f.is_file():
            link(f, dest/f.name)
    changed = {}
    for stem, (digest, replacements) in RULES.items():
        p = dest/(PREFIX+stem+".py")
        if sha(p) != digest:
            raise ValueError(("Different proposal source", p, sha(p)))
        code = p.read_text()
        for a, b, n in replacements:
            if code.count(a) != n:
                raise ValueError(("Changed numerical acceptance expression", stem, a))
            code = code.replace(a, b)
        compile(code, str(p), "exec")
        # Do not write through the source hard link.
        p.unlink()
        p.write_text(code)
        changed[stem] = dict(original=digest, executed=sha(p))
    return changed


def worker(scripts, phase, args):
    if phase not in ("full_grid_exchange", "chart_clock_continue"):
        raise ValueError(("Unexpected physical phase", phase))
    calls = install_observer(scripts)
    p = scripts/(PREFIX+phase+".py")
    sys.argv = [str(p), *args]
    m = module(p)
    (m.run if phase == "full_grid_exchange" else m.main)()
    if not calls[0]:
        raise ArithmeticError("No seven-grid physical observer used the mounted arm budget")
    emit("short_arm_physical_sampling", phase=phase, complete_metric=COMPLETE, physical_observations=calls[0])


def run(o):
    src = o.scripts.resolve()
    gate = json.loads(subprocess.check_output(["node", str(HERE/"3f95_r262_f162_short_arm_family.cjs")], text=True))
    if (gate["metric_sha"], gate["family_sha"]) != (COMPLETE, SEED_FAMILY):
        raise ValueError("The complete marked arm geometry differs")
    o.out.mkdir(parents=True, exist_ok=False)
    scripts = o.out/"solver-tree"/"topics"/"visible-flexible-closed-surface"/"scripts"
    changed = tree(src, scripts)
    base = o.chart_work/"archive"
    chain = json.loads((o.from_stress/"complete-stress-continuation.json").read_bytes())
    spec = module(src/"3f95_short_full_metric_parents.py").CASES["r372_f162"]
    if ((chain["target"], chain["reference"]) != (TARGET, spec["reference"]) or len(chain["ancestors"]) != 5 or
        chain["fields"][-3:] != [spec[k] for k in ("chart", "first", "parent")] or
        sha(o.fitted96) != spec["fitted"] or sha(base/"base-pairs/complete-frozen-metric.npz") != spec["reference"]):
        raise ValueError("The actual donor, nonaxisymmetric parent or frozen f162 metric differs")
    fixture_cmd = [sys.executable, "-u", str(Path(__file__).resolve()), "fixture", str(scripts)]
    subprocess.run(fixture_cmd, check=True)
    driver = module(scripts/(PREFIX+"peak_stress_ci.py"))
    target = o.out/"position"
    # Route only the two physical children through the new geometry observer.
    def launch(cmd, check):
        p = Path(cmd[2]).resolve()
        if p.parent != scripts or cmd[:2] != [sys.executable, "-u"] or not check:
            raise ValueError(("Unexpected search command", cmd))
        phase = p.stem.removeprefix(PREFIX)
        subprocess.run([sys.executable, "-u", str(Path(__file__).resolve()), "worker",
                        str(scripts), phase, *cmd[3:]], check=True)
    driver.subprocess = SimpleNamespace(run=launch)
    sys.argv = [str(scripts/(PREFIX+"peak_stress_ci.py")), "--chart-work", str(o.chart_work),
                "--from-stress", str(o.from_stress), "--manifest", str(o.manifest), "--data", str(o.data),
                "--out", str(target), "--sites", str(o.sites), "--steps", str(o.steps), "--levels", str(o.levels),
                "--full-matched-grids", "--marked-energies", "--coupled-strain", "--common-inward",
                "--full-metric-lsmr", "--expected-origin", TARGET, FIELD, COEFFICIENT]
    emit("actual_f162_short_arm_full_space_start", metric=COMPLETE, parent_family=SEED_FAMILY,
         nonarm_target=TARGET, parent=FIELD, reference=spec["reference"],
         sampled_geometry=gate["continuation_geometry"], proposal_sources=changed, observer=sha(__file__))
    driver.main()
    p = target/"complete-stress-continuation.json"
    cert = json.loads(p.read_bytes())
    if cert["starting"] != [TARGET, FIELD, COEFFICIENT] or not cert["matches_expected"]:
        raise ValueError("The restored physical starting tensor changed")
    for row in cert["accepted"]:
        terminal = row["seventh_grid"]
        if (terminal["violation"] != 0. or max(terminal["K"], row["sampled_K"]) > 9.41 or
            min(terminal["W"], row["sampled_W"]) < .1062 or not row["marked_energies"]["passed"]):
            raise ArithmeticError(("An accepted physical tensor failed its final seven-grid gate", row))
    last = cert["accepted"][-1] if cert["accepted"] else {"field": FIELD, "coefficient": COEFFICIENT}
    # Hash using the very same JS serialization as the directed cover.
    hash_cmd = ("const f=require(process.argv[1]).repository();const c=require('node:crypto');"
                "console.log(c.createHash('sha256').update(JSON.stringify({...f.family,"
                "physical:process.argv[2],coefficient:process.argv[3]})).digest('hex'));")
    family = subprocess.check_output(["node", "-e", hash_cmd, str(HERE/"3f95_r262_f162_short_arm_family.cjs"),
                                     last["field"], last["coefficient"]], text=True).strip()
    if not cert["accepted"] and family != SEED_FAMILY:
        raise ValueError("Selected the input but mounted a different arm species")
    result = dict(complete_metric=COMPLETE, complete_family=family, initial_family=SEED_FAMILY, nonarm=TARGET,
                  field=last["field"], coefficient=last["coefficient"], accepted=len(cert["accepted"]),
                  parent=FIELD, active_space=[175,278], proposal_sources=changed, observer=sha(__file__),
                  reach_budget=.1062, principal_curvature_budget=9.41, complete_search=sha(p),
                  inherited_whole_proof=None if cert["accepted"] else gate["exact_R372_coverage"]["proof"])
    (o.out/"mounted-selection.json").write_text(json.dumps(result, indent=2)+"\n")
    emit("actual_short_arm_full_metric_terminal", **result)


if __name__ == "__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        worker(Path(sys.argv[2]).resolve(), sys.argv[3], sys.argv[4:])
    elif len(sys.argv)>1 and sys.argv[1]=="fixture":
        fixture(Path(sys.argv[2]).resolve())
    else:
        ap = argparse.ArgumentParser(description=__doc__)
        for name in ("scripts","chart-work","from-stress","manifest","data","fitted96","out"):
            ap.add_argument("--"+name, type=lambda x:Path(x).resolve(), required=True)
        ap.add_argument("--levels",type=int,default=4)
        ap.add_argument("--steps",type=int,default=16)
        ap.add_argument("--sites",type=int,default=112)
        run(ap.parse_args())
