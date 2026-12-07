"""Continue the measured H.2 two-spring equilibrium at 295 degrees using its true 4096-point source."""
import argparse
import ast
from copy import copy
from hashlib import sha256
import inspect
import json
from math import fsum
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
import contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d as previous

BASE,check,raw=previous.BASE,previous.check,previous.raw
HERE=Path(__file__).resolve()
SPECIAL='peak_field/paired_295_search'
save=previous.save


def components(ref):
    path=BASE/ref[0]
    check(previous.reader.digest(path.read_bytes())==ref[1],'Different paired-work source')
    source=path.read_text()
    def function(name):
        nodes=[n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name==name]
        check(len(nodes)==1,'Changed material-work function '+name)
        return ast.get_source_segment(source,nodes[0])
    contact=function('contact_work')
    # Both finger centers move. Keep the original shell surface displacement separately for each center.
    substitutions=[
        ('def contact_work(ctrl,x,tx,d):','def contact_work(ctrl,x,tx,d,td):'),
        ('body_centers=centers@rotation','trial_centers=cp.rest_centers.copy()\n    trial_centers[:,1]+=SIGNS*td'),
        ('for state in (x,tx):','for state,body_centers in ((x,centers@rotation),(tx,trial_centers@rotation)):'),
        ('for center in centers:\n            final=lab-center',
         'for finger,(center,new_center) in enumerate(zip(centers,trial_centers,strict=True)):\n'
         '            final=lab-new_center\n'
         '            rel=ds.copy();rel[:,1]-=SIGNS[finger]*(td[finger]-d[finger])'),
        ('np.linalg.norm(final-ds,axis=-1)','np.linalg.norm(final-rel,axis=-1)'),
        ('np.sum((2*final-ds)*ds,axis=-1)','np.sum((2*final-rel)*rel,axis=-1)')]
    for old,new in substitutions:contact=previous.replace(contact,old,new)
    ns=dict(np=np,check=check,fsum=fsum)
    exec(compile('\n\n'.join((function('tensor_work'),function('multipliers'),contact)),
                 str(path)+'::two_moving_centers', 'exec'),ns)
    return ns['tensor_work'],ns['multipliers'],ns['contact_work']


def metadata(path):
    with np.load(path,allow_pickle=False) as z:return json.loads(z['metadata'].item())


def paired_group(high,points,x,key,anchor,folder,standard,guard,packed,unpack,sweep,tensor):
    """Share each native tile between alpha and alpha/2, including both energy differences in the same commit."""
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import shells
    scalar=sweep.__globals__['actual_tile']
    def paired_tile(one,xx):
        block,area=one.block(0)
        change=block.basis.apply(xx-x)
        forms=block.forms_at
        pair=[]
        def measure(y):
            geo=forms(y);pair.append(tensor(block,y,geo,change));return geo
        block.forms_at=measure
        child=copy(one);child.block=lambda unused:(block,area)
        try:um,ub,g,ob=scalar(child,xx)
        finally:block.forms_at=forms
        check(len(pair)==1,'Different material tile evaluation')
        return um,ub,g,ob,np.asarray(pair[0])
    code=inspect.getsource(shells)
    edits=[
        ('key=dict(group=identity,source=stream.rule','key=dict(paired=anchor,group=identity,source=stream.rule'),
        ('s=dict(U=np.zeros((n,2))','s=dict(work=np.zeros((n,2,2)),U=np.zeros((n,2))'),
        ('try:_,g,ob=StreamedShell.evaluate(one,x)','try:um,ub,g,ob,change=paired_tile(one,x)'),
        ("s['U'][a]+=1000*np.array([ob['membrane_J'],ob['bending_J']])",
         "s['U'][a]+=np.array([um,ub])\n            sums,err=s['work'][a]\n"
         "            merged=sums+change\n            err+=np.where(abs(sums)>=abs(change),(sums-merged)+change,(change-merged)+sums)\n"
         "            sums[:]=merged"),
        ('(done%32==0 or done==len(stream.schedule))','True')]
    for old,new in edits:code=previous.replace(code,old,new)
    ns=dict(shells.__globals__,paired_tile=paired_tile,anchor=anchor)
    exec(compile(code,str(HERE)+'::paired_shell_tiles','exec'),ns)
    dest=folder/'work.npz';xs=[xx for xx,dd in points]
    ns['shells'](high,xs,key,dest,guard)
    m=metadata(dest);owner=m['identity'];data,_=unpack(dest,owner)
    check(owner['paired']==anchor and owner['group']==key and m['done']==owner['schedule_length']==len(high.stream.schedule),
          'Incomplete paired source')
    parts=data.pop('work')
    clean=dict(owner);del clean['paired']
    if standard.exists():
        old,prior=unpack(standard,clean)
        check(prior['done']==m['done'] and set(old)==set(data) and all(raw(old[k])==raw(v) for k,v in data.items()),
              'Different completed two-point group')
    else:packed(standard,clean,data,done=m['done'])
    return data['valid'],[list(map(fsum,v.T)) for v in parts]


def inherited_groups(a,proof,ctrl,high,x,d,state,frame,work,number,guard,sweep,unpack,current_gradient):
    """Restore only genuine current-parent groups. The compact receipt identifies which one still has a live cursor."""
    parent=[raw(x),raw(d)]
    if proof['current_x_d']!=parent or len(proof['accepted_updates'])!=number:return []
    shown=proof['search'];direction=shown.get('latest_direction')
    if not direction or not shown['latest_parent_is_current']:return []
    unfinished=[r for r in shown['current_or_pending_material'] if r.get('parent')==parent and
                r.get('direction')==direction['delta'] and r['done']<r['total']]
    check(len(unfinished)<=1,'Ambiguous active physical group')
    groups=[]
    for record in shown['current_or_pending_material']:
        if record.get('parent')!=parent or record.get('direction')!=direction['delta']:continue
        if record['done']<record['total'] and record not in unfinished:continue
        path=a.out/record['member'];index=int(path.stem.split('_')[-1]);mode=direction['mode']
        meta=metadata(path);key=meta['identity']['group'];_,m=unpack(path,meta['identity'])
        check(m['done']>=record['done'] and m['done']<=record['total']==2218 and
              key['parent']==parent and key['frame']==frame and key['request']==a.short_sha and
              key['projected']==raw(state[1]) and key['gradient']==current_gradient and key['direction']==direction['delta'] and
              key['points']==record['points'] and key['alphas']==record['alphas'],'Different inherited 295-degree source group')
        root=a.out/previous.HISTORY/str(number);dirfile=root/(mode+'_direction.npz')
        dm=metadata(dirfile);v=previous.read_bank(dirfile,dm['owner']);delta=v['delta']
        check(raw(delta)==key['direction'] and raw(v['projected'])==raw(state[1]) and
              [raw(v['x']),raw(v['d'])]==parent,'Different inherited direction')
        points=[]
        for alpha,ends in zip(key['alphas'],key['points'],strict=True):
            path0=root/mode/('point_'+float(alpha).hex()+'.npz')
            identity=dict(marker=a.short_sha,parent=parent,projected=key['projected'],gradient=current_gradient,
                          direction=key['direction'],operator=ctrl.operator_identity,W=frame['W'],mode=mode,
                          number=number,index=index,alpha=alpha)
            v=previous.read_bank(path0,identity);xx,dd=v['trial_x'],v['trial_d']
            check([raw(xx),raw(dd)]==ends,'Different inherited trial coordinates')
            points.append((xx,dd))
        ok,info=sweep(high,[xx for xx,dd in points],key,path,guard)
        check(info['restored']==m['done'] and info['tiles_total']==2218,'Changed original group cursor')
        trials=[]
        for j,(valid,point) in enumerate(zip(ok,points,strict=True)):
            if not valid:trials.append(None);continue
            actual=ctrl.read(high,*point);mat=high.values[raw(point[0])]
            decision=root/mode/('decision_'+float(key['alphas'][j]).hex()+'.json')
            previous_decision=json.loads(decision.read_bytes()) if decision.is_file() else None
            if previous_decision is not None:
                check([previous_decision['x'],previous_decision['d']]==key['points'][j] and
                      previous_decision['projected_sha256']==raw(actual[1]),'Different preceding measured decision')
            trials.append((actual,mat,previous_decision))
        groups.append((key,path,delta,points,trials))
    return groups


def select_basis(g,moves,work,unpack,extra,multipliers,matrix):
    """At most four accepted secants plus the nearest current-parent secant; discard duplicate rays."""
    samples=[]
    for row in moves[-4:]:
        v,_=unpack(work/row['step_file'],row['step_key']);samples.append((v['s'],v['y']))
    if extra:samples.append(min(extra,key=lambda t:np.linalg.norm(t[0])))
    basis=[]
    for s,y in reversed(samples):
        norm=float(np.linalg.norm(s))
        if not norm or not np.any(y) or not np.isfinite([s,y]).all():continue
        unit=s/norm
        if any(abs(float(unit@u))>=1-64*np.finfo(float).eps for u,_,_ in basis):continue
        basis.append((unit,s,y))
    if basis:
        S=np.column_stack([s for _,s,_ in basis]);Y=np.column_stack([y for _,_,y in basis]);c=multipliers(g,S,Y)
        if c is not None and np.max(abs(g+Y@c))<np.max(abs(g)) and float(g@(S@c))<0:
            return S@c,dict(mode='measured',coefficients=c.tolist(),S=raw(S),Y=raw(Y),
                            predicted_inf=float(np.max(abs(g+Y@c))))
    return previous.diagonal(matrix,g,2.),dict(mode='scaled_gradient',secants=len(basis))


def publish_step(work,moves,frame,key,group_file,delta,parent_gradient,rec,other,point,j,keep,packed):
    i=len(moves);alpha=key['alphas'][j];endpoint=key['points'][j]
    step_key=dict(request=key['request'],parent=key['parent'],endpoint=endpoint,source='g5t4096')
    step_file='accepted_%03d.npz'%i
    check(raw(parent_gradient)==key['projected'],'Different accepted parent gradient')
    packed(work/step_file,step_key,dict(s=alpha*delta,y=other[1]-parent_gradient,delta=delta))
    row=dict(parent=key['parent'],endpoint=endpoint,step_file=step_file,step_key=step_key,source='g5t4096',
             operator=frame['operator'],request=key['request'],group_file=group_file.name,group_key=key,
             group_alphas=key['alphas'],index=j,observation=rec)
    save(work/('accepted_%03d.json'%i),row)
    keep(*point,other[2]);moves.append(row)


def search(a,proof,tools,folder,ctrl,high,x,d,state,keep,event,guard,frame,work,moves,current_g,packed,unpack,sweep):
    import contact_H020_soft_free295_shorter_steps_from_both_measured_4096_trials_4f20805d as old
    tensor,multipliers,contact=tools
    short=len(proof['accepted_updates']);root=a.out/SPECIAL
    check(len(moves)>=short and high.name=='g5t4096' and ctrl.W.shape==(1935,1929) and ctrl.stiffness==1 and
          (proof['current_x_d']==[raw(x),raw(d)] if len(moves)==short else
           moves[short]['parent']==proof['current_x_d']),'Different measured or resumed parent')
    for m,known in zip(moves[:short],proof['accepted_updates'],strict=True):
        path=a.out/known['record']['member']
        check(previous.reader.digest(path.read_bytes())==known['record']['sha256'] and m['endpoint']==
              [known['observation']['x'],known['observation']['d']],'Different accepted predecessor')
    while not ctrl.allowed(state[2]):
        guard();i=len(moves);g=state[1];parent=[raw(x),raw(d)]
        sub=root/str(i);sub.mkdir(parents=True,exist_ok=True)
        prev=inherited_groups(a,proof,ctrl,high,x,d,state,frame,work,i,guard,sweep,unpack,current_g)
        extra=[];visited=set();accepted=None
        for key,file,delta,points,observed in prev:
            for j,(alpha,point,tr) in enumerate(zip(key['alphas'],points,observed,strict=True)):
                visited.add(tuple(key['points'][j]))
                if tr is None:continue
                other,mat,decision=tr
                extra.append((alpha*delta,other[1]-g))
                if (decision is not None and not decision['accepted']) or accepted is not None:continue
                rec=old.trial_record(state,other,alpha,delta,point);diff=float(other[0]-state[0])
                rhs=1.e-4*alpha*float(g@delta);ok=bool(rec['accepted'] and diff<=rhs)
                rec.update(accepted=ok,difference_Nmm=diff,armijo_work_Nmm=rhs,
                    parent_x=parent[0],parent_d=parent[1],shell_gradient_sha256=raw(mat[1]),mode='registered continuation')
                save(sub/('inherited_'+float(alpha).hex()+'.json'),rec)
                if ok:
                    high.bind_signed(point[0],*mat)
                    publish_step(work,moves,frame,key,file,delta,g,rec,other,point,j,keep,packed)
                    accepted=(*point,other,raw(mat[1]))
        if accepted is not None:x,d,state,current_g=accepted;continue
        matrix=old.shell_matrix(ctrl,x,d,guard)
        for row in moves[-4:]:
            v,_=unpack(work/row['step_file'],row['step_key']);matrix=old.secant_update(matrix,v['s'],v['y'])
        path=sub/'direction.npz'
        owner=dict(parent=parent,projected=raw(g),material=current_g,frame=frame,origin=a.short_sha,iteration=i)
        if path.exists():
            delta=previous.read_bank(path,owner)['delta']
        else:
            delta,choice=select_basis(g,moves,work,unpack,extra,multipliers,matrix)
            save(sub/'choice.json',choice)
            previous.bank(path,owner,delta=delta)
        slope=float(g@delta);check(delta.shape==(1931,) and np.isfinite(slope) and slope<0,'No physical descent')
        alpha=1.
        for j in range(13):
            guard();alphas=[alpha,alpha/2]
            loc=sub/('%02d'%j);loc.mkdir(exist_ok=True);path=loc/'points.npz'
            base=dict(request=a.short_sha,frame=frame,parent=parent,gradient=current_g,projected=raw(g),
                      direction=raw(delta),alphas=alphas)
            base_owner=dict(source=a.measured,entry=a.paired_entry,parent=owner)
            if path.exists():
                anchor=metadata(path)['owner'];key=anchor['trial']
                ids=key['points']
                check(key==dict(base,points=ids) and anchor==dict(base_owner,trial=key),
                      'Different recorded material trial')
                actual=previous.read_bank(path,anchor)
                points=[(actual['x'+str(n)],actual['d'+str(n)]) for n in range(2)]
                check([[raw(xx),raw(dd)] for xx,dd in points]==ids and
                      all(xx.shape==x.shape and dd.shape==d.shape for xx,dd in points),'Different recorded trial coordinates')
            else:
                points=[ctrl.trial(x,d,t*delta) for t in alphas]
                ids=[[raw(xx),raw(dd)] for xx,dd in points];key=dict(base,points=ids);anchor=dict(base_owner,trial=key)
            if parent in ids or ids[0]==ids[1]:break
            if any(tuple(v) in visited for v in ids):alpha/=4.;continue
            visited.update(tuple(v) for v in ids)
            if not path.exists():
                previous.bank(path,anchor,x0=points[0][0],d0=points[0][1],x1=points[1][0],d1=points[1][1])
            group_file=work/('trials_%03d_%02d.npz'%(i,64+j))
            valid,pieces=paired_group(high,points,x,key,anchor,loc,group_file,guard,packed,unpack,sweep,tensor)
            cuts=[]
            for n,(t,point) in enumerate(zip(alphas,points,strict=True)):
                if not valid[n]:continue
                tx,td=point;other=ctrl.read(high,tx,td);obs=other[2]
                check([obs['x_sha256'],obs['d_sha256']]==ids[n] and obs['operator_identity']==frame['operator'] and
                      obs['source_rule']==high.name,'Different measured trial in held space')
                cm,ends=contact(ctrl,x,tx,d,td)
                check(np.allclose(ends,[state[2]['contact_J']*1000,obs['contact_J']*1000],rtol=2e-7,atol=2e-12),
                      'Different contact integration at the measured ends')
                spring=float(.5*ctrl.stiffness*np.longdouble(td-d)@np.longdouble(td+d))
                change=fsum([*pieces[n],cm,spring]);bound=1.e-4*t*slope
                rec=old.trial_record(state,other,t,delta,point)
                ok=bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and np.isfinite(other[1]).all()
                        and bound<0 and change<=bound)
                mat=high.values[ids[n][0]]
                rec.update(accepted=ok,parent_x=parent[0],parent_d=parent[1],mode='paired source work',
                           membrane_difference_Nmm=pieces[n][0],bending_difference_Nmm=pieces[n][1],
                           contact_difference_Nmm=cm,spring_difference_Nmm=spring,difference_Nmm=change,
                           ordinary_difference_Nmm=float(other[0]-state[0]),armijo_work_Nmm=bound,
                           shell_gradient_sha256=raw(mat[1]))
                save(loc/('decision_'+str(n)+'.json'),rec);event(dict(short_step=i,**rec))
                der=float(other[1]@delta);curv=(der-slope)/t
                if np.isfinite(curv) and curv>0:cuts.append(-slope/curv)
                if ok:
                    publish_step(work,moves,frame,key,group_file,delta,g,rec,other,point,n,keep,packed)
                    accepted=(*point,other,raw(mat[1]));break
            if accepted:break
            alpha=min([alpha/4.]+cuts)
        if accepted is None:raise old.RetainedField('No distinct measured paired 4096 step at the saved field')
        x,d,state,current_g=accepted
    return x,d,state


def run(a):
    p=previous.signed([str(a.plan),a.plan_sha256]);req=previous.signed(p['original_request'])
    job=previous.signed(p['original_job']);proof=previous.signed(p['measured']);arc=proof['archive']
    check(p['expected_execution']==[arc['run_id'],arc['job_id'],arc['source_commit']] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          job['script']==Path(previous.__file__).name and job['args'][:4]==['--plan','{task}/'+p['original_request'][0],
          '--plan-sha256',p['original_request'][1]] and job['args'][-4:]==['--later','{task}/'+p['earlier'][0],
          '--later-sha256',p['earlier'][1]] and p['earlier']==proof['restart_measurement'] and
          proof['case']==req['case']=='H020_free295' and proof['archive_read_complete'] and
          proof['continuation_of_received_field']['received_history_prefix_matches'] is True and
          previous.reader.digest(Path(previous.__file__).read_bytes())==p['original_worker'][1],'Different resumed search')
    a.measured=p['measured'];a.paired_entry=previous.reader.digest(HERE.read_bytes())
    tools=components(p['paired_source'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.later=BASE/p['measured'][0];a.later_sha256=p['measured'][1]
    receipt,params,restore_original=previous.receive(a,req)
    marker=dict(entry=a.paired_entry,measurement=p['measured'],physical_input=p['original_request'],case=req['case'])
    def restore():
        restore_original()
        if p['paired_archive']:
            prior=p['paired_archive'];zip_path=a.grid_dir/'paired_continuation.zip'
            previous.reader.archive_download(prior,zip_path)
            check(zip_path.stat().st_size==prior['archive_bytes'] and
                  previous.reader.digest(zip_path.read_bytes())==prior['archive_sha256'],'Different paired continuation')
            with ZipFile(zip_path) as z:
                check(json.loads(z.read('paired_295_inputs.json'))==marker,'Different paired-field owner')
                previous.archive_files(z,a.out,req['case'],True)
        save(a.out/'paired_295_inputs.json',marker)
    source=inspect.getsource(previous.outgoing295)
    start='        while not ctrl.allowed(state[2]):';end='    body=inspect.getsource(old.short_steps)'
    check(source.count(start)==source.count(end)==1,'Different measured solver entry')
    first,rest=source.split(start);unused,last=rest.split(end)
    call=('        return paired(a,proof,tools,folder,ctrl,high,x,d,state,keep,event,guard,frame,work,moves,'
          'current_g,packed,unpack,sweep)\n\n')
    ns=dict(previous.outgoing295.__globals__,paired=search,proof=proof,tools=tools)
    exec(compile(first+call+end+last,str(HERE)+'::measured_295_parent','exec'),ns)
    return ns['outgoing295'](a,receipt,params,restore)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','plan','grid-dir'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:raise SystemExit(run(args))
    except Exception as err:
        save(args.out/'paired_295_stop.json',dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-4000:]))
        raise
