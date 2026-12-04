"""Continue the signed return-295 degree, 839-coordinate G5 correction from its accepted budget checkpoint."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

# This chart used the Haswell dispatcher selected by this original OpenBLAS core name.
os.environ['OPENBLAS_CORETYPE'] = 'Zen'
os.environ['NPY_DISABLE_CPU_FEATURES'] = 'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[variable] = '1'
import numpy as np

BASE = Path(__file__).resolve().parents[1]


def require(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.partial')
    tmp.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
    tmp.replace(path)


def read_checkpoint(q, run, archive):
    require(run['run_id'] == str(q['run']) and run['case'] == q['case'] and
            run['source_sha'] == q['source_sha'] and run['solver_step'] == q['producer_solver_step'] == 'failure' and
            run['script_sha256'] == q['producer_sha256'] and run['job']['args'] == q['original_args'],
            'A different original run or operator was supplied')
    data = {}
    for name, expect in q['members'].items():
        b = archive.read(name)
        require(sha256(b).hexdigest() == expect == run['outputs'][name]['sha256'] and
                len(b) == run['outputs'][name]['bytes'], 'Invalid signed member ' + name)
        data[name] = b
    failure, summary, frame, first, same, p = [json.loads(data[name]) for name in
        ('failure_small.json', 'phase_work_summary.json', 'phase_frame.json',
         'field/first_order.json', 'same_field.json', 'field/progress.json')]
    require(failure['type'] == 'TimeoutError' and 'ctrl.read(high,px,pd)' in failure['traceback'] and
            p['origin'] == summary['parent'] == same['origin'] and p['origin']['index'] == 85 and
            p['origin']['direction'] == 'decreasing' and p['origin']['theta_deg'] == 295 and
            (frame['old_allowed_kept'], frame['additional_directions']) == (825,12) and
            first['owner'] == p['model_contract'] == same['model'], 'Different budget or chart')
    c = p['model_contract']
    require(all(c[k] == frame[k] for k in ('A','W','H0')) and
            (c['gap'], c['end'], c['contact_radial'], c['contact_angular'], c['penalty'], c['finger_stiffness'])
            == ('compliant','free',96,3072,128.,1.), 'Different held actuator')
    observed = p['observed']
    state_member = 'field/' + p['file']
    g_member = 'field/saved_g5_' + p['x_sha256'] + '.npz'
    require(q['members'][state_member] == p['state_sha256'], 'Different last physical snapshot')
    with np.load(BytesIO(data[state_member]), allow_pickle=False) as d:
        x,travel = d['x'].copy(),d['d'].copy()
        m = json.loads(d['metadata'].item())
    with np.load(BytesIO(data[g_member]), allow_pickle=False) as d:
        gs = d['gradient'].copy()
        gm = json.loads(d['metadata'].item())
    require((x.shape,travel.shape,gs.shape) == ((843,),(2,),(843,)) and
            gm['owner'] == observed['operator_identity'] and gm['x'] == raw(x) == p['x_sha256'] == m['x_sha256'] and
            raw(travel) == p['d_sha256'] == m['d_sha256'] and gm['g'] == raw(gs) and
            m['origin'] == p['origin'] and m['model_contract'] == c and m['observed'] == observed and
            m['rule'] == p['rule'] == 'g5t512' and np.array_equal(travel, observed['finger_travel_mm']) and
            abs(gm['Nmm'] - 1000*observed['shell_J']) < 2e-10, 'Different actual return endpoint or G5 derivative')
    receipt = dict(run=q['run'], case=q['case'], source=q['source_sha'], artifact_id=q['artifact_id'],
                   zip_sha256=q['zip_sha256'], run_sha256=q['receipt_sha256'], members=q['members'],
                   controlled_shell=837, independent_travels=2, operator=gm['owner'],
                   x_sha256=raw(x), d_sha256=raw(travel), gs_sha256=raw(gs),
                   original_F15_residual=same['original']['projected_inf'],
                   expanded_same_state_residual=summary['full_source_inf'], first_order=first['result'],
                   last_budget_state=observed, failure=failure['type'],
                   scope='The saved G5 iterate is the continuation seed. Its full residual exceeds 2e-5. No equilibrium or history comparison follows at this stage.')
    return receipt,x,travel,gs,gm


def main(a):
    require(digest(a.registration)==a.registration_sha256, 'Different signed continuation registration')
    q=json.loads(a.registration.read_bytes())
    if a.verify_only:
        require(a.run_json and a.zip and digest(a.run_json)==q['receipt_sha256'] and
                a.zip.stat().st_size==q['zip_bytes'] and digest(a.zip)==q['zip_sha256'], 'Different official objects')
        with ZipFile(a.zip) as archive:
            receipt,*_ = read_checkpoint(q,json.loads(a.run_json.read_bytes()),archive)
        write(a.out/'return295_budget_source.json',receipt)
        return 0
    import contact_H020_return295_phase_exact_pad_recovery_4f20805d as original
    from contact_source_fixed_tile_cache_4f20805d import attach
    require(digest(Path(original.__file__))==q['producer_sha256'] and
            digest(Path(attach.__code__.co_filename))==q['sample_cache_sha256'], 'Different numerical implementation')
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    run,archive=branch_archive(q,a.grid_dir/'partial')
    with archive:
        receipt,x,d,gs,meta=read_checkpoint(q,run,archive)
    write(a.out/'return295_budget_source.json',receipt)
    original_stationary=original.stationary_field
    def continue_at(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face):
        p=json.loads((folder/'progress.json').read_bytes())
        require(ctrl.operator_identity==meta['owner'] and origin==p['origin'] and contract==p['model_contract'] and
                p['x_sha256']==raw(x) and p['d_sha256']==raw(d) and ctrl.W.shape==(843,837) and ctrl.soft and
                high.name=='g5t512' and high.traversals==0, 'Different reconstructed field/operator')
        high.bind_signed(x,meta['Nmm'],gs,meta['material'])
        _,g,ob=ctrl.read(high,x,d)
        keys=('projected_inf','projected_l2','total_potential_J','shell_J','membrane_J','bending_J','finger_J',
              'contact_J','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio','finger_N')
        require(high.traversals==0 and g.shape==(839,) and ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                all(np.allclose(ob[k],p['observed'][k],rtol=2e-7,atol=2e-8) for k in keys),
                'Saved material and current two-finger values failed their same-state replay')
        stream=high.stream.stream
        require(stream.size==843 and len(stream.u)==512, 'Different G5 source sampler')
        stats=attach(stream,a.grid_dir,a.kernel_cache_mib,dict(operator=ctrl.operator_identity,plan=a.registration_sha256),guard)
        write(a.out/'actual_return_replay.json',dict(x=raw(x),d=raw(d),material_gradient=raw(gs),
              actual_projected_inf=ob['projected_inf'],actual_projected_l2=ob['projected_l2'],material_traversals=high.traversals))
        try:
            return original_stationary(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face)
        finally:
            write(a.out/'immutable_sample_cache.json',stats)
    original.stationary_field=continue_at
    args=argparse.Namespace(plan=BASE/q['original_plan'],plan_sha256=q['original_plan_sha256'],
         pad_recovery=BASE/q['pad_recovery'],pad_recovery_sha256=q['pad_recovery_sha256'],
         resume=a.registration,resume_sha256=a.registration_sha256,cache=a.cache,grid_dir=a.grid_dir,
         out=a.out,tile_rings=a.tile_rings,minutes=a.minutes,kernel_cache_mib=0)
    return original.run(args)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','out'): parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    for name in ('cache','grid-dir','zip','run-json'): parser.add_argument('--'+name,type=Path)
    parser.add_argument('--verify-only',action='store_true')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    a=parser.parse_args()
    try:
        raise SystemExit(main(a))
    except Exception as error:
        write(a.out/'failure_small.json',dict(type=type(error).__name__,message=str(error)[:700],traceback=traceback.format_exc()[-3600:]))
        raise
