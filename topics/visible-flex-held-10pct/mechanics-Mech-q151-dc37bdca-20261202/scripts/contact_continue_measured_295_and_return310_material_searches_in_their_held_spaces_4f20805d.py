"""Restore one measured held-shell field and continue the original material correction."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as reader

BASE=reader.BASE
raw,check,signed=reader.raw,reader.check,reader.signed
HERE=Path(__file__).resolve()
HISTORY='material_search_after_measured_trials'


def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp');tmp.write_bytes(reader.encoded(value));tmp.replace(path)


def read_bank(path,owner):
    with np.load(path,allow_pickle=False) as z:
        m=json.loads(z['metadata'].item());data={k:z[k].copy() for k in z.files if k!='metadata'}
    check(m['owner']==owner and m['payload']=={k:raw(v) for k,v in data.items()} and
          all(np.isfinite(v).all() for v in data.values()),'Different saved direction or trial in '+str(path))
    return data


def bank(path,owner,**arrays):
    if path.exists():return read_bank(path,owner)
    path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix('.tmp')
    with tmp.open('wb') as f:
        np.savez_compressed(f,metadata=np.array(json.dumps(dict(owner=owner,payload={k:raw(v) for k,v in arrays.items()}))),**arrays)
    tmp.replace(path);return arrays


def replace(text,old,new):
    check(text.count(old)==1,'Changed original corrector fragment: '+old)
    return text.replace(old,new)


def curve_step(alpha,start,trial,slope,derivative):
    # Source forces and the two complete held potentials use N and N mm.
    kg=(derivative-slope)/alpha
    ke=2.*((trial-start)-alpha*slope)/alpha**2
    positive=[k for k in (kg,ke) if np.isfinite(k) and k>0]
    return min(alpha/2.,-slope/max(positive)) if positive else alpha/2.


def diagonal(h,g,radius):
    scale=np.abs(np.diag(h));floor=np.finfo(float).eps*max(1.,float(np.max(scale)))
    v=-g/np.maximum(scale,floor)
    slope=float(v@g);n=float(np.linalg.norm(v));k=float(v@(h@v))
    check(n>0 and slope<0 and np.isfinite([n,slope,k]).all(),'Invalid diagonally preconditioned projected gradient')
    length=radius/n
    if k>0:length=min(length,-slope/k)
    return length*v


def archive_files(z,out,case,extension):
    names=z.namelist();check(len(set(names))==len(names),'Duplicate correction member')
    for name in names:
        path=Path(name);parts=path.parts
        check(parts and not path.is_absolute() and '..' not in parts,'Invalid measured member')
        ordinary=(parts[0]=='peak_field' if case=='H020_free295' else
                  parts[0] in ('proposals','fields') or name=='accepted_material_field.npz')
        if not (ordinary or (extension and parts[0]==HISTORY)) or path.suffix not in ('.npz','.json','.jsonl'):continue
        target=out/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(name))


def receive(a,p):
    receipt=signed(p['measurement']);registration=signed(p['reader_plan'])
    case=next(row for row in registration['cases'] if row['key']==p['case'])
    check(receipt['archive_read_complete'] and receipt['archive']==case['archive'] and
          receipt['worker']==case['worker'] and receipt['input_parameters']==case['parameters'] and
          sha256(Path(reader.__file__).read_bytes()).hexdigest()==p['reader'][1] and
          sha256((BASE/case['worker'][0]).read_bytes()).hexdigest()==case['worker'][1],
          'Different measured archive, original worker or reader')
    arc=case['archive'];path=a.grid_dir/'measured_correction.zip'
    reader.archive_download(arc,path)
    with ZipFile(path) as z:
        b=reader.Members(z)
        seen=dict(case=case['key'],archive=arc,worker=case['worker'],input_parameters=case['parameters'],
                  new_equilibria=0,new_integrations=0,producer_stop=reader.stops(b))
        if p['case']=='H020_free295':
            reader.short_case(b,case['parameters'],seen)
        else:
            req=dict(signed(case['parameters']['plan']),original_4096_document=case['original_4096_document'])
            reader.trust_case(b,p['case'],req,case['parameters']['plan'][1],seen)
        reader.small_tables(seen);seen['archive_read_complete']=True
        check(seen==receipt,'Different accepted field, actual stop, source members or trial history')
    marker=dict(case=p['case'],entry=reader.digest(HERE.read_bytes()),measurement=p['measurement'],
                original_archive=arc['archive_sha256'],original_parameters=case['parameters'])
    save(a.out/'extension_material_restart.json',dict(marker=marker,stop_types={k:v['stop'].get('type') for k,v in receipt['producer_stop'].items()}))
    def restore():
        with ZipFile(path) as z:archive_files(z,a.out,p['case'],False)
        if a.later:
            later=signed([str(a.later),a.later_sha256])['archive']
            newer=a.grid_dir/'later_measured.zip';reader.archive_download(later,newer)
            with ZipFile(newer) as z:
                check(json.loads(z.read('extension_material_restart.json'))['marker']==marker,'Different later correction owner')
                archive_files(z,a.out,p['case'],True)
    return receipt,case['parameters'],restore


def return310(a,receipt,params,restore):
    import contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d as old
    cur=receipt['accepted_field'];initial=receipt['initial_complete_4096']
    complete=next(r for r in receipt['material_progress'] if r['uniform']['remaining']==0)
    unfinished=next(r for r in receipt['material_progress'] if r['uniform']['remaining']>0)
    stored,=receipt['proposals']
    check(cur['state'] is None and cur['history']==[] and len(receipt['material_progress'])==2 and
          complete['uniform']['done']==2218 and (unfinished['uniform']['done'],unfinished['uniform']['remaining'])==(1815,403) and
          cur['x']==stored['owner']['x'] and stored['owner']['projected']==initial['force_members'][1][-1] and
          initial['done']==initial['total']==2218 and not initial['stationary'],'Different 4096 starting source')
    restore()
    latest={}
    def search(ctrl,it,x,d,v,original,shift,radius,Hs,guard,measure):
        start,gradient=v[:2]
        who=dict(original=receipt['archive']['archive_sha256'],x=raw(x),d=raw(d),projected=raw(gradient),
                 operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),iteration=it,radius=radius)
        folder=a.out/HISTORY/str(it)
        first=it==0 and who['x']==cur['x'] and who['d']==cur['d']
        def point(step,alpha):
            sc=raw(step);own=dict(who,delta=sc,alpha=alpha)
            path=folder/sc/('trial_'+float(alpha).hex()+'.npz')
            if path.exists():
                data=read_bank(path,own);xx,dd=data['trial_x'],data['trial_d']
            else:
                xx,dd=ctrl.trial(x,d,alpha*step)
                bank(path,own,trial_x=xx,trial_d=dd)
            check(xx.shape==(3606,) and np.array_equal(dd,d),'Different fixed 310-degree field')
            return xx,dd
        def log(step,alpha,obs,mode):
            slope=float(gradient@step);der=float(obs[1]@step);en=obs[0]
            info=dict(parent_x=who['x'],parent_d=who['d'],mode=mode,alpha=alpha,delta=raw(step),
                      x=obs[2]['x_sha256'],d=obs[2]['d_sha256'],projected=raw(obs[1]),residual=obs[2]['projected_inf'],
                      delta_Nmm=en-start,slope_Nmm=slope,trial_derivative_Nmm=der,
                      armijo_Nmm=1e-4*alpha*slope,energy_Nmm=en,spacing_Nmm=float(np.spacing(abs(start))))
            save(folder/raw(step)/('measurement_'+float(alpha).hex()+'.json'),info)
            return curve_step(alpha,start,en,slope,der)
        def direction_file(mode,step):
            data=bank(folder/(mode+'.npz'),dict(who,mode=mode),delta=step,x=x,d=d,gradient=gradient)
            return data['delta']
        def offer(mode,step,sh,alpha):
            xx,dd=point(step,alpha);latest.update(folder=folder,step=raw(step),mode=mode)
            return step,sh,alpha,xx,dd
        slope=float(original@gradient);check(slope<0,'No descent on the retained proposal')
        original=direction_file('registered',original);seed=1.;used=set()
        if first:
            check(raw(original)==stored['direction'] and raw(gradient)==stored['owner']['projected'],
                  'Different stored 3599-direction step or material force')
            match={}
            for j in range(13):
                alpha=2.**(-j);xx,dd=ctrl.trial(x,d,alpha*original)
                for row in (complete,unfinished):
                    if (raw(xx),raw(dd))==(row['x'],row['d']):match[row['x']]=alpha
            check(len(match)==2 and match[complete['x']]>match[unfinished['x']],'Different original two trial lengths')
            replay=[]
            for row in (complete,unfinished):
                alpha=match[row['x']];xx,dd=point(original,alpha)
                check((raw(xx),raw(dd))==(row['x'],row['d']),'Different registered 4096 trial')
                # The complete record reloads its two saved gradients. The other accumulator starts at 1815.
                _,obs=measure(xx,dd,5)
                proposal=log(original,alpha,obs,'original')
                seed=min(proposal,seed);replay.append(alpha)
            for alpha in replay:
                used.add(alpha);yield offer('registered',original,shift,alpha)
        for _ in range(4 if first else 5):
            if seed in used or not (0<seed<=1.) or (first and abs(seed*slope)<np.spacing(abs(start))):break
            xx,dd=point(original,seed)
            if raw(xx)==who['x']:break
            used.add(seed);yield offer('registered',original,shift,seed)
            rec=a.out/'fields'/(raw(xx)+'_'+raw(dd))/'g5t4096'/'observed.json'
            if rec.exists():
                _,obs=measure(xx,dd,5);seed=log(original,seed,obs,'registered')
            else:seed*=.5
        guard()
        from contact_loaded_tangent_4f20805d import assemble_loaded
        hc,_,_,_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=None,guard=guard)
        hc+=Hs
        step=direction_file('diagonal',diagonal(hc,gradient,radius));sh=0.
        check(float(step@gradient)<0,'Different fallback direction or force')
        alpha=1.
        for _ in range(8):
            if not (0<alpha<=1.):break
            xx,dd=point(step,alpha)
            if raw(xx)==who['x']:break
            yield offer('diagonal',step,sh,alpha)
            rec=a.out/'fields'/(raw(xx)+'_'+raw(dd))/'g5t4096'/'observed.json'
            if rec.exists():
                _,obs=measure(xx,dd,5);alpha=log(step,alpha,obs,'diagonal')
            else:alpha*=.5

    def decision(alpha,other,v,slope,ok):
        name='decision_'+float(alpha).hex()+'.json'
        save(latest['folder']/latest['step']/name,dict(mode=latest['mode'],parent=v[2]['x_sha256'],
             x=other[2]['x_sha256'],d=other[2]['d_sha256'],delta=latest['step'],alpha=alpha,
             projected=raw(other[1]),residual=other[2]['projected_inf'],difference_Nmm=other[0]-v[0],
             armijo_Nmm=1e-4*alpha*slope,accepted=ok))
    core=inspect.getsource(old.common.after)
    before='            for j in range(13):\n                guard();alpha=2.**(-j)\n                nx,nd=ctrl.trial(x,d,alpha*delta)'
    core=replace(core,before,'            for delta,shift,alpha,nx,nd in search(ctrl,it,x,d,v,delta,shift,radius,Hs,guard,measure):\n'
                 '                guard();slope=float(delta@v[1])')
    core=replace(core,'other[0]<=v[0]+1.e-4*alpha*slope','(other[0]-v[0])<=1.e-4*alpha*slope')
    logline="                with (a.out/'positive_source_trials.jsonl').open('a') as f:"
    core=replace(core,logline,'                decision(alpha,other,v,slope,ok)\n'+logline)
    core=replace(core,"if alpha<.5:radius=max(1e-8,radius*.5)",
                 "if latest['mode']=='diagonal' or alpha<.5:radius=max(1e-8,min(radius,2*alpha*float(np.linalg.norm(delta))))")
    core=replace(core,'None of the thirteen original Armijo trial lengths reduced the measured high-rule potential',
                 'No measured trial reduced the 4096 potential by the required Armijo work')
    text=replace(inspect.getsource(old.trust_steps),'text=inspect.getsource(common.after)','text=core')
    text=replace(text,'env=dict(common.after.__globals__,proposal=proposal)',
                 'env=dict(common.after.__globals__,proposal=proposal,search=search,decision=decision,latest=latest)')
    scope=dict(old.trust_steps.__globals__,core=core,search=search,decision=decision,latest=latest)
    exec(compile(text,str(HERE)+'::original_310_correction','exec'),scope)
    child=copy(a);child.plan=BASE/params['plan'][0];child.plan_sha256=params['plan'][1]
    child.resume=child.resume_sha256=None
    with patch.object(old,'trust_steps',scope['trust_steps']):return old.run(child)


def outgoing295(a,receipt,params,restore):
    import contact_H020_soft_free295_shorter_steps_from_both_measured_4096_trials_4f20805d as old
    observed=receipt['current_field'];current=observed['actual'];registered=receipt['material_progress']
    trials={r['member']:r for r in registered if r.get('parent')==[current['x_sha256'],current['d_sha256']]}
    order=sorted(trials);incomplete=trials[order[-1]]
    check(len(receipt['accepted_updates'])==1 and not observed['stationary'] and
          [trials[k]['done'] for k in order]==[2218,2218,2218,128] and incomplete['remaining']==2090 and
          len({r['direction'] for r in trials.values()})==1 and
          incomplete['projected']==receipt['accepted_updates'][0]['observation']['projected_sha256'] and
          incomplete['material_gradient']==observed['gradient'][-1],'Different actual short-step course')

    def advance(a,folder,ctrl,high,x,d,state,keep,event,guard,frame,work,moves,current_g,packed,unpack,sweep,direction):
        def write_trial(mode,number,index,alpha,delta,xx,dd):
            owner=dict(marker=a.short_sha,parent=[raw(x),raw(d)],projected=raw(state[1]),gradient=current_g,
                       direction=raw(delta),operator=frame['operator'],W=frame['W'],mode=mode,
                       number=number,index=index,alpha=alpha)
            path=a.out/HISTORY/str(number)/mode/('point_'+float(alpha).hex()+'.npz')
            saved=bank(path,owner,trial_x=xx,trial_d=dd)
            return saved['trial_x'],saved['trial_d']

        while not ctrl.allowed(state[2]):
            guard();number=len(moves)
            matrix=old.shell_matrix(ctrl,x,d,guard)
            for move in moves[-4:]:
                data,_=unpack(work/move['step_file'],move['step_key'])
                matrix=old.secant_update(matrix,data['s'],data['y'])
            initial=number==1 and (raw(x),raw(d))==(current['x_sha256'],current['d_sha256'])
            parent=dict(marker=a.short_sha,x=raw(x),d=raw(d),projected=raw(state[1]),material_gradient=current_g,
                        source=high.name,operator=frame['operator'],W=frame['W'],A=frame['A'],H0=frame['H0'],iteration=number)
            def actual_direction(mode):
                path=a.out/HISTORY/str(number)/(mode+'_direction.npz')
                owner=dict(parent,mode=mode)
                if path.exists():arr=read_bank(path,owner)
                else:
                    if mode=='diagonal':vec=diagonal(matrix,state[1],2.)
                    else:vec,_=direction(matrix,state[1],2.)
                    arr=bank(path,owner,delta=vec,x=x,d=d,projected=state[1])
                check(arr['delta'].shape==(1931,) and raw(arr['projected'])==parent['projected'] and
                      raw(arr['x'])==parent['x'] and raw(arr['d'])==parent['d'],'Different search basis or saved direction')
                return arr['delta']
            def group(mode,index,alpha,delta,existing):
                alphas=[float(alpha),float(alpha/2.)];pairs=[]
                for t in alphas:
                    xx,dd=ctrl.trial(x,d,t*delta)
                    pairs.append(write_trial(mode,number,index,t,delta,xx,dd))
                xs=[raw(xx) for xx,dd in pairs];ends=[[raw(xx),raw(dd)] for xx,dd in pairs]
                if all(end==[parent['x'],parent['d']] for end in ends):return [],None
                key=dict(request=a.short_sha,frame=frame,parent=[parent['x'],parent['d']],gradient=current_g,
                         projected=parent['projected'],direction=raw(delta),alphas=alphas,points=ends)
                name='trials_%03d_%02d.npz'%(number,index)
                if existing:
                    r=trials['peak_field/measured_short_steps/'+name]
                    check(r['points']==ends and r['direction']==key['direction'] and r['projected']==key['projected'] and
                          r['material_gradient']==current_g and (work/name).exists(),'Different inherited trial state or source')
                ok,_=sweep(high,[xx for xx,dd in pairs],key,work/name,guard)
                cached=[high.values[q] if valid else None for q,valid in zip(xs,ok)]
                decisions=[]
                for j,(value,mat,point) in enumerate(zip(alphas,cached,pairs)):
                    if mat is None:continue
                    high.bind_signed(point[0],*mat);other=ctrl.read(high,*point)
                    rec=old.trial_record(state,other,value,delta,point)
                    slope=rec['slope_Nmm'];work_Nmm=1.e-4*value*slope;diff=float(other[0]-state[0])
                    rec['accepted']=bool(rec['accepted'] and diff<=work_Nmm)
                    rec.update(difference_Nmm=diff,armijo_work_Nmm=work_Nmm,parent_x=parent['x'],parent_d=parent['d'],
                               shell_gradient_sha256=raw(mat[1]),mode=mode)
                    save(a.out/HISTORY/str(number)/mode/('decision_'+float(value).hex()+'.json'),rec)
                    event(dict(short_step=number,reduction=index,source=high.name,old_x=raw(x),old_d=raw(d),**rec))
                    cut=curve_step(value,state[0],other[0],slope,rec['directional_derivative_Nmm'])
                    decisions.append((value,cut))
                    if rec['accepted']:
                        skey=dict(request=a.short_sha,parent=key['parent'],endpoint=ends[j],source=high.name)
                        sfile='accepted_%03d.npz'%number
                        packed(work/sfile,skey,dict(s=value*delta,y=other[1]-state[1],delta=delta))
                        row=dict(parent=key['parent'],endpoint=ends[j],step_file=sfile,step_key=skey,source=high.name,
                                 operator=ctrl.operator_identity,request=a.short_sha,group_file=name,group_key=key,
                                 group_alphas=alphas,index=j,observation=rec)
                        save(work/('accepted_%03d.json'%number),row)
                        high.bind_signed(point[0],*mat);keep(point[0],point[1],other[2]);moves.append(row)
                        return decisions,(point[0],point[1],other,raw(mat[1]))
                return decisions,None

            delta=actual_direction('registered');found=None;seed=1.;eligible=True;next_index=0
            slope=float(delta@state[1])
            if initial:
                exact=raw(delta)==incomplete['direction'] and parent['projected']==incomplete['projected'] and current_g==incomplete['material_gradient']
                checked=[]
                for name in order:
                    r=trials[name]
                    pts=[ctrl.trial(x,d,t*delta) for t in r['alphas']]
                    same=[[raw(xx),raw(dd)] for xx,dd in pts]==r['points']
                    exact=exact and same
                    checked.append(dict(member=name,alphas=r['alphas'],same_coordinates=same,done=r['done'],total=r['total']))
                save(a.out/HISTORY/'original_groups_at_295.json',dict(actual=parent,old_delta=incomplete['direction'],
                     reconstructed=raw(delta),exact=bool(exact),groups=checked))
                eligible=bool(exact)
                if eligible:
                    for idx,name in enumerate(order[:-1]):
                        vals,found=group('registered',idx,trials[name]['alphas'][0],delta,True)
                        if found:break
                        if vals:seed=min(seed,*(cut for _,cut in vals))
                    if not found:
                        old_a=incomplete['alphas'][0]
                        # Reuse the remaining group if it contributes a trial at the measured local scale.
                        # A much shorter measured scale starts its own group; the original 128 tiles remain intact.
                        used=seed>=old_a/2.
                        save(a.out/HISTORY/'pending_295_trial_choice.json',dict(registered=incomplete['member'],done=128,total=2218,
                             measured_proposed_alpha=seed,pending_alphas=incomplete['alphas'],continue_original=used))
                        if used:
                            vals,found=group('registered',3,old_a,delta,True)
                            seed=min([old_a/4.]+[cut for _,cut in vals])
                        next_index=4
            for mode in ('registered','diagonal'):
                if found:break
                if mode=='registered' and (not eligible or slope>=0):continue
                if mode=='diagonal':
                    delta=actual_direction(mode);slope=float(delta@state[1]);seed=1.;next_index=32
                check(slope<0 and np.isfinite(slope),'No descending material direction')
                for idx in range(next_index,next_index+(4 if mode=='registered' else 8)):
                    if not 0<seed<=1. or (mode=='registered' and initial and abs(seed*slope)<np.spacing(abs(state[0]))):break
                    vals,found=group(mode,idx,seed,delta,False)
                    if found or not vals:break
                    seed=min([seed/4.]+[cut for _,cut in vals])
            if not found:raise old.RetainedField('No distinct measured 4096 Armijo step was accepted at the saved field')
            x,d,state,current_g=found
        return x,d,state

    body=inspect.getsource(old.short_steps)
    anchor='    while not ctrl.allowed(state[2]):'
    check(body.count(anchor)==1,'Different original 4096 short-step corrector')
    body=body.split(anchor)[0]+('    return advance(a,folder,ctrl,high,x,d,state,keep,event,guard,frame,work,moves,'
                               'current_shell_gradient,packed,unpack,sweep,direction)\n')
    scope=dict(old.short_steps.__globals__,advance=advance)
    exec(compile(body,str(HERE)+'::actual_295_source','exec'),scope)
    child=copy(a)
    for name,ref in params.items():
        setattr(child,name,BASE/ref[0]);setattr(child,name+'_sha256',ref[1])
    def recover(child,short):
        check(short==params['resume'][1],'Different underlying 295-degree correction')
        restore()
    with patch.object(old,'restore_current',recover),patch.object(old,'short_steps',scope['short_steps']):
        return old.run(child)


def run(a):
    p=signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    doc,params,restore=receive(a,p)
    if p['case']=='H020_free295':return outgoing295(a,doc,params,restore)
    check(p['case']=='H080_sync310','Unknown held correction')
    return return310(a,doc,params,restore)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','plan','grid-dir'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--later',type=Path);parser.add_argument('--later-sha256')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        save(a.out/'stored_material_search_stop.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4000:]))
        raise
