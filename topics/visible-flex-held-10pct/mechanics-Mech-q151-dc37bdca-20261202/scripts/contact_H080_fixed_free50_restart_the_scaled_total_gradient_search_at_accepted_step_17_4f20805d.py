"""Continue the H080 free50 material field from step 17 in a new scaled-gradient search."""
import argparse
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
from types import MethodType
from unittest.mock import patch

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
CORE='contact_fixed_free_positive_material_steps_from_measured_projected_residual_secants_4f20805d'
CORE_SHA='07b6eb000596955cbe75b01ab166043334eeaad6378658a3aa90cf79e369fdb0'
OLD='held_material_search'
EPOCH='held_scaled_gradient_search_since_accepted_17'
FROZEN='original_441_material_search_at_accepted_17'
MARK='H080_free50_scaled_gradient_epoch_origin.json'
RETIRED='H080_free50_abandoned_unfinished_441_search.json'
STOP='H080_free50_scaled_gradient_epoch_stop.json'
SCHEMA='q151-h080-free50-original-scaled-gradient-epoch-v1'


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(data):
    return sha256(data).hexdigest()


def encoded(v):
    return (json.dumps(v,separators=(',',':'),allow_nan=False)+'\n').encode()


def signed(ref):
    p=BASE/ref[0];data=p.read_bytes()
    check(digest(data)==ref[1],'Different signed input '+ref[0])
    return json.loads(data)


def write(path,v):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.writing');tmp.write_bytes(encoded(v));tmp.replace(path)


def origin(ref):
    p=signed(ref);e=p['optimizer_epoch']
    base=signed(e['core_request']);job=signed(e['core_job']);proof=signed(e['parent_measurement'])
    check(e['schema']==SCHEMA and e['core']==['scripts/'+CORE+'.py',CORE_SHA] and
          proof['producer']==e['core'] and proof['producer_request']==e['core_request'] and
          proof['producer_job']==e['core_job'] and job['script']==CORE+'.py' and
          job['args'][:4]==['--plan','{task}/'+e['core_request'][0],'--plan-sha256',e['core_request'][1]] and
          {k:v for k,v in p.items() if k not in ('continued_archive','epoch_continuation','optimizer_epoch')}==
          {k:v for k,v in base.items() if k!='continued_archive'} and base['continued_archive'] is None and
          proof['archive']==e['parent_archive'] and proof['archive_read_complete'] and
          p['case']==proof['case']=='H080_free50','Different original 407 request or 441 receipt')
    a=proof['accepted_field'];active=proof['search']['latest_direction']
    check(len(a['history'])==17 and proof['continuation_of_received_field']['received_history_prefix_matches'] and
          active['iteration']==17 and proof['search']['latest_parent_is_current'] and
          proof['current_x_d']==[a['x'],a['d']]==[active['x'],active['d']] and
          active['mode']=='measured total projected secants' and len(proof['active_trial_material_rows'])==1 and
          proof['last_report_matches_accepted_field'] and not proof['face_grids'],
          'Different signed accepted field or unfinished search')
    expected=dict(schema=SCHEMA,case=p['case'],entry=['scripts/'+HERE.name,digest(HERE.read_bytes())],
        core=e['core'],core_request=e['core_request'],core_job=e['core_job'],parent=e['parent_measurement'],
        physical_archive=e['parent_archive'],accepted_source=a['state']['source'],iteration=17,
        point=[a['x'],a['d']],gradient=active['projected'],abandoned_direction=active['delta'],namespace=EPOCH)
    check(e['selection']=='original diagonal descent from the total projected gradient','Different epoch selection')
    return p,proof,expected


def job_registration(ref):
    name=Path(ref[0]);j=name.with_name(name.stem+'_job.json');data=(BASE/j).read_bytes()
    doc=json.loads(data);args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
                            '--grid-dir','{grid}','--out','{out}','--tile-rings','4','--minutes','270']
    check(doc['script']==HERE.name and doc['args']==args,'Different outer job')
    return [str(j),digest(data)],doc


def outer_marker(ref,run,source):
    p,proof,e=origin(ref);reg,j=job_registration(ref)
    return dict(epoch=e,request=ref,job=reg,case=j['name'],run_id=int(run),source_commit=source)


def rows(table):
    return [dict(zip(table['columns'],v,strict=True)) for v in table['rows']] if isinstance(table,dict) else table


def deferred(proof):
    s=proof['search'];refs=[s['latest_direction']['source']]
    refs += [r['source'] for r in rows(s['trials'])]+[r['source'] for r in rows(s['measurements'])]
    c=s['current_or_pending_material'][proof['active_trial_material_rows'][0]]
    u=c['uniform'];ref=u['source'].copy()
    check((c['rule'],u['done'],u['total'])==('g5t1024',2168,2218) and
          (c['x'],c['d']) in {(v['x'],v['d']) for v in rows(s['trials'])},'Different original unfinished trial')
    ref[0]='material_fields/'+c['x']+'_'+c['d']+'/'+c['rule']+'/'+ref[0]
    return refs,ref


def earlier_partials(proof):
    search=proof['search'];active=set(proof['active_trial_material_rows'])
    result=[]
    for index in search['partial_rows']:
        if index in active:continue
        row=search['current_or_pending_material'][index]
        root='material_fields/'+row['x']+'_'+row['d']+'/'+row['rule']
        for part in ('uniform','rectangles'):
            v=row.get(part,{})
            if not v.get('remaining'):continue
            source=[root+'/'+v['source'][0],*v['source'][1:]]
            result.append(dict(source=source,point=[row['x'],row['d']],rule=row['rule'],part=part,
                done=v['done'],total=v['total'],frozen=[FROZEN+'/prior_material_'+str(len(result))+'.npz',*source[1:]]))
    return result


def checked_bytes(z,ref):
    data=z.read(ref[0]);check(len(data)==ref[1] and digest(data)==ref[2],'Changed archive member '+ref[0])
    return data


def parent_sources(z,proof):
    current=proof['accepted_field'];here=[current['x'],current['d']]
    matches=[v for v in proof['search']['current_or_pending_material'] if v['rule']=='g5t1024'
             and [v['x'],v['d']]==here and v['role']=='current']
    check(len(matches)==1,'Missing signed primary source')
    row=matches[0];root='material_fields/'+'_'.join(here)+'/g5t1024'
    for k in ('uniform','rectangles'):
        r=row[k];s=r['source'];check(r['done']==r['total'],'Incomplete accepted material response')
        checked_bytes(z,[root+'/'+s[0],*s[1:]])
    r=row['record'];observed=json.loads(checked_bytes(z,[root+r[0],*r[1:]]))
    for order,field in proof['current_measured_sources']['g5t1024'].items():
        registered=observed['orders'][order]['arrays']
        for key,src in zip(('shell_gradient','projected_total'),field['force_members'],strict=True):
            spec=registered[key]
            check(Path(spec['path']).name==src[0] and spec['raw_sha256']==src[3] and
                  spec['npz_sha256']==src[2],'Different registered accepted force')
            checked_bytes(z,[root+'/order_'+order+'/'+spec['path'],src[1],src[2]])


def install_archive(z,folder,plan,proof,epoch):
    import numpy as np
    names=z.namelist();check(len(names)==len(set(names)),'Duplicate producer archive member')
    parent_sources(z,proof)
    old_ref=proof['accepted_field']['state']['source'];refs,unfinished=deferred(proof)
    for ref in refs:
        checked_bytes(z,ref)
    original=FROZEN+'/accepted_material_field.npz'
    partial=FROZEN+'/abandoned_i17_uniform.npz'
    continuation=plan['epoch_continuation']
    if continuation is None:
        check(plan['continued_archive']==proof['archive'] and MARK not in names,'Different initial 441 producer')
        for ref in (proof['secant_origin_member'],proof['restart_receipt']):
            checked_bytes(z,ref)
        data=checked_bytes(z,old_ref);cursor=checked_bytes(z,unfinished)
        old_names=sorted(n for n in names if n.startswith(OLD+'/') and Path(n).suffix in ('.npz','.json'))
        old_set=[[n,z.getinfo(n).file_size,digest(z.read(n))] for n in old_names]
        retirement=dict(epoch=epoch,status='abandoned_unfinished',current_step=17,original_direction=refs[0],
            original_search_members_digest=digest(encoded(old_set)),original_search_members_count=len(old_set),
            registered_i17_members=refs,partial=[unfinished[0],unfinished[1],unfinished[2]],done=2168,total=2218,
            archived_accepted=[original,*old_ref[1:]],archived_partial=[partial,*unfinished[1:]])
    else:
        arc=plan['continued_archive'];reg=outer_marker(continuation['request'],arc['run_id'],arc['source_commit'])
        check(reg==json.loads(z.read(MARK)) and reg['job']==continuation['job'] and reg['epoch']==epoch and
              arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+reg['case'],'Different later epoch producer')
        retirement=json.loads(z.read(RETIRED))
        check(retirement['epoch']==epoch and retirement['status']=='abandoned_unfinished' and
              retirement['registered_i17_members']==refs and retirement['partial']==unfinished,'Changed retirement provenance')
        data=checked_bytes(z,[original,*old_ref[1:]])
        cursor=checked_bytes(z,[partial,*unfinished[1:]])
        for n in names:
            parts=Path(n).parts
            if parts[:1]!=(EPOCH,):continue
            check(Path(n).as_posix()==n and '..' not in parts and len(parts)==3 and parts[1].isdigit() and
                  Path(n).suffix in ('.npz','.json'),'Different epoch member path')
            dest=folder/n;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(n))
    (folder/FROZEN).mkdir(exist_ok=True);(folder/original).write_bytes(data);(folder/partial).write_bytes(cursor)
    earlier=earlier_partials(proof)
    if continuation is None:
        retirement['earlier_unfinished_material']=earlier
    else:
        check(retirement['earlier_unfinished_material']==earlier,'Different earlier unfinished source registration')
    for material in earlier:
        ref=material['source'] if continuation is None else material['frozen']
        (folder/material['frozen'][0]).write_bytes(checked_bytes(z,ref))
    old_files=sorted((folder/OLD).rglob('*'))
    manifest=[[str(f.relative_to(folder)),f.stat().st_size,digest(f.read_bytes())] for f in old_files
              if f.is_file() and f.suffix in ('.json','.npz')]
    check(len(manifest)==retirement['original_search_members_count'] and
          digest(encoded(manifest))==retirement['original_search_members_digest'],'Different original search directory')
    with np.load(folder/original,allow_pickle=False) as old,np.load(folder/'accepted_material_field.npz',allow_pickle=False) as cur:
        a=json.loads(old['metadata'].item());m=json.loads(cur['metadata'].item())
        check(a['history']==proof['accepted_field']['history']==m['history'][:17] and len(m['history'])>=17 and
              a['payload']==proof['accepted_field']['state']['payload'] and
              all(np.array_equal(old[k],cur[k][:17]) for k in ('secant_s','secant_y')),
              'Changed prefix of the committed field or its material secants')
        if len(m['history'])==17:
            check([digest(np.ascontiguousarray(cur[k]).tobytes()) for k in ('x','d','secant_s','secant_y')]==a['payload'],
                  'Different step 17 state')
    write(folder/RETIRED,retirement)


def diagonal_method(original):
    src=inspect.getsource(original)
    start='        first=i==self.first_index\n';stop='        meta=dict(parent,mode=kind'
    lo='            diag=abs(h.diagonal())\n';hi='        else:\n            step,shift=direction(h,v[1],radius)'
    check(all(src.count(k)==1 for k in (start,stop,lo,hi)),'Different signed diagonal fallback')
    fragment=src[src.index(lo):src.index(hi)]
    fragment=''.join(line[4:] if line.strip() else line for line in fragment.splitlines(keepends=True))
    source=src[:src.index(start)]+'        first=False;original=None;probes=[];indices={}\n'+fragment+src[src.index(stop):]
    import textwrap
    scope=dict(original.__globals__)
    exec(compile(textwrap.dedent(source),str(HERE)+'::original_diagonal','exec'),scope)
    return scope['choose']


def run(a):
    req=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    plan,proof,epoch=origin(req)
    job_registration(req)
    core=importlib.import_module(CORE)
    check(Path(core.__file__).resolve()==HERE.with_name(CORE+'.py') and
          core.prior.digest(Path(core.__file__))==CORE_SHA,'Different original secant producer')
    prior=core.prior
    old_copy=prior.copy_members;old_corrected=prior.corrected_function
    choose=diagonal_method(prior.Search.choose)
    def copy_members(z,folder,own=False):
        retained=old_copy(z,folder,own)
        if own:
            install_archive(z,folder,plan,proof,epoch)
            write(folder/MARK,outer_marker(req,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA']))
        return retained
    def bind(original,search):
        search.folder=search.folder.parent/EPOCH
        search.marker=dict(physical=search.marker,epoch=epoch)
        def select(self,ctrl,x,d,v,h,radius,i,direction):
            if i==17:
                check([self.raw(x),self.raw(d)]==epoch['point'] and self.raw(v[1])==epoch['gradient'] and
                      not ctrl.soft and ctrl.W.shape==(1875,1869) and ctrl.p.gtol==2e-5,
                      'Different first scaled-gradient field')
            return choose(self,ctrl,x,d,v,h,radius,i,direction)
        search.choose=MethodType(select,search)
        return old_corrected(original,search)
    with patch.object(prior,'copy_members',copy_members),patch.object(prior,'corrected_function',bind):
        return core.run(a)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','out','grid-dir'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--tile-rings',type=int,default=4);ap.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=ap.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        import traceback
        write(a.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4500:]))
        raise
