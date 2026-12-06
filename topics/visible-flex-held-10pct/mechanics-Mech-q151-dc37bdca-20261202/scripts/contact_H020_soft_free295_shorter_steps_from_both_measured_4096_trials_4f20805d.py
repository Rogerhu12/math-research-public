"""Continue G5/4096 at 295 degrees from the two completely integrated reference proposals."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H020_soft_free295_from_actual_4096_trial_tile_cursor_4f20805d as received

original=received.source
check,digest,raw,save=original.check,original.digest,original.raw,original.save
BASE=original.owner.previous.BASE
HERE=Path(__file__).resolve()


def read_signed(ref):
    path=BASE/ref[0]
    check(not Path(ref[0]).is_absolute() and '..' not in Path(ref[0]).parts and digest(path)==ref[1],
          'Different registered material source')
    return json.loads(path.read_bytes())


def retained(a,p):
    registration=read_signed(p['original_registration'])
    observed=read_signed(p['measured_cursor'])
    arc=registration['archive']
    check(observed['archive']==arc and observed['source_rule']=='g5t4096' and
          not observed['resume_incomplete_source'] and observed['original_stop']['details']['type']=='TimeoutError'
          and 'in _tangent' in observed['original_stop']['details']['traceback'] and
          observed['current']['projected_inf']==registration['initial_projected_inf']>2e-5 and
          observed['current']['x_sha256']==registration['initial_x_sha256'] and
          observed['current']['d_sha256']==registration['initial_d_sha256'] and
          observed['gradient']['raw_sha256']==registration['initial_material_gradient'] and
          observed['current']['operator_identity']==registration['operator'],'Different current shell/finger solution')
    groups={val['member'].rsplit('/',1)[1]:val for val in observed['source_groups']}
    tile=groups['actual_tiles.npz']; bank=groups['candidates.npz']
    check(tile['done']==tile['total']==2218 and tile['remaining']==0 and tile['valid']==[True,True] and
          tile['fields']==bank['fields'] and bank['identity']['source_order']==[1.,.5] and
          bank['identity']['gradient']==observed['gradient']['raw_sha256'] and
          tile['identity']['group']['indices']==[0,1] and
          tile['identity']['group']['points']==[list(pair) for pair in zip(bank['fields'],bank['travel'])],
          'Different completed two-candidate sweep')
    archive=a.grid_dir/'original_282_completed.zip'
    if not archive.is_file() or archive.stat().st_size!=arc['archive_bytes'] or digest(archive)!=arc['archive_sha256']:
        original.owner.previous.transport.archive_download(arc,archive)
    check(digest(archive)==arc['archive_sha256'] and archive.stat().st_size==arc['archive_bytes'],'Changed original archive')
    with ZipFile(archive) as z:
        for record in [observed['pointer'],observed['current_state'],observed['gradient'],bank,tile]:
            content=z.read(record['member'])
            check(len(content)==record['bytes'] and sha256(content).hexdigest()==record['sha256'],'Wrong retained array')
            path=PurePosixPath(record['member'])
            check(path.parts[0]=='peak_field' and '..' not in path.parts,'Unexpected field member')
            target=a.out/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(content)
    return observed,bank,tile


def restore_current(a,p):
    if a.checkpoint is None:
        return
    check(digest(a.checkpoint)==a.checkpoint_sha256,'Different short-step checkpoint registration')
    arc=json.loads(a.checkpoint.read_bytes())['archive']
    path=a.grid_dir/'short_step_checkpoint.zip'
    original.owner.previous.transport.archive_download(arc,path)
    with ZipFile(path) as z:
        proof=json.loads(z.read('short_step_request.json'))
        check(proof=={'source':digest(HERE),'plan':p,'physical_plan':a.plan_sha256},'Different prior short-step material model')
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate short-step checkpoint')
        for name in z.namelist():
            rel=PurePosixPath(name)
            check(not rel.is_absolute() and '..' not in rel.parts,'Unexpected checkpoint path')
            if rel.parts and rel.parts[0]=='peak_field' and rel.suffix in {'.npz','.json','.jsonl'}:
                target=a.out/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(name))


def shell_matrix(ctrl,x,d,guard):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    h,_,_,_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=ctrl.stiffness,guard=guard)
    h[:1929,:1929]+=ctrl.W.T@(ctrl.shell._reference@ctrl.W)
    return h


def secant_update(h,step,force_change):
    applied=h@step
    quadratic=float(step@applied)
    curvature=float(step@force_change)
    if quadratic>0 and curvature>1e-12*np.linalg.norm(step)*np.linalg.norm(force_change):
        h=h+np.outer(force_change,force_change)/curvature-np.outer(applied,applied)/quadratic
    return h


def trial_record(state,trial,alpha,step,point):
    slope=float(state[1]@step)
    energy,g,ob=trial
    armijo=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                np.isfinite(energy) and np.isfinite(g).all() and energy<=state[0]+1e-4*alpha*slope)
    return dict(x=raw(point[0]),d=raw(point[1]),alpha=alpha,slope_Nmm=slope,
                directional_derivative_Nmm=float(g@step),projected_sha256=raw(g),energy_J=energy/1000.,parent_energy_J=state[0]/1000.,
                armijo_bound_J=(state[0]+1e-4*alpha*slope)/1000.,projected_inf=ob['projected_inf'],accepted=armijo)


class RetainedField(Exception):
    pass


def short_steps(a,files,folder,pointer,events,ctrl,high,x,d,state,keep,event,guard):
    from contact_phase_fine_trust_4f20805d import direction
    observed,bank,tile=files
    packed,unpack,sweep=original.numerical_support()
    current_shell_gradient=raw(high.values[raw(x)][1])
    initial=bank['identity']
    frame=initial['frame']
    check(ctrl.soft and ctrl.p.end=='free' and ctrl.stiffness==1 and ctrl.p.gtol==2e-5 and
          ctrl.W.shape==(1935,1929) and ctrl.A.shape==(6,1935) and state[1].shape==(1931,) and
          frame==dict(operator=ctrl.operator_identity,schedule=original.schedule_signature(high.stream),source=high.name,
                      W=raw(ctrl.W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference),script=digest(original.HERE)),
          'Different reference columns, contact or source schedule')
    arrays,_=unpack(a.out/bank['member'],initial)
    delta=arrays['delta']; parent=(initial['parent_x'],initial['parent_d']); here=(raw(x),raw(d))
    work=folder/'measured_short_steps';work.mkdir(parents=True,exist_ok=True)
    moves=[]
    position=parent
    while True:
        marker=work/('accepted_%03d.json'%len(moves))
        if not marker.exists():break
        data=json.loads(marker.read_bytes())
        check(data['parent']==list(position) and data['operator']==ctrl.operator_identity and data['source']==high.name and
              data['request']==a.short_sha,'Different accepted shorter-step history')
        moves.append(data);position=tuple(data['endpoint'])
    # Each decision precedes its field pointer. A checkpoint can contain either side of this update.
    if here==parent and not moves:
        check(np.allclose(arrays['projected'],state[1],rtol=2e-7,atol=2e-8) and
              abs(arrays['energy'][0]-state[0])<=2e-8 and raw(high.values[here[0]][1])==initial['gradient'],
              'Different original full 4096 gradient')
        points=list(zip(arrays['X'],arrays['D']))
        for (xx,dd),alpha in zip(points,(1.,.5)):
            xx0,dd0=ctrl.trial(x,d,alpha*delta)
            check(np.allclose(xx,xx0,rtol=2e-13,atol=2e-14) and np.allclose(dd,dd0,rtol=2e-13,atol=2e-14),
                  'Different physical reference proposals')
        # The grouped source is complete. Its original accumulator reconstructs both shell gradients without integration.
        ok,info=sweep(high,[point[0] for point in points],tile['identity']['group'],a.out/tile['member'],guard)
        check(all(ok),'Different original material validity')
        materials=[high.values[raw(point[0])] for point in points]
        values=[]
        for point,material in zip(points,materials):
            high.bind_signed(point[0],*material)
            values.append(ctrl.read(high,*point))
        trials=[trial_record(state,v,alpha,delta,point) for v,alpha,point in zip(values,(1.,.5),points)]
        for row,trial,material in zip(trials,values,materials):
            row['shell_gradient_sha256']=raw(material[1])
            row['energies_J']={key:trial[2][key] for key in ('membrane_J','bending_J','shell_J','contact_J','finger_J')}
        slope=float(state[1]@delta)
        curvature=(trials[1]['directional_derivative_Nmm']-slope)/.5
        check(slope<0 and np.isfinite(slope) and all(not t['accepted'] for t in trials),'Different original Armijo trials')
        save(a.out/'measured_original_4096_reference_trials.json',dict(archive=observed['archive'],state=observed['current_state'],
             current=state[2],gradient=observed['gradient'],trial_fields=trials,material_coverage=[tile['done'],tile['total']],
             original_direction=bank['raw_arrays']['delta'],secant_curvature_Nmm=curvature,
             membrane_bending_Nmm_payload=tile['raw_arrays']['U'],two_shell_gradients=tile['raw_arrays']['G']))
        first_alpha=min(.25,-slope/curvature) if np.isfinite(curvature) and curvature>0 else .25
    else:
        # An archive can end immediately after writing a decision and before saving its corresponding pointer.
        check(here==position or (moves and here==tuple(moves[-1]['parent'])),'Different resumed short-step field')
        if here!=position:
            last=moves[-1]
            decision,_=unpack(work/last['step_file'],last['step_key'])
            xx,dd=ctrl.trial(x,d,decision['s'])
            check((raw(xx),raw(dd))==position,'Different saved accepted update')
            part=work/last['group_file']
            ok,_=sweep(high,[ctrl.trial(x,d,al*decision['delta'])[0] for al in last['group_alphas']],last['group_key'],part,guard)
            check(ok[last['index']],'Invalid accepted saved trial')
            current_shell_gradient=raw(high.values[raw(xx)][1])
            state=ctrl.read(high,xx,dd);x,d=xx,dd;keep(x,d,state[2])
        first_alpha=1.
    while not ctrl.allowed(state[2]):
        guard()
        number=len(moves)
        if number:
            h=shell_matrix(ctrl,x,d,guard)
            for move in moves[-4:]:
                step,_=unpack(work/move['step_file'],move['step_key'])
                h=secant_update(h,step['s'],step['y'])
            delta,_shift=direction(h,state[1],2.)
            first_alpha=1.
        slope=float(state[1]@delta)
        if not np.isfinite(delta).all() or not(slope<0):
            raise RetainedField('No descending reference direction at the saved field')
        took=False
        alpha=first_alpha
        for reduction in range(24):
            guard()
            alphas=[float(alpha),float(.5*alpha)]
            points=[ctrl.trial(x,d,val*delta) for val in alphas]
            # When the physical coordinates no longer change, further contractions have no distinct trial state.
            if all(raw(xx)==raw(x) and raw(dd)==raw(d) for xx,dd in points):break
            key=dict(request=a.short_sha,frame=frame,parent=[raw(x),raw(d)],gradient=current_shell_gradient,
                     projected=raw(state[1]),direction=raw(delta),alphas=alphas,
                     points=[[raw(xx),raw(dd)] for xx,dd in points])
            group='trials_%03d_%02d.npz'%(number,reduction)
            valid,info=sweep(high,[xx for xx,dd in points],key,work/group,guard)
            materials=[high.values[raw(point[0])] if ok else None for point,ok in zip(points,valid)]
            for j,(valid_j,point,val) in enumerate(zip(valid,points,alphas)):
                if not valid_j:continue
                high.bind_signed(point[0],*materials[j])
                trial=ctrl.read(high,*point)
                rec=trial_record(state,trial,val,delta,point)
                event(dict(short_step=number,reduction=reduction,source=high.name,old_x=raw(x),old_d=raw(d),**rec))
                if rec['accepted']:
                    skey=dict(request=a.short_sha,parent=[raw(x),raw(d)],endpoint=[raw(point[0]),raw(point[1])],source=high.name)
                    sfile='accepted_%03d.npz'%number
                    packed(work/sfile,skey,dict(s=val*delta,y=trial[1]-state[1],delta=delta))
                    marker=dict(parent=skey['parent'],endpoint=skey['endpoint'],step_file=sfile,step_key=skey,source=high.name,
                                operator=ctrl.operator_identity,request=a.short_sha,group_file=group,group_key=key,
                                group_alphas=alphas,index=j,observation=rec)
                    save(work/('accepted_%03d.json'%number),marker)
                    current_shell_gradient=raw(materials[j][1])
                    x,d=point;state=trial;keep(x,d,state[2]);moves.append(marker)
                    took=True;break
            if took:break
            alpha*=.25
        if not took:
            raise RetainedField('No distinct accepted shorter Armijo trial at the current material field')
    return x,d,state


def run(a):
    check(digest(a.resume)==a.resume_sha256,'Different actual short-step registration')
    p=json.loads(a.resume.read_bytes());a.short_sha=a.resume_sha256
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    files=None
    def restore(args,reg):
        nonlocal files
        pointer,events=received.ORIGINAL_RECORD(args,reg)
        files=retained(args,p)
        restore_current(args,a.short_sha)
        return pointer,events
    def advance(*args):
        return short_steps(a,files,*args)
    save(a.out/'short_step_request.json',dict(source=digest(HERE),plan=a.short_sha,physical_plan=a.plan_sha256))
    a.resume=a.resume_sha256=None
    with patch.object(original,'original_record',restore),patch.object(original,'measured_steps',advance):
        try:
            return original.run(a)
        except RetainedField as stop:
            state=json.loads((a.out/'peak_field'/'progress.json').read_bytes())
            save(a.out/'retained_short_step_state.json',dict(reason=str(stop),current=state['observed'],file=state['file'],
                 state_sha256=state['state_sha256'],source=state['rule']))
            return 2

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir','trial-registration'):
        ap.add_argument('--'+key,type=Path,required=True)
    for key in ('plan-sha256','trial-registration-sha256'):
        ap.add_argument('--'+key,required=True)
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--kernel-cache-mib',type=float,default=0.)
    ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--checkpoint',type=Path);ap.add_argument('--checkpoint-sha256')
    args=ap.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3000:]))
        raise
