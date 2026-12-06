"""Read the measured soft synchronous 90-degree field, hand reactions and independent sources."""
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


def measurements(z,p,old):
    names = set(z.namelist())
    check(len(names)==len(z.infolist()),'Duplicate physical archive member')
    members={}
    def get(name):
        key=Path(name)
        check(not key.is_absolute() and '..' not in key.parts,'Invalid member name')
        b=z.read(name)
        members[name]=dict(bytes=len(b),sha256=sig(b))
        return b
    def document(name):
        return json.loads(get(name))
    s=document('actual_soft_sync_90_material_space_comparison.json')
    t=document('peak_field/terminal.json')
    ptr=document('peak_field/progress.json')
    key=s['parent']
    before=s['original_response']
    current=t['final']
    added=3*len(key['material_windows'])
    endpoint='peak_field/'+t['endpoint']
    check(key['plan']==p['physical_plan'][1] and key['operator']==old['operator'] and key['endpoint']==old['endpoint'].split('/')[-1][:-4]
          and (s['physical_dimensions'],s['allowed_shell_dimensions'],s['allowed_dimensions'])==
          ([639,639+added],[632,632+added],[634,634+added]) and added in (6,9,12)
          and s['spring_coordinates']==2 and (key['x'],key['d'])==(before['x_sha256'],before['d_sha256'])
          and key['material_windows']==s['sites']['accepted_windows'] and before['source_rule']==s['source']=='g5t512',
          'Different measured 90-degree fixture, material windows or original source')
    check(t['origin']['index']==18 and t['origin']['theta_deg']==90. and t['origin']['original_step_sha256']==old['source_step']
          and t['origin']['endpoint']==old['endpoint'] and t['origin']['original_639_operator']==old['operator']
          and t['operator']==current['operator_identity'] and t['endpoint_sha256']==s['endpoint']==ptr['state_sha256']
          and t['endpoint']==ptr['file'] and current==s['current']==ptr['observed'],'Different retained endpoint')
    b=get(endpoint)
    check(sig(b)==t['endpoint_sha256'],'Different endpoint NPZ')
    with np.load(BytesIO(b),allow_pickle=False) as n:
        x,d=n['x'].copy(),n['d'].copy()
    check(x.shape==(639+added,) and d.shape==(2,) and (raw(x),raw(d))==(current['x_sha256'],current['d_sha256'])
          and d.tolist()==current['finger_travel_mm'] and current['source_rule']=='g5t512','Different physical shape or springs')
    groups={}
    for name in ('new_material_work','new_natural_frame'):
        identity=document(name+'/identity.json')
        check(identity['owner']==key,'Different saved natural frame or material work')
        groups[name]=dict(owner_sha256=sig(json.dumps(key,sort_keys=True).encode()),identity=members[name+'/identity.json'])
    out=dict(archive=p['archive'],producer=p['worker'],numerical_stage=s['stage'],terminal_stage=t['stage'],
             origin=t['origin'],endpoint=t['endpoint_sha256'],operator=t['operator'],spaces=dict(
             physical=s['physical_dimensions'],allowed_shell=s['allowed_shell_dimensions'],including_springs=s['allowed_dimensions']),
             original_639=before,original_face=s['original_face'],appended_cartesian_directions=added,
             originating_windows=s['sites'],initial=s['initial'],accepted_or_last=current,
             two_spring_travels_mm=d.tolist(),retained_frame_members=groups,
             new_projected_work=s['new_projected_work'],source_members=members,
             new_equilibria=0,new_source_integrations=0,new_main_cycle_controls=0)
    if 'gradient_arrays' in t:
        shapes=dict(shell_gradient=(639+added,),contact_gradient=(639+added,),contact_travel_gradient=(2,),
                    spring_gradient=(2,),projected_total=(634+added,))
        check(set(shapes)==set(t['gradient_arrays']) and t['full_allowed']==634+added,'Different complete force vector')
        data={}
        for label,rec in t['gradient_arrays'].items():
            b=get('peak_field/'+rec['path'])
            with np.load(BytesIO(b),allow_pickle=False) as n:arr=n['values'].copy()
            check(sig(b)==rec['npz_sha256'] and raw(arr)==rec['raw_sha256'] and arr.shape==shapes[label],
                  'Different '+label)
            data[label]=arr
        check(np.array_equal(data['spring_gradient'],d) and np.allclose(data['projected_total'][-2:],
              data['spring_gradient']+data['contact_travel_gradient'],atol=2e-8,rtol=2e-7),
              'Different two spring balance equations')
        out['source_gradients']=t['gradient_arrays']
    out['independent_sources']=t.get('source_axes',{})
    for label,axis in out['independent_sources'].items():
        ob=axis['actual']
        check(label in ('g3t512','g5t256') and ob['source_rule']==label and ob['operator_identity']==t['operator']
              and (ob['x_sha256'],ob['d_sha256'])==(raw(x),raw(d)),'Another field in the independent source')
    if s['stage']=='adjacent displacement space measured':
        check(t['stage']=='accepted source, independent rules and peaks' and t['face']==s['current_face']
              and t['face']['grid']==s['original_face']['grid']==[48,512] and s['current_source_axes']==t['source_axes']
              and set(out['independent_sources'])=={'g3t512','g5t256'} and s['original_held_actual']==before
              and s['current_two_travels_mm']==d.tolist(),'Different same-point comparison')
        out.update(current_face=t['face'],space_comparisons=s['comparison'],material_field_moved=s['material_field_moved'],
                   maximum_native_position_change_mm=s['maximum_native_position_change_mm'],original_family_fit=s['original_family_fit'],
                   current_family_fit=s['current_family_fit'],current_vectors=s['current_vectors'],current_fingers=s['current_fingers'],
                   original_fingers=s['original_fingers'],original_travels_mm=s['original_two_travels_mm'])
    return out


def run(a):
    p=signed(a.plan,a.plan_sha256)
    old=signed(BASE/p['physical_plan'][0],p['physical_plan'][1])
    job=signed(BASE/p['job'][0],p['job'][1])
    check(sig((BASE/p['worker'][0]).read_bytes())==p['worker'][1] and job['script']==Path(p['worker'][0]).name
          and job['args'][:4]==['--plan','{task}/'+p['physical_plan'][0],'--plan-sha256',p['physical_plan'][1]]
          and p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],
          'Different signed original 90-degree job')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'original.zip'
        transport.archive_download(p['archive'],target)
        with ZipFile(target) as z:result=measurements(z,p,old)
    write(a.out,'measured_H080_soft_sync_90_spring_loads_surface_strains_and_material_sources.json',result)
    print('MEASURED_H080_90',result['numerical_stage'],result['spaces'],result['accepted_or_last']['projected_inf'],
          result['accepted_or_last']['finger_N'],{k:v['actual']['projected_inf'] for k,v in result['independent_sources'].items()},flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
