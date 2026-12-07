"""Read the fixed-gap 80-degree material trials, accepted field, independent rules and faces."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d as prior

old,check=prior.old,prior.check
P=prior.PREFIX
CURSOR='independent/g5t8192/current_source_partial.npz'
OUTPUT='actual_H060_fixed_free80_8192_searches_and_material_cursors_after_the_half_step.json'


def packed(z,name):
    with np.load(BytesIO(z.read(name)),allow_pickle=False) as f:
        return json.loads(f['metadata'].item()),{k:f[k].copy() for k in f.files if k!='metadata'}



def cursor(z,path,base,x,d):
    k,v=packed(z,path)
    key=json.loads(k['identity'])
    hashes=[old.raw(v[a]) for a in ('sums','gradient','peaks')]
    done=k['next_tile']
    check(key==dict(base,x=x,travel=d) and key['size']==4203 and key['tiles']==4436 and
          set(v)=={'sums','gradient','peaks'} and [v[a].shape for a in ('sums','gradient','peaks')]==[(3,),(4203,),(3,2)] and
          all(np.isfinite(a).all() for a in v.values()) and k['payload']==hashes and type(done) is int and 0<done<=4436,
          'Different 8192 material trial or accumulated arrays')
    return dict(done=done,total=4436,remaining=4436-done,payload=hashes)


def measured(z,p,source,original_job,proof,incoming,result,output):
    current=prior.inspect(z,dict(source,actual_archive=p['archive']),original_job,proof)
    f=current['accepted_field'];step=current['accepted_step'];files=current.pop('verified_member_hashes')
    check(step>=incoming['accepted_step'] and (step or f['member']==incoming['accepted_field']['member']),
          'Different original 8192 accepted field')
    fixed=f['d'];base=proof['current_8192_cursor']['identity']
    ident=packed(z,P+'accepted.npz')[0]['identity']
    props={r['iteration']:r for r in current['proposals']}
    def parent(i):
        q=props[i]
        return dict(physical=ident,iteration=i,x=q['parent_x'],d=q['parent_d'],
                    projected_g=q['projected'],energy_Nmm=q['energy_Nmm'])
    vec={(i,'saved'):r['direction'] for i,r in props.items()}
    directions=[];accepted_secants=[]
    for path in sorted(files):
        n=path[len(P):]
        alt=re.fullmatch(r'measured_direction_(\d+)_(secant|gradient)\.npz',n)
        sec=re.fullmatch(r'accepted_secant_(\d+)\.npz',n)
        if not (alt or sec):continue
        k,v=packed(z,path);i=int((alt or sec).group(1))
        check(k['payload']=={name:old.raw(a) for name,a in v.items()} and
              all(a.shape==(4197,) and np.isfinite(a).all() for a in v.values()),'Different direction arrays')
        if alt:
            kind=alt.group(2);owner=k['identity']
            check(set(v)=={'v'} and owner['parent']==parent(i) and owner['method']==
                  {'secant':'measured_secant','gradient':'projected_gradient'}[kind],'Different alternate direction')
            vec[i,kind]=k['payload']['v']
            directions.append(dict(iteration=i,kind=kind,v=vec[i,kind],member=path,source=files[path]))
        else:
            check(set(v)=={'v','shell_gradient_difference'} and k['identity']==dict(root=ident,index=i)
                  and k['old_x']==parent(i)['x'],'Different accepted shell secant')
            accepted_secants.append(dict(iteration=i,old_x=k['old_x'],new_x=k['new_x'],
                                    payload=k['payload'],member=path,source=files[path]))
    result.update(current=current,alternate_directions=directions,accepted_secants=accepted_secants,
                  searches=[],unresolved_search=None)
    records={}
    for t in current['material_trials']:
        i,j=t['iteration'],t['search_index']
        check(i==0 and 0<=j<len(incoming['material_trials']),'Different restored trial')
        orig=incoming['material_trials'][j]
        check((t['x'],t['d'],t['total'])==(orig['x'],orig['d'],orig['total']) and t['done']>=orig['done'],
              'Different restored material group')
        if orig['done']==orig['total']:
            check(t['member']==orig['member'] and t['payload']==orig['payload'] and t['decision']==orig['decision'],
                  'Different previously complete material trial')
        t['incoming_tiles']=orig['done'];t['new_tiles']=t['done']-orig['done']
        records[i,'saved',t['x']]=dict(alpha=2.**(-j),d=t['d'],cursor=t,trace=None)
    fresh=[]
    for path in sorted(files):
        m=re.fullmatch(r'material_(\d+)_(saved|secant|gradient)_(\d+)/material_search_identity\.json',path[len(P):])
        if not m:continue
        i,kind,j=int(m[1]),m[2],int(m[3]);owner=json.loads(z.read(path))
        check(0<=j<13 and owner['parent']==parent(i) and owner['kind']==kind and owner['rule']=='g5t8192'
              and owner['direction']==vec[i,kind] and owner['d']==fixed and owner['source_kernel']==ident['source_kernel']
              and np.isfinite(owner['alpha']) and 0<owner['alpha']<=1.,'Different material search identity')
        field=owner['x'];key=(i,kind,field)
        check(key not in records,'Duplicate trial on same direction')
        saved=path.rsplit('/',1)[0]+'/'+CURSOR
        c=cursor(z,saved,base,field,fixed) if saved in files else None
        records[key]=dict(alpha=owner['alpha'],d=fixed,cursor=c,trace=None)
        fresh.append(dict(iteration=i,kind=kind,search_index=j,parent_x=parent(i)['x'],x=field,d=fixed,
                          alpha=owner['alpha'],direction=vec[i,kind],identity_member=path,identity=files[path],
                          source_member=saved if c else None,source=files.get(saved),cursor=c))
    all_new={k for k in files if k.startswith(P+'material_') and k.endswith('/'+CURSOR)}
    check(all_new=={r['source_member'] for r in fresh if r['cursor']},'Material cursor has no registered direction')
    # Keep each iteration's decision record independent of its accepted.npz pointer.
    accepted={}
    for path in sorted(files):
        m=re.fullmatch(r'measured_search_(\d+)\.json',path[len(P):])
        if not m:continue
        i=int(m[1]);log=json.loads(z.read(path))
        check(log['parent']==parent(i),'Different measured search parent')
        decisions=[]
        for row in log['steps']:
            src=row['source'];kind=src['kind'];key=(i,kind,src['x']);entry=records[key]
            check(src['direction']==vec[i,kind] and src['alpha']==entry['alpha'] and src['d']==entry['d'] and
                  src['source_kernel']==ident['source_kernel'] and src['rule']=='g5t8192' and entry['trace'] is None,
                  'Different measured step or repeated decision')
            ob=row['observed']
            if ob is not None:
                c=entry['cursor']
                check(c is not None and c['done']==c['total'] and
                      ob['difference_Nmm']==ob['energy_Nmm']-parent(i)['energy_Nmm'] and
                      ob['armijo_work_Nmm']==1.e-4*row['applied_slope_Nmm'] and row['applied_slope_Nmm']<0 and
                      ob['accepted']==bool(ob['pose'] and ob['constraint']<1.e-7 and
                          ob['difference_Nmm']<=ob['armijo_work_Nmm']), 'Different complete trial or actual Armijo decision')
                if ob['accepted']:
                    check(i not in accepted,'Multiple selections for one parent');accepted[i]=src['x']
            entry['trace']=True
            decisions.append(dict(kind=kind,alpha=src['alpha'],x=src['x'],d=src['d'],slope_Nmm=row['applied_slope_Nmm'],
                                  observed=ob,short_step=row.get('short_step_model_below_one_energy_ulp')))
        leaf='measured_8192_decisions_'+str(i)+'.json'
        old.write(output.parent/leaf,dict(source=dict(member=path,**files[path]),decisions=decisions))
        result['searches'].append(dict(iteration=i,parent_x=parent(i)['x'],count=len(decisions),selected=accepted.get(i),
               original=dict(member=path,**files[path]),decision_file=leaf,decision_file_sha256=old.digest(output.parent/leaf)))
    for row in accepted_secants:
        i=row['iteration']
        check(accepted.get(i)==row['new_x'],'Different selected field and saved shell secant')
        if i<step:
            check(row['new_x']==(f['x'] if i+1==step else parent(i+1)['x']),'Different accepted field chain')
    check({r['iteration'] for r in accepted_secants if r['iteration']<step}==set(range(step)),
          'Missing accepted shell secant')
    for r in fresh:
        r['has_measured_decision']=bool(records[r['iteration'],r['kind'],r['x']]['trace'])
    result['material_searches']=fresh
    if len(json.dumps(fresh,separators=(',',':')).encode())>40000:
        result['material_searches']=[]
        for i in sorted({r['iteration'] for r in fresh}):
            group=[r for r in fresh if r['iteration']==i]
            path=output.parent/('material_8192_trials_'+str(i)+'.json')
            old.write(path,group)
            result['material_searches'].append(dict(iteration=i,trials=len(group),file=path.name,sha256=old.digest(path),
                partial=[dict(x=r['x'],remaining=r['cursor']['remaining']) for r in group if r['cursor'] and r['cursor']['remaining']]))
    exhausted=P+'unresolved_search.json'
    if exhausted in files:
        q=json.loads(z.read(exhausted))
        check(q['parent']==parent(q['parent']['iteration']) and q['accepted_new_field'] is False and
              q['source']=='g5t8192','Different unresolved search')
        result['unresolved_search']=dict(record=q,source=dict(member=exhausted,**files[exhausted]))
    result['verified_archive_read']=True
    old.write(output,result)


def run(a):
    p=prior.signed([str(a.plan),a.plan_sha256]);arc=p['archive']
    job=prior.signed(p['producer_job']);req=prior.signed(p['producer_request'])
    check(arc and arc['run_id']==p['run_id'] and arc['job_id']==p['job_id'] and arc['source_commit']==p['source_commit']
          and arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          job['script']==Path(p['producer'][0]).name and old.digest(old.BASE/p['producer'][0])==p['producer'][1] and
          job['args'][:4]==['--request','{task}/'+p['producer_request'][0],'--request-sha',p['producer_request'][1]] and
          old.digest(Path(prior.__file__))==p['previous_reader'][1],'Different measured correction registration')
    proof0=prior.signed(req['measured']);reg=prior.signed(req['reader_plan'])
    source=prior.signed(reg['physical_plan']);job0=prior.signed(source['original_job'])
    check(proof0['verified_archive_read'] and proof0['physical_archive']==reg['archive'] and
          proof0['execution']==[reg['worker'],reg['physical_plan'],reg['job']] and
          old.digest(Path(old.__file__))==reg['worker'][1],'Different verified prior material source')
    initial=proof0['current'];root=prior.signed(source['original_request'])['completed_8192']
    proof=prior.signed([root['path'],root['sha256']])
    check(initial['accepted_step']==0 and not initial['accepted_field_stationary'] and
          [(t['done'],t['total']) for t in initial['material_trials']]==[(4436,4436),(2373,4436)] and
          initial['material_trials'][0]['decision']['accepted'] is False,'Different incoming 8192 material history')
    result=dict(archive=arc,execution=[p['producer'],p['producer_request'],p['producer_job']],incoming_source=req['measured'],
                incoming_accepted=initial['accepted_field'],incoming_trials=initial['material_trials'],stops={},marker=None,
                current=None,verified_archive_read=False,new_material_integrations=0,new_path_controls=0)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True);output=a.out/OUTPUT
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack=Path(tmp)/'actual.zip';prior.archive_download(arc,pack)
        check(pack.stat().st_size==arc['archive_bytes'] and old.digest(pack)==arc['archive_sha256'],'Different original archive')
        with ZipFile(pack) as z:
            names=set(z.namelist());check(len(names)==len(z.namelist()),'Duplicate archived member')
            for path in ('actual_8192_half_step_continuation_stop.json','failure_small.json'):
                if path in names:
                    rec,ref=prior.document(z,path);result['stops'][path]=dict(record=rec,source=ref)
            marker='retained_8192_half_step_identity.json'
            if marker in names:
                rec,ref=prior.document(z,marker)
                check(rec==dict(entry=p['producer'][1],source=req['measured'],archive=reg['archive'],
                        original_request=source['original_request'],parent=initial['accepted_field']['x'],
                        fixed_d=initial['accepted_field']['d'],direction=initial['proposals'][0]['direction'],
                        restored_members=initial['verified_member_hashes']),'Different retained source marker')
                result['marker']=ref
            old.write(output,result)
            if all(P+n in names for n in ('accepted.npz','accepted.json')):
                check(result['marker'] is not None,'Missing original restoration marker')
                measured(z,p,source,job0,proof,initial,result,output)
            else:
                result['available_correction_members']=[n for n in sorted(names) if n.startswith(P) and n.endswith(('.npz','.json'))]
                old.write(output,result)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','grid-dir','out'):ap.add_argument('--'+n,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    args=ap.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        old.write(args.out/'failure_reading_actual_8192_searches.json',dict(type=type(exc).__name__,error=str(exc)))
        raise
