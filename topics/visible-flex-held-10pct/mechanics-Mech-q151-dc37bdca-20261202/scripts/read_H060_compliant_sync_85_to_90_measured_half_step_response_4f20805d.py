"""Read the two measured H.6 compliant synchronous half-steps and their shared 90-degree comparison."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download

BASE=Path(__file__).resolve().parent.parent
PART='held_85_to_90_step_2p5/'
def check(value,message):
    if not value:raise ValueError(message)
def digest(data):
    return sha256(data).hexdigest()
def raw(value):
    return digest(np.ascontiguousarray(value).tobytes())
def save(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')


def run(a,p):
    files={}
    for key,(rel,expected) in p['inputs'].items():
        data=(BASE/rel).read_bytes()
        check(digest(data)==expected,'Different signed input '+key)
        if key in ('segment','resume'):files[key]=json.loads(data)
    segment,reg=files['segment'],files['resume']
    source=p['archive']
    check(segment['physical_archive']['archive_sha256']==reg['archive_sha256']
          and reg['physical_model']['fixture']=='H060-compliant-sync' and reg['allowed_shell']==632
          and segment['fine_controls_deg']==[87.5,90] and segment['coarse_step_deg']==[85,90],
          'Different original grip or control interval')
    archive=a.cache/'original_H060_85_90.zip'
    a.cache.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    if not archive.exists() or archive.stat().st_size!=source['archive_bytes'] or digest(archive.read_bytes())!=source['archive_sha256']:
        archive_download(source,archive)
    check(archive.stat().st_size==source['archive_bytes'] and digest(archive.read_bytes())==source['archive_sha256'],
          'Different measured half-step archive')
    seen={}
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate original member')
        def member(name,expected=None):
            data=z.read(name);sha=digest(data)
            if expected is not None:check(sha==expected,'Different original member '+name)
            seen[name]=dict(bytes=len(data),sha256=sha)
            return data
        def doc(name,expected=None):
            return json.loads(member(name,expected))
        def node(folder,table,i):
            props=table['nodes'][str(i)]
            name=props['summary']
            check(re.fullmatch(r'[0-9a-f]{64}\.json',name) is not None, 'Invalid original node summary')
            row=doc(folder+'path_objects/'+name,name[:-5])
            step=folder+'source_step_%03d.json'%i
            if step in z.namelist():
                member(step,name[:-5])
            check(row['index']==i and row['stationary_on_fine_rule']
                  and row['actual']['proper_pose'] and row['actual']['projected_inf']<=2e-5
                  and row['actual']['constraint_residual']<1e-7,'Different accepted original row')
            path=row['endpoint']
            check(re.fullmatch(r'path_objects/[0-9a-f]{64}\.npz',path) is not None,'Invalid saved physical endpoint')
            selected=table['candidates'][str(i)+'/'+props['selected']]
            check(row['selected_seed']==props['selected'] and selected['completed'] and path=='path_objects/'+selected['state'],
                  'Different selected state')
            with np.load(BytesIO(member(folder+path,Path(path).stem)),allow_pickle=False) as snap:
                x,d=snap['x'].copy(),snap['d'].copy()
            check(x.shape==(639,) and d.shape==(2,) and
                  (raw(x),raw(d))==(row['actual']['x_sha256'],row['actual']['d_sha256'])==
                  (selected['x_sha256'],selected['d_sha256']),'Different actual shell or spring travel')
            return row,x,d

        comparison=doc(PART+'angle_step_comparison.json')
        history=doc(PART+'source_path_progress.json')
        coarse=doc('source_path_progress.json')
        check(history['physical_model']==coarse['physical_model']==reg['physical_model']
              and history['request_sha256']==comparison['contract']==p['inputs']['segment'][1]
              and comparison['archive']==segment['physical_archive'] and
              comparison['original_pointer']==segment['original_pointer_sha256']
              and comparison['status']=='two true half steps with both same-control material and face reads',
              'Different held history, source anchor or finished status')
        rows={};prev=None;values={}
        for i,deg in ((16,80.),(17,85.),(18,87.5),(19,90.)):
            row,x,d=node(PART,history,i)
            check(abs(row['theta_deg']-deg)<1e-10 and (prev is None or row['source_predecessor']==prev),
                  'Disconnected refined control')
            if i<18:
                check(row['endpoint']==segment['coarse_endpoints'][str(i)],'Different original step to 85 degrees')
            else:
                f=comparison['fine_controls'][str(i)]
                check(f['selected_seed']=='source_predecessor' and f['endpoint']==row['endpoint'] and
                      f['source_predecessor']==prev and f['actual']==row['actual'] and
                      (f['x'],f['d'],f['operator'])==(raw(x),raw(d),row['operator_identity']),
                      'Refined control differs from the selected candidate')
                g=f['material_gradient']
                check(g['file']=='materials/saved_g5_'+raw(x)+'.npz','Different material gradient pointer')
                with np.load(BytesIO(member(PART+g['file'],g['npz_sha256'])),allow_pickle=False) as saved:
                    vector=saved['gradient'];meta=json.loads(saved['metadata'].item())
                    check(vector.shape==(639,) and raw(vector)==g['raw_sha256']==meta['g'] and
                          meta['x']==raw(x) and meta['owner']==comparison['physical_model'],'Different signed G5 variation')
                values[str(i)]=dict(f,source_step_sha256=history['nodes'][str(i)]['summary'][:-5])
            rows[i]=row;prev=row['endpoint']
        coarse90,cx,cd=node('',coarse,18)
        common=comparison['common_90']
        check(coarse90['endpoint']==segment['coarse_endpoints']['18']==common['coarse_endpoint']
              and coarse90['source_predecessor']==rows[17]['endpoint'] and coarse90['operator_identity']==rows[19]['operator_identity']
              and common['fine_endpoint']==rows[19]['endpoint'] and common['preceding_87p5']==rows[18]['endpoint']
              and common['same_state_and_contact_operator']==(raw(x)==raw(cx) and raw(d)==raw(cd))
              and np.isclose(common['coefficient_l2_mm'],np.linalg.norm(x-cx),rtol=2e-12,atol=2e-13)
              and np.allclose(common['travel_difference_mm'],d-cd,rtol=2e-12,atol=2e-13),'Different 90 degree endpoints')
        fine=doc(PART+'physical_019.json',common['fine_physical_sha256'])
        old=doc('physical_018.json',segment['coarse90_physical_sha256'])
        check(fine['model']==old['model']==comparison['physical_model'] and
              old['endpoint']==coarse90['endpoint'] and fine['endpoint']==rows[19]['endpoint'] and
              common['coarse_axes']==old['source_axes'] and common['fine_axes']==fine['source_axes'] and
              set(old['source_axes'])==set(fine['source_axes'])=={'g3t512','g5t256'} and
              old['face']['grid']==common['original_grid'] and fine['face']['grid']==common['fine_grid'] and
              old['face']['fine_envelope']==common['original_face'] and fine['face']['fine_envelope']==common['fine_face'],
              'Different independent sources or 90 degree face read')
        out=dict(source=source,anchor_archive=segment['physical_archive'],root_85=rows[17]['endpoint'],
                 coarse90=dict(endpoint=coarse90['endpoint'],actual=coarse90['actual']),
                 fine_controls=values,common_90=common,status=comparison['status'],new_equilibria=0,new_source_integrations=0)
        save(a.out/'H060_soft_sync_same_parent_two_half_steps_and_90_degree_response.json',out)
        save(a.out/'original_half_step_member_signatures.json',seen)
        print(json.dumps(dict(fine_degrees=[87.5,90.],same_x_and_travel=common['same_state_and_contact_operator'],
                              opening_N=common['quantities']['finger_N'],amplitude=common['quantities']['amplitude_ratio'])))
    return 0


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--cache',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    check(digest(a.plan.read_bytes())==a.plan_sha256,'Different measured comparison registration')
    raise SystemExit(run(a,json.loads(a.plan.read_bytes())))
