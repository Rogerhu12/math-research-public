"""Read the two original H080 cases from run 237 and their existing source arrays."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import subprocess
from pathlib import Path
import zipfile

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download


def file(plan):
    path,expected,*refs=plan
    actual=BASE/path
    body=actual.read_bytes() if actual.is_file() else None
    if (body is None or sha256(body).hexdigest()!=expected) and refs:
        body=subprocess.check_output(['git','show',refs[0]+':./'+str(path)],cwd=BASE)
    check(body is not None and sha256(body).hexdigest()==expected,'Different registered input '+str(path))
    return json.loads(body)


def archive_data(z,name,expected=None):
    data=z.read(name)
    if expected:check(sha256(data).hexdigest()==expected,'Different archived bytes '+name)
    return data


def fine_segment(z,p,out):
    prefix='held_70_to_90_step_2p5/'
    plan=file(p['segment'])
    coarse=file(plan['coarse_formal'])
    expected=plan['degrees']
    def content(name):return archive_data(z,prefix+name)
    def doc(name):return json.loads(content(name))
    def obj(name):
        path=Path(name)
        check(path.name==name and len(path.stem)==64,'Unexpected path object')
        return archive_data(z,prefix+'path_objects/'+name,path.stem)
    pointer=doc('source_path_progress.json')
    report=doc('angle_step_comparison.json')
    anchor=coarse['accepted'][14]
    check(pointer['request_sha256']==report['contract']==p['segment'][1] and
          report['status']=='eight real half steps completed' and report['accepted_root']==anchor and
          report['requested_degrees']==expected==[72.5,75.,77.5,80.,82.5,85.,87.5,90.] and
          report['actual_fine_nodes']==list(range(15,23)) and len(coarse['accepted'])==19 and
          pointer['physical_model']==coarse['physical_model'] and pointer['physical_model']['fixture']=='H080-compliant-sync' and
          pointer['physical_model']['allowed_shell']==632 and
          pointer['physical_model']['spring_coordinates']==2,'Different original two-spring fine loading path')
    out.mkdir(parents=True,exist_ok=True)
    output=[]
    previous=anchor
    for i,degree in enumerate(expected,15):
        node=pointer['nodes'][str(i)]
        step=json.loads(obj(node['summary']))
        detail=json.loads(obj(node['detail']))
        item=doc('measured_control_%03d.json'%i)
        can=pointer['candidates'][str(i)+'/'+node['selected']]
        key=str(float(degree))
        check(step['index']==i and step['theta_deg']==degree and node['selected']==step['selected_seed']=='source_predecessor' and
              step['detailed_sha256']==Path(node['detail']).stem and detail['index']==i and detail['actual']==step['actual'] and
              item==report['common_angle_comparisons'][key] and can['completed'] and
              item['actual_parent']==step['source_predecessor']==previous['endpoint'] and step['stationary_on_fine_rule'] and
              item['fine_field']==step['endpoint']=='path_objects/'+can['state'] and item['source']==step['actual'] and
              step['actual']['operator_identity']==can['operator_identity'] and step['actual']['source_rule']=='g5t512',
              'Different original fine predecessor, operator or comparison')
        with np.load(BytesIO(obj(can['state'])),allow_pickle=False) as arrays:
            x,d=arrays['x'].copy(),arrays['d'].copy()
        check(raw(x)==can['x_sha256']==step['actual']['x_sha256'] and raw(d)==can['d_sha256']==step['actual']['d_sha256'] and
              x.shape==(639,) and d.shape==(2,),'Different actual fine coefficients')
        gradient=content('materials/saved_g5_'+raw(x)+'.npz')
        with np.load(BytesIO(gradient),allow_pickle=False) as arr:
            g=arr['gradient'].copy()
            meta=json.loads(arr['metadata'].item())
        check(meta['x']==raw(x) and meta['g']==raw(g) and meta['owner']==report['model'] and
              g.shape==(639,) and np.isfinite(g).all(),'Different signed material gradient')
        if degree%5==0:
            base=coarse['accepted'][int(degree/5)]
            check(item['coarse_field']==base['endpoint'] and
                  item['quantities']['amplitude_ratio']['coarse']==base['amplitude_ratio'] and
                  item['quantities']['amplitude_ratio']['fine']==step['actual']['amplitude_ratio'],
                  'Different same-angle independent coarse history')
        save(out/('measured_control_%03d.json'%i),item)
        output.append(dict(index=i,degree=degree,parent=step['source_predecessor'],endpoint=step['endpoint'],
            x=raw(x),d=raw(d),material_gradient=raw(g),material_gradient_npz=sha256(gradient).hexdigest(),
            selected=node['selected'],amplitude_ratio=step['actual']['amplitude_ratio'],
            finger_N=step['actual']['finger_N'],upper_Nm=step['actual']['upper_drive_torque_Nm'],
            lower_Nm=step['actual']['lower_drive_torque_Nm'],total_Nm=step['actual']['drive_torque_Nm'],
            projected_inf=step['actual']['projected_inf'],comparison_member='measured_control_%03d.json'%i))
        previous=step
    event=doc('largest_observed_amplitude_drop_spectrum.json')
    i=event['index']
    check(15<=i<=22 and event['endpoint']==output[i-15]['endpoint'] and event['contract']==report['contract'] and
          event['source']=='g5t512','Different measured event diagnostic')
    spectrum=event['spectrum']
    head={k:v for k,v in spectrum.items() if k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
    save(out/'angle_step_segment.json',dict(archive=p['archive'],status=report['status'],model=report['model'],
         accepted_root=plan['root70'],coarse_archive=report['original_coarse_archive'],degrees=expected,
         measured=output,observed_extrema=report['observed_extrema'],
         largest_actual_drop=dict(index=i,degree=event['theta_deg'],endpoint=event['endpoint'],
            amplitude_drop=event['amplitude_drop'],operator=event['operator'],spectrum=head),
         new_source_integrations=0,new_equilibria=0))


def terminal(z,p,out):
    def stored(name):return archive_data(z,name,p['members'][name])
    term=json.loads(stored('field/terminal.json'))
    failure=json.loads(stored('failure_small.json'))
    ptr=json.loads(stored('field/progress.json'))
    check(term['stage']=='accepted source, independent rules and peaks' and 'fine.stream.tangent' in failure['trace'] and
          'TimeoutError' in failure['trace'] and term['endpoint_sha256']==ptr['state_sha256'] and
          term['final']==ptr['observed'] and term['origin']==p['origin'] and term['origin']['index']==54 and term['operator']==p['operator'] and term['face']['grid']==[48,512] and
          set(term['source_axes'])=={'g3t4096','g5t8192'},'Different completed sources or tangent stop')
    with np.load(BytesIO(stored('field/'+term['endpoint'])),allow_pickle=False) as arr:
        x,d=arr['x'].copy(),arr['d'].copy()
    check(x.shape==(3015,) and d.shape==(2,) and raw(x)==term['final']['x_sha256'] and raw(d)==term['final']['d_sha256'],
          'Different archived field or soft-finger travel')
    def verify(name,info):
        with np.load(BytesIO(stored(name)),allow_pickle=False) as values:
            gradient=values['values'].copy()
        check(raw(gradient)==info['raw_sha256'] and list(gradient.shape)==info['shape'] and
              p['members'][name]==info['npz_sha256'],'Different signed terminal derivative')
    for key,ref in term['gradient_arrays'].items():verify('field/'+ref['path'],ref)
    for rule,axis in term['source_axes'].items():
        ref=axis['shell_gradient']
        verify('field/independent/'+rule+'/'+ref['path'],ref)
        check(axis['actual']['x_sha256']==raw(x) and axis['actual']['d_sha256']==raw(d) and axis['stationary'],
              'Different independent source or field')
    out.mkdir(parents=True,exist_ok=True)
    save(out/'actual_terminal_source_and_faces.json',dict(archive=p['archive'],stage=term['stage'],
        origin=term['origin'],endpoint=term['endpoint_sha256'],operator=term['operator'],final=term['final'],
        source_axes=term['source_axes'],face=term['face'],original_tangent_stop=failure,
        gradient_arrays=term['gradient_arrays'],new_equilibria=0,new_source_integrations=0))


def run(a):
    p=file([a.plan,a.plan_sha256])
    study=file(p['source_request'])
    for k,read in [('fine',fine_segment),('terminal',terminal)]:
        rec=p[k];art=rec['archive'];job=next(j for j in study['jobs'] if j['name']==rec['case'])
        check(art['archive_name']=='q151-extension-'+str(art['run_id'])+'-1-'+job['name'] and
              digest(BASE/'scripts'/job['script'])==rec['entry_sha256'],'Different original source job')
        a.grid_dir.mkdir(parents=True,exist_ok=True)
        path=a.grid_dir/('original_'+str(art['archive_id'])+'.zip')
        if not path.is_file() or path.stat().st_size!=art['archive_bytes'] or digest(path)!=art['archive_sha256']:
            archive_download(art,path)
        check(path.stat().st_size==art['archive_bytes'] and digest(path)==art['archive_sha256'],'Different signed archive')
        with zipfile.ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())),'Duplicate original member')
            read(z,rec,a.out/k)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True);parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    run(parser.parse_args())
