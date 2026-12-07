"""Read a spring-held 265 or 275 degree endpoint, its own trial group and same-field sources."""
import argparse
from io import BytesIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as files

check,raw=files.check,files.raw
REPORT='neighboring_fine_and_coarse_grip_response.json'
POINTER='peak_field/progress.json'
TERMINAL='peak_field/terminal.json'
RULES={'g3t4096':(3,4096),'g5t8192':(5,8192)}
DIMS={'shell_gradient':3027,'contact_gradient':3027,'projected_total':3023,
      'spring_gradient':2,'contact_travel_gradient':2}


def canonical(doc):
    return files.digest(json.dumps(doc,sort_keys=True,separators=(',',':')).encode())


def checked_control(local,degree,parent,initial):
    current=parent['last_current'];frame=local['material_frame'];before=parent['terminal']['final']
    check((local['parent'],local['parent_x'],local['parent_d'],local['degrees'],local['parent_control'])==
          (current['state_sha256'],current['x'],current['d'],degree,before['operator_identity']) and
          frame['source']=='g5t4096' and all(frame[k]==v for k,v in current['frame'].items()),
          'Different registered 270 degree field or retained material frame')
    # LoadedControl hashes the signed original JSON number representation.
    signed=files.digest(json.dumps(frame,sort_keys=True).encode())
    def identity(angle,penalty,stiffness):
        return canonical(dict(signed_model=signed,theta_radians=float(np.deg2rad(float(angle))).hex(),W=frame['W'],
                              A=frame['A'],gap='compliant',end='free',penalty=penalty,finger_stiffness=stiffness))
    check(signed=='64aa14f14b3528bc52cc283a5d3ac3707e351a9b67107fd0be6a5d9db721d606' and
          identity(270,128.,1.)==local['parent_control'] and identity(degree,128.,1.)==local['local_control'],
          'Different signed 3023 frame, local angle or actuator identity')
    desc=('five-degree continuation from outgoing 270' if degree==275 else
          'five-degree local unloading from outgoing 270')
    origin=dict(parent_endpoint=current['state_sha256'],parent_index=54,index=degree//5,theta_deg=degree,path_description=desc)
    if initial is not None:
        check((initial['x_sha256'],initial['d_sha256'],initial['operator_identity'],initial['source_rule'])==
              (current['x'],current['d'],local['local_control'],'g5t4096'),'Different initial local control')
    return origin


class Source(files.Members):
    def __init__(self,z):
        super().__init__(z)
        self.restore={}

    def retain(self,ref):
        name,size,sha=ref[:3];path=Path(name)
        check(not path.is_absolute() and '..' not in path.parts and path.parts[0] in
              ('peak_field','terminal_face_grids') and path.suffix in ('.json','.npz'),'Unexpected recovery member')
        self.restore[name]=dict(bytes=size,sha256=sha)

    def state(self,name):
        data,ref=self.read(name)
        with np.load(BytesIO(data),allow_pickle=False) as z:
            meta=json.loads(z['metadata'].item());x=z['x'].copy();d=z['d'].copy()
        check(x.shape==(3027,) and d.shape==(2,) and np.isfinite(x).all() and np.isfinite(d).all(),'Invalid held coordinates')
        return meta,x,d,ref

    def packed(self,name):
        data,ref=self.read(name)
        with np.load(BytesIO(data),allow_pickle=False) as z:
            meta=json.loads(z['metadata'].item());arrays={k:z[k].copy() for k in meta['payload']}
            check(set(z.files)=={'metadata',*arrays},'Different candidate-array members')
        check({k:raw(v) for k,v in arrays.items()}==meta['payload'],'Different candidate payload')
        return meta,arrays,ref


def current_pointer(b,parent,degree,top):
    ptr,ref=b.doc(POINTER);local=ptr['model_contract']
    at=checked_control(local,degree,parent,top.get('initial'))
    if top:check(top['control']==local,'Different signed local control in the reported field')
    obs=ptr['observed'];end=ptr['state_sha256'];name=ptr['file']
    check(name=='states/'+end+'.npz','Different current state path')
    m,x,d,state_ref=b.state('peak_field/'+name)
    check(state_ref[2]==end and (x.shape,d.shape)==((3027,),(2,)) and
          (raw(x),raw(d))==(m['x_sha256'],m['d_sha256'])==(ptr['x_sha256'],ptr['d_sha256'])==
          (obs['x_sha256'],obs['d_sha256']) and m['observed']==obs and
          m['origin']==ptr['origin']==at and m['model_contract']==local and
          m['rule']==ptr['rule']==obs['source_rule']=='g5t4096' and obs['operator_identity']==local['local_control'] and
          np.array_equal(d,obs['finger_travel_mm']) and obs['proper_pose'] and obs['constraint_residual']<1e-7,
          'Different accepted material state or two spring travels')
    b.retain(state_ref);b.retain(ref)
    gname='peak_field/saved_g5_'+raw(x)+'.npz';saved=None
    if gname in b.names:
        data,gref=b.read(gname)
        with np.load(BytesIO(data),allow_pickle=False) as z:
            g=z['gradient'].copy();m=json.loads(z['metadata'].item())
        check(g.shape==(3027,) and np.isfinite(g).all() and m['numeric_shape']==[3027] and
              (m['x'],m['owner'],m['g'])==(raw(x),local['local_control'],raw(g)) and
              np.isclose(m['Nmm']/1000.,obs['shell_J'],rtol=2e-13,atol=1e-17),
              'Different actual shell-gradient checkpoint')
        b.retain(gref);saved=dict(source=gref,raw=m['g'],energy_Nmm=m['Nmm'])
    return dict(point=[raw(x),raw(d)],state=state_ref,pointer=ref,previous=ptr.get('previous'),actual=obs,
                source_stationary=files.equilibrated(obs),saved_shell_gradient=saved),local,at,d


def trial_group(b,cur,frame,d,helper,kernel):
    x,travel=cur['point']
    folder='peak_field/joint_trials_'+x+'/';name=folder+'candidates.npz'
    if name not in b.names:return None
    meta,arrays,ref=b.packed(name);owner=meta['identity'];parents=arrays['parents'];vectors=arrays['vectors'];n=len(parents)
    check(owner['helper']==helper and (owner['progress_parent'],owner['d'],owner['operator'],owner['W'])==
          (x,travel,cur['actual']['operator_identity'],frame['W']) and owner['source']=='g5t4096' and owner['search']=='g5t512'
          and np.isclose(owner['energy_Nmm']/1000.,cur['actual']['total_potential_J'],rtol=2e-13,atol=1e-17)
          and parents.tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]) and vectors.shape==(n,3023) and np.isfinite(vectors).all(),
          'Different joint search on the accepted parent')
    b.retain(ref)
    trial_travels=[]
    for v,parent in zip(vectors,parents):
        base=d if parent<0 else trial_travels[parent]
        trial_travels.append(base+v[-2:])
    row=dict(candidates=ref,parent=[x,travel],projected_gradient_sha256=owner['g'],energy_Nmm=owner['energy_Nmm'],
             payload=meta['payload'],trial_parents=parents.tolist(),trial_count=n,
             trial_travel_sha256=[raw(td) for td in trial_travels],primary_rule=owner['source'],search_rule=owner['search'],
             done=None,total=None,remaining=None)
    name=folder+'actual_tiles.npz'
    if name in b.names:
        m,acc,cursor=b.packed(name);w=m['identity'];done=m['done'];total=w['schedule_length']
        check(w['group']==owner and w['scalar']==kernel and w['source']['order']==5 and w['source']['nt']==4096 and
              len(w['state_sha256'])==n and all(files.re.fullmatch(files.HEX,h) for h in w['state_sha256']) and
              type(done) is int and 0<=done<=total and w['material_rows_per_tile']>0 and
              set(acc)=={'U','G','area','lo','hi','valid'} and acc['U'].shape==(n,2) and acc['G'].shape==(n,3027) and
              acc['area'].shape==acc['valid'].shape==(n,) and acc['lo'].shape==acc['hi'].shape==(n,3) and
              acc['valid'].dtype==np.bool_,'Different true trial fields or material cursors')
        b.retain(cursor);row.update(cursor=cursor,done=done,total=total,remaining=total-done,rule=w['source'],
                    material_rows_per_tile=w['material_rows_per_tile'],trial_x_sha256=w['state_sha256'],
                    valid=acc['valid'].tolist(),accumulator_sha256=m['payload'])
    return row


def terminal(b,cur,at,d):
    if TERMINAL not in b.names:return None
    data,ref=b.doc(TERMINAL)
    row=dict(source=ref,stage=data['stage'],endpoint=data['endpoint_sha256'])
    matches=(row['endpoint']==cur['state'][2] and data['origin']==at and data['operator']==cur['actual']['operator_identity'])
    row['matches_current']=matches
    if not matches:return row
    check(data['endpoint']==cur['state'][0].removeprefix('peak_field/') and data['final']==cur['actual'],
          'Different terminal observation')
    accepted=data['stage']=='real source field';row['primary_stationary']=accepted
    check(accepted==cur['source_stationary'] and (accepted or data['stage']=='source residual unresolved'),
          'Different recorded terminal stationarity')
    b.retain(ref)
    if accepted:
        check(set(data['gradient_arrays'])==set(DIMS) and data['full_allowed']==3023,'Incomplete terminal force')
        refs={}
        for k,n in DIMS.items():
            vals,refs[k]=b.vector('peak_field',data['gradient_arrays'][k],n);b.retain(refs[k])
            if k=='spring_gradient':check(np.array_equal(vals,d),'Different independent spring coordinates')
            if k=='projected_total':
                check(np.isclose(np.max(abs(vals)),cur['actual']['projected_inf'],rtol=2e-7,atol=2e-10),
                      'Different terminal projected force')
        if cur['saved_shell_gradient']:
            check(refs['shell_gradient'][-1]==cur['saved_shell_gradient']['raw'],'Different terminal shell gradient')
        row.update(gradient_arrays=refs,initial=data['initial'])
    return row


def sources(b,cur,at,frame,terminal,top,kernel):
    out={};end=cur['state'][2];point=tuple(cur['point']);op=cur['actual']['operator_identity']
    for tag,(order,nt) in RULES.items():
        prefix='peak_field/source_comparisons/'+tag+'/';name=prefix+'current_source_partial.npz';response=prefix+'response.json'
        if name not in b.names and response not in b.names:continue
        record=out[tag]={};same=False;done=None
        if name in b.names:
            head,(u,g,pk),ref=b.arrays(name,['sums','gradient','peaks']);who=json.loads(head['identity'])
            same=(who['x'],who['travel'],who['endpoint'],who['operator'],who['origin'])==(*point,end,op,at)
            record.update(cursor=ref,matches_current=same)
            if not same:continue
            done,total=head['next_tile'],who['tiles']
            check(terminal is not None and terminal.get('primary_stationary') and who['kernel']==kernel and
                  (who['A'],who['W'])==(frame['A'],frame['W']) and (who['source']['order'],who['source']['nt'])==(order,nt) and
                  (u.shape,g.shape,pk.shape)==((3,),(3027,),(3,2)) and type(done) is int and 0<done<=total and
                  np.all(pk[:,0]<=pk[:,1]),'Different independent source')
            b.retain(ref);record.update(done=done,total=total,remaining=total-done,source=who['source'],
                                        schedule=who['schedule'],payload=head['payload'])
        if response in b.names:
            orig,ref=b.doc(response);obs=orig['actual'];record['response_member']=ref
            if (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])!=(*point,op):
                record['response_matches_current']=False;continue
            check(same and done==total and obs['source_rule']==tag and orig['gradient_sha256']==head['payload'][1] and
                  files.re.fullmatch(files.HEX,orig['projected_force_sha256']) and orig['stationary']==files.equilibrated(obs),
                  'Different completed independent source response')
            b.retain(ref);record.update(response_matches_current=True,response=orig)
            if tag in top.get('independent_sources',{}):
                check(top['independent_sources'][tag]==dict(orig,tiles=total,schedule=who['schedule']),
                      'Different independently published rule')
    return out


def faces(b,cur,t,top):
    grids={};point=cur['point']
    for key in ('48x512','96x512','48x1024'):
        name='terminal_face_grids/'+key+'.json'
        if name not in b.names:continue
        doc,ref=b.doc(name);who=doc['identity']
        matches=(who['endpoint']==cur['state'][2] and who['operator']==cur['actual']['operator_identity'] and
                 [who['x'],who['d']]==point)
        row=grids[key]=dict(source=ref,matches_current=matches)
        if not matches:continue
        face=doc['face'] if key=='48x512' else {k:doc[k] for k in ('grid','coordinates','envelope')}
        check(t and t.get('primary_stationary') and who['grid']==face['grid']==[int(k) for k in key.split('x')],
              'Different face-grid control')
        for layer in ('middle','exterior','interior'):
            lo,hi=[face['coordinates'][layer+'_'+s]['strain'] for s in ('min','max')]
            check(lo<=hi and np.isclose(max(abs(lo),abs(hi)),face['envelope'][layer+'_max_abs_strain'],
                  rtol=1e-9,atol=1e-13),'Different signed surface extrema')
        b.retain(ref);row.update(face)
        if key in top.get('face_grids',{}):
            published=top['face_grids'][key]
            check(all(published[k]==v for k,v in face.items()),'Different published face-grid source')
            row.update({k:published[k] for k in ('versus_48x512','signed_principal_strains') if k in published})
    return grids


def collect(b,c,p,parent,cert,job):
    top,ref=b.doc(REPORT) if REPORT in b.names else ({},None)
    stop,stopref=b.doc('failure_neighbor.json') if 'failure_neighbor.json' in b.names else (None,None)
    degree=p['target_degree'];base=parent['last_current']
    result=dict(degree=degree,archive=c['archive'],parent_270=dict(state=base['state_sha256'],x=base['x'],d=base['d'],
                force=base['actual']['finger_N'],source_certificate=p['source_check_receipt']),
                original_report=ref,stop_member=stopref,original_stop=stop,reported_stage=top.get('stage'),
                historical_2048=cert['previous_g5t2048']['stationary'],
                path=('outgoing 270 to 275' if degree==275 else 'local unloading from outgoing 270 to 265'),
                original_coarse_reference_indices=([55,89] if degree==275 else [53,91]),current=None,terminal=None,
                current_joint_trial_group=None,independent_sources={},face_grids={})
    if top:
        checked_control(top['control'],degree,parent,top['initial'])
        check(top['target_degree']==degree and top['parent_270']==parent['terminal']['final'] and
              top['source_archive']==parent['archive'] and top['verified_270_sources']==p['source_check_receipt']
              and top['new_main_cycle_controls']==0 and not top['completed_high_order_cycle'],'Different neighboring source')
        result.update(reported_measurement=top.get('measured'),coarse_force_references=top.get('coarse_force_references'),
                      parent_to_neighbor_finger_N=top.get('parent_to_neighbor_finger_N'),initial=top['initial'])
    if POINTER not in b.names:return result
    cur,local,at,d=current_pointer(b,parent,degree,top);frame=local['material_frame']
    t=terminal(b,cur,at,d)
    group=trial_group(b,cur,frame,d,c['candidate_helper'][1],c['source_kernel'][1])
    if group and t and t.get('gradient_arrays'):
        check(group['projected_gradient_sha256']==t['gradient_arrays']['projected_total'][-1],
              'Different terminal and trial-parent projected force')
    result.update(current=cur,origin=at,frame={k:frame[k] for k in ('A','W','H0')},terminal=t,current_joint_trial_group=group,
          independent_sources=sources(b,cur,at,frame,t,top,c['source_kernel'][1]),face_grids=faces(b,cur,t,top),
          reported_endpoint_matches=(top['endpoint']==cur['state'][2] if top.get('endpoint') else None))
    return result


def read_case(a,c,p,job,parent,cert,reader_case):
    arc=c['archive'];degree=c['target_degree']
    check(arc and [arc['run_id'],arc['job_id'],arc['source_commit']]==c['expected_execution'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          c['solver_step'] in ('success','failure'),'Different registered neighboring archive')
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip';files.archive_download(arc,path)
        check(path.stat().st_size==arc['archive_bytes'] and files.digest(path.read_bytes())==arc['archive_sha256'],
              'Different official neighboring archive')
        with ZipFile(path) as z:
            b=Source(z);result=collect(b,c,p,parent,cert,job)
    manifest=files.signed(c['original_manifest']) if c.get('original_manifest') else None
    if manifest:
        check(manifest['run_id']==str(arc['run_id']) and manifest['source_sha']==arc['source_commit'] and
              manifest['case']==job['name'] and manifest['script_sha256']==c['worker'][1] and
              manifest['solver_step']==c['solver_step'] and manifest['job']==job and
              all(all(manifest['outputs'][n][k]==v for k,v in spec.items()) for n,spec in b.restore.items()),
              'Different original signed manifest')
    result.update(script_sha256=c['worker'][1],job=job,case=job['name'],source_sha=arc['source_commit'],
                  run_id=str(arc['run_id']),solver_step=c['solver_step'],outputs=b.restore,
                  original_manifest=c.get('original_manifest'),manifest_scope='Verified current scientific recovery members from the official archive')
    name='actual_H080_soft_free_'+str(degree)+'_current_field_sources_and_trial_progress.json'
    files.save(a.out/name,result)
    if result['current']:
        loc=str((a.out/name).resolve())
        if os.environ.get('GITHUB_RUN_ID') and os.environ.get('GITHUB_RUN_ATTEMPT'):
            loc='results/runs/'+os.environ['GITHUB_RUN_ID']+'/extension-'+os.environ['GITHUB_RUN_ATTEMPT']+'-'+reader_case+'/output/'+name
        rec=dict(run=arc['run_id'],source_sha=arc['source_commit'],case=job['name'],producer_solver_step=c['solver_step'],
                 receipt_path=loc,receipt_sha256=files.digest(files.encoded(result)),artifact_id=arc['archive_id'],
                 zip_bytes=arc['archive_bytes'],zip_sha256=arc['archive_sha256'])
        files.save(a.out/('restore_H080_soft_free_'+str(degree)+'_current_field_and_trials.json'),rec)


def run(a):
    registration=files.signed([str(a.plan),a.plan_sha256])
    cases=registration['cases']
    check(cases and len({v['target_degree'] for v in cases})==len(cases),'Duplicate neighboring controls')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    for c in cases:
        for path,sha in (c['worker'],c['candidate_helper'],c['source_kernel']):
            check(files.digest((files.BASE/path).read_bytes())==sha,'Different registered implementation '+path)
        job=files.signed(c['producer_job']);p=files.signed(c['producer_plan'])
        base=dict(p,source_check_receipt=None,source_check_archive=None)
        check(c['target_degree']==p['target_degree'] in (265,275) and canonical(base)==c['unbound_plan_canonical_sha256'] and
              job['script']==Path(c['worker'][0]).name and job['args'][:4]==['--plan','{task}/'+c['producer_plan'][0],
              '--plan-sha256',c['producer_plan'][1]],'Different measured control registration')
        parent=files.signed(p['actual_3023']);cert=files.signed(p['source_check_receipt'])
        check(parent['terminal']['stage']=='real source field' and parent['stationarity'] and cert['all_sources_stationary']
              and ['peak_field/progress.json',10458,'36f73d9409e49d341aab986ce4ff5110c17021d7f8efcbe8b69bf5dae1df9636'] in parent['source_members']
              and cert['angular_pair']==['g5t4096','g5t8192'] and cert['primary']==parent['terminal']['final'] and
              cert['endpoint']==parent['last_current']['state_sha256'] and cert['previous_g5t2048']['stationary'] is False,
              'Different measured 270-degree starting field')
        read_case(a,c,p,job,parent,cert,registration['reader_case'])


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
