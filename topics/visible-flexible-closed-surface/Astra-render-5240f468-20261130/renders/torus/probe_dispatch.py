#!/usr/bin/env python3
"""Match an original torus numerical fingerprint, then replay every physical coefficient.

This optional entry point is for a second job when two default runners choose
the same frozen goal. It tries usual x86 floating-point dispatch settings on
the actual job's NumPy/OpenBLAS wheels. Each trial is a fresh Python process.
The final job still checks the entire terminal file SHA and recorded metric.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
TARGET = {
    "r372-cartesian": (
        "8e3274babdc2b1adaebdd94d0b58ac3897aac457d294cdfa8f775c6d22c903f8",
        "2b45fa16dc0ffb42b28a2570d55191e05820f0c1b43ee255ae2c9e0b8e656af8"),
    "37adc-seven-grid": (
        "4bc4cd47a458727c09ea0c577770adce930381e6e1481591e4aa57836645e7a7", "58c5792cce94e960957b7c29cf8962b71c90a4011a61140ae2b94f45208ea319")
}


def bootstrap(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


def one_probe(original, manifest, data, folder):
    solver = bootstrap(original / "3f95_short_toroidal_true_solve.py", "probe_original_solver")
    first = []
    def observe(stage, **values):
        if stage != "actual_toroidal_field":
            return
        if values["step"] == 0:
            first.append(values["train_target"])
        if values["step"] == 1:
            print("FINGERPRINT " + json.dumps([first[0], values["field"]]), flush=True)
            raise SystemExit(0)
    solver.emit = observe
    sys.argv = [str(solver.__file__), "--manifest", str(manifest), "--data", str(data),
                "--out", str(folder / "field"), "--kind", "pairs", "--tau", ".4",
                "--first-steps", "14", "--design-steps", "20", "--fixed-steps", "24"]
    solver.main()
    raise RuntimeError("Did not encounter original first selected design step")


def main():
    if sys.argv[1:2] == ["--single"]:
        one_probe(*map(Path, sys.argv[2:]))
        return
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--branch", choices=tuple(TARGET), required=True)
    p.add_argument("--work", required=True, type=Path)
    p.add_argument("--shared-work", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--frames", type=int, default=17)
    p.add_argument("--probe-only", action="store_true", help="Report the first matching dispatch and stop")
    args = p.parse_args()
    tool = bootstrap(HERE / "rebuild.py", "torus_render_replay")
    shared = args.shared_work.resolve()
    original = tool.source_tree(tool.ORIGINAL, shared)
    manifest, data = tool.common_inputs(tool.source_tree(tool.HISTORY, shared), shared)
    flags = set(Path("/proc/cpuinfo").read_text().lower().split())
    if "avx2" not in flags:
        raise SystemExit("The original x86-64 AVX2 CPU profile is unavailable")
    cores = [None, "Haswell", "Zen", "Zen2", "Zen3"]
    if "avx512f" in flags:
        cores += ["SkylakeX", "Cooperlake", "SapphireRapids", "Zen4"]
    modules = [None]
    if "avx512f" in flags:
        modules += ["AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR"]
    # Preserve the unmodified defaults first, then compare arithmetic dispatches.
    sweep = [(c, m) for m in modules for c in cores]
    for core, mask in sweep:
        env = os.environ.copy()
        if core:
            env["OPENBLAS_CORETYPE"] = core
        if mask:
            env["NPY_DISABLE_CPU_FEATURES"] = mask
        with tempfile.TemporaryDirectory(dir=shared) as tmp:
            probe = subprocess.run([sys.executable, __file__, "--single", original, manifest, data, tmp],
                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
        result = next((json.loads(line[len("FINGERPRINT "):]) for line in probe.stdout.splitlines()
                       if line.startswith("FINGERPRINT ")), [])
        print(json.dumps(dict(cpu=core, numpy_mask=mask, fingerprint=result, status=probe.returncode)), flush=True)
        if tuple(result) != TARGET[args.branch] or probe.returncode != 0:
            continue
        if args.probe_only:
            return
        # A new interpreter is necessary for both NumPy module dispatch and BLAS setup.
        subprocess.run([sys.executable, HERE / "rebuild.py", "--branch", args.branch,
                        "--shared-work", shared, "--work", args.work, "--output", args.output,
                        "--frames", str(args.frames)], check=True, env=env)
        return
    raise SystemExit("None of the supported dispatches reproduced this target's exact original fingerprint")


if __name__ == "__main__":
    main()
