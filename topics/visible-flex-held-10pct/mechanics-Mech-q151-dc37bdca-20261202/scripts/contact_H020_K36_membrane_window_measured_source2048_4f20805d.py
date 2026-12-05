"""Refine the 1931-direction outgoing H.2 point using its archived 2048-angle gradient."""
import argparse
from hashlib import sha256
import inspect
from io import BytesIO
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H020_K36_membrane_actual_angular1024_4f20805d as prior
import numpy as np

BASE, check, digest, raw, save = prior.BASE, prior.check, prior.digest, prior.raw, prior.save


def read_field(a, request):
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    r, archive = branch_archive(request['producer'], a.grid_dir / 'completed1024')
    with archive as z:
        check(r['script_sha256'] == digest(Path(prior.__file__)) and r['job']['args'] == request['producer_args'] and
              r['solver_step'] == 'success', 'Different measured 1024 producer')
        for name, h in request['members'].items():
            check(r['outputs'][name]['sha256'] == h, 'Changed measured source ' + name)
        doc = lambda name: json.loads(member(z, r, name))
        t, p, summary, spectral = map(doc, ('field/terminal.json','field/progress.json',
                                            'angular_summary.json','field/spectrum.json'))
        f = t['final']
        check(t['stage'] == summary['stage'] == 'complete' and t['full_allowed'] == 1931 and
              t['origin']['index'] == 59 and t['origin']['direction'] == 'increasing' and
              t['origin']['theta_deg'] == 295. and t['origin']['h_mm'] == .2 and
              p['rule'] == f['source_rule'] == 'g5t1024' and p['observed'] == summary['final'] == f and
              t['endpoint_sha256'] == p['state_sha256'] == summary['endpoint_sha256'] == request['endpoint'] and
              t['endpoint'] == p['file'] and t['face']['grid'] == [48,512] and
              t['spectrum_sha256'] == r['outputs']['field/spectrum.json']['sha256'] and
              spectral['owner'] == [f['x_sha256'], f['d_sha256'], t['operator']] and
              len(spectral['spectrum']['sorted_eigenvalues']) == 1931, 'Different accepted parent or coordinate system')
        high = t['source_axes']['g5t2048']
        check(not high['stationary'] and high['actual']['source_rule'] == 'g5t2048' and
              t['source_axes']['g3t1024']['stationary'] and high['actual']['projected_inf'] > 2e-5,
              'Different independent source to refine')
        with np.load(BytesIO(member(z,r,'field/' + p['file'])), allow_pickle=False) as data:
            x, d = data['x'].copy(), data['d'].copy()
            state = json.loads(data['metadata'].item())
        check(x.shape == (1935,) and d.shape == (2,) and state['origin'] == t['origin'] == p['origin'] and
              state['model_contract'] == p['model_contract'] and state['observed'] == f and
              raw(x) == p['x_sha256'] == high['actual']['x_sha256'] and
              raw(d) == p['d_sha256'] == high['actual']['d_sha256'], 'Different actual field or independent travels')
        def array(prefix, info):
            name = prefix + info['path']
            check(r['outputs'][name]['sha256'] == info['npz_sha256'], 'Changed source derivative ' + name)
            with np.load(BytesIO(member(z,r,name)),allow_pickle=False) as zarr:
                val = zarr['values'].copy()
            check(list(val.shape) == info['shape'] and raw(val) == info['raw_sha256'], 'Changed array ' + name)
            return val
        terms = {k:array('field/', info) for k, info in t['gradient_arrays'].items()}
        return t, p, x, d, terms, array('field/independent/g5t2048/',high['shell_gradient'])


def run(a):
    import contact_H020_K36_membrane_extrema_72_4f20805d as assembly
    import contact_H020_K36_membrane_stationary_4f20805d as method
    from contact_held_grid_from_terminal_4f20805d import difference
    from contact_held_peak_material_locations_4f20805d import read_locations
    from contact_held_private_tile_transport_4f20805d import attach
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    check(digest(a.plan) == a.plan_sha256, 'Changed refinement registration')
    request = json.loads(a.plan.read_bytes())
    parent_file = BASE / request['previous_plan']
    check(digest(parent_file)==request['previous_plan_sha256'] and
          digest(Path(__file__))==request['entry_sha256'], 'Changed parent plan or current execution')
    old = json.loads(parent_file.read_bytes())
    for name,h in old['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Changed material or numerical implementation '+name)
    folder, _, _, _, t512, frame = prior.read_parent(a,old)
    t,p,x,d,terms,g2048 = read_field(a,request)
    f, independently = t['final'], t['source_axes']['g5t2048']['actual']
    owner = [a.plan_sha256,digest(Path(__file__)),t['endpoint_sha256']]
    prior_restore = inspect.getsource(prior.restore)
    check(prior_restore.count('digest(Path(__file__))')==1, 'Different original resume contract')
    context = dict(prior.restore.__globals__,__file__=__file__)
    exec(compile(prior_restore, __file__+'::original_restore','exec'),context)
    context['restore'](a,owner)
    runfile = a.out/'angular_summary.json'
    out = json.loads(runfile.read_bytes()) if runfile.exists() else dict(owner=owner,stage='restored G5/1024')
    check(out['owner']==owner, 'Different numerical continuation')
    body=inspect.getsource(method.stationary_field)
    labels="('g5t512','g5t4096','g5t8192')"
    check(body.count(labels)==1, 'Different original source-rule validation')
    namespace=dict(method.stationary_field.__globals__)
    exec(compile(body.replace(labels,"('g5t2048',)"),__file__+'::same_physical_solver','exec'),namespace)
    solve=namespace['stationary_field']

    class Done(Exception):
        pass

    def dispatch(_,ctrl,low,embedded,seed,origin,contract,guard,make,prior_face,old_axes):
        check(frame==contract==p['model_contract']['parent'] and t512['operator']==ctrl.operator_identity and
              p['model_contract']['prior_operator']==t512['operator'] and
              p['model_contract']['plan']==request['previous_plan_sha256'] and
              p['model_contract']['source_endpoint']==t512['endpoint_sha256'] and
              ctrl.W.shape==(1935,1929) and ctrl.A.shape==(6,1935) and ctrl.soft and
              ctrl.stiffness==1 and ctrl.p.end=='free' and ctrl.p.penalty==128 and low.name=='g5t512' and
              old_axes==[(3,512,16),(5,256,32)], 'Different retained material windows or controls')
        def control(model):
            return type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,
                              sha256(json.dumps(model,sort_keys=True).encode()).hexdigest())
        previous=control(p['model_contract'])
        check(previous.operator_identity==t['operator'], 'Different 1024 control')
        def replay(r, control, g, recorded):
            r.bind_signed(x,1000*recorded['shell_J'],g,{k:recorded[k] for k in prior.MATERIAL})
            before=r.traversals
            state=control.read(r,x,d)
            check(r.traversals==before and all(np.allclose(state[2][k],recorded[k],rtol=2e-7,atol=2e-8)
                  for k in prior.OBSERVED) and state[2]['proper_pose'] and state[2]['constraint_residual']<1e-7,
                  'Different same-field force, travel, torque, energy or admissibility')
            return state
        low1024=make(5,1024,32,0.)
        try:
            old_state=replay(low1024,previous,terms['shell_gradient'],f)
            ce,gc,gd,_,stats=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            check(previous.allowed(old_state[2]) and np.allclose(old_state[1],terms['projected_total'],rtol=2e-7,atol=2e-8)
                  and np.allclose(gc,terms['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,terms['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
                  np.array_equal(d*ctrl.stiffness,terms['spring_gradient']) and
                  [v['active_nodes'] for v in stats['fingers']]==[v['active_nodes'] for v in t['hand']['fingers']],
                  'Different original 1024 equilibrium or spring/contact forces')
        finally:
            low1024.stream.close()
        model=dict(parent=p['model_contract'],source='g5t2048',source_endpoint=t['endpoint_sha256'],
                   prior_operator=t['operator'],plan=a.plan_sha256)
        fresh=control(model)
        high=make(5,2048,32,0.)
        stats=attach(high.stream,a.grid_dir,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        try:
            initial=replay(high,fresh,g2048,independently)
            expected=np.r_[fresh.W.T@(g2048+gc),gd+ctrl.stiffness*d]
            check(g2048.shape==x.shape and np.allclose(expected,initial[1],rtol=2e-7,atol=2e-8),
                  'Different registered 2048 full gradient')
            out.update(old_1024=f,initial_2048=initial[2],incoming_shell_gradient=raw(g2048),
                       existing_1024_and_2048_source_traversals=[low1024.traversals,high.traversals])
            save(runfile,out)
            origin=dict(t['origin'],source_endpoint=t['endpoint_sha256'],source_operator=t['operator'])
            result=solve(a.out/'field',fresh,high,initial,(x,d),origin,model,guard,make,t['face'],[(3,2048,16),(5,4096,32)])
            out.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(a.out/'field/terminal.json'),
                       endpoint=result['endpoint'],endpoint_sha256=result['endpoint_sha256'],
                       held_changes_1024_to_2048=compare_values(f,result['final']))
            if 'face' in result:
                with np.load(a.out/'field'/result['endpoint'],allow_pickle=False) as state:
                    actual=state['x'].copy()
                check(raw(actual)==result['final']['x_sha256'],'Different location field')
                out.update(matched_grid=result['face']['grid'],face_changes_1024_to_2048=difference(t['face']['envelope'],result['face']['envelope']),
                           independent_sources={k:dict(stationary=v['stationary'],observed=v['actual']) for k,v in result['source_axes'].items()},
                           material_locations=read_locations(ctrl.shell,actual,result['face']['coordinates'],result['hand']['fingers'],raw(actual)))
            out.update(spectrum_head=result.get('spectrum_head'),classification=result.get('effective_classification'))
            save(runfile,out)
        finally:
            if stats is not None:save(a.out/'kernel_statistics.json',stats)
            high.stream.close()
        raise Done()

    args=argparse.Namespace(plan=BASE/old['assembly_plan'],plan_sha256=old['assembly_plan_sha256'],grid_dir=a.grid_dir/'assembly',
                            cache=a.cache,out=folder,tile_rings=a.tile_rings,minutes=a.minutes,kernel_cache_mib=0.,resume=None,resume_sha256=None)
    with patch.object(method,'stationary_field',dispatch):
        try:assembly.run(args)
        except Done:pass
        else:raise ValueError('The original loaded material space was not restored')
    return 0 if out['stage']=='complete' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Incomplete actual budget registration')
    try:raise SystemExit(run(a))
    except Exception as error:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()[-4500:]))
        raise
