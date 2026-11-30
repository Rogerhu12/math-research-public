"""Smoke-test the full strong continuation import graph and its small real numerical fixtures."""
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import py_compile
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def load(name):
    path = ROOT / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def main():
    continuation = load("3f95_strong_99958_sobolev_continuation")
    gram = load("3f95_strong_99958_correlated_gram")
    covered = {}
    with tempfile.TemporaryDirectory() as out:
        for path in sorted(ROOT.glob("3f95_strong_99958_*.py")):
            py_compile.compile(str(path), str(Path(out) / (path.stem + ".pyc")), doraise=True)
            covered[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    for name in ("signed_history", "correlated_gram", "sobolev_continuation"):
        subprocess.run([sys.executable, str(ROOT / ("3f95_strong_99958_" + name + ".py")), "--help"], check=True)
    # Exercise the same dynamically assembled class source as the live physical
    # path. Returning the class instead of constructing it avoids loading any PVA.
    source = inspect.getsource(continuation.actual_field)
    patch = 'return env["Field"](o,o.physical,o.chart)'
    if source.count(patch) != 1:
        raise ArithmeticError("The terminal field construction has changed")
    space = dict(continuation.__dict__)
    exec(compile(source.replace(patch, 'return env["Field"]'), __file__, "exec"), space)
    field = space["actual_field"](None)
    observer_source = inspect.getsource(continuation.prod.independent_observer)
    end = 'return env["Observer"](F)'
    if observer_source.count(end) != 1:
        raise ArithmeticError("The physical observer construction has changed")
    space = dict(continuation.prod.__dict__)
    exec(compile(observer_source.replace(end, 'return env["Observer"]'), __file__, "exec"), space)
    observer = space["independent_observer"](None)
    if not callable(field.original_jets) or not callable(observer.covectors) or not callable(gram.bounds):
        raise ArithmeticError("Physical field or continuous consumer unavailable")
    guards = load("3f95_strong_99958_signed_guard_fixture").fixture(continuation)
    green = continuation.green.fixture(continuation)
    result = continuation.marked_fix.fixture(continuation.prod.step)
    for file, opts in (("exact_nesting", ["--fixture"]), ("sobolev_fixture", [])):
        subprocess.run([sys.executable, str(ROOT / ("3f95_strong_99958_" + file + ".py")), *opts], check=True)
    print(json.dumps({"stage": "full-Sobolev-real-Python-import-and-fixtures", "compiled_count": len(covered),
                      "source_SHA256": {k: covered[k] for k in covered if k in {
                          "3f95_strong_99958_signed_history.py", "3f95_strong_99958_correlated_gram.py",
                          "3f95_strong_99958_sobolev_continuation.py","3f95_strong_99958_marked_generator.py"}},
                      "full_signed_guards": guards, "replayed_green_controls": green, "real_extension_marked_curve": result}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
