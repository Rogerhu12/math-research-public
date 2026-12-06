"""Read the original H8 refined-angle stop and the completed H6 polar-release spectrum."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import traceback
from zipfile import ZipFile

import numpy as np
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download


def check(ok,message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return sha256(data).hexdigest()


def array_sha(a):
    return sha(np.ascontiguousarray(a).tobytes())


def save(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


def checked(z,name,spec=None):
    data=z.read(name)
    if spec:
        check(len(data)==spec['bytes'] and sha(data)==spec['sha256'],'Different '+name)
    return data


def spectrum(z,p):
    prefix='release_source/009-polar/'
    root=p['formal']['polar_release']
    prior=p['formal']['held_parent']
    prog=json.loads(checked(z,prefix+'progress.json',root['detailed_progress']))
    r=prog['attempts'][prog['chosen']]
    s=r['spectrum']
    obs=prog['observed']
    check(prog['schema']=='q151-true-held-source-release-v1' and prog['stationary'] and prog['complete']
          and prog['origin']['parent_index']==9 and prog['origin']['release']=='polar'
          and prog['origin']['parent_endpoint']==prior['endpoint'] and prog['origin']['operator']==root['operator']
          and r['state']==Path(root['source_member']).name and r['final']==obs
          and r['x_sha256']==root['original_x_sha256'] and r['extra_sha256']==root['original_pose_sha256']
          and obs['source_rule']=='g5t512' and obs['projected_inf']==root['projected_inf']
          and s['classification']==prog['spectrum_classification']==root['spectrum'],
          'Different actual polar-release field, hands or tangent')
    with np.load(BytesIO(checked(z,root['source_member'],root['source_state'])),allow_pickle=False) as f:
        check(f['x'].shape==(4131,) and f['extra'].shape==(6,)
              and array_sha(f['x'])==r['x_sha256'] and array_sha(f['extra'])==r['extra_sha256'],
              'Different source-state payload')
    eig=np.asarray(s['complete_eigenvalues'],dtype=np.float64)
    check(len(eig)==s['dimension']==4131 and s['shell_coordinates']==4125 and s['pose_coordinates']==6
          and s['finger_coordinates']==0 and len(s['mode_checks'])==2 and np.isfinite(eig).all()
          and np.all(np.diff(eig)>=0) and eig[0]==s['smallest'],'Different complete spectrum')
    name=prefix+r['lowest_mode']
    data=checked(z,name)
    check(sha(data)+'.npz'==r['lowest_mode'],'Different lowest mode')
    with np.load(BytesIO(data),allow_pickle=False) as f:
        check(f['mode'].shape==eig.shape and np.isfinite(f['mode']).all(),'Different lowest-mode dimension')
    axes=prog['source_axes']
    check(set(axes)=={'angular_probe','radial_probe'} and all(x['stationary'] for x in axes.values()),
          'Different independent source read')
    return dict(producer=p['archive'],accepted_field=obs,signed_progress=root['detailed_progress'],
                chosen=prog['chosen'],actual_source_axes=axes,release_shape=prog['shape'],
                spectrum={k:v for k,v in s.items() if k!='complete_eigenvalues'},
                first_eight=eig[:8].tolist(),last=float(eig[-1]),all_eigenvalues_sha256=array_sha(eig),
                measured_mode=dict(member=name,bytes=len(data),sha256=sha(data)),
                new_source_integrals=0,new_equilibria=0)


def angle(z,p):
    base='held_70_to_90_step_2p5/'
    reg=p['registration']
    names=set(z.namelist())
    lookup={}
    def read(n):
        b=checked(z,n)
        lookup[n]=dict(bytes=len(b),sha256=sha(b))
        return json.loads(b)
    out=dict(archive=p['archive'],segment_sha256=p['registration_sha256'],root70=reg['root70'],
             failures={},inherited=[],fine_nodes=[],current_candidates={},local_pointer=None,source_members=lookup,
             new_equilibria=0,new_source_integrals=0)
    for n in sorted(names):
        if re.fullmatch(r'failure(?:_[A-Za-z0-9]+)*\.json',n):
            out['failures'][n]=read(n)
    ptr=base+'source_path_progress.json'
    if ptr in names:
        doc=read(ptr)
        out['local_pointer']=lookup[ptr]
        check(doc['request_sha256']==p['registration_sha256'] and doc['physical_model']['fixture']=='H080-compliant-sync'
              and doc['physical_model']['spring_coordinates']==2 and doc['physical_model']['source_rule']=='g5t512',
              'Different local held-history request or material')
        numbers=sorted(map(int,doc['nodes']))
        check(not numbers or numbers==list(range(13,numbers[-1]+1)) and numbers[-1]<=22,
              'Different local fine controls')
        previous=None
        for i in numbers:
            n=doc['nodes'][str(i)]
            row=read(base+'path_objects/'+n['summary'])
            raw=checked(z,base+'source_step_'+str(i).zfill(3)+'.json')
            c=doc['candidates'][str(i)+'/'+n['selected']]
            check(sha(raw)+'.json'==n['summary'] and row==json.loads(raw) and c['completed']
                  and row['index']==i and row['endpoint']=='path_objects/'+c['state']
                  and (i<15 or row['theta_deg']==reg['degrees'][i-15]) and
                  (previous is None or row['source_predecessor']==previous) and row['stationary_on_fine_rule'],
                  'Different accepted field or true previous local control')
            previous=row['endpoint']
            m=row['actual']
            item=dict(index=i,theta_deg=row['theta_deg'],endpoint=previous,source_predecessor=row['source_predecessor'],
                      x_sha256=c['x_sha256'],d_sha256=c['d_sha256'],operator=row['operator_identity'],
                      source_step_sha256=sha(raw),projected_inf=m['projected_inf'],finger_N=m['finger_N'],
                      upper_drive_torque_Nm=m['upper_drive_torque_Nm'],lower_drive_torque_Nm=m['lower_drive_torque_Nm'],
                      drive_torque_Nm=m['drive_torque_Nm'],amplitude_ratio=m['amplitude_ratio'])
            if i==14:
                check((item['endpoint'],item['x_sha256'],item['d_sha256'])==
                      tuple(reg['root70'][k] for k in ('endpoint','x','d')),'Different measured 70-degree field')
            out['inherited' if i<=14 else 'fine_nodes'].append(item)
        for k,c in doc['candidates'].items():
            if c['index'] not in numbers:
                name=base+'path_objects/'+c['state']
                b=checked(z,name)
                check(sha(b)+'.npz'==c['state'],'Different candidate state')
                with np.load(BytesIO(b),allow_pickle=False) as v:
                    check(v['x'].shape==(639,) and v['d'].shape==(2,) and array_sha(v['x'])==c['x_sha256']
                          and array_sha(v['d'])==c['d_sha256'],'Different original partial field')
                out['current_candidates'][k]={field:c.get(field) for field in
                    ('index','name','state','x_sha256','d_sha256','seed_x','seed_d','completed','operator_identity')}
    for n in (base+'angle_step_comparison.json',base+'unresolved.json',base+'largest_observed_amplitude_drop_spectrum.json'):
        if n in names:
            info=read(n)
            out[Path(n).stem]={k:v for k,v in info.items() if k not in ('complete_eigenvalues','eigenvalues')}
    return out


def main(a):
    raw=a.plan.read_bytes()
    check(sha(raw)==a.plan_sha256,'Different readback request')
    params=json.loads(raw)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    base=Path(__file__).resolve().parents[1]
    results={}
    for key,read in [('H8_fine',angle),('H6_polar',spectrum)]:
        p=params[key].copy()
        try:
            path,digest=p['document']
            blob=(base/path).read_bytes()
            check(sha(blob)==digest,'Different registered field or segment')
            p['registration' if key=='H8_fine' else 'formal']=json.loads(blob)
            if key=='H8_fine':
                p['registration_sha256']=digest
            spec=p['archive']
            with TemporaryDirectory(dir=a.grid_dir) as folder:
                archive=Path(folder)/'source.zip'
                archive_download(spec,archive)
                check(archive.stat().st_size==spec['archive_bytes'] and sha(archive.read_bytes())==spec['archive_sha256'],
                      'Different original archive')
                with ZipFile(archive) as z:
                    check(len(z.namelist())==len(set(z.namelist())),'Duplicate numerical member')
                    report=read(z,p)
                    save(a.out/(key+'.json'),report)
                    results[key]={'source_sha256':sha((a.out/(key+'.json')).read_bytes())}
        except Exception as error:
            results[key]=dict(error=str(error),type=type(error).__name__,trace=traceback.format_exc()[-2600:])
        save(a.out/'actual_two_archive_results.json',results)
    check(all('source_sha256' in v for v in results.values()),'See the archived case readback')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
