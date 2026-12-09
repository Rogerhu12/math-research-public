"""Compare a saved H080 neighbouring state with its same-point contact replay.

This is an observation job. It restores the original coordinate inputs and
reads the saved shell derivative. It creates no search proposal, material
integral, accepted field, replacement gradient or relaxed acceptance test.
"""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
SCHEMA='q151-H080-neighbour-same-point-physical-replay-observation-v1'
WORKER=['scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py',
        '94635f17e070d51e985b8bba8cfce8f8b8d6e3703af5b930b636c326c6f64cd9']
HELPER=['scripts/contact_H080_neighbour_registered_coordinate_inputs_4f20805d.py',
        '275514a65ad04711b3a9e025c6cc21c9124acab07fe74a9571d9b1330c1d4db2']
RESULT='H080_neighbour_same_point_physical_replay.json'


def raw(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def source(path,root):
    return [path.relative_to(root).as_posix(),path.stat().st_size,io.digest(path)]


def search_members(root):
    return [source(p,root) for p in sorted((root/'search').rglob('*')) if p.is_file()]


def difference(saved,live):
    io.require(saved.shape==live.shape and saved.dtype==live.dtype and
               np.isfinite(saved).all() and np.isfinite(live).all(),'Different finite array layout')
    delta=live-saved
    absolute=np.abs(delta)
    flat=int(np.argmax(absolute))
    where=np.unravel_index(flat,saved.shape)
    sv=float(saved[where]);lv=float(live[where])
    maximum=float(absolute[where])
    scale=float(np.max(np.abs(saved)))
    spacing=np.abs(np.spacing(saved))
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        ulps=np.divide(absolute,spacing,out=np.zeros_like(absolute),where=spacing!=0)
    finite=np.isfinite(ulps)
    return dict(shape=list(saved.shape),dtype=saved.dtype.str,saved_raw=raw(saved),live_raw=raw(live),
        bytes_equal=raw(saved)==raw(live),different_values=int(np.count_nonzero(saved!=live)),
        maximum_absolute=maximum,relative_to_saved_infinity_norm=maximum/scale if scale else None,
        l2_absolute=float(np.linalg.norm(delta)),worst_index=list(map(int,where)),
        saved_at_worst=sv,live_at_worst=lv,max_finite_absolute_over_saved_spacing=float(np.max(ulps[finite])) if finite.any() else None,
        nonfinite_spacing_ratios=int(np.count_nonzero(~finite)),
        interpretation='Finite arithmetic comparison only; not a rigorous rounding or quadrature error bound')


def observe(a,p,q,ctrl,oracle,make,old,frame,mark):
    folder=a.out/'search'
    before=search_members(a.out)
    ptr,m,point=old.get_state(folder)
    x,d,gs,u,parts=point
    state=folder/io.safe(ptr['member'])
    with np.load(state,allow_pickle=False) as bank:
        saved={k:bank[k].copy() for k in ('gc','gd','physical','travel')}
    io.require(m['observed']['physical_total']==raw(saved['physical']) and
               m['observed']['travel_total']==raw(saved['travel']) and
               m['observed']['shell_gradient']==raw(gs) and
               m['observed']['contact_gradient']==raw(saved['gc']),
               'Different saved physical-force source')
    rule=make(5,4096,32)
    try:
        io.require(rule.traversals==0,'Unexpected initial material work')
        rule.bind_signed(x,u,gs,parts)
        first=old.measure(ctrl,rule,oracle,x,d)
        second=old.measure(ctrl,rule,oracle,x,d)
        io.require(rule.traversals==0,'Read-only replay performed a new material traversal')
        energy,gradient,observed,physical,travel,values,forces=first
        io.require(raw(values[0])==raw(x) and raw(values[1])==raw(d) and raw(values[2])==raw(gs) and
                   values[3]==u and values[4]==parts,'Different bound original shell response')
        oldenergy=m['observed']['total_potential_J']
        checks=dict(physical_total=observed['physical_total']==m['observed']['physical_total'],
                    travel_total=observed['travel_total']==m['observed']['travel_total'],
                    total_potential_J=energy/1000==oldenergy)
        stored_consistency=dict(
            physical_equals_saved_shell_plus_saved_contact=raw(gs+saved['gc'])==raw(saved['physical']),
            travel_equals_saved_contact_plus_current_stiffness_times_saved_d=raw(saved['gd']+ctrl.stiffness*d)==raw(saved['travel']))
        comparison=dict(contact=difference(saved['gc'],forces['contact']),
                        contact_travel=difference(saved['gd'],forces['contact_travel']),
                        physical=difference(saved['physical'],physical),
                        travel=difference(saved['travel'],travel))
        repeat=dict(contact=difference(forces['contact'],second[6]['contact']),
                    contact_travel=difference(forces['contact_travel'],second[6]['contact_travel']),
                    physical=difference(physical,second[3]),travel=difference(travel,second[4]),
                    energy_Nmm_equal=energy==second[0],projected=difference(gradient,second[1]))
        arrays=BytesIO()
        np.savez_compressed(arrays,x=x,d=d,shell_gradient=gs,
            saved_contact=saved['gc'],saved_contact_travel=saved['gd'],
            saved_physical=saved['physical'],saved_travel=saved['travel'],
            live_contact=forces['contact'],live_contact_travel=forces['contact_travel'],
            live_physical=physical,live_travel=travel,live_projected=gradient,
            repeated_contact=second[6]['contact'],repeated_contact_travel=second[6]['contact_travel'],
            repeated_physical=second[3],repeated_travel=second[4],repeated_projected=second[1])
        payload=arrays.getvalue()
        io.require(len(payload)<5000000,'Oversized observed force vectors')
        dest=Path(mark['output_directory'])/'same_point_saved_and_replayed_forces.npz'
        io.write(dest,payload)
        io.require(before==search_members(a.out),'Changed original accepted fields, pending trials or material cursors')
        result=dict(schema=SCHEMA,producer={k:v for k,v in mark.items() if k!='output_directory'},
            degree=p['degree'],physical_plan=q['physical_plan'],physical_worker=WORKER,
            original_saved_execution=p['continued'],original_field=p['current'],frame=frame,
            saved_state_pointer=ptr,saved_state=source(state,a.out),
            current_x_d=[raw(x),raw(d)],saved_observed=m['observed'],replayed_observed=observed,
            exact_original_check=checks,all_original_equalities_hold=all(checks.values()),
            stored_force_arithmetic=stored_consistency,differences=comparison,repeated_live_evaluation=repeat,
            energy=dict(saved_J=oldenergy,live_J=energy/1000,ordinary_difference_J=energy/1000-oldenergy,
                        saved_hex=float(oldenergy).hex(),live_hex=float(energy/1000).hex()),
            stored_physical_original_scale=oracle.evaluate(saved['physical'],saved['travel']),
            material_traversals=rule.traversals,new_equilibria=0,new_directions=0,new_accepted_fields=0,
            original_search_members_unchanged=True,original_search_member_count=len(before),
            original_search_member_list_sha256=sha256(json.dumps(before,separators=(',',':')).encode()).hexdigest(),
            force_array_member=source(dest,Path(mark['output_directory'])),
            dispatch={k:os.environ.get(k) for k in DISPATCH},numpy_version=np.__version__,
            scope='Same saved x,d and original shell derivative; live contact evaluated twice. No search or acceptance override.')
        io.save(Path(mark['output_directory'])/RESULT,result)
    finally:
        rule.stream.close()


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    q=io.doc(ref)
    entry=[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)]
    io.require(q['schema']==SCHEMA and q['entry']==entry and q['worker']==WORKER and
               q['input_helper']==HELPER and q['case']==os.environ['CASE'] and a.minutes==20,
               'Different registered read-only execution')
    p=io.doc(q['physical_plan'])
    io.FIXED={row['path']:row for row in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_sources'
    io.require(p['entry']==WORKER and p['degree'] in (265,275) and p['continued'] is not None and
               p['input_helper']==HELPER and io.module(HELPER) is io,'Different original physical input')
    old=io.module(WORKER)
    for registered in p['implementations']:
        io.signed(registered)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    child=copy(a)
    child.out=a.grid_dir/'restored_original_workspace'
    child.grid_dir=a.grid_dir/'original_grid'
    child.out.mkdir(parents=True,exist_ok=True)
    child.grid_dir.mkdir(parents=True,exist_ok=True)
    transport=io.module(p['transport'])
    mark=dict(entry=entry,request=ref,execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),
        attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE']),
        failed_original_execution=q['previous_failure'],output_directory=str(a.out.resolve()))
    io.save(a.out/'H080_neighbour_readonly_replay_origin.json',
            {k:v for k,v in mark.items() if k!='output_directory'})
    start=time.monotonic()
    def guard():
        if time.monotonic()-start>=a.minutes*60:
            raise TimeoutError('Read-only same-point diagnosis exceeded its registered observation budget')
    io.restore(p,child,transport)
    paths=io.archives(p,child,transport)
    native=io.doc(p['native_cycle'])
    manifest=io.doc(p['frozen_manifest'])
    geom=io.doc(p['inventory'])['phase12']['material_geometry']
    io.require(manifest['source_fields_sha256']==geom and
               all(io.digest(a.cache/k)==h for k,h in geom.items()),'Different original natural material files')
    freezer=io.module(p['freezer'])
    with tempfile.TemporaryDirectory(prefix='q151-neighbour-replay-',dir=a.grid_dir) as td:
        frozen,upstream=freezer.freeze(Path(td),manifest)
        model=native['model_source_sha256']
        io.require(not [name for name in model if Path(name).stem in sys.modules] and
                   all(io.digest(frozen/io.safe(k))==v for k,v in model.items()),'Different frozen numerical sources')
        sys.path.insert(0,str(frozen))
        try:
            geometry=io.module(p['frame_worker'])
            ctrl,oracle,make,frame=geometry.frame(child,p,paths,guard)
            loaded={k:Path(sys.modules[Path(k).stem].__file__).resolve()
                    for k in model if Path(k).stem in sys.modules}
            io.require(all(v==(frozen/io.safe(k)).resolve() for k,v in loaded.items()),
                       'Different imported material frame')
            old.input_point(p,paths['field'])
            observe(child,p,q,ctrl,oracle,make,old,frame,mark)
        finally:
            sys.path.remove(str(frozen))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,required=True)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        io.save(args.out/'H080_neighbour_same_point_replay_stop.json',
            dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
                 new_equilibria=0,new_accepted_fields=0))
        raise
