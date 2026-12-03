"""Recover the four signed material tables before continuing the measured K57 phase field."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def signed(root, name, expected):
    file = root / name
    if digest(file) != expected:
        raise ValueError('Changed source ' + name)
    return json.loads(file.read_bytes())


def persist(path, record):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(record, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def probe(a, request):
    import numpy as np
    import scipy
    from free_shell_4f20805d import grid_cache
    import q151_ritz as native
    import amplitude_radial_equilibrium_4f20805d as radial
    carrier = signed(a.base, request['carrier'], request['carrier_sha256'])
    axes = carrier['representation']['exact_material_q_groups']
    width = .05 * native.D
    edges = [.1 * native.D, .1 * native.D + width]
    qs, ws = native.partitions(0, native.L, 48, [native.L + native.DC - v for v in edges])
    qc, wc = native.partitions(0, native.R, 8, [])
    q = {k:radial.digest(qs if k.startswith('shoulder/') else qc) for k in axes}
    qok = {k:v == axes[k]['native'] for k,v in q.items()}
    record = dict(numpy=np.__version__, scipy=scipy.__version__, q_sha256=q,
                  native_meridians_match=qok, shoulder_weights_sha256=radial.digest(ws),
                  cap_weights_sha256=radial.digest(wc), all_four_native_material_payloads_exact=False)
    # In the original grid the two sides share shoulder and cap quadrature.
    if all(qok.values()):
        grid = native.Grid(grid_cache(a.cache, a.probe_grid), 48, 128, ss=2)
        original = carrier['rebuilt_native_source']
        actual = {}
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                key = f'{chart}/{side}'
                ix = np.flatnonzero((grid.side == side) & ((grid.dq < 0) == (chart == 'shoulder')))
                if radial.digest(grid.q[ix]) != q[key]:
                    raise ValueError('Stale probe grid or different original material rows')
                actual[key] = radial.digest(grid.samples[:,ix])
        record['raw_angular_material_sha256'] = actual
        record['per_chart_payload_exact'] = {k:v == original[k]['original_sha256'] for k,v in actual.items()}
        record['all_four_native_material_payloads_exact'] = len(actual) == 4 and all(record['per_chart_payload_exact'].values())
    persist(a.diagnostic, record)


def compute(a, request):
    import amplitude_H010_actual_K57_free_local_meridian_4f20805d as original
    p = signed(a.base, request['original_plan'], request['original_plan_sha256'])
    if digest(Path(original.__file__)) != request['original_entry_sha256']:
        raise ValueError('Different frozen W1 physical solver')
    certificate = json.loads((a.out / 'native_material_environment.json').read_bytes())
    if certificate['request_sha256'] != a.plan_sha or not certificate['matched']:
        raise ValueError('Original four signed charts were not restored')
    # Bind resume to the actual workflow entry. The physical operator and all original checks remain in run().
    rebind = original.solved.chart.bound
    resume = rebind(original.resume, __file__=__file__)
    run = rebind(original.run, resume=resume, __file__=__file__)
    a.deadline = a.absolute_deadline
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,p,Path(tmp))
    except TimeoutError as exc:
        persist(a.out / 'incomplete.json', dict(status='resumable_budget',reason=str(exc)))
    except Exception as exc:
        persist(a.out / 'W1_physical_failure.json', dict(status='failed',reason=str(exc),
                exception=type(exc).__name__,frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name)
                for f in traceback.extract_tb(exc.__traceback__)[-12:]]))
        raise


def environment_modes():
    import phase_carrier_archive_and_chart_4f20805d as chart
    native = dict(os.environ)
    # BLAS dispatch and NumPy ufunc dispatch are independent. Disable only supported optional groups.
    try:
        from numpy._core import _multiarray_umath as simd
    except ImportError:
        from numpy.core import _multiarray_umath as simd
    active = simd.__cpu_features__
    optional = [name for name in ('AVX512_SPR','AVX512_ICL','AVX512_CLX','AVX512_CNL','AVX512_SKX',
                'AVX512_KNL','AVX512_KNM','AVX512F','AVX2','FMA3') if active.get(name,False)]
    groups = [()] + [tuple(k for k in optional if k.startswith('AVX512')), tuple(optional)]
    used = set()
    for group in groups:
        off = tuple(dict.fromkeys([k for k in native.get('NPY_DISABLE_CPU_FEATURES','').split(',') if k] + list(group)))
        for core in chart.modes():
            env = dict(native)
            if core != 'current':
                env['OPENBLAS_CORETYPE'] = core
            if off:
                env['NPY_DISABLE_CPU_FEATURES'] = ','.join(off)
            key = (env.get('OPENBLAS_CORETYPE','automatic'),env.get('NPY_DISABLE_CPU_FEATURES',''))
            if key in used:
                continue
            used.add(key)
            env.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
            yield key, env


def launch(a, request):
    if not 0 < a.minutes <= 295:
        raise ValueError('Invalid W1 time budget')
    deadline = time.monotonic() + a.minutes*60
    signed(a.base, request['predecessor_failure'], request['predecessor_failure_sha256'])
    observed = []
    target = a.out / 'native_material_environment.json'
    args = [sys.executable, __file__, '--cache', str(a.cache), '--base', str(a.base), '--grid-dir', str(a.grid_dir),
            '--out', str(a.out), '--plan',str(a.plan), '--plan-sha',a.plan_sha,
            '--minutes',str(a.minutes),'--absolute-deadline',str(deadline),'--max-steps',str(a.max_steps)]
    if a.resume:
        args += ['--resume',a.resume]
    for index, (mode,env) in enumerate(environment_modes()):
        if time.monotonic() >= deadline:
            raise TimeoutError('Native material selection budget exhausted')
        # Isolate cached Grid files so a different BLAS kernel cannot inherit another candidate's samples.
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            folder=Path(tmp)
            first=folder/'probe.json'
            result=subprocess.run(args+['--operation','probe','--probe-grid',str(folder),'--diagnostic',str(first)],
                                  env=env,check=False)
            state=json.loads(first.read_bytes()) if result.returncode==0 and first.is_file() else {}
            matched=bool(state.get('all_four_native_material_payloads_exact'))
            observed.append(dict(index=index,environment=mode,exit_code=result.returncode,measurement=state))
            persist(target,dict(request_sha256=a.plan_sha,original_W1=request['original_entry_sha256'],
                                attempts=observed,matched=matched,selected=mode if matched else None))
            if not matched:
                continue
            grids=list(folder.glob('ritzgrid6_48_128_*.npz'))
            if len(grids)!=1:
                raise ValueError('Missing exact measured native cache')
            shutil.copyfile(grids[0], a.grid_dir/grids[0].name)
            # Registered high-precision six jets, row constraints, G3/G5 layout and phase rank
            # are recomputed by the unmodified physical solver in the same selected runtime.
            subprocess.run(args+['--operation','compute'],env=env,check=True)
            return
    raise ValueError('Available runtimes could not reproduce all four registered native material arrays')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=270)
    p.add_argument('--max-steps',type=int,default=120)
    p.add_argument('--resume')
    p.add_argument('--operation',choices=('launch','probe','compute'),default='launch')
    p.add_argument('--absolute-deadline',type=float)
    p.add_argument('--probe-grid',type=Path)
    p.add_argument('--diagnostic',type=Path)
    a=p.parse_args()
    request=signed(a.base,str(a.plan),a.plan_sha)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    if a.operation=='probe':
        return probe(a,request)
    if a.operation=='compute':
        return compute(a,request)
    try:
        launch(a,request)
    except Exception as exc:
        persist(a.out/'incomplete.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
