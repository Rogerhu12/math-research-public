"""Read the 2447-coordinate 270-degree field and the archived material-trial accumulators."""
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
    result=dict(original_archive=p['archive'],producer=p['worker'],physical_plan=p['physical_plan'],prior=p['previous'],
                source_members=members,observed_stops={},current=None,search=None,scalar_cursors=[],
                independently_accepted_field=False,new_equilibria=0,new_material_integrations=0)
    for name in sorted(names):
        path=Path(name)
        if path.parts and path.parts[0] in ('new_material_work','new_natural_frame','peak_field') and path.suffix in ('.json','.npz'):
            fetch(name)
        if name.startswith('failure') and name.endswith('.json'):result['observed_stops'][name]=doc(name)
    old=signed(BASE/p['previous'][0],p['previous'][1])
    proof='received_2447_material_cursor.json'
    if proof in names:
        a=doc(proof)
        check((a['archive'],a['state'],a['x'],a['g'])==
              (old['artifact_id'],old['checkpoint'],old['x_sha256'],old['gradient']),'Different actual second 2447 field')
        result['inherited']=a
    main='actual_peak_displacement_comparison.json'
    if main in names:
        result['space_report']=doc(main)
    path='peak_field/'
    if path+'progress.json' not in names:return result
    ptr=doc(path+'progress.json')
    ob=ptr['observed'];contract=ptr['model_contract'];report=result['space_report']
    check(report['source']==contract['parent'] and report['full_allowed']==[2435,2447]
          and report['current_operator']==ob['operator_identity'] and
          ptr['origin']['index']==54 and ptr['rule']==ob['source_rule']=='g5t4096',
          'Different material frame, original 270-degree actuator or 4096 source')
    with npz(path+ptr['file']) as a:
        x,d=a['x'].copy(),a['d'].copy();meta=json.loads(a['metadata'].item())
    check(x.shape==(2451,) and d.shape==(2,) and np.isfinite(x).all() and np.isfinite(d).all() and
          (raw(x),raw(d))==(ptr['x_sha256'],ptr['d_sha256'])==(ob['x_sha256'],ob['d_sha256']) and
          all(meta[k]==ptr[k] for k in ('origin','model_contract','rule','observed','x_sha256','d_sha256')) and
          members[path+ptr['file']]['sha256']==ptr['state_sha256'],'Different actual retained 2447 field')
    gname=path+'saved_g5_'+raw(x)+'.npz'
    result['current']=dict(pointer=ptr,source_gradient=None)
    if gname in names:
        with npz(gname) as a:g=a['gradient'].copy();m=json.loads(a['metadata'].item())
        check(g.shape==(2451,) and np.isfinite(g).all() and (m['x'],m['g'],m['owner'])==
              (raw(x),raw(g),ob['operator_identity']),'Different current shell gradient')
        result['current']['source_gradient']=dict(member=gname,raw=raw(g),Nmm=m['Nmm'],material=m['material'])
    trial=path+'current_4096_trials/'
    direction=trial+'source_'+raw(x)+'_'+raw(d)+'/direction.npz'
    if direction in names:
        m,a=vectors(direction);identity=m['identity']
        check((identity['x'],identity['d'])==(raw(x),raw(d)) and
              identity['frame']['operator']==ob['operator_identity'] and identity['frame']['contract']==contract and
              identity['frame']['W']==contract['W'] and identity['frame']['requested']=='g5t4096' and
              a['direction'].shape==a['projected'].shape==(2447,) and a['energy'].shape==(1,) and
              m['search'] in ('g5t512','g5t4096') and all(np.isfinite(v).all() for v in a.values()),
              'Different retained curvature, direction or base force')
        result['search']=dict(member=direction,metadata=m,projected_inf=float(np.max(abs(a['projected']))),
                              slope_Nmm=float(a['direction']@a['projected']))
    for name in sorted(n for n in names if n.startswith(trial+'tiles_') and n.endswith('/current_source_partial.npz')):
        with npz(name) as a:m=json.loads(a['metadata'].item());v=[a[k].copy() for k in ('sums','gradient','peaks')]
        ident=json.loads(m['identity']);done=m['next_tile']
        check(ident['operator']==ob['operator_identity'] and ident['W']==contract['W'] and ident['A']==contract['A']
              and ident['origin']==ptr['origin'] and ident['endpoint']==ident['x']
              and name==trial+'tiles_'+ident['x']+'_'+ident['travel']+'/current_source_partial.npz' and
              ident['size']==2451 and ident['execution']==p['worker'][1] and 0<done<=ident['tiles'] and
              m['payload']==[raw(t) for t in v] and [t.shape for t in v]==[(3,),(2451,),(3,2)] and
              all(np.isfinite(t).all() for t in v),'Different actual trial source integral')
        result['scalar_cursors'].append(dict(member=name,x=ident['x'],d=ident['travel'],done=done,total=ident['tiles'],
            remaining=ident['tiles']-done,gradient_sha256=m['payload'][1],sum_membrane_bending_Nmm=v[0][:2].tolist()))
    terminal=path+'terminal.json'
    if terminal in names:
        t=doc(terminal);check(t['final']==ob and t['endpoint_sha256']==ptr['state_sha256'],'Different terminal checkpoint')
        result['terminal']=t
        result['independently_accepted_field']=(t['stage']=='real source field' and
            report['status']=='adjacent displacement space measured' and ob['projected_inf']<=2e-5 and ob['proper_pose']
            and ob['constraint_residual']<1e-7 and t['operator']==ob['operator_identity'])
    return result


def run(a):
    p=signed(a.plan,a.plan_sha256)
    old=signed(BASE/p['previous'][0],p['previous'][1]);physical=signed(BASE/p['physical_plan'][0],p['physical_plan'][1])
    job=signed(BASE/p['job'][0],p['job'][1]);args=job['args'];which=args.index('--resume')
    check(sig((BASE/p['worker'][0]).read_bytes())==p['worker'][1] and
          args[:4]==['--plan','{task}/'+p['physical_plan'][0],'--plan-sha256',p['physical_plan'][1]]
          and args[which:which+4]==['--resume','{task}/'+p['previous'][0],'--resume-sha256',p['previous'][1]]
          and job['script']==Path(p['worker'][0]).name and p['archive']['archive_name']==
              'q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],'Different original 2447 source restart')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'parent.zip'
        transport.archive_download(p['archive'],target)
        with ZipFile(target) as z:report=read(z,p)
    write(a.out,'actual_soft_free_270_2447_measured_field_and_source_trials.json',report)
    print('READ_2447',report['current'] and report['current']['pointer']['state_sha256'],
          report['independently_accepted_field'],len(report['scalar_cursors']),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
