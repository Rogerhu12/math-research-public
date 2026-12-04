"""Continue the measured M24/+12 return-to-310-degree state and its saved G5 derivative."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace
from zipfile import ZipFile


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def read_archive(pack, run, registration, *, original):
    import numpy as np
    raw = lambda a: sha256(np.ascontiguousarray(a).tobytes()).hexdigest()

    def member(name):
        data = pack.read(name)
        ref = run['outputs'][name]
        check(len(data) == ref['bytes'] and sha256(data).hexdigest() == ref['sha256'], 'Changed member ' + name)
        return data

    def obj(name):
        return json.loads(member(name))

    check(run['case'] == registration['case'] and run['run_id'] == str(registration['run']) and
          run['source_sha'] == registration['source_sha'] and run['solver_step'] == registration['producer_solver_step'] and
          run['script_sha256'] == registration['producer_sha256'], 'Different signed producer or run')
    comparison = obj('comparison.json')
    frame = obj('natural_frame/frame.json')
    p = obj('field/progress.json')
    o = p['observed']
    c = p['model_contract']
    state = 'field/' + p['file']
    grad = 'field/saved_g5_' + p['x_sha256'] + '.npz'
    check(run['outputs'][state]['sha256'] == p['state_sha256'] == registration['state_sha256'] and
          run['outputs'][grad]['sha256'] == registration['saved_gradient_sha256'] and
          run['outputs']['natural_frame/frame.json']['sha256'] == registration['natural_frame_sha256'],
          'Different physical endpoint, derivative or natural frame')
    with np.load(BytesIO(member(state)), allow_pickle=False) as f:
        x, d, md = f['x'], f['d'], json.loads(f['metadata'].item())
    with np.load(BytesIO(member(grad)), allow_pickle=False) as f:
        gs, gm = f['gradient'], json.loads(f['metadata'].item())
    contract_sha = sha256(json.dumps(c, sort_keys=True).encode()).hexdigest()
    control_key = dict(signed_model=contract_sha, theta_radians=float(c['theta']).hex(), W=c['W'], A=c['A'],
                       gap='fixed', end='sync', penalty=256., finger_stiffness=None)
    op = sha256(json.dumps(control_key, sort_keys=True, separators=(',',':')).encode()).hexdigest()
    check(all(md[k] == p[k] for k in ('origin','rule','model_contract','observed','x_sha256','d_sha256')) and
          raw(x) == gm['x'] == p['x_sha256'] == registration['x_sha256'] and
          x.shape == gs.shape == (3555,) and raw(gs) == gm['g'] and gm['numeric_shape'] == [3555] and
          np.array_equal(d, np.zeros(2)) and raw(d) == p['d_sha256'] and
          gm['owner'] == op == o['operator_identity'] and abs(gm['Nmm']/1000-o['shell_J']) < 2e-12 and
          c['physical_coordinates'] == 3555 and c['allowed'] == 3548 and c['M'] == c['K'] == 24 and
          c['contact'] == [96,3072,256.] and c['source'] == p['rule'] == 'g5t512' and
          (p['origin']['index'],p['origin']['theta_deg'],p['origin']['direction']) == (82,310,'decreasing') and
          o['proper_pose'] and o['constraint_residual'] < 1e-7 and
          frame['A'] == c['A'] and frame['H0'] == c['H0'] and frame['W'] == c['W'] and
          frame['literal_old_columns'] and len(frame['chunks']) == 18 and frame['added_allowed']['shape'] == [3555,576],
          'Different current physical state, seven controls or natural tangent')
    checked = []
    for matrix in [v['values'] for v in frame['chunks']] + [frame['added_allowed']]:
        h = sha256()
        rows = 0
        for part in matrix['parts']:
            ref = part['ref']
            path = 'natural_frame/' + ref['path']
            check(run['outputs'][path]['sha256'] == ref['npz_sha256'], 'Wrong natural block registration')
            with np.load(BytesIO(member(path)), allow_pickle=False) as f:
                arr = f['values']
            check(part['start'] == rows and list(arr.shape) == ref['shape'] and raw(arr) == ref['raw_sha256'] and
                  part['stop'] == rows+len(arr), 'Changed natural matrix rows')
            h.update(np.ascontiguousarray(arr).tobytes())
            rows += len(arr)
        check(rows == matrix['shape'][0] and h.hexdigest() == matrix['raw_sha256'], 'Different natural matrix')
        checked.append(h.hexdigest())
    if original:
        check(obj('failure_small.json')['type']=='TimeoutError' and o['projected_inf']>2e-5 and
              comparison['producer_sha256']==c['producer']==run['script_sha256'] and
              comparison['plan_sha256']==c['plan']==registration['original_plan_sha256'] and
              comparison['stage']=='all 576 additional Cartesian works measured','Different physical budget stop')
    return dict(state=state,state_sha256=p['state_sha256'],raw_x=p['x_sha256'],raw_d=p['d_sha256'],
        gradient=grad,raw_gradient=gm['g'],operator=op,current=o,embedded=obj('initial.json')['observed'],
        retained_gradient_inf=comparison['retained_inf'],added_gradient_inf=comparison['added_inf'],
        natural=dict(A=c['A'],W=c['W'],H0=c['H0'],columns_restored=576,allowed_columns_restored=576,
                     verified_slab_arrays=checked,allowed_dimension=3548),
        spectrum='unmeasured at this nonstationary iterate')


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Wrong registered continuation')
    plan=json.loads(a.plan.read_bytes())
    q=plan['actual']
    if a.verify_only:
        check(digest(a.manifest)==q['receipt_sha256'] and digest(a.zip)==q['zip_sha256'] and
              a.zip.stat().st_size==q['zip_bytes'],'Different official archive')
        with ZipFile(a.zip) as z: summary=read_archive(z,json.loads(a.manifest.read_bytes()),q,original=True)
        save(a.out,dict(source=q,plan_sha256=a.plan_sha256,verified=summary))
        return 0

    from contact_F15_30deg_fine_4f20805d import BASE
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    import contact_H080_sync_return310_measured_phase_M20_to_M24_4f20805d as original
    from unittest.mock import patch
    for name, expected in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==expected,'Changed continuation implementation '+name)
    original_plan=BASE/q['original_plan']
    check(digest(original_plan)==q['original_plan_sha256'] and digest(original.__file__)==q['producer_sha256'],
          'Different original calculation')
    allow_prefixes={'natural_frame','initial_work','field','reference_arrays'}
    replay={}
    def restore(inner):
        source=q
        if a.resume:
            check(digest(a.resume)==a.resume_sha256,'Different secondary archive')
            source=json.loads(a.resume.read_bytes())
        run,z=branch_archive(source,a.grid_dir/'continuation_archive')
        with z:
            evidence=read_archive(z,run,source,original=not a.resume)
            replay.update(evidence)
            if a.resume:
                prior=json.loads(z.read('continuation.json'))
                check(run['outputs']['continuation.json']['sha256']==sha256(z.read('continuation.json')).hexdigest() and
                      prior['original']==q and prior['plan_sha256']==a.plan_sha256 and
                      source['producer_sha256']==digest(__file__),'Different secondary calculation')
            for key,ref in run['outputs'].items():
                path=Path(key)
                if key not in ('initial.json','comparison.json') and not (path.parts and
                      path.parts[0] in allow_prefixes and path.suffix in ('.npz','.json')):
                    continue
                check(not path.is_absolute() and '..' not in path.parts,'Invalid physical archive member')
                data=z.read(key)
                check(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'],'Invalid '+key)
                # Reuse the last iterate for a short true-energy gradient search before rebuilding the current Hessian.
                if not a.resume and key=='field/first_order.json':
                    path=Path('earlier_first_order.json')
                dest=a.out/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
            save(a.out/'continuation.json',dict(plan_sha256=a.plan_sha256,producer=digest(__file__),
                original=q,resumed_from=source,measured=evidence))
    inner=SimpleNamespace(**vars(a));inner.plan=original_plan;inner.plan_sha256=q['original_plan_sha256']
    prior_solver=original.stationary_field
    def continued(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face=None):
        import numpy as np
        prior_read=ctrl.read
        matched=False
        def measured(rule,x,d):
            nonlocal matched
            owner=sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
            verify=rule is high and not matched and owner==replay['raw_x']
            if verify:
                check(owner in high.values,'Signed derivative was not restored before the source read')
                before=high.traversals
            result=prior_read(rule,x,d)
            if verify:
                actual=result[2];old=replay['current']
                keys=('membrane_J','bending_J','shell_J','total_potential_J','projected_inf','projected_l2',
                      'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N','amplitude_ratio')
                check(before==high.traversals and ctrl.operator_identity==replay['operator'] and
                      ctrl.W.shape==(3555,3548) and ctrl.A.shape==(7,3555) and actual['proper_pose'] and
                      actual['constraint_residual']<1e-7 and all(np.allclose(actual[k],old[k],atol=2e-8,rtol=2e-7) for k in keys),
                      'Different measured terminal gradient, constraints, forces or split polar moments')
                matched=True
                save(folder/'received_field_replay.json',dict(x=owner,gradient=replay['raw_gradient'],
                     source_traversals=high.traversals-before,checks={k:actual[k] for k in keys}))
            return result
        with patch.object(ctrl,'read',measured):
            return prior_solver(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face)
    with patch.object(original,'restore',restore),patch.object(original,'stationary_field',continued):
        return original.run(inner)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    for k in ('cache','grid-dir','manifest','zip','resume'):ap.add_argument('--'+k,type=Path)
    ap.add_argument('--resume-sha256');ap.add_argument('--verify-only',action='store_true')
    ap.add_argument('--tile-rings',type=int,default=4);ap.add_argument('--kernel-cache-mib',type=float,default=7500)
    ap.add_argument('--minutes',type=float,default=270)
    args=ap.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256) or (args.verify_only and not(args.zip and args.manifest)) or (not args.verify_only and not(args.cache and args.grid_dir)):
        ap.error('Incomplete physical inputs or archive registration')
    if not args.verify_only:
        os.environ.update(OPENBLAS_CORETYPE='Zen',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1',
            NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
    try:sys.exit(run(args))
    except Exception as exc:
        if not args.verify_only:
            import traceback
            save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-3200:]))
        raise
