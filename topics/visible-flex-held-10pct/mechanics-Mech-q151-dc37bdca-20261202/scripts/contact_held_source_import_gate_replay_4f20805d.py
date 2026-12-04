"""Replay the source imports preceding numerical assembly in separate Python interpreters."""
import argparse
import ast
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys

CASES = {
    'old-M12': 'contact_H040_fixed75_M12_saved_G5_material_descent_4f20805d',
    'fixed-M12': 'contact_H040_fixed75_M12_after_signed_source_binding_4f20805d',
    'soft-295': 'contact_H020_soft_out295_signed_full_gradient_4f20805d',
    'fine-50': 'contact_H080_fixed_free50_phase_finer_fingers_4f20805d',
}
FROZEN_NAMES = ('q151_ritz', 'q151_geometry', 'free_shell_4f20805d',
                'contact_waist_4f20805d', 'contact_cycle_4f20805d', 'ritz_tangent')


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def measure(case, frozen):
    title = CASES[case]
    entry = importlib.import_module(title)
    path = Path(inspect.getfile(entry)).resolve()
    tree = ast.parse(path.read_bytes())
    run = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run')
    # Include every direct import before freeze, including those between archive checks.
    # Nested optional diagnostic branches do not run in these production requests.
    for statement in run.body:
        if isinstance(statement, ast.With) and any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
                                                  and c.func.id == 'freeze' for c in ast.walk(statement)):
            break
        if isinstance(statement, (ast.Import, ast.ImportFrom)):
            exec(compile(ast.Module(body=[statement], type_ignores=[]), str(path), 'exec'), {})
    if case in ('old-M12', 'fixed-M12'):
        # Both keyed workers hand off to this exact producer, whose run() starts with freeze.
        from contact_resume_4f20805d import freeze
    model = {name + '.py': digest(frozen / (name + '.py')) for name in FROZEN_NAMES}
    pre = [name for name in FROZEN_NAMES if name in sys.modules]
    sys.path.insert(0, str(frozen))
    from contact_cycle_4f20805d import FreeShell, Contact, Experiment
    from q151_geometry import Q151Geometry
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    for name in FROZEN_NAMES:
        importlib.import_module(name)
    records = loaded_sources(frozen, model, (FreeShell, Contact, Experiment, Q151Geometry), pre)
    rows = {k: {'module': val['module'], 'actual': val['actual_sha256'], 'signed': val['signed_sha256']}
            for k, val in records['files'].items()}
    if any('module:' + name not in rows for name in FROZEN_NAMES):
        raise ValueError('The check did not inspect all six active model modules')
    return {'entry': path.name, 'entry_sha256': digest(path), 'preloaded': pre,
            'imports': rows, 'pass': records['actual_files_match_signed']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--frozen', required=True, type=Path)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--case', choices=CASES)
    args = parser.parse_args()
    frozen = args.frozen.resolve()
    model = json.loads(args.plan.read_bytes())['frozen_model']
    if set(model) != {s + '.py' for s in FROZEN_NAMES} or any(digest(frozen / k) != v for k, v in model.items()):
        raise ValueError('The six files differ from the signed parent')
    if args.case:
        print(json.dumps(measure(args.case, frozen)))
        return
    cases = {}
    for key in CASES:
        argv = [sys.executable, __file__, '--frozen', str(frozen), '--case', key, '--plan', str(args.plan)]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
        cases[key] = json.loads(subprocess.check_output(argv, env=env, text=True))
    bad = {v['module'] for v in cases['old-M12']['imports'].values() if v['actual'] != v['signed']}
    if bad != {'contact_cycle_4f20805d'} or cases['old-M12']['pass'] or not all(
            row['pass'] for name, row in cases.items() if name != 'old-M12'):
        raise ValueError('Different model import behavior')
    report = dict(cases=cases, registered_model=model, source_sha256=digest(Path(__file__)),
                  plan_sha256=digest(args.plan), equilibrium_evaluations=0,
                  scope='Imports and live source files for the path to numerical assembly at the signed parent.')
    args.out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
