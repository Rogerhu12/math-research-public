"""Read the G5/8192 material cursor at the signed soft-finger 270 degree terminal."""
import argparse
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import json

import numpy as np
import contact_H080_soft_free270_G5_8192_angular_source_at_the_accepted_3023_field_4f20805d as source
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as receive

BASE=source.BASE
TAG='g5t8192'
FOLDER=source.FOLDER+TAG
CURSOR='current_source_partial.npz'
STOP='actual_3023_8192_source_stop.json'
OUT='actual_H080_soft_free270_8192_material_cursor_at_the_accepted_3023_field.json'
SIZES={'shell_gradient':3027,'projected_total':3023}
check=source.check


def leaf(name):
    return FOLDER+'/'+name


def field_cursor(b,old,frame,ref):
    m,(s,g,peaks),observed=b.arrays(ref[0],['sums','gradient','peaks'])
    with np.load(BytesIO(b.z.read(ref[0])),allow_pickle=False) as z:
        check(set(z.files)=={'metadata','sums','gradient','peaks'},'Different source checkpoint members')
    ident=json.loads(m['identity'])
    rule=ident['source']
    base=old['independent_sources']['g5t2048']
    check(observed==ref and (s.shape,g.shape,peaks.shape)==((3,),(3027,),(3,2)) and
          (ident['x'],ident['travel'],ident['endpoint'],ident['operator'],ident['origin'])==
          (old['x'],old['d'],old['endpoint'],old['operator'],old['origin']) and
          (ident['W'],ident['A'])==(frame['W'],frame['A']) and
          (rule['order'],rule['nt'],rule['cap_panels'])==(5,8192,32) and
          ident['tiles']==base['tiles'] and ident['schedule']==base['schedule'] and
          ident['size']==3027 and ident['h_mm']==.8 and np.isclose(ident['angle_rad'],1.5*np.pi) and
          ident['kernel']=='20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e' and
          ident['u']==rule['u_sha256'] and s[2]>0 and np.all(peaks[:,0]<=peaks[:,1]) and
          type(m['next_tile']) is int and 0<m['next_tile']<=ident['tiles'],'Different angular source cursor')
    return dict(member=ref,identity=ident,payload=m['payload'],next_tile=m['next_tile'],
                tiles=ident['tiles'],remaining=ident['tiles']-m['next_tile'],
                sums=s.tolist(),peaks=peaks.tolist())


def receive_result(b,old,frame,base,spec,p):
    names=[CURSOR,'response.json','terminal_force_arrays.json']+['reference_arrays/'+k+'.npz' for k in SIZES]
    refs={}
    values={}
    meta=None
    response=None
    cursor=None
    for name in names:
        path=leaf(name)
        if path not in b.names:continue
        data,ref=b.read(path)
        refs[path]={'bytes':ref[1],'sha256':ref[2]}
        if name==CURSOR:
            cursor=field_cursor(b,old,frame,ref)
        elif name=='response.json':
            response=json.loads(data)
        elif name=='terminal_force_arrays.json':
            meta=json.loads(data)
        else:
            key=Path(name).stem
            with np.load(BytesIO(data),allow_pickle=False) as z:
                check(set(z.files)=={'values'},'Changed angular force array '+key)
                arr=z['values'].copy()
            check(arr.shape==(SIZES[key],) and np.isfinite(arr).all(),'Different angular force '+key)
            values[key]=dict(raw_sha256=receive.raw(arr),inf=float(np.max(abs(arr))))
    if meta is not None:
        check(set(meta)==set(SIZES),'Different registered force components')
        for key,n in SIZES.items():
            r=meta[key];name='reference_arrays/'+key+'.npz'
            check(r['path']==name and tuple(r['shape'])==(n,) and values[key]['raw_sha256']==r['raw_sha256'] and
                  refs[leaf(name)]['sha256']==r['npz_sha256'],'Different registered source force '+key)
    if 'shell_gradient' in values:
        check(cursor is not None and cursor['remaining']==0 and
              cursor['payload'][1]==values['shell_gradient']['raw_sha256'],'Different completed shell force')
    if response is not None:
        obs=response['actual']
        check(cursor is not None and cursor['remaining']==0 and meta is not None and
              (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
              (old['x'],old['d'],old['operator'],TAG) and
              np.allclose(cursor['sums'][:2],[1000*obs['membrane_J'],1000*obs['bending_J']]) and
              response['gradient_sha256']==values['shell_gradient']['raw_sha256'] and
              response['projected_force_sha256']==values['projected_total']['raw_sha256'] and
              np.isclose(values['projected_total']['inf'],obs['projected_inf'],rtol=2e-7,atol=2e-10) and
              response['stationary']==receive.equilibrated(obs),'Different completed G5/8192 measurement')
    report,report_ref=b.doc(source.REPORT) if source.REPORT in b.names else (None,None)
    final=None
    if report is not None:
        for k in ('x','d','operator','endpoint','origin','coordinates','primary','primary_force_arrays'):
            check(report[k]==old[k],'Different source-report field '+k)
        if 'previous_g5t2048' in report:
            check(report['previous_g5t2048']==old['independent_sources']['g5t2048'] and
                  report['independent_sources']['g3t4096']==old['independent_sources']['g3t4096'] and
                  report['face_grids']==old['face_grids'],'Changed preceding source or face result')
        final=report['independent_sources'].get(TAG)
        if final is not None:
            check(response is not None and final==dict(response,gradient_arrays=meta,completed=cursor['next_tile'],
                  tiles=cursor['tiles'],schedule=cursor['identity']['schedule']),'Different published angular response')
    stop,stop_ref=b.doc(STOP) if STOP in b.names else (None,None)
    return dict(script=p['worker'][1],plan=p['producer_request'][1],x=old['x'],d=old['d'],endpoint=old['endpoint'],
        operator=old['operator'],archive=spec,members=refs,original_field=base['measured_terminal'],
        coordinates=old['coordinates'],origin=old['origin'],frame=frame,primary=old['primary'],
        comparisons_from_340={k:{j:v[j] for j in ('stationary','completed','tiles','projected_force_sha256')}
                              for k,v in old['independent_sources'].items()},
        cursor=cursor,force_arrays=meta,available_force_components=values,completed_response=response,
        source_report=report_ref,report_contains_8192=final is not None,original_stop=stop,stop_member=stop_ref,
        original_face_grids=list(old['face_grids']),new_equilibria=0)


def run(a):
    p=source.previous.continuation.signed(a.plan,a.plan_sha256)
    for key,module in [('worker',source),('archive_reader',receive)]:
        check((BASE/p[key][0]).resolve()==Path(module.__file__).resolve() and
              source.checksum(module.__file__)==p[key][1],'Changed signed reader '+key)
    base=source.previous.signed(p['producer_request']);job=source.previous.signed(p['producer_job'])
    old=source.previous.signed(base['measured_terminal'])
    prev=source.previous.signed(base['original_request']);proof=source.previous.signed(prev['receipt'])
    field=proof['last_current'];frame=field['frame'];spec=p['archive']
    check(spec and [spec['run_id'],spec['job_id'],spec['source_commit']]==p['expected_execution'] and
          spec['archive_name']=='q151-extension-'+str(spec['run_id'])+'-1-'+job['name'] and
          job['script']==Path(source.__file__).name and job['args'][:4]==['--plan','{task}/'+p['producer_request'][0],
          '--plan-sha256',p['producer_request'][1]],'Different archived execution')
    check(old['coordinates']==field['shape']==[3027,3021,2] and proof['stationarity'] and
          (old['x'],old['d'],old['endpoint'],old['operator'])==
          (field['x'],field['d'],field['state_sha256'],proof['terminal']['final']['operator_identity']) and
          old['primary']==proof['terminal']['final'] and old['primary_force_arrays']==proof['terminal']['gradient_arrays'] and
          old['independent_sources']['g3t4096']['stationary'] is True and
          old['independent_sources']['g5t2048']['stationary'] is False,'Different accepted parent')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp,source.archive(spec,Path(tmp)/'source.zip') as z:
        r=receive_result(receive.Members(z),old,frame,base,spec,p)
    source.previous.save(a.out/OUT,r)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
