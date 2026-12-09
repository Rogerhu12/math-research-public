"""Read saved free50 optimizer scalars from the exact completed 548 archive.

No shell model is imported, no source integral is evaluated, and no equilibrium
or direction is recomputed. Recorded potential subtraction is not paired work.
"""
import argparse
import ast
import gzip
import hashlib
import importlib.util
from io import BytesIO
import json
import math
import os
from pathlib import Path, PurePosixPath
import sys
from tempfile import TemporaryDirectory
import time
import urllib.error
import urllib.request
from unittest.mock import patch
from zipfile import ZipFile
import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-free50-saved-model-scalars-v1'
RESULT = 'H080_free50_actual_saved_recent_models_and_ordinary_decisions.json'
FAILURE = 'H080_free50_saved_model_scalar_read_failure.json'
EPOCH = 'held_recent_positive_total_gradient_search'
MODELS = 'held_recent_positive_total_gradient_models'
MODE = 'recent positive total-gradient L-BFGS'
RECOVER_SHA = 'e00dc492192dabf4816ccf776523b4083595dd2ea5a4be23c0a6b98368eaf51a'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def raw(array):
    return sha(np.ascontiguousarray(array).tobytes())


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    body = encoded(value)
    check(len(body) < 100000, 'Scalar result exceeds the original whole-text limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    target = path.with_suffix('.writing')
    target.write_bytes(body)
    target.replace(path)


def signed(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE), 'Different signed local scope')
    data = path.read_bytes()
    check(len(data) < 100000 and sha(data) == ref[1], 'Different signed small source ' + ref[0])
    return data


def load_module(path, expected, name):
    check(sha(path.read_bytes()) == expected, 'Different archive recovery implementation')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    check(Path(module.__file__).resolve() == path.resolve(), 'Different loaded recovery path')
    return module


def downloader(p):
    text = signed(p['transport']).decode()
    nodes = [n for n in ast.parse(text).body
             if isinstance(n, ast.FunctionDef) and n.name in ('require', 'archive_download')]
    check([n.name for n in nodes] == ['require', 'archive_download'],
          'Different original exact archive transport')
    recovery = BASE.parent / 'scripts' / 'resume_a1252693' / 'recover_artifacts.py'
    recover = load_module(recovery, RECOVER_SHA, '_q151_free50_scalars_recovery')
    scope = dict(hashlib=hashlib, urllib=urllib, recover=recover)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(BASE/p['transport'][0]), 'exec'), scope)
    signed(p['rate'])
    rate = load_module(BASE/p['rate'][0], p['rate'][1], '_q151_free50_scalars_rate')
    return scope['archive_download'], recover, rate


def member(z, ref):
    check(len(ref) == 3 and isinstance(ref[0], str) and type(ref[1]) is int
          and 0 < ref[1] < 5000000, 'Different signed archive member')
    name = PurePosixPath(ref[0])
    check(not name.is_absolute() and '..' not in name.parts and name.as_posix() == ref[0],
          'Different archive member path')
    data = z.read(ref[0])
    check(len(data) == ref[1] and sha(data) == ref[2], 'Changed archived member ' + ref[0])
    return data


def actual_member(z, name):
    item = z.getinfo(name)
    check(0 < item.file_size < 5000000, 'Different ordinary metadata or small array size')
    data = z.read(name)
    return data, [name, len(data), sha(data)]


def arrays(z, ref):
    data = member(z, ref)
    with np.load(BytesIO(data), allow_pickle=False) as bank:
        metadata_text = bank['metadata'].item()
        m = json.loads(metadata_text)
        check(isinstance(m.get('payload'), dict), 'Different named array payload')
        values = {k:bank[k].copy() for k in m['payload']}
        check(set(bank.files) == {'metadata', *values}, 'Different array members')
    check(all(v.dtype.kind == 'f' and v.dtype.itemsize == 8 and np.isfinite(v).all()
              for v in values.values()) and {k:raw(v) for k,v in values.items()} == m['payload'],
          'Different saved finite array payload')
    owner = m['owner'] if set(m) == {'owner', 'payload'} else {k:v for k,v in m.items() if k != 'payload'}
    return owner, values, dict(bytes=len(metadata_text.encode()), sha256=sha(metadata_text.encode()))


def read_saved(p, a):
    for ref in p['original_sources']:
        signed(ref)
    current = json.loads(signed(p['received']))
    previous = json.loads(signed(p['previous_received']))
    cr = current['complete_readback']
    compressed_path = (BASE / p['complete_readback'][0]).resolve()
    check(compressed_path.is_relative_to(BASE) and
          p['complete_readback'][1:] == cr['source'][1:] and
          compressed_path.name == cr['source'][0], 'Different complete readback path')
    compressed = compressed_path.read_bytes()
    check(len(compressed) == cr['source'][1] and sha(compressed) == cr['source'][2],
          'Different complete readback bytes')
    body = gzip.decompress(compressed)
    check(len(body) == cr['uncompressed_bytes'] and sha(body) == cr['uncompressed_sha256'],
          'Different complete readback expansion')
    full = json.loads(body)
    omitted = {'complete_readback', 'abandoned_unfinished', 'recent_total_gradient_models'}
    check({k:v for k,v in full.items() if k not in omitted}
          == {k:v for k,v in current.items() if k not in omitted},
          'Different compact and complete original receipt')
    rows = full['recent_total_gradient_models']
    history = full['accepted_field']['history']
    before = previous['accepted_field']['history']
    check(full['case'] == previous['case'] == 'H080_free50' and
          full['archive_read_complete'] and full['archive'] == p['archive'] and
          full['producer'] == p['original_sources'][0] and
          full['producer_request'] == p['producer_request'] and
          full['expected_execution'] == [p['archive'][k] for k in ('run_id', 'job_id', 'source_commit')] and
          full['previous_measurement'] == p['previous_received'] and
          len(history) == 53 and len(before) == 47 and history[:47] == before and
          len(rows) == 19 and len({r['i'] for r in rows}) == len(rows) and
          len(rows) == current['recent_total_gradient_models']['entries'] and
          full['material_frame'] == previous['material_frame'] and
          full['frame_A_W'] == previous['frame_A_W'] and full['K36_replay'] == previous['K36_replay'],
          'Different completed free50 producer, accepted prefix or model table')
    trial_rows = full['search']['trials']
    trials = [dict(zip(trial_rows['columns'], row)) for row in trial_rows['rows']]
    pending = full['search']['current_or_pending_material']
    active = [pending[i] for i in full['active_trial_material_rows']]
    check(full['current_x_d'] == [full['accepted_field'][k] for k in ('x', 'd')] and
          full['search']['latest_parent_is_current'] and
          full['search']['latest_direction']['iteration'] == 53 and len(active) == 1 and
          active[0]['uniform']['done'] == 288 and active[0]['uniform']['total'] == 2218 and
          any(t['alpha'] == 1 and [t['x'], t['d']] == [active[0]['x'], active[0]['d']] for t in trials),
          'Different retained iteration-53 direction or material cursor')
    download, recover, rate = downloader(p)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    original_open = urllib.request.OpenerDirector.open
    waiter = rate.RateWait(original_open, time.time() + rate.WAIT_BUDGET_SECONDS)
    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)
    with TemporaryDirectory(dir=a.grid_dir) as temporary:
        path = Path(temporary) / 'original_548.zip'
        with patch.object(urllib.request.OpenerDirector, 'open', limited_open):
            job = recover.metadata('/actions/jobs/' + str(p['archive']['job_id']))
            origin = full['recent_total_gradient_origin']
            check(job['id'] == p['archive']['job_id'] and job['run_id'] == p['archive']['run_id'] and
                  job['head_sha'] == p['archive']['source_commit'] and job['name'] == origin['case'],
                  'Different actual original physical job')
            download(p['archive'], path)
        check(path.stat().st_size == p['archive']['archive_bytes'] and
              sha(path.read_bytes()) == p['archive']['archive_sha256'], 'Different complete original ZIP')
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(names) == len(set(names)), 'Duplicate original ZIP member')
            check(json.loads(member(z, full['recent_total_gradient_origin_member'])) == origin,
                  'Different true physical producer marker')
            restored = json.loads(member(z, full['restored_input_receipt']))
            check(restored['received'] == p['previous_received'] and
                  restored['accepted_steps'] == 47 and
                  restored['accepted_source'] == previous['accepted_field']['state']['source'],
                  'Different actual inherited accepted field')
            check(len(member(z, full['accepted_field']['state']['source'])) ==
                  full['accepted_field']['state']['source'][1], 'Different current accepted field bytes')
            items, by_iteration = [], {}
            for row in sorted(rows, key=lambda r:r['i']):
                i = row['i']
                check(row['mode'] in (MODE, 'new diagonal descent') and
                      row['direction'][0] == EPOCH+'/'+str(i)+'/direction.npz',
                      'Different registered recent direction path or mode')
                owner, vectors, direction_meta = arrays(z, row['direction'])
                check(set(vectors) == {'x', 'd', 'gradient', 'delta'} and
                      vectors['x'].shape == (1875,) and vectors['d'].shape == (2,) and
                      vectors['gradient'].shape == vectors['delta'].shape == (1869,) and
                      owner['i'] == i and owner['mode'] == row['mode'] and
                      [owner['x'], owner['d'], owner['projected'], owner['delta']] ==
                      [raw(vectors[k]) for k in ('x', 'd', 'gradient', 'delta')] and
                      owner['origin']['epoch'] == origin['epoch'],
                      'Different saved direction dimensions or identity')
                record, inputs, model_meta = None, {}, None
                radius, slope = float(owner['radius']), float(owner['slope_Nmm'])
                scale, quadratic = None, None
                if row['mode'] == MODE:
                    check(row['inputs'][0] == MODELS+'/'+str(i)+'/model.npz',
                          'Different registered recent model path')
                    model, inputs, model_meta = arrays(z, row['inputs'])
                    record = model['record']
                    check(set(inputs) == {'seed_diagonal', 'steps', 'total_differences'} and
                          inputs['seed_diagonal'].shape == (1869,) and
                          inputs['steps'].shape == inputs['total_differences'].shape ==
                            (record['selected_pairs'], 1869) and 1 <= record['selected_pairs'] <= 4 and
                          np.all(inputs['seed_diagonal'] > 0), 'Different saved model dimensions')
                    check(owner['selector'] == full['producer'] and owner['choice']['model'] == row['inputs'] and
                          model['operator'] == full['material_frame']['operator'] and
                          model['policy'] == origin['epoch']['policy'] and
                          model['helper'] == origin['epoch']['proposal_helper'] and
                          all(owner[k] == value for k,value in model['parent'].items()) and
                          record['gradient'] == owner['projected'] and record['delta'] == owner['delta'] and
                          record['actual_slope_Nmm'] == owner['slope_Nmm'] and
                          record['radius'] == owner['radius'] and record['stored_secant_y_used'] is False and
                          [record[k] for k in ('seed_diagonal','steps','total_differences')] ==
                          [raw(inputs[k]) for k in ('seed_diagonal','steps','total_differences')],
                          'Different complete saved recent model identity')
                    scale = float(record['scale'])
                    check(math.isfinite(scale) and 0 < scale <= 1, 'Different recorded proposal scale')
                    quadratic = -scale*slope
                else:
                    check(row.get('inputs') is None, 'Unregistered fallback model inputs')
                norm = float(np.linalg.norm(vectors['delta']))
                parent_potential = float(owner['potential_Nmm'])
                check(all(math.isfinite(v) for v in (radius, slope, norm, parent_potential)) and
                      radius > 0 and slope < 0 and norm > 0, 'Different finite saved direction scalars')
                ulp = math.ulp(parent_potential)
                decisions = []
                prefix = EPOCH+'/'+str(i)+'/decision_'
                for name in sorted(n for n in names if n.startswith(prefix) and n.endswith('.json')):
                    data, decision_ref = actual_member(z, name)
                    check(len(data) < 100000, 'Oversized original decision JSON')
                    d = json.loads(data)
                    alpha = float(d['alpha'])
                    check(math.isfinite(alpha) and 0 < alpha <= 1 and
                          name == prefix+alpha.hex()+'.json' and
                          [d[k] for k in ('i','parent','parent_d','delta','mode')] ==
                          [owner[k] for k in ('i','x','d','delta','mode')] and
                          d['armijo_work_Nmm'] == 1.e-4*alpha*slope and type(d['accepted']) is bool and
                          math.isfinite(d['difference_Nmm']), 'Different original measured decision')
                    trial_name = EPOCH+'/'+str(i)+'/trial_'+alpha.hex()+'.npz'
                    trial_data, trial_ref = actual_member(z, trial_name)
                    tm, tv, _ = arrays(z, trial_ref)
                    check(set(tv) == {'x','d'} and tv['x'].shape == (1875,) and tv['d'].shape == (2,) and
                          [raw(tv[k]) for k in ('x','d')] == [d['x'],d['d']] and
                          [tm[k] for k in ('i','parent','travel','delta','operator','marker','alpha')] ==
                          [i,owner['x'],owner['d'],owner['delta'],owner['operator'],owner['origin'],alpha],
                          'Different actual decision trial coordinates')
                    if d['accepted']:
                        check(i < len(history) and
                              [history[i][k] for k in ('i','x','d','alpha','residual')] ==
                              [i,d['x'],d['d'],alpha,d['balance']], 'Different original accepted decision')
                    prediction = (-alpha*slope-.5*alpha*alpha*quadratic) if quadratic is not None else None
                    prediction = prediction if prediction is not None and math.isfinite(prediction) and prediction > 0 else None
                    decisions.append(dict(source=decision_ref, trial_source=trial_ref, alpha=alpha,
                        accepted=d['accepted'], trial_point=[d['x'],d['d']], balance=d['balance'],
                        ordinary_difference_Nmm=d['difference_Nmm'], ordinary_decrease_Nmm=-d['difference_Nmm'],
                        armijo_work_Nmm=d['armijo_work_Nmm'], parent_potential_Nmm=parent_potential,
                        ulp_at_parent_potential_Nmm=ulp, ordinary_difference_in_parent_ulps=d['difference_Nmm']/ulp,
                        paired_work_Nmm=None, inverse_BFGS_model_prediction_Nmm=prediction,
                        ordinary_difference_model_ratio=(-d['difference_Nmm']/prediction) if prediction else None,
                        protected_rule_next_radius_recomputed=max(1.e-8,min(radius,2*alpha*norm))
                          if d['accepted'] else None))
                check(sum(d['accepted'] for d in decisions) == (1 if i < len(history) else 0),
                      'Different complete accepted-decision count')
                item=dict(i=i, mode=row['mode'], parent=[owner['x'],owner['d']], direction=row['direction'],
                    model=row.get('inputs'), direction_metadata=direction_meta, model_metadata=model_meta,
                    array_shapes={k:list(v.shape) for k,v in inputs.items()},
                    selected_pairs=record['selected_pairs'] if record else None,
                    seed_kind='saved positive diagonal' if record else 'original diagonal fallback', gamma=None,
                    unscaled_norm=record['unscaled_norm'] if record else None,
                    unscaled_slope_Nmm=record['unscaled_slope_Nmm'] if record else None,
                    scale=scale, radius=radius, radius_limited_record=(scale < 1) if scale is not None else None,
                    recorded_scaled_norm=scale*record['unscaled_norm'] if record else None, delta_norm_recomputed=norm,
                    delta_norm_over_radius=norm/radius, actual_slope_Nmm=slope,
                    derived_inverse_BFGS_direction_curvature_Nmm=quadratic,
                    decisions=decisions, actual_next_radius=None, actual_next_radius_source=None)
                items.append(item)
                by_iteration[i]=item
            check(53 in by_iteration and by_iteration[53]['direction'] ==
                  full['search']['latest_direction']['source'] and
                  by_iteration[53]['parent'] == full['current_x_d'], 'Missing retained current direction')
            for item in items:
                i=item['i']
                if i+1 in by_iteration:
                    item['actual_next_radius']=by_iteration[i+1]['radius']
                    item['actual_next_radius_source']=by_iteration[i+1]['direction']
                elif i+1 == len(history):
                    item['actual_next_radius']=full['accepted_field']['state']['radius']
                    item['actual_next_radius_source']=full['accepted_field']['state']['source']
            stops={}
            for name,row in full['producer_stop'].items():
                stop=json.loads(member(z,row['source']))
                check({k:stop[k] for k in row['stop']}==row['stop'],'Different recorded producer STOP')
                stops[name]=dict(source=row['source'],type=stop.get('type'),error=stop.get('error'),
                    identical_to_previous_record=previous['producer_stop'].get(name)==row)
    return dict(schema=SCHEMA, execution=dict(run_id=os.environ.get('GITHUB_RUN_ID'),
        source_commit=os.environ.get('GITHUB_SHA')), entry=p['entry'], received=p['received'],
        previous_received=p['previous_received'], complete_readback=p['complete_readback'],
        original_sources=p['original_sources'], physical_archive=p['archive'],
        original_producer=origin, accepted_steps=53, preserved_accepted_prefix=47,
        preserved_history_prefix_equal=True, current_point=full['current_x_d'],
        current_source=full['accepted_field']['state']['source'], current_radius=full['accepted_field']['state']['radius'],
        coordinate_dimensions=full['material_frame']['shell_and_allowed'], frame_A_W=full['frame_A_W'],
        norm_scope='Original allowed-coordinate delta, not physical displacement norm',
        retained_current_direction=full['search']['latest_direction'], retained_trials=full['search']['trials'],
        retained_active_material=active, model_count=len(items), models=items, producer_stop=stops,
        model_prediction_scope='Derived inverse-BFGS quadratic: q=-scale*(delta dot g); prediction=-alpha*slope-alpha^2*q/2. This is a finite-arithmetic model diagnostic, not a measured physical tangent or paired work.',
        ordinary_difference_scope='Read original trial-minus-parent subtraction; ULP uses the saved parent potential. No compensated difference is invented.',
        observer_numpy_version=np.__version__,
        recomputed_norm_scope='Norms are recomputed from signed saved deltas in this observer; no bitwise replay of the original BLAS reduction is claimed.',
        new_integrations=0,new_equilibria=0,new_directions=0,scientific_acceptance_changed=False)


def run(a):
    ref=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    p=json.loads(signed(ref))
    check(p['schema']==SCHEMA and p['entry']==[str(HERE.relative_to(BASE)),sha(HERE.read_bytes())],
          'Different scalar extraction implementation')
    result=read_saved(p,a)
    save(a.out/RESULT,result)
    print(json.dumps(dict(models=result['model_count'],accepted_steps=result['accepted_steps'],
                          new_integrations=0,new_equilibria=0,new_directions=0)),flush=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/FAILURE,dict(type=type(exc).__name__,error=str(exc),
             new_integrations=0,new_equilibria=0,new_directions=0))
        raise
