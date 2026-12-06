"""Receive the measured G5/1024 stationary field and both angular face grids at return 105 degrees."""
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


def require(test,message):
    if not test:
        raise ValueError(message)


def signed(path,checksum):
    data=Path(path).read_bytes()
    require(sha256(data).hexdigest()==checksum,'Different registered '+str(path))
    return json.loads(data)


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def receive(z,old,p):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate original source member')
    refs={}
    def data(name):
        path=Path(name)
        require(not path.is_absolute() and '..' not in path.parts,'Unexpected member path')
        b=z.read(name)
        refs[name]=dict(member=name,bytes=len(b),sha256=sha256(b).hexdigest())
        return b
    def doc(name):
        return json.loads(data(name))
    name='actual_650_field_512_to_1024.json'
    if name not in names:
        return dict(stage='no numerical report in the original archive',original_stops={
            n:doc(n) for n in sorted(names) if Path(n).name.startswith('failure_') and n.endswith('.json')},source_members=refs)
    result=doc(name)
    require(result['reference_512']==old['current_response'] and
            (result['parent'],result['input_x'],result['input_d'],result['operator'])==
            (old['endpoint'],old['x_sha256'],old['d_sha256'],old['operator']),
            'Different measured G5/512 parent')
    initial=result['initial_1024']
    require(initial['source_rule']=='g5t1024' and initial['operator_identity']==old['operator']
            and (initial['x_sha256'],initial['d_sha256'])==(result['input_x'],result['input_d']),
            'Different material source at the original state')
    b=data('peak_field/initial_1024_force.npz')
    require(sha256(b).hexdigest()==result['initial_source_member'],'Different initial full force')
    with np.load(BytesIO(b),allow_pickle=False) as a:
        g=a['gradient'];m=json.loads(a['metadata'].item())
        require(g.shape==(657,) and np.isfinite(g).all() and m['gradient']==raw(g)
                and m['identity']==dict(endpoint=old['endpoint'],operator=old['operator'],x=old['x_sha256'],
                    d=old['d_sha256'],rule='g5t1024',plan=p['physical_plan'][1]),'Different initial source force or owner')
    if result['stage']!='angular source and face comparisons received':
        return dict(measured=result,source_members=refs,original_stops={
            n:doc(n) for n in sorted(names) if Path(n).name.startswith('failure_') and n.endswith('.json')})
    t=doc('peak_field/terminal.json');ptr=doc('peak_field/progress.json')
    end=t['final'];coarse=result['current_512']
    require(t['stage']=='real source field' and t['operator']==old['operator'] and t['full_allowed']==650
            and t['origin']['index']==123 and end==result['corrected']==ptr['observed']
            and end['projected_inf']<=2e-5 and end['proper_pose'] and end['constraint_residual']<1e-7
            and ptr['model_contract']['material']==old['physical_frame']
            and ptr['model_contract']['original_endpoint']==old['endpoint'] and ptr['model_contract']['source']=='g5t1024'
            and ptr['model_contract']['rule_plan']==p['physical_plan'][1]
            and end['source_rule']=='g5t1024' and coarse['source_rule']=='g5t512'
            and coarse['operator_identity']==end['operator_identity']==t['operator']
            and (coarse['x_sha256'],coarse['d_sha256'])==(end['x_sha256'],end['d_sha256']),
            'Different stationary field, 512 comparison or source contract')
    b=data('peak_field/'+t['endpoint'])
    require(sha256(b).hexdigest()==t['endpoint_sha256']==ptr['state_sha256']==result['endpoint'],
            'Different 1024-rule endpoint')
    with np.load(BytesIO(b),allow_pickle=False) as a:
        x,d=a['x'],a['d']
        require(x.shape==(657,) and d.shape==(2,) and not d.any() and np.isfinite(x).all() and
                (raw(x),raw(d))==(end['x_sha256'],end['d_sha256']) and
                result['material_field_moved']==(raw(x)!=old['x_sha256']),'Different shell state or fixed gap')
    for key,rec in t['gradient_arrays'].items():
        b=data('peak_field/'+rec['path'])
        require(sha256(b).hexdigest()==rec['npz_sha256'],'Different source force member')
        with np.load(BytesIO(b),allow_pickle=False) as a:
            v=a['values']
            require(list(v.shape)==rec['shape'] and np.isfinite(v).all() and raw(v)==rec['raw_sha256'],
                    'Different physical force '+key)
    for nt in (512,1024):
        item=doc('peak_field/measured_face_%d.json'%nt)
        ident=item['identity']
        require(ident['grid']==[48,nt] and (ident['x'],ident['d'],ident['operator'])==
                (end['x_sha256'],end['d_sha256'],t['operator']) and item['face']==result['faces'][str(nt)]
                and ident['fingers']==t['hand']['fingers'],'Different measured face grid or fixed pads')
    return dict(measured=result,source_members=refs,gradient_arrays=t['gradient_arrays'],hand=t['hand'],
                field=t['endpoint'],physical_frame=old['physical_frame'],new_equilibria=0,new_source_integrations=0)


def main(a):
    p=signed(a.plan,a.plan_sha256)
    previous=signed(BASE/p['previous_512'][0],p['previous_512'][1])
    physical=signed(BASE/p['physical_plan'][0],p['physical_plan'][1])
    job=signed(BASE/p['physical_job'][0],p['physical_job'][1])
    arc=p['physical_archive']
    require(sha256((BASE/p['physical_worker'][0]).read_bytes()).hexdigest()==p['physical_worker'][1]
            and job['script']==Path(p['physical_worker'][0]).name and p['physical_plan'][1] in job['args']
            and physical['receipt']==p['previous_512'] and arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],
            'Different registered physical producer')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file=Path(tmp)/'measured.zip'
        transport.archive_download(arc,file)
        with ZipFile(file) as z:result=receive(z,previous,p)
    result.update(source_archive=arc,previous_512=p['previous_512'],new_equilibria=0,new_source_integrations=0)
    (a.out/'H040_return105_measured_650_at_512_and_1024.json').write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    main(cli.parse_args())
