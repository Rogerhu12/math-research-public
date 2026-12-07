"""Read the H6 fixed/free 80-degree paired shell/contact work and high-source checkpoints."""
import argparse
from hashlib import sha256
import json
from math import fsum,isfinite
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H060_fixed_free80_actual_8192_searches_and_material_cursors_after_the_retained_half_step_4f20805d as earlier

prior,old,check,np=earlier.prior,earlier.old,earlier.check,earlier.np
P=earlier.P
OUTPUT='actual_H060_fixed_free80_paired_material_work_and_current_8192_field.json'


def signature(z, name):
    data=z.read(name)
    return dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest())


def signed_arrays(z,name,shapes):
    meta,data=earlier.packed(z,name)
    check(set(data)==set(shapes) and
          all(a.shape==shapes[k] and np.isfinite(a).all() for k,a in data.items()) and
          meta['payload']=={k:old.raw(a) for k,a in data.items()},'Different numeric field '+name)
    return meta,data


class VisibleMembers:
    def __init__(self,archive,hidden):
        self.archive=archive
        self.hidden=hidden

    def infolist(self):
        return [i for i in self.archive.infolist() if i.filename not in self.hidden]

    def read(self,path):
        return self.archive.read(path)


def old_trials(z,receipt):
    out=[]
    for j,t in enumerate(receipt['current']['material_trials']):
        name=P+'trial_0_'+str(j)+'/'+earlier.CURSOR
        check(signature(z,name)==dict(member=name,**t['member']),'Different retained full or half trial')
        out.append(dict(x=t['x'],done=t['done'],source=signature(z,name),decision=t['decision']))
    third=receipt['material_searches'][0]
    path=third['source_member']
    check(signature(z,path)==dict(member=path,**third['source']),'Different retained projected-gradient trial')
    for name,sp in ((third['identity_member'],third['identity']),
                    (receipt['alternate_directions'][0]['member'],receipt['alternate_directions'][0]['source'])):
        check(signature(z,name)==dict(member=name,**sp),'Different retained source or direction identity')
    log=receipt['searches'][0]['original']
    check(signature(z,log['member'])==log,'Different original 8192 search record')
    out.append(dict(x=third['x'],done=third['cursor']['done'],source=signature(z,path),direction=third['direction']))
    return out


def inspect_archive(z,plan,req,arc,receipt,old_decisions,out):
    names=set(z.namelist())
    check(len(names)==len(z.namelist()),'Duplicate archive member')
    def get(n):return json.loads(z.read(n))
    def addrow(n):return dict(source=signature(z,n),record=get(n))
    earlier_field=receipt['current']['accepted_field']
    entry=plan['producer'][1]
    original=receipt['unresolved_search']['record']['parent']
    frame=original['physical']
    anchor=dict(parent=original,decisions=receipt['searches'][0]['decision_file_sha256'],entry=entry)
    expected=dict(entry=entry,field=req['current'],decisions=req['decisions'],archive=receipt['archive'],
                  execution=receipt['execution'],parent=earlier_field['x'])
    result=dict(archive=arc,execution=[plan['producer'],plan['producer_request'],plan['producer_job']],
                input_measured_field=req['current'],input_decisions=req['decisions'],input_archive=receipt['archive'],
                prior_model_proposals=[dict(direction=r['kind'],estimate=r['short_step']) for r in old_decisions['decisions']
                                        if r['short_step'] is not None],
                origin=None,stops={},current=None,raw_pointer=None,uncommitted_state=None,
                iteration_reports=[],final_response=None,independent_cursors=[],verified_archive_read=False,
                new_physical_integrations_by_reader=0)
    for n in ('paired_material_stop.json','failure_small.json','actual_8192_half_step_continuation_stop.json'):
        if n in names:result['stops'][n]=addrow(n)
    origin='paired_material_job_origin.json'
    legacy='retained_8192_half_step_identity.json'
    if legacy in names:
        check(signature(z,legacy)==receipt['marker'],'Different signed original restoration marker')
        result['earlier_restore_marker']=receipt['marker']
    if origin not in names:
        result['stage']='paired material source not yet restored'
        result['available_source_pointers']=[signature(z,p) for p in (P+'accepted.npz',P+'accepted.json',
                                            P+'response.json',P+'unresolved_search.json') if p in names]
        return result
    check(legacy in names and get(origin)==expected,'Different measured parent or continuation program')
    result['origin']=signature(z,origin)
    result['received_earlier_trials']=old_trials(z,receipt)
    if P+'unresolved_search.json' in names:
        n=P+'unresolved_search.json'
        check(signature(z,n)==receipt['unresolved_search']['source'],'Different preceding exhausted search')
        result['preceding_exhausted_search']=signature(z,n)
    reg=prior.signed(req['reader_plan'])
    source=prior.signed(reg['physical_plan'])
    job=prior.signed(source['original_job'])
    root=prior.signed(source['original_request'])['completed_8192']
    proof=prior.signed([root['path'],root['sha256']])
    baseline=proof['current_8192_cursor']['identity']
    parent_x=earlier_field['x'];parent_g=earlier_field['projected_total'];travel=earlier_field['d']
    ptr=P+'accepted.json';vec=P+'accepted.npz';final=P+'response.json'
    pointer=get(ptr) if ptr in names else None
    committed=False
    if vec in names:
        state,arrays=earlier.packed(z,vec)
        check(state['identity']==frame and set(arrays)=={'x','d','gradient'} and
              all(a.shape==((2,) if k=='d' else (4203,)) and np.isfinite(a).all() for k,a in arrays.items()) and
              (old.raw(arrays['x']),old.raw(arrays['d']),old.raw(arrays['gradient']))==
              (state['x'],state['d'],state['g']) and state['d']==travel and not np.any(arrays['d']),
              'Different current 8192 iterate')
        committed=pointer is not None and pointer['member']==signature(z,vec)['sha256']
        if not committed:
            result['uncommitted_state']=dict(step=state['step'],x=state['x'],g=state['g'],field=state['field'],
                                             source=signature(z,vec))
    if pointer is not None:result['raw_pointer']=addrow(ptr)
    if committed:
        hidden=[]
        if final in names:
            published=get(final)
            if published['iterate_sha256']!=pointer['member']:
                result['earlier_response']=dict(source=signature(z,final),x=published['x'],d=published['d'],
                                                stationary=published['stationary'])
                hidden.append(final)
        current=prior.inspect(VisibleMembers(z,set(hidden)),dict(source,actual_archive=arc),job,proof)
        result.update(current=current['accepted_field'],stationary=current['accepted_field_stationary'],
                      independent_cursors=current['independent_cursors'],final_response=current['final_response'])
        if current['final_response'] is not None:
            result['response_member']=signature(z,final)
            result['response_field_origin']='original field' if current['accepted_step']==0 else 'accepted corrected field'
    if P+'paired_search_stop.json' in names:result['stops']['paired_search_stop']=addrow(P+'paired_search_stop.json')
    basis=P+'paired_measured_basis.npz'
    S=Y=None
    if basis in names:
        k,a=signed_arrays(z,basis,dict(S=(4197,2),Y=(4197,2)))
        check(k['identity']==anchor and k['full_trial_gradient']==old_decisions['decisions'][0]['observed']['projected_gradient'],
              'Different initial measured secant model')
        S,Y=a['S'],a['Y']
        result['measured_basis']=dict(source=signature(z,basis),payload=k['payload'])
    trials={};indices=set()
    for n in sorted(names):
        if not n.startswith(P):continue
        key=n[len(P):]
        m=re.fullmatch(r'paired_(\d+)_(\d+)/(.+)',key)
        if m:
            i,j=int(m[1]),int(m[2]);indices.add(i)
            trials.setdefault(i,{}).setdefault(j,{})[m[3]]=n
        m=re.fullmatch(r'paired_(?:accepted|direction)_(\d+)\.npz',key)
        if m:indices.add(int(m[1]))
    selected={}
    for i in sorted(indices):
        direction=P+'paired_direction_'+str(i)+'.npz'
        check(S is not None and direction in names,'Missing measured direction or basis')
        m,a=signed_arrays(z,direction,dict(v=(4197,)))
        start=m['identity'];v=a['v']
        check(start['physical']==frame and start['iteration']==i and start['entry']==entry and
              (start['parent_x'],start['d'],start['projected'])==(parent_x,travel,parent_g) and
              (start['basis'],start['differences'])==(old.raw(S),old.raw(Y)) and
              start['archive']==receipt['archive']['archive_sha256'] and start['source']=='g5t8192',
              'Different measured direction owner')
        report=dict(iteration=i,parent_x=parent_x,parent_g=parent_g,travel=travel,
                    direction=dict(source=signature(z,direction),v=m['payload']['v'],selection_strategy=start['strategy'],
                                   secant_basis=start['basis'],secant_differences=start['differences']),trials=[])
        observed=[]
        for j,files in sorted(trials.get(i,{}).items()):
            n=files.get('coordinates.npz')
            if n is None:
                check(not any(k.endswith('.npz') or k=='decision.json' for k in files),'Missing coordinates for material trial')
                continue
            cm,coords=signed_arrays(z,n,dict(x=(4203,),d=(2,),step=(4197,)))
            owner=cm['identity'];x=cm['payload']['x'];alpha=owner['alpha']
            check(owner==dict(start=start,alpha=alpha,direction=old.raw(v),trial_x=x) and alpha>0 and
                  cm['payload']['d']==travel and cm['payload']['step']==old.raw(alpha*v),
                  'Different trial coordinates, travel, direction or actual step')
            t=dict(index=j,alpha=alpha,x=x,d=travel,step=cm['payload']['step'],coordinates=signature(z,n),
                   work_cursor=None,gradient_cursor=None,measured=None)
            count=0
            if earlier.CURSOR in files:
                n=files[earlier.CURSOR];cursor=earlier.cursor(z,n,baseline,x,travel)
                t['gradient_cursor']=dict(**cursor,source=signature(z,n));count=cursor['done']
            wd=0;pieces=None
            if 'paired_material_work.npz' in files:
                n=files['paired_material_work.npz']
                wk,w=signed_arrays(z,n,dict(parts=(2,2)))
                who=wk['identity'];wd=wk['next_tile']
                check(who['field']==owner and who['entry']==entry and who['tiles']==4436 and
                      type(wd) is int and 0<wd<=4436 and 0<=wd-count<=1,'Different paired shell-work cursor')
                pieces=[fsum(w['parts'][:,k]) for k in range(2)]
                t['work_cursor']=dict(done=wd,total=4436,remaining=4436-wd,signed_partial_Nmm=pieces,
                                    native_increment=who['actual_increment'],payload=wk['payload'],source=signature(z,n))
            else:check(count==0,'Missing paired work alongside accumulated gradient')
            if 'decision.json' in files:
                n=files['decision.json'];d=get(n)
                check(d['owner']==owner,'Different measured decision owner')
                if d.get('degenerate'):
                    check(d['accepted'] is False,'Different degenerate trial decision')
                    t['measured']={k:d[k] for k in ('accepted','degenerate','reason')}
                else:
                    f=d['field'];parts=[d['membrane_difference_Nmm'],d['bending_difference_Nmm']]
                    check(count==wd==4436 and parts==pieces and fsum([*parts,d['contact_difference_Nmm']])==
                          d['difference_Nmm'] and (f['x_sha256'],f['d_sha256'],f['operator_identity'],f['source_rule'])==
                          (x,travel,frame['operator'],'g5t8192') and isfinite(f['projected_inf']) and
                          d['armijo_work_Nmm']<0 and d['accepted']==bool(f['proper_pose'] and
                          f['constraint_residual']<1e-7 and d['difference_Nmm']<=d['armijo_work_Nmm']),
                          'Different completed field, polarization, contact work or Armijo decision')
                    check(d['ordinary_contact_difference_Nmm']==d['contact_ends_Nmm'][1]-d['contact_ends_Nmm'][0],
                          'Different absolute-contact readback')
                    t['measured']={k:value for k,value in d.items() if k!='owner'}
                    if d['accepted']:observed.append((j,x,d['projected_gradient'],cm['payload']['step'],f))
                t['decision_source']=signature(z,n)
            report['trials'].append(t)
        check(len(observed)<=1,'Multiple selections on one direction')
        n=P+'paired_accepted_'+str(i)+'.npz'
        if n in names:
            sm,a=signed_arrays(z,n,dict(step=(4197,),gradient_change=(4197,)))
            check(len(observed)==1 and sm['identity']==dict(basis=anchor,index=i) and
                  (sm['trial'],sm['new_x'],sm['new_g'],sm['payload']['step'])==observed[0][:4],
                  'Different selected trial and curvature update')
            j,parent_x,parent_g,_,field=observed[0]
            selected[i]=dict(trial=j,x=parent_x,projected=parent_g,field=field)
            report['selected']=dict(trial=j,x=parent_x,g=parent_g,source=signature(z,n),payload=sm['payload'])
            S=np.column_stack((S,a['step']));Y=np.column_stack((Y,a['gradient_change']))
            sec=P+'accepted_secant_'+str(i)+'.npz'
            if sec in names:
                sk,sv=signed_arrays(z,sec,dict(v=(4197,),shell_gradient_difference=(4197,)))
                check(sk['identity']==dict(root=frame,index=i) and sk['old_x']==start['parent_x'] and sk['new_x']==parent_x
                      and sk['payload']['v']==sm['payload']['step'],'Different accepted native shell secant')
                report['native_secant']=dict(source=signature(z,sec),payload=sk['payload'])
        elif observed:
            report['armijo_accepted_update_pending']=dict(trial=observed[0][0],x=observed[0][1])
        leaf=out/('paired_8192_direction_'+str(i)+'.json')
        old.write(leaf,report)
        result['iteration_reports'].append(dict(iteration=i,parent=start['parent_x'],direction=old.raw(v),
             trials=len(report['trials']),selected=report.get('selected'),file=leaf.name,bytes=leaf.stat().st_size,
             sha256=old.digest(leaf),partial=[dict(index=t['index'],x=t['x'],
                gradient=(t['gradient_cursor'] or {}).get('done',0),work=(t['work_cursor'] or {}).get('done',0),total=4436)
                for t in report['trials'] if t['measured'] is None]))
    if committed:
        field=result['current'];step=field['step']
        if step:
            check(set(range(step)).issubset(selected) and
                  (field['x'],field['projected_total'],field['field'])==
                  (selected[step-1]['x'],selected[step-1]['projected'],selected[step-1]['field']),
                  'Different committed 8192 field or incomplete accepted chain')
        else:check(field==earlier_field,'Different original uncorrected field')
    result['stage']='accepted pointer verified' if committed else 'accepted pointer not committed'
    result['verified_archive_read']=True
    return result


def run(a):
    plan=prior.signed([str(a.plan),a.plan_sha256]);arc=plan['archive']
    req=prior.signed(plan['producer_request']);job=prior.signed(plan['producer_job'])
    check(arc and arc['run_id']==plan['run_id'] and arc['source_commit']==plan['source_commit'] and
          (plan['job_id'] is None or arc['job_id']==plan['job_id']) and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name']
          and old.digest(old.BASE/plan['producer'][0])==plan['producer'][1] and
          job['script']==Path(plan['producer'][0]).name and
          job['args'][:4]==['--request','{task}/'+plan['producer_request'][0],'--request-sha',plan['producer_request'][1]]
          and old.digest(Path(earlier.__file__))==plan['earlier_reader'][1],'Different paired-work registration')
    receipt=prior.signed(req['current']);decisions=prior.signed(req['decisions'])
    check(receipt['verified_archive_read'] and receipt['archive']==req['later_archive'] and
          receipt['current']['accepted_step']==0 and decisions['source']==receipt['searches'][0]['original']
          and req['decisions'][1]==receipt['searches'][0]['decision_file_sha256'],
          'Different previous complete 8192 trials')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack=Path(tmp)/'measured.zip'
        prior.archive_download(arc,pack)
        check(pack.stat().st_size==arc['archive_bytes'] and old.digest(pack)==arc['archive_sha256'],
              'Different paired-work archive')
        with ZipFile(pack) as z:
            result=inspect_archive(z,plan,req,arc,receipt,decisions,a.out)
        old.write(a.out/OUTPUT,result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True)
        old.write(args.out/'failure_reading_paired_8192_material_work.json',dict(type=type(exc).__name__,error=str(exc)))
        raise
