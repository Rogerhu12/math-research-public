"""Algebraic model audit using only the measured H040 return105 direction documents.

No new trial is sent to the contact or shell operators. Fit earlier total
gradient changes, then evaluate predictions on later accepted steps that
were not used for that fit. Never replace an actual work or a stationarity test.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import time
from unittest.mock import patch
import urllib.request
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key] = '1'

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
import recover_artifacts_with_official_rate_limit_wait_4f20805d as limits

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H040-fixed-return105-stored-total-secant-audit-v1'
CASE = 'read-H040-return105-70-real-steps-predict-held-out-gradients'
OUTPUT = 'H040_return105_actual_secant_prediction_checks.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def raw(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def file_digest(path):
    return sha256(path.read_bytes()).hexdigest()


def ref(path):
    return [path.resolve().relative_to(BASE).as_posix(), file_digest(path)]


def signed(pair):
    path = BASE / pair[0]
    check(ref(path) == pair and path.is_file() and not path.is_symlink()
          and path.stat().st_size < 100000, 'Changed receipt ' + pair[0])
    return json.loads(path.read_bytes())


def fetch(spec, name):
    if not name.exists() or name.stat().st_size != spec['archive_bytes'] or file_digest(name) != spec['archive_sha256']:
        original = urllib.request.OpenerDirector.open
        waiter = limits.RateWait(original, time.time() + limits.WAIT_BUDGET_SECONDS)
        def limited(opener, url, *args, **kwargs):
            return waiter.open(opener, url, *args, **kwargs)
        with patch.object(urllib.request.OpenerDirector, 'open', limited):
            transport.archive_download(spec, name)
    check(name.stat().st_size == spec['archive_bytes'] and file_digest(name) == spec['archive_sha256'],
          'Different physical archive')


def member(bank, name, size, digest):
    info = bank.getinfo(name)
    check(0 < info.file_size == size < 5000000, 'Different saved member size')
    body = bank.read(info)
    check(sha256(body).hexdigest() == digest, 'Different accepted history member')
    return body


def read_signed_history(bank, actual, steps, directions):
    check(len(bank.namelist()) == len(set(bank.namelist())), 'Duplicate ZIP member')
    state = actual['current']['accepted_state_member']
    check(state['member'] == 'accepted_material_field.npz', 'Unexpected restart location')
    with np.load(BytesIO(member(bank, state['member'], *state['bytes_sha256'])), allow_pickle=False) as z:
        saved = json.loads(z['metadata'].item())
        x, d, S, shell_y = (z[key].copy() for key in ('x','d','secant_s','secant_y'))
    check(saved['payload'] == state['payload'] == list(map(raw, (x,d,S,shell_y)))
          and len(saved['history']) == len(steps) == 70 and len(directions) == 71
          and S.shape == shell_y.shape == (70,650) and x.shape == (657,) and d.shape == (2,)
          and np.isfinite(S).all() and saved['radius'] == state['radius']
          and actual['current']['x'] == raw(x) and actual['current']['d'] == raw(d),
          'Different signed accepted sequence')
    gradients, contracts = [], set()
    for i, row in enumerate(directions):
        source = row['source']
        name = 'return105_direction_history/' + str(i) + '/direction.npz'
        check(source['member'] == name and row['i'] == i, 'Different direction member order')
        with np.load(BytesIO(member(bank, name, source['bytes'], source['sha256'])), allow_pickle=False) as z:
            meta = json.loads(z['metadata'].item())
            a = {key:z[key].copy() for key in z.files if key != 'metadata'}
        check(set(a) == {'x','d','gradient','delta'} and meta['payload'] == {k:raw(v) for k,v in a.items()}
              and a['gradient'].shape == a['delta'].shape == (650,) and a['x'].shape == (657,)
              and all(v.dtype == np.dtype('float64') and np.isfinite(v).all() for v in a.values())
              and meta['i'] == i and meta['d'] == raw(a['d']) == raw(d) == row['d']
              and meta['gradient'] == raw(a['gradient']) == row['parent_projected']
              and meta['delta'] == raw(a['delta']) == row['delta']
              and meta['x'] == raw(a['x']) == row['parent_x'], 'Different TOTAL history')
        contracts.add(tuple(meta[k] for k in ('operator','W','A','H0')))
        gradients.append(a['gradient'])
        if i:
            check(meta['x'] == steps[i-1]['x'] == saved['history'][i-1]['x']
                  and float(np.abs(a['gradient']).max()) == steps[i-1]['residual'],
                  'Mismatch between accepted endpoint and following gradient')
        if i == len(steps):
            check(meta['x'] == raw(x), 'Different current state')
            continue
        accepted = steps[i]
        check(accepted['i'] == i and accepted['measured_decision']['accepted'] is True
              and accepted['alpha'] == saved['history'][i]['alpha']
              and accepted['parent_x'] == row['parent_x'] and accepted['delta'] == row['delta']
              and raw(S[i]) == raw(accepted['alpha'] * a['delta']),
              'Different physical step in the recorded frame')
    check(len(contracts) == 1, 'Inconsistent original direction coordinates')
    G = np.stack(gradients)
    return S, G, np.diff(G, axis=0), state['radius'], list(next(iter(contracts)))


def norm(a):
    return float(np.linalg.norm(a))


def magnitudes(a):
    return dict(inf=float(np.abs(a).max()), l2=norm(a))


def summary(values):
    x = np.asarray(values, dtype=float)
    return dict(min=float(x.min()), median=float(np.median(x)), max=float(x.max()))


def subspace(images, right, rtol):
    # The columns are independently scaled before truncation; do not
    # form a squared normal equation or extrapolate retained zero modes.
    u, sigma, vt = np.linalg.svd(images, full_matrices=False)
    keep = sigma > rtol * sigma[0]
    check(sigma[0] > 0 and keep.any(), 'No usable signed history directions')
    z = vt[keep].T @ ((u[:,keep].T @ right) / sigma[keep])
    return z, int(keep.sum()), float(sigma[0]/sigma[keep][-1])


def evaluate(S, Y, G, width, rtol, radius):
    # For prediction at index i only information at states through i
    # is used for fitting. The step S[i] is the input known afterwards;
    # its observed gradient change Y[i] is only the test response.
    held = []
    for i in range(56,70):
        steps, changes = S[i-width:i].T, Y[i-width:i].T
        scale = np.linalg.norm(steps, axis=0)
        check(np.all(scale > 0) and norm(S[i]) > 0 and norm(Y[i]) > 0, 'Zero measured step or change')
        X, D = steps/scale, changes/scale
        weights, rank, cond = subspace(X, S[i], rtol)
        predicted = D @ weights
        held.append(dict(i=i, rank=rank, condition=cond,
            step_outside_span=norm(S[i] - X @ weights)/norm(S[i]),
            error_vs_zero_change=norm(predicted - Y[i])/norm(Y[i]),
            actual_next_inf=magnitudes(G[i+1])['inf'],
            estimated_next_inf=magnitudes(G[i] + predicted)['inf'],
            amplification=norm(weights)/norm(S[i])))
    # Separately inspect what part of the already known terminal gradient
    # is in the span of recent measured changes. This is NOT a trial.
    changes, steps = Y[-width:].T, S[-width:].T
    t = np.linalg.norm(changes, axis=0)
    check(np.all(t > 0), 'Zero terminal change')
    z, rank, cond = subspace(changes/t, -G[-1], rtol)
    movement = (steps/t) @ z
    change = (changes/t) @ z
    size = norm(movement)
    factor = min(1., radius/size) if size else 1.
    forecast = G[-1]+factor*change
    slope = float(G[-1] @ (factor*movement))
    return dict(width=width, relative_svd_cut=rtol,
        held_out_step_range=[56,69], held_out_count=len(held),
        step_fraction_unrepresented=summary([r['step_outside_span'] for r in held]),
        relative_change_error=summary([r['error_vs_zero_change'] for r in held]),
        better_than_zero_change=sum(r['error_vs_zero_change'] < 1 for r in held),
        held_out_rank=summary([r['rank'] for r in held]),
        coefficient_amplification=summary([r['amplification'] for r in held]),
        held_out=held,
        terminal_descriptive_fit=dict(rank=rank, condition=cond, unscaled_step_length=size,
            scaled_by_radius=factor, coefficient_l1=float(np.abs(z/t).sum())*factor,
            linear_slope_Nmm=slope, descent=slope < 0, predicted_gradient=magnitudes(forecast),
            predicted_gradient_l2_ratio=norm(forecast)/norm(G[-1]),
            actual_trial_evaluated=False, measured_terminal_change=None))


def audit(S, G, Y, radius):
    work = np.einsum('ij,ij->i', S,Y)
    sn = np.linalg.norm(S,axis=1)
    yn = np.linalg.norm(Y,axis=1)
    check(np.all(sn > 0) and np.all(yn > 0), 'Missing measured direction lengths')
    rate = work/(sn*sn)
    secants = dict(accepted_steps=70, measured_total_gradients=71,
        positive_count=int(np.count_nonzero(work > 1.e-9*sn*yn)),
        gradient_raw=raw(G), accepted_steps_raw=raw(S), measured_total_differences_raw=raw(Y),
        whole_directional_curvature=summary(rate), last14_directional_curvature=summary(rate[-14:]),
        last14_measured_inf=[magnitudes(v)['inf'] for v in G[-14:]],
        terminal=magnitudes(G[-1]), measured_radius=radius)
    cutoffs = (1.e-3, 1.e-6)
    comparisons = [evaluate(S,Y,G,n,t,radius) for n in (6,12,24,40) for t in cutoffs]
    return dict(measured=secants, comparisons=comparisons,
        interpretation='Forward tests use the actual accepted step but exclude its gradient change from the fit. '
                       'A relative change error of one matches a zero-change predictor. '
                       'The terminal inverse fits describe only the measured span, not the true residual of any new point.',
        held_out_is_independent_scientific_convergence=False, current_direction_changed=False,
        new_material_integrations=0, new_equilibria=0, new_physical_trials=0,
        scientific_acceptance_changed=False)


def run(a):
    request = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    p = signed(request)
    check(p['schema'] == SCHEMA and p['entry'] == ref(HERE) and p['case'] == os.environ['CASE'] == CASE
          and p['transport'] == ref(Path(transport.__file__)) and p['rate_wait'] == ref(Path(limits.__file__))
          and file_digest(Path(transport.recover.__file__)) == limits.ORIGINAL_SHA256,
          'Changed signed audit or archive transport')
    actual = signed(p['measured'])
    check(actual['accepted_prefix_matches'] and actual['source_read_complete']
          and actual['accepted_steps_count'] == 70 and actual['earlier_accepted_count'] == 63
          and actual['physical_archive'] == p['archive'] and actual['current']['reported_matches_pointer']
          and actual['latest_direction']['i'] == 70
          and actual['latest_direction']['trials'][0]['uniform']['done'] == 1505,
          'Different completed observations or current unfinished trial')
    rows = {}
    for name in ('accepted_steps','directions'):
        part, = actual['history_documents'][name]
        path = Path(p['measured'][0]).with_name(part['file'])
        page = signed([path.as_posix(),part['sha256']])
        check((BASE/path).stat().st_size == part['bytes'] and page['offset'] == 0 and
              page['category'] == name and len(page['rows']) == part['count'],
              'Different full history receipt ' + name)
        rows[name] = page['rows']
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    archive = a.grid_dir / 'retained_H040_return105_directions.zip'
    fetch(p['archive'], archive)
    with ZipFile(archive) as bank:
        S,G,Y,radius,identity = read_signed_history(bank, actual, rows['accepted_steps'], rows['directions'])
    check(magnitudes(G[-1])['inf'] == actual['current']['producer_reported_field']['projected_inf'],
          'Different current projected gradient maximum')
    result = audit(S,G,Y,radius)
    result.update(schema=SCHEMA, case=CASE, entry=p['entry'], request=request,
        source=p['measured'], documents=actual['history_documents'], archive=p['archive'],
        contract=dict(zip(('operator','W','A','H0'),identity,strict=True)),
        execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                       source_commit=os.environ['GITHUB_SHA']), numpy=np.__version__)
    body = (json.dumps(result,separators=(',',':'),allow_nan=False)+'\n').encode()
    check(len(body)<95000, 'Oversized algebraic report')
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out/OUTPUT).write_bytes(body)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
