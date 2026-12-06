"""Read the 3023-coordinate soft/free 270-degree field and each surviving numerical cursor."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]


def check(ok,message):
    if not ok:raise ValueError(message)


def sig(b):
    return sha256(b).hexdigest()


def raw(a):
    return sig(np.ascontiguousarray(a).tobytes())


def signed(path,expected):
    b=Path(path).read_bytes()
    check(sig(b)==expected,'Different registered '+str(path))
    return json.loads(b)


def write(folder,name,obj):
    (folder/name).write_text(json.dumps(obj,allow_nan=False,separators=(',',':'))+'\n')


def read(z,p):
    names=set(z.namelist())
    check(len(names)==len(z.infolist()),'Duplicate original archive member')
    members={}
    def fetch(name):
        path=Path(name)
        check(not path.is_absolute() and '..' not in path.parts,'Invalid individual member')
        b=z.read(name)
        members[name]=dict(bytes=len(b),sha256=sig(b))
        return b
    def doc(name):return json.loads(fetch(name))
    def npz(name):
        return np.load(BytesIO(fetch(name)),allow_pickle=False)
    def vectors(name):
        with npz(name) as data:
            meta=json.loads(data['metadata'].item())
            arrays={k:data[k].copy() for k in meta['payload']}
        check({k:raw(v) for k,v in arrays.items()}==meta['payload'],'Different actual array payload: '+name)
        return meta,arrays
    result=dict(original_archive=p['archive'],producer=p['worker'],plan=p['physical_plan'],stage=None,
                observed_stops={},source_members=members,new_equilibria=0,new_source_integrations=0,
                can_seed_neighbour=False)
    for name in sorted(names):
        if name.startswith('failure') and name.endswith('.json'):
            result['observed_stops'][name]=doc(name)
    for name in sorted(names):
        path=Path(name)
        if path.parts and path.parts[0] in ('new_material_work','new_natural_frame','peak_field') and path.suffix in ('.json','.npz'):
            fetch(name)
    for name in sorted(names):
        if name in ('peak_field/fine_trials.jsonl','peak_tangent.jsonl') and z.getinfo(name).file_size<100000:
            records=[json.loads(v) for v in fetch(name).splitlines() if v.strip()]
            if records:result.setdefault('source_progress',{})[name]=dict(count=len(records),last=records[-1])
    main='measured_free270_six_surface_curvature_directions.json'
    previous=signed(BASE/p['original_3017'][0],p['original_3017'][1])
    report=doc(main) if main in names else None
    if report is not None:
        own=report['source']
        check(report['allowed_dimensions']==[3017,3023] and report['physical_dimensions']==[3021,3027]
              and own['plan']==p['physical_plan'][1] and own['source']=='g5t4096' and
              report['original_source']==previous['current_material_response'] and
              own['accepted_field']==previous['endpoint'],'Different 3017 parent or 3023 force probe')
        result['space_report']=report
        result['stage']=report.get('stage')
    for folder in ('new_material_work','new_natural_frame'):
        name=folder+'/identity.json'
        if name not in names:continue
        identity=doc(name)
        if report is not None:check(identity['owner']==report['source'],'Different exact window owner')
        for spec in identity['arrays'].values():
            data=fetch(folder+'/'+spec['path'])
            check(sig(data)==spec['npz_sha256'],'Different measured material matrix')
    path='peak_field/'
    ptr=doc(path+'progress.json') if path+'progress.json' in names else None
    if ptr is None:return result
    obs=ptr['observed']
    own=ptr['model_contract']
    check(report is not None and report['source']==own['parent'] and report['operator']==obs['operator_identity']
          and ptr['origin']['index']==54 and previous['fixture']['theta_deg']==270 and
          ('theta_deg' not in ptr['origin'] or abs(ptr['origin']['theta_deg']-270)<1e-10)
          and obs['source_rule']==ptr['rule']=='g5t4096','Different 270-degree active source')
    with npz(path+ptr['file']) as a:
        x,d=a['x'].copy(),a['d'].copy()
        meta=json.loads(a['metadata'].item())
    check((raw(x),raw(d))==(obs['x_sha256'],obs['d_sha256'])==(ptr['x_sha256'],ptr['d_sha256'])
          and x.shape==(3027,) and d.shape==(2,) and np.isfinite(x).all() and np.isfinite(d).all()
          and members[path+ptr['file']]['sha256']==ptr['state_sha256'] and meta['observed']==obs
          and meta['origin']==ptr['origin'] and meta['model_contract']==own and meta['rule']==ptr['rule'],
          'Changed retained field or the two real spring coordinates')
    result['current']=dict(state=ptr['file'],state_sha256=ptr['state_sha256'],x=raw(x),d=raw(d),actual=obs,
                           material_frame=own,origin=ptr['origin'],spring_travel_mm=d.tolist())
    gname=path+'saved_g5_'+raw(x)+'.npz'
    if gname in names:
        with npz(gname) as a:g=a['gradient'].copy();m=json.loads(a['metadata'].item())
        check(g.shape==(3027,) and np.isfinite(g).all() and
              (m['owner'],m['x'],m['g'])==(obs['operator_identity'],raw(x),raw(g)),
              'Different saved G5 gradient for the active field')
        result['current']['saved_shell_gradient']=dict(member=gname,raw=raw(g),Nmm=m['Nmm'])
    base=path+'joint_trials_'+raw(x)+'/'
    bank=base+'candidates.npz'
    if bank in names:
        m,a=vectors(bank)
        k=m['identity'];n=len(a['parents'])
        check(k['progress_parent']==raw(x) and k['d']==raw(d) and k['operator']==obs['operator_identity']
              and k['W']==own['W'] and k['source']=='g5t4096' and k['search']=='g5t512'
              and a['vectors'].shape==(n,3023) and a['parents'].tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]),
              'Different real trial fields or search root')
        result['current_group']=dict(member=bank,vectors=m['payload'],count=n,parents=a['parents'].tolist(),identity=k)
        tile=base+'actual_tiles.npz'
        if tile in names:
            meter,acc=vectors(tile);side=meter['identity'];done=meter['done']
            check(side['group']==k and 0<=done<=side['schedule_length'] and len(side['state_sha256'])==n and
                  acc['U'].shape==(n,2) and acc['G'].shape==(n,3027) and acc['area'].shape==acc['valid'].shape==(n,)
                  and acc['lo'].shape==acc['hi'].shape==(n,3),'Different material trial cursor')
            result['current_group'].update(actual_tiles=tile,done=done,total=side['schedule_length'],
                                          remaining=side['schedule_length']-done,source=side['source'],
                                          state_sha256=side['state_sha256'],accumulators=meter['payload'])
    terminal=doc(path+'terminal.json') if path+'terminal.json' in names else None
    if terminal is not None:
        check(terminal['endpoint_sha256']==ptr['state_sha256'] and terminal['final']==obs and terminal['origin']==ptr['origin'],
              'Different terminal field')
        result['terminal']=terminal
        if terminal['stage']=='real source field':
            check(terminal['operator']==obs['operator_identity'] and obs['projected_inf']<=2e-5 and
                  obs['proper_pose'] and obs['constraint_residual']<1e-7,'Different terminal equilibrium')
            dims=dict(shell_gradient=3027,contact_gradient=3027,projected_total=3023,spring_gradient=2,contact_travel_gradient=2)
            check(set(terminal['gradient_arrays'])==set(dims),'Incomplete real terminal force')
            for key,spec in terminal['gradient_arrays'].items():
                name=path+spec['path']
                with npz(name) as a:v=a['values'].copy()
                check(members[name]['sha256']==spec['npz_sha256'] and raw(v)==spec['raw_sha256'] and
                      v.shape==(dims[key],) and np.isfinite(v).all(),'Different decomposed terminal force')
            result['can_seed_neighbour']=(report['stage']=='adjacent displacement space measured' and
                report['current']==obs and report['endpoint']==ptr['state_sha256'])
    axes={}
    for tag in ('g3t4096','g5t2048'):
        prefix=path+'source_comparisons/'+tag+'/'
        entry={}
        if prefix+'current_source_partial.npz' in names:
            with npz(prefix+'current_source_partial.npz') as a:
                m=json.loads(a['metadata'].item());v=[a[n].copy() for n in ('sums','gradient','peaks')]
            who=json.loads(m['identity'])
            check(who['x']==raw(x) and who['travel']==raw(d) and who['operator']==obs['operator_identity']
                  and m['payload']==[raw(t) for t in v] and v[1].shape==(3027,)
                  and 0<m['next_tile']<=who['tiles'],'Different independent integral cursor')
            entry.update(done=m['next_tile'],tiles=who['tiles'],stored_arrays=m['payload'],rule=who['source'])
        if prefix+'response.json' in names:
            answer=doc(prefix+'response.json')
            ob=answer['actual']
            check((ob['x_sha256'],ob['d_sha256'],ob['source_rule'],ob['operator_identity'])==
                  (raw(x),raw(d),tag,obs['operator_identity']),'Different independent field response')
            entry['response']=answer
        if entry:axes[tag]=entry
    result['independent_rules']=axes
    return result


def run(a):
    p=signed(a.plan,a.plan_sha256)
    old=signed(BASE/p['physical_plan'][0],p['physical_plan'][1])
    job=signed(BASE/p['job'][0],p['job'][1])
    check(sig((BASE/p['worker'][0]).read_bytes())==p['worker'][1] and old['receipt']==p['original_3017']
          and job['args'][:4]==['--plan','{task}/'+p['physical_plan'][0],'--plan-sha256',p['physical_plan'][1]]
          and job['script']==Path(p['worker'][0]).name and p['archive']['archive_name']==
              'q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],'Different physical producer')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'parent.zip'
        transport.archive_download(p['archive'],target)
        with ZipFile(target) as z:doc=read(z,p)
    write(a.out,'actual_soft_free_270_curvature_field_and_remaining_sources.json',doc)
    print('READ_SOFT_270',doc['stage'],doc.get('current',{}).get('x'),doc.get('current_group',{}).get('done'),
          'can_seed_neighbour',doc['can_seed_neighbour'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
