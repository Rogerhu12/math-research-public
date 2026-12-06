"""Resume the measured 295-degree H.2 G5/4096 correction and its actual material trial sums."""
import argparse
import inspect
import json
from hashlib import sha256
from pathlib import Path
from textwrap import dedent
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H020_soft_free295_same_signed_membrane_windows_and_4096_correction_4f20805d as owner

HERE = Path(__file__).resolve()
check, digest, raw, save = owner.check, owner.digest, owner.raw, owner.save
ORIGINAL_SOLVER = owner.previous.current_corrector


def original_record(a, reg):
    arc = reg['archive']
    path = a.grid_dir / ('actual_' + str(arc['archive_id']) + '.zip')
    if not path.exists() or path.stat().st_size != arc['archive_bytes'] or digest(path) != arc['archive_sha256']:
        owner.previous.transport.archive_download(arc, path)
    check(path.stat().st_size == arc['archive_bytes'] and digest(path) == arc['archive_sha256'], 'Different 257 archive')
    with ZipFile(path) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original material archive member')
        data = {}
        for name, record in reg['members'].items():
            if name == 'peak_field/fine_trials.jsonl' and name not in z.namelist():
                check(arc['archive_id'] == 15989447311 and arc['archive_sha256'] ==
                      'f76a0e59e81b31d07d1166067ff83bd8154180f91cb554cae5ff48a6e9b70c2c'
                      and record == {'bytes':532, 'sha256':'cacb9a60d37201e9226f36a76d104b449be91d8eac3331be6f189c2e824e6c9b'},
                      'Missing registered reference-trial file from a different archive')
                continue
            content = z.read(name)
            check(len(content) == record['bytes'] and sha256(content).hexdigest() == record['sha256'],
                  'Different actual 257 member ' + name)
            data[name] = content
    pointer = json.loads(data['peak_field/progress.json'])
    report = json.loads(data['actual_4096_held_correction.json'])
    failure = json.loads(data['failure_small.json'])
    archived_events = data.get('peak_field/fine_trials.jsonl')
    old_events = [] if archived_events is None else [json.loads(line) for line in archived_events.splitlines() if line]
    check(pointer['state_sha256'] == reg['members']['peak_field/' + pointer['file']]['sha256']
          and pointer['x_sha256'] == report['initial_4096']['x_sha256']
          and pointer['d_sha256'] == report['initial_4096']['d_sha256']
          and pointer['observed']['operator_identity'] == report['operator']
          and pointer['rule'] == 'g5t4096' and failure['type'] == 'TimeoutError'
          and 'in reference_steps' in failure['traceback'] and report['initial_4096']['projected_inf'] > 2e-5,
          'Different actual 4096 correction stop')
    # The original producer's subsequent restore overlays any newer signed self checkpoint.
    for name, content in data.items():
        if name.startswith('peak_field/'):
            target = a.out / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
    save(a.out / 'archived_257_reference_trials.json',
         dict(source=arc, registered_member=reg['members']['peak_field/fine_trials.jsonl'],
              member_present_in_zip=archived_events is not None,
              events=old_events if archived_events is not None else None, accepted_state=pointer['state_sha256'],
              gradient=report['gradient_4096'], projected_inf=pointer['observed']['projected_inf']))
    return pointer, old_events


def replace_once(source, before, after):
    check(source.count(before) == 1, 'Changed numerical statement: ' + before)
    return source.replace(before, after)


def numerical_support():
    # Import the material runtime after the original model has frozen its q151 implementation.
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed, unpack, shells
    from contact_parent_stream_rule_4f20805d import StreamedShell
    check(digest(Path(inspect.getsourcefile(shells))) == 'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e'
          and digest(Path(inspect.getsourcefile(StreamedShell.evaluate))) ==
          '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e', 'Different material accumulator')
    source = replace_once(dedent(inspect.getsource(StreamedShell.evaluate)),
                          'return um+ub,grad,self.latest.copy()', 'return um,ub,grad,self.latest.copy()')
    env = dict(StreamedShell.evaluate.__globals__)
    exec(compile(source, str(HERE) + '::actual_tile', 'exec'), env)
    source = replace_once(inspect.getsource(shells), 'try:_,g,ob=StreamedShell.evaluate(one,x)',
                          'try:um,ub,g,ob=actual_tile(one,x)')
    source = replace_once(source, "1000*np.array([ob['membrane_J'],ob['bending_J']])", 'np.array([um,ub])')
    parallel = dict(shells.__globals__, actual_tile=env['evaluate'])
    exec(compile(source, str(HERE) + '::physical_source_group', 'exec'), parallel)
    return packed, unpack, parallel['shells']


def schedule_signature(stream):
    h = sha256()
    for chart, side, q, weights in stream.schedule:
        h.update(json.dumps([chart, int(side), raw(q), raw(weights)]).encode())
    return dict(schedule_sha256=h.hexdigest(), angular_sha256=raw(stream.u), coefficient_count=stream.size)


def previously_rejected(records, state, point, alpha, slope, rule):
    ob = state[2]
    for record in records:
        if (record.get('accepted') is False and record.get('old_x') == ob['x_sha256']
                and record.get('old_d') == ob['d_sha256'] and record.get('source') == rule
                and record.get('x') == raw(point[0]) and record.get('d') == raw(point[1])
                and record.get('alpha') == alpha and record.get('slope') == slope
                and record.get('previous_energy_J') == state[0] / 1000.
                and 1000. * record['energy_J'] > state[0] + 1e-4 * alpha * slope):
            return True
    return False


def measured_steps(folder, pointer, old_events, ctrl, high, x, d, state, keep, event, guard):
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    packed, unpack, sweep = numerical_support()
    w, h0 = ctrl.W, ctrl.shell._reference
    check(ctrl.soft and ctrl.p.end == 'free' and ctrl.operator_identity == pointer['observed']['operator_identity']
          and high.name == 'g5t4096' and w.shape == (1935,1929) and state[1].shape == (1931,)
          and d.shape == (2,), 'Different measured H020 material or finger controls')
    if h0 is None or h0.shape != (1935,1935):
        return x,d,state
    reference = w.T @ (h0 @ w)
    if not np.isfinite(reference).all():
        return x,d,state
    frame = dict(operator=ctrl.operator_identity, schedule=schedule_signature(high.stream), source=high.name,
                 W=raw(w), A=raw(ctrl.A), H0=raw(h0), script=digest(HERE))
    reach = [(pointer['x_sha256'], pointer['d_sha256'])]
    for i in range(2):
        marker = folder / ('accepted_reference_%d.json' % i)
        if not marker.exists():
            break
        move = json.loads(marker.read_bytes())
        check(move['frame'] == frame and tuple(move['parent']) == reach[-1], 'Different measured reference step')
        reach.append(tuple(move['end']))
    here = (raw(x),raw(d))
    if here not in reach:
        return x,d,state  # The original deformed tangent already moved beyond the reference steps.
    for number in range(reach.index(here),2):
        guard()
        if ctrl.allowed(state[2]):
            break
        group = folder / ('reference_%d_' % number + raw(x))
        group.mkdir(parents=True,exist_ok=True)
        key = dict(frame=frame,parent_x=raw(x),parent_d=raw(d),gradient=raw(high.values[raw(x)][1]),
                   reference_step=number, source_order=[1.,.5])
        bank = group / 'candidates.npz'
        if bank.exists():
            arrays,_ = unpack(bank,key)
        else:
            H,_,_,_ = assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,w,
                                      spring_stiffness=ctrl.stiffness,guard=guard)
            H[:1929,:1929] += reference
            try:
                delta,shift = direction(H,state[1],2.)
            except np.linalg.LinAlgError:
                break
            slope = float(state[1] @ delta)
            if not np.isfinite(delta).all() or not np.isfinite(slope) or slope >= 0.:
                break
            points = [ctrl.trial(x,d,alpha*delta) for alpha in (1.,.5)]
            arrays = dict(X=np.stack([p[0] for p in points]), D=np.stack([p[1] for p in points]),
                          delta=delta, projected=state[1], energy=np.array([state[0]]), shift=np.array([shift]))
            packed(bank,key,arrays)
        check(arrays['X'].shape==(2,1935) and arrays['D'].shape==(2,2) and arrays['delta'].shape==(1931,)
              and np.isfinite(arrays['X']).all() and np.isfinite(arrays['D']).all()
              and np.allclose(arrays['projected'],state[1],rtol=2e-7,atol=2e-8)
              and abs(float(arrays['energy'][0])-state[0])<=2e-8, 'Different actual parent of the material trials')
        slope=float(state[1] @ arrays['delta'])
        check(np.isfinite(slope) and slope<0.,'Nondecreasing saved direction')
        points=list(zip(arrays['X'],arrays['D']))
        for alpha,point in zip((1.,.5),points):
            expected=ctrl.trial(x,d,alpha*arrays['delta'])
            check(all(np.allclose(p,q,rtol=2e-13,atol=2e-14) for p,q in zip(expected,point)),
                  'Different physical trial displacement')
        frozen_state=(float(arrays['energy'][0]),arrays['projected'],state[2])
        frozen_slope=float(arrays['projected'] @ arrays['delta'])
        remaining=[i for i,alpha in enumerate((1.,.5)) if not previously_rejected(
            old_events,frozen_state,points[i],alpha,frozen_slope,high.name)]
        if not remaining:
            break
        key=dict(key,indices=remaining,points=[[raw(points[i][0]),raw(points[i][1])] for i in remaining])
        valid, info = sweep(high,[points[i][0] for i in remaining],key,group/'actual_tiles.npz',guard)
        save(group/'material_sweep.json',dict(identity=key,**info))
        took=False
        for i,ok in zip(remaining,valid):
            if not ok:
                continue
            xx,dd=points[i]; alpha=(1.,.5)[i]
            E,g,ob=ctrl.read(high,xx,dd)
            took=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and np.isfinite(g).all()
                      and np.isfinite(E) and E<=state[0]+1e-4*alpha*slope)
            event(dict(reference_step=number,old_x=raw(x),old_d=raw(d),x=raw(xx),d=raw(dd),alpha=alpha,
                       shift=float(arrays['shift'][0]),slope=slope,previous_energy_J=state[0]/1000.,
                       energy_J=E/1000.,projected_inf=ob['projected_inf'],accepted=took,source=high.name))
            if took:
                save(folder/('accepted_reference_%d.json'%number),
                     dict(frame=frame,parent=[raw(x),raw(d)],end=[raw(xx),raw(dd)],alpha=alpha))
                x,d,state=xx,dd,(E,g,ob)
                keep(x,d,ob)
                break
        if not took:
            break
    return x,d,state


def resumable_solver(original):
    solve=ORIGINAL_SOLVER(original)
    def current(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis=None):
        _,_,sweep=numerical_support()
        def attach(rule):
            stream=rule.stream
            if 'evaluate' in vars(stream):
                return rule
            source=schedule_signature(stream)
            def evaluate(x):
                key=dict(field=raw(x),operator=ctrl.operator_identity,source=rule.name,
                         physical_schedule=source,script=digest(HERE))
                dest=folder/'scalar_sources'/rule.name/key['field']
                dest.mkdir(exist_ok=True,parents=True)
                valid,info=sweep(rule,[x],key,dest/'actual_tiles.npz',guard)
                if not valid[0]:
                    raise ValueError('Degenerate or nonfinite fine-rule field')
                save(dest/'source_progress.json',dict(identity=key,**info))
                return rule.values[raw(x)]
            stream.evaluate=evaluate
            return rule
        def source(*args,**kwargs):
            return attach(build(*args,**kwargs))
        # Reference trials use their group cursor. The original fallback and moved-field independent
        # sources use the same scalar material kernel with a separate cursor for each actual shell x.
        return solve(folder,ctrl,attach(high),start,seed,origin,contract,guard,source,old_face,source_axes,read_seed_axis)
    return current


def run(a):
    check(digest(a.trial_registration)==a.trial_registration_sha256,'Different trial registration')
    reg=json.loads(a.trial_registration.read_bytes())
    check(digest(Path(owner.__file__))==reg['owner'] and a.plan_sha256==reg['original_plan_sha256']
          and digest(a.plan)==a.plan_sha256,'Different 257 source owner or physical request')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    pointer,events=original_record(a,reg)
    folder=a.out/'peak_field'
    def first(ctrl,high,x,d,state,keep,event,guard):
        return measured_steps(folder,pointer,events,ctrl,high,x,d,state,keep,event,guard)
    with patch.object(owner,'HERE',HERE), patch.object(owner.previous,'reference_steps',first), \
         patch.object(owner.previous,'current_corrector',resumable_solver):
        return owner.run(a)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir','trial-registration'):
        ap.add_argument('--'+key,type=Path,required=True)
    for key in ('plan-sha256','trial-registration-sha256'):
        ap.add_argument('--'+key,required=True)
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--kernel-cache-mib',type=float,default=0.)
    ap.add_argument('--tile-rings',type=int,default=4)
    args=ap.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3000:]))
        raise
