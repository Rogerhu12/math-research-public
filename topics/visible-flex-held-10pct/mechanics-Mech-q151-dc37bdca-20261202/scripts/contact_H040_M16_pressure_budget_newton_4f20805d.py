"""Restart the exact accepted H0.4 pressure-patch G5 field at the deformed Newton stage."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import argparse
import json
import os
import traceback

os.environ.update(OPENBLAS_CORETYPE='Zen', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
                  MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1',
                  NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR')
import numpy as np

BASE = Path(__file__).resolve().parents[1]


def require(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def write(path, obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    pending=path.with_suffix(path.suffix+'.tmp')
    pending.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
    pending.replace(path)


def data(q,r,z):
    require((r['run_id'],r['case'],r['source_sha'],r['script_sha256'],r['solver_step']) ==
            (str(q['run']),q['case'],q['source_sha'],q['producer_sha256'],'failure') and
            r['job']['args']==q['original_args'], 'Wrong pressure branch or producer')
    def read(name):
        b=z.read(name)
        require(sha256(b).hexdigest()==q['members'][name]==r['outputs'][name]['sha256'] and
                len(b)==r['outputs'][name]['bytes'], 'Different received member '+name)
        return b
    text=lambda name:json.loads(read(name))
    st=text('pressure_summary.json');s=text('same_state.json');p=text('field/progress.json')
    c=p['model_contract'];o=p['observed'];error=text('failure_small.json')
    require(error['type']=='TimeoutError' and 'x,d,v=correct(ctrl,high,x,d,v,keep,event,guard)' in error['traceback'] and
            (c['physical'],c['allowed_shell'],c['spring_coordinates'],c['source'],c['common_face'])==(2439,2433,2,'g5t512',[48,512])
            and st['frame']==c and st['producer']==q['producer_sha256'] and st['plan']==q['original_plan_sha256']
            and st['same_state_sha256']==q['members']['same_state.json'] and p['origin']==st['anchor']==s['origin'] and
            p['origin']['index']==54 and p['origin']['theta_deg']==270 and o['projected_inf']>2e-5 and len(s['new_work'])==36,
            'Incorrect loaded continuation stage, control or coordinates')
    sets={}
    for group,keys in [('reference',{'small','cross','local','top'}),('screen',{'g','gram','source_map'})]:
        record=text(group+'/identity.json');owner=record['owner']
        require(set(record['arrays'])==keys and owner['plan']==st['plan'] and owner['origin']==c['origin'] and
                owner['x']==p['origin']['x_sha256'] and owner['d']==p['origin']['d_sha256'] and
                owner['patches']==c['patches'] and owner['source']=='g5t512', 'Wrong natural border or screening bank')
        sets[group]={}
        for k,reg in record['arrays'].items():
            n=group+'/'+reg['path'];b=read(n)
            require(q['members'][n]==reg['npz_sha256'],'Wrong archived bank entry')
            with np.load(BytesIO(b),allow_pickle=False) as source:arr=source['values']
            require(list(arr.shape)==reg['shape'] and raw(arr)==reg['raw_sha256'],'Wrong natural, coupling or derivative array '+k)
            sets[group][k]=dict(shape=reg['shape'],raw_sha256=reg['raw_sha256'])
    n='field/'+p['file'];require(q['members'][n]==p['state_sha256'],'Different last accepted snapshot')
    with np.load(BytesIO(read(n)),allow_pickle=False) as f:
        x=f['x'].copy();d=f['d'].copy();m=json.loads(f['metadata'].item())
    gn='field/saved_g5_'+p['x_sha256']+'.npz'
    with np.load(BytesIO(read(gn)),allow_pickle=False) as f:g=f['gradient'].copy();gm=json.loads(f['metadata'].item())
    require((x.shape,d.shape,g.shape)==((2439,),(2,),(2439,)) and
            raw(x)==p['x_sha256']==m['x_sha256']==o['x_sha256']==gm['x'] and
            raw(d)==p['d_sha256']==m['d_sha256']==o['d_sha256'] and
            raw(g)==gm['g'] and gm['owner']==o['operator_identity'] and m['origin']==p['origin'] and
            m['model_contract']==c and m['observed']==o and p['rule']==m['rule']=='g5t512' and
            abs(gm['Nmm']-1000*o['shell_J'])<2e-10 and np.array_equal(d,o['finger_travel_mm']),
            'The actual shell derivative, two finger travels or control differs')
    report=dict(run=q['run'],case=q['case'],source_sha=q['source_sha'],artifact_id=q['artifact_id'],zip_sha256=q['zip_sha256'],
                run_sha256=q['receipt_sha256'],owner=gm['owner'],members=q['members'],state_sha256=p['state_sha256'],
                x_sha256=raw(x),d_sha256=raw(d),shell_gradient_sha256=raw(g),saved_banks=sets,
                source='g5t512',original_allowed=2399,added_directions=36,current_allowed=2435,
                previous_stationary=s['original'],unchanged_field=s['initial'],new_work=s['new_work'],
                true_native_metric=s['natural_metric']['common_native_metric'],old_peak_coverage=s['peak_coverage'],
                last_budget_state=o,scope='The budget iterate is an initial state for the next full G5 solve. The source and face checks and loaded spectrum belong to a corrected terminal field.')
    return report,x,d,g,gm


def main(a):
    require(digest(a.registration)==a.registration_sha256,'Wrong continuation plan')
    q=json.loads(a.registration.read_bytes())
    if a.verify_only:
        require(digest(a.run_json)==q['receipt_sha256'] and a.zip.stat().st_size==q['zip_bytes'] and
                digest(a.zip)==q['zip_sha256'],'Wrong official producer archive')
        with ZipFile(a.zip) as z:report,*_=data(q,json.loads(a.run_json.read_bytes()),z)
        write(a.out/'measured_pressure_budget.json',report)
        return 0
    import contact_H040_M16_pressure_footprint_correct_4f20805d as producer
    import contact_pressure_phase_stationary_4f20805d as solver
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    require(digest(Path(producer.__file__))==q['producer_sha256'] and
            digest(Path(solver.__file__))==q['stationary_sha256'] and
            digest(Path(attach.__code__.co_filename))==q['sample_cache_sha256'],'Different production operator')
    r,archive=branch_archive(q,a.grid_dir/'partial')
    with archive:report,x,d,g,gm=data(q,r,archive)
    write(a.out/'measured_pressure_budget.json',report)
    stationary=solver.stationary_field
    def continue_field(folder,ctrl,high,start,seed,origin,contract,guard,build,face,axes):
        from contact_pressure_joint_gradient_descent_4f20805d import correct
        import contact_pressure_joint_gradient_descent_4f20805d as search
        require(ctrl.W.shape==(2439,2433) and ctrl.soft and ctrl.operator_identity==gm['owner'] and
                axes==[(3,512,16),(5,256,32)] and high.name=='g5t512' and high.traversals==0,
                'Wrong material and pressure trial space, fingers or independent rules')
        p=json.loads((folder/'progress.json').read_bytes())
        require(p['origin']==origin and p['model_contract']==contract and p['state_sha256']==report['state_sha256'],
                'Different accepted continuation branch')
        high.bind_signed(x,gm['Nmm'],g,gm['material'])
        _,gradient,ob=ctrl.read(high,x,d)
        fields=('projected_inf','projected_l2','shell_J','membrane_J','bending_J','total_potential_J','contact_J',
                'finger_J','finger_N','finger_travel_mm','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')
        require(gradient.shape==(2435,) and high.traversals==0 and ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                all(np.allclose(ob[k],p['observed'][k],rtol=2e-7,atol=2e-8) for k in fields),
                'Source and moving contacts do not replay the complete accepted iterate')
        stats=attach(high.stream,a.grid_dir,a.kernel_cache_mib,dict(operator=ctrl.operator_identity,registration=a.registration_sha256),guard)
        write(a.out/'measured_start_replay.json',dict(actual=ob,source_traversals=high.traversals))
        def enter_newton(control,rule,xx,dd,v,keep,event,guard):
            require(control is ctrl and rule is high and raw(xx)==raw(x) and raw(dd)==raw(d) and
                    np.allclose(v[1],gradient,rtol=2e-7,atol=2e-8), 'Wrong first deformed Newton state')
            event(dict(kind='continued_actual_pressure_iterate',x=raw(xx),d=raw(dd),source=rule.name,
                       projected_inf=float(max(abs(v[1]))),previous_stage='budget in full-gradient search'))
            return xx,dd,v
        search.correct=enter_newton
        try:return stationary(folder,ctrl,high,start,seed,origin,contract,guard,build,face,axes)
        finally:
            search.correct=correct
            write(a.out/'immutable_sample_cache.json',stats)
    solver.stationary_field=continue_field
    args=argparse.Namespace(plan=BASE/q['original_plan'],plan_sha256=q['original_plan_sha256'],
             resume=a.registration,resume_sha256=a.registration_sha256,read_parent_only=False,
             grid_dir=a.grid_dir,cache=a.cache,out=a.out,tile_rings=a.tile_rings,minutes=a.minutes,kernel_cache_mib=0.)
    return producer.run(args)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','out'):p.add_argument('--'+k,type=Path,required=True)
    for k in ('cache','grid-dir','run-json','zip'):p.add_argument('--'+k,type=Path)
    p.add_argument('--registration-sha256',required=True);p.add_argument('--verify-only',action='store_true')
    p.add_argument('--minutes',type=float,default=270.);p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--tile-rings',type=int,default=4);a=p.parse_args()
    try:raise SystemExit(main(a))
    except Exception as exc:
        write(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-4000:]))
        raise
