"""Read the actual H060 replay wrapper, signed field and independent-rule material cursors."""
import argparse
from hashlib import sha256
from io import BytesIO
import importlib
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

BASE=Path(__file__).resolve().parents[1]
RESULT='actual_H060_replayed_8192_field_independent_sources_and_original_face.json'
PRODUCER='contact_H060_fixed_free80_continue_the_signed_8192_replay_and_current_4096_tiles_4f20805d'
CORE='contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d'
RULES=('g5t4096','g3t4096')


def check(ok,message):
    if not ok:
        raise ValueError(message)


def read(ref):
    data=(BASE/ref[0]).read_bytes()
    check(sha256(data).hexdigest()==ref[1],'Different signed source '+ref[0])
    return data


def doc(ref):
    return json.loads(read(ref))


def member(z,name,limit):
    info=z.getinfo(name)
    check(0<info.file_size<=limit,'Different member size '+name)
    data=z.read(info)
    return data,dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest())


def material(z,name,tag,identity,x,expected_scalar,initial_source):
    from contact_F15_30deg_fine_4f20805d import raw
    data,ref=member(z,name,200000)
    with np.load(BytesIO(data),allow_pickle=False) as f:
        m=json.loads(f['metadata'].item())
        shapes={'U':(1,2),'G':(1,4203),'area':(1,),'lo':(1,3),'hi':(1,3),'valid':(1,)}
        check(set(f.files)=={'metadata',*shapes} and set(m['payload'])==set(shapes),
              'Different original scalar material accumulator')
        for key,shape in shapes.items():
            value=f[key]
            check(value.shape==shape and raw(value)==m['payload'][key],'Different material payload '+key)
    k=m['identity'];order=5 if tag==RULES[0] else 3
    check(k['group']==dict(root=identity,accepted=x,check=tag) and k['state_sha256']==[x] and
          k['scalar']==expected_scalar and k['source']['kind']=='source' and
          (k['source']['order'],k['source']['nt'])==(order,4096) and k['material_rows_per_tile']>0 and
          type(m['done']) is int and 0<=m['done']<=k['schedule_length'],'Different independent source owner')
    if initial_source is not None:
        check(k==initial_source and m['done']>=3040,'Changed original G5 source schedule or owner')
    return dict(member=ref,done=m['done'],total=k['schedule_length'],payload=m['payload'],identity=k)


def run(a):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as files
    from contact_F15_30deg_fine_4f20805d import raw
    p=doc([str(a.plan.resolve().relative_to(BASE)),a.plan_sha256])
    arc=p['archive']
    check(isinstance(arc,dict) and p['producer'][0]=='scripts/'+PRODUCER+'.py',
          'Missing actual replay producer or ZIP')
    read(p['producer']);worker=importlib.import_module(PRODUCER)
    q=worker.checked_request(p['producer_request'])
    rec=worker.origin(p['producer_request'],arc['run_id'],arc['source_commit'],1)
    native=worker.registered_module(CORE,worker.CORE_SHA)
    check(rec['entry']==p['producer'] and rec['job']==p['producer_job'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+rec['case'],
          'Different outer producer, request, job or archive name')
    actual=files.recover.metadata('/actions/jobs/'+str(arc['job_id']))
    steps=[s for s in actual['steps'] if s['name']=='Run the requested shell calculation']
    check(actual['id']==arc['job_id'] and actual['run_id']==arc['run_id'] and actual['name']==rec['case'] and
          actual['head_sha']==arc['source_commit'] and len(steps)==1 and steps[0]['status']=='completed',
          'Different actual physical job')
    receipt=doc(q['receiver_447']);accepted=receipt['current'];x,d=accepted['x'],accepted['d']
    expected_origin=dict(worker=p['producer'][1],base=sha256(json.dumps(native.settings(q),
        sort_keys=True,separators=(',',':')).encode()).hexdigest(),source_434=receipt['archive'],
        receipt=q['receiver_447'],original_cycle_sha256=q['cycle'][1])
    folder=a.grid_dir;folder.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    pack=folder/'actual_physical.zip';files.archive_download(arc,pack)
    check(pack.stat().st_size==arc['archive_bytes'] and native.digest(pack)==arc['archive_sha256'],'Different physical ZIP')
    stream=BASE/'scripts/contact_parent_stream_rule_4f20805d.py'
    scalar=native.digest(stream)
    result=dict(producer=rec,archive=arc,solver_step=steps[0]['conclusion'],accepted=accepted,
        signed_447=q['receiver_447'],current_sources={},cursors={},face=None,new_integrations=0,new_equilibria=0)
    with ZipFile(pack) as z:
        names=z.namelist();check(len(names)==len(set(names)),'Duplicate ZIP member')
        for name,expected in ((worker.OUTER,rec),(native.MARK,dict(expected_origin,request_sha256=p['producer_request'][1]))):
            data,ref=member(z,name,50000);check(json.loads(data)==expected,'Different source marker '+name)
            result.setdefault('markers',[]).append(ref)
        for name,(size,sign) in q['source_434_members'].items():
            _,ref=member(z,'source434/'+Path(name).name,200000)
            check([ref['bytes'],ref['sha256']]==[size,sign],'Different signed 434 '+name)
        data,_=member(z,'source434/accepted.npz',200000)
        with np.load(BytesIO(data),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item())
            check([raw(f[key]) for key in ('x','d','gradient')]==[x,d,accepted['g']] and
                  m['projected']==q['projected_total'] and m['step']==1 and m['field']==accepted['field'],
                  'Different original committed state')
        identity=m['identity']
        data,_=member(z,'source434/g5t4096_tiles.npz',200000)
        with np.load(BytesIO(data),allow_pickle=False) as f:
            m0=json.loads(f['metadata'].item());check(m0['done']==3040,'Different inherited cursor')
        if worker.VERIFIED in names:
            data,ref=member(z,worker.VERIFIED,50000);v=json.loads(data)
            check(v['origin']==rec and v['original_primary_check_passed'] is True and v['new_8192_material_tiles']==0
                  and v['identity']==identity and v['current']==[x,d,accepted['g']] and
                  v['raw_projected']==q['projected_total'] and v['primary_source']=='g5t8192',
                  'Different original primary-check receipt')
            result['verified_primary']=dict(receipt=v,source=ref)
        for tag in RULES:
            name='independent/'+tag+'_tiles.npz'
            if name in names:
                result['cursors'][tag]=material(z,name,tag,identity,x,scalar,m0['identity'] if tag==RULES[0] else None)
        for name in (native.CARRY,native.RESULT):
            if name not in names:
                continue
            data,ref=member(z,name,99999);state=json.loads(data)
            check(state['origin']==expected_origin,'Different independent report')
            if name==native.RESULT:
                check(state['current']==accepted and state['new_equilibria']==state['new_8192_material_tiles']==0,
                      'Different report owner')
                result['physical_stage']=state['stage']
            for tag,item in state.get('source_results',{}).items():
                c=result['cursors'][tag];v=item['observed']
                check(c['done']==c['total'] and item['checkpoint_sha256']==c['member']['sha256'] and
                      (v['x_sha256'],v['d_sha256'],v['source_rule'],v['operator_identity'])==(x,d,tag,identity['operator']) and
                      item['stationary']==bool(v['proper_pose'] and v['constraint_residual']<1e-7 and v['projected_inf']<=2e-5),
                      'Different completed source result')
                result['current_sources'][tag]=dict(observed=v,stationary=item['stationary'],source=ref)
            face=state.get('face')
            if face:
                check(face['owner']==dict(x=x,d=d,endpoint=accepted['member']['sha256'],
                      operator=identity['operator'],grid=[96,512],index=16) and set(result['current_sources'])==set(RULES),
                      'Different face owner or incomplete independent sources')
                result['face']=dict(receipt=face,source=ref)
        if worker.STOP in names:
            data,ref=member(z,worker.STOP,30000);result['stop']=dict(receipt=json.loads(data),source=ref)
    result['verified_archive_read']=True
    result['complete']=bool(result.get('verified_primary') and set(result['current_sources'])==set(RULES) and result['face'])
    result['all_required_sources_stationary']=bool(result.get('verified_primary') and
        set(result['current_sources'])==set(RULES) and all(v['stationary'] for v in result['current_sources'].values()))
    native.put(a.out/RESULT,result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
