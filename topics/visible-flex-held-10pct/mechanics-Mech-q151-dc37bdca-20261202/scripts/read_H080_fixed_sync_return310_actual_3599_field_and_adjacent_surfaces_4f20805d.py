"""Read the measured 3599-direction fixed synchronous 310-degree field and its face peaks."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download

BASE=Path(__file__).resolve().parents[1]
REPORT='return310_common_face_peak_half_radius_comparison.json'

def require(value,message):
    if not value:raise ValueError(message)

def signed(ref):
    path=BASE/ref[0]
    require(not Path(ref[0]).is_absolute() and '..' not in Path(ref[0]).parts and
            sha256(path.read_bytes()).hexdigest()==ref[1],'Different producer input '+ref[0])
    return path

def record(body):
    return dict(bytes=len(body),sha256=sha256(body).hexdigest())

def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()

def collect(z,p,out):
    names=[v.filename for v in z.infolist() if not v.is_dir()]
    require(len(names)==len(set(names)) and all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in names),
            'Unrecognized held archive member')
    refs={}
    def output(name):
        content=z.read(name)
        require(len(content)<100000 and json.loads(content) is not None,'Different small scientific JSON '+name)
        ref=record(content);refs[name]=ref
        return json.loads(content)
    report=output(REPORT)
    previous=json.loads(signed(p['old_result']).read_bytes())
    require(previous['fixture']==[.8,'fixed','synchronous'] and previous['index']==82 and previous['theta_deg']==310 and
            report['source']['accepted_field']==previous['current_endpoint']['sha256'] and
            report['original_source']==previous['current'] and report['old_face']['envelope']==previous['current_face']['envelope'] and
            report['allowed_dimensions']==[3596,3599] and report['physical_dimensions']==[3603,3606] and
            report['source']['source']=='g5t2048' and report['source']['x']==report['original_source']['x_sha256'] and
            report['source']['d']==report['original_source']['d_sha256'] and report['source']['previous_operator']==
            report['original_source']['operator_identity'] and report['source']['plan'] in p['job']['args'] and
            report['old_face']['grid']==[96,512],'Different retained 310-degree pressure and strain field')
    checked=dict(archive=p['archive'],producer=p['producer'],job=p['job'],stage=report['stage'],
                 source=report['source'],observed_stops={},signed_members=refs,new_equilibria=0,new_source_integrations=0)
    for name in names:
        if name.endswith('.json') and (name.startswith('failure') or name.startswith('incomplete')):
            checked['observed_stops'][name]=output(name)
    end_name='peak_field/terminal.json'
    if end_name in names:
        end=output(end_name);ptr=output('peak_field/progress.json')
        member='peak_field/'+ptr['file']
        body=z.read(member);refs[member]=record(body)
        obs=ptr['observed']
        require(end['endpoint_sha256']==ptr['state_sha256']==refs[member]['sha256']==report['endpoint'] and
                end['endpoint']==ptr['file'] and end['final']==obs==report['current'] and
                end['operator']==report['operator']==obs['operator_identity'] and obs['source_rule']=='g5t2048',
                'Different actual equilibrium report or control')
        with np.load(BytesIO(body),allow_pickle=False) as f:
            x,d=f['x'],f['d'];md=json.loads(f['metadata'].item())
            require(x.shape==(3606,) and d.shape==(2,) and not d.any() and md['observed']==obs and
                    raw(x)==ptr['x_sha256']==obs['x_sha256'] and raw(d)==ptr['d_sha256']==obs['d_sha256'],
                    'Different 3606 physical coefficients or fixed finger travel')
        checked['actual_field']={'member':member,**refs[member],'x':obs['x_sha256'],'d':obs['d_sha256'],
                                 'operator':obs['operator_identity'],'projected_inf':obs['projected_inf']}
        gradients=end.get('gradient_arrays',{})
        for label,ref in gradients.items():
            member='peak_field/'+ref['path'];body=z.read(member);refs[member]=record(body)
            require(refs[member]['sha256']==ref['npz_sha256'],'Different '+label+' payload')
            with np.load(BytesIO(body),allow_pickle=False) as f:
                v=f['values'];require(raw(v)==ref['raw_sha256'] and list(v.shape)==ref['shape'],'Different '+label+' vector')
        checked['gradient_arrays']=gradients
    if report['stage']=='adjacent displacement space measured':
        require('actual_field' in checked and report['current']['proper_pose'] and
                report['current']['constraint_residual']<1e-7 and report['current']['projected_inf']<=2.e-5 and
                report['current_face']['grid']==[96,512] and len(report['new_projected_work'])==3,
                'Unresolved field or different face readback')
        for name in ('middle','exterior','interior'):
            loc=report['current_face']['coordinates']
            peak=max(abs(loc[name+'_min']['strain']),abs(loc[name+'_max']['strain']))
            require(peak==report['current_face']['envelope'][name+'_max_abs_strain'],'Different reported '+name+' absolute strain')
    # Preserve the original stiffness-space, load, energy and face comparisons byte for byte.
    (out/REPORT).write_bytes(z.read(REPORT))
    (out/'actual_3599_field_and_source_members.json').write_text(json.dumps(checked,separators=(',',':'),allow_nan=False)+'\n')

def main(a):
    require(sha256(a.plan.read_bytes()).hexdigest()==a.plan_sha256,'Different numerical receipt registration')
    p=json.loads(a.plan.read_bytes());original=signed(p['producer']);request=json.loads(signed(p['producer_request']).read_bytes())
    require(request['accepted']==p['old_result'],'Different retained source result')
    args=p['job']['args'];require(p['job']['script']==original.name and p['producer_request'][1] in args and
        p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+p['job']['name'],
        'Different original numerical execution')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'held_3599.zip';archive_download(p['archive'],path)
        with ZipFile(path) as z:collect(z,p,a.out)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);main(parser.parse_args())
