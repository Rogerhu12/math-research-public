#!/usr/bin/env python3
"""One small true-checkpoint comparison of the two dead-array deletions.

Reads the complete genuine unaccepted support parameters, evaluates every
original provider field and all three complete parameter jets at thirteen
actual source quadrature angles, and checks literal values. No BVP, full
Jacobian, manufactured accepted field or changed physical input is used.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import material_support_dead_array_release as adapter


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def equal(left, right, name, rows):
    if isinstance(left, dict):
        if type(right) is not dict or set(left) != set(right):
            raise AssertionError('Complete returned dictionary keys differ: '+name)
        for key in left:
            equal(left[key], right[key], name+'/'+key, rows)
    elif isinstance(left, (tuple, list)):
        if type(left) is not type(right) or len(left) != len(right):
            raise AssertionError('Complete returned sequence differs: '+name)
        for index, (a, b) in enumerate(zip(left, right)):
            equal(a, b, name+'/'+str(index), rows)
    elif isinstance(left, np.ndarray):
        ok = (isinstance(right, np.ndarray) and left.shape == right.shape
              and left.dtype == right.dtype and left.tobytes(order='C') == right.tobytes(order='C'))
        rows.append(dict(field=name, dtype=left.dtype.str, shape=list(left.shape),
                         complete_bytes_equal=ok))
        if not ok:
            raise AssertionError('Complete original array bytes differ: '+name)
    else:
        ok = type(left) is type(right) and left == right
        rows.append(dict(field=name, scalar_equal=bool(ok)))
        if not ok:
            raise AssertionError('Original scalar differs: '+name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--source-run', type=Path, required=True)
    parser.add_argument('--nodal', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    repo = args.repo.resolve()
    record = json.loads(args.source_run.read_text())
    command = record['command']
    source_topic = Path(command[command.index('--source-topic')+1])
    support_path = source_topic/'notes/fixed_metric_mode3_core.py'
    material_path = repo/'topics/visible-flex-held-10pct/scripts/resume_transfer/material_flattened_support_core.py'
    core_path = Path(command[command.index('--core-config')+1])
    source_hashes = {str(path.resolve()):sha(path) for path in
        (Path(__file__),Path(adapter.__file__),args.source_run,args.nodal,support_path,material_path,core_path)}
    if source_hashes[str(args.nodal.resolve())] != '97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279':
        raise ValueError('This diagnostic is bound to the actual current full unaccepted nodal state')
    if sha(material_path) != adapter.EXPECTED_PROVIDER_MODULE_SHA:
        raise ValueError('The actual complete material provider source differs')
    if sha(support_path) != 'a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead':
        raise ValueError('The actual finite original support provider differs')
    with np.load(args.nodal, allow_pickle=False) as raw:
        p, scales = raw['p'].copy(), raw['pscale'].copy()
        nodes, state_shape = len(raw['x']), tuple(raw['y'].shape)
    if (len(p) != record['modes'] or len(scales) != len(p)-1
            or state_shape != (3*len(p)+1,nodes)
            or not np.array_equal(scales,np.asarray(record['parameter_scales']))):
        raise ValueError('The complete actual nodal dimensions/scales differ')
    support_module = load('actual_dead_array_reference_support',support_path)
    material = load('actual_dead_array_material_provider',material_path)
    support = support_module.PlanarSupportCore(record['gauge_q'],p[1:]*scales,3)
    settings = json.loads(core_path.read_text())
    if settings != record['core_settings']:
        raise ValueError('The actual material settings differ from the real run')
    original = material._support_fields
    original_core = material.MaterialFlattenedSupportCore(support,**settings)
    installation, restore = adapter.install(material)
    try:
        changed_core = material.MaterialFlattenedSupportCore(support,**settings)
        # These are actual quadrature nodes of the real finite source, not a
        # fabricated field or a comparison of a different physical problem.
        grid=original_core._integration_grid
        all_angles=((grid[:-1,None]+grid[1:,None])/2
                    +(grid[1:,None]-grid[:-1,None])*original_core._gx[None,:]/2).ravel()
        indices=np.linspace(0,len(all_angles)-1,13,dtype=int)
        theta=all_angles[indices]
        rows=[]
        equal(original(support,theta),material._support_fields(support,theta),'provider',rows)
        equal(original_core.evaluate(theta),changed_core.evaluate(theta),'complete_geometry',rows)
        equal(original_core.jet_parameter_derivatives(theta),changed_core.jet_parameter_derivatives(theta),
              'all_parameter_three_jets',rows)
        for name in ('_gx','_gw','_transition_grid','_omega_grid','_omega_end','_beta_all',
                     '_integration_grid','_position_grid','_origin','_cache_theta','_cache_jets'):
            equal(getattr(original_core,name),getattr(changed_core,name),'complete_core_state/'+name,rows)
        for name in ('k','beta','reflection_roundoff','curvature_lower_bound','curvature_upper_bound'):
            equal(getattr(original_core,name),getattr(changed_core,name),'complete_core_scalar/'+name,rows)
    finally:
        restore()
    for path,digest in source_hashes.items():
        if sha(path) != digest:
            raise ValueError('A real source/input changed during this small comparison')
    result=dict(scope=__doc__,source_hashes=source_hashes,actual_adapter_installation=installation,
        actual_source_is_unaccepted_full_nodal=True,nodes=nodes,all_physical_support_parameters=len(p),
        actual_material_settings=settings,actual_quadrature_angle_indices=indices.tolist(),
        full_source_quadrature_angle_count=len(all_angles),actual_selected_angles=theta.tolist(),
        comparisons=rows,all_complete_bytes_and_scalars_equal=True,
        exact_original_source_restored=material._support_fields is original,
        full_J_or_BVP_executed=False,scientific_acceptance_claimed=False,
        elapsed_seconds=time.monotonic()-start,maximum_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    path=args.outdir/'comparison.json'
    path.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(report=str(path),report_sha256=sha(path),
        source_sha256=sha(__file__),adapter_sha256=sha(adapter.__file__),
        complete_comparisons=len(rows),all_equal=True,full_J_or_BVP_executed=False,
        elapsed_seconds=result['elapsed_seconds'],maximum_rss_kib=result['maximum_rss_kib'])))


if __name__=='__main__':
    main()
