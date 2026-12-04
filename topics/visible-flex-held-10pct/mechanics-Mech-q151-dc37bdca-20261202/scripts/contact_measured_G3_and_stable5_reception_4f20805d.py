"""Read two real #72 budget checkpoints, checking both physical seeds and the M12 reference arrays."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw


def member(pack,name,expected):
    data=pack.read(name);check(sha256(data).hexdigest()==expected,'Wrong received member '+name)
    return data


def measured_state(data,meta,size):
    with np.load(BytesIO(data),allow_pickle=False) as f:
        x,d=f['x'],f['d']
        check(x.shape==(size,) and d.shape==(2,) and np.array_equal(d,np.zeros(2)) and
              raw(x)==meta['x_sha256'] and raw(d)==meta['d_sha256'],'Different measured fixed-gap state')
        return dict(physical_size=size,x_sha256=raw(x),d_sha256=raw(d),travel_mm=d.tolist())


def observation(v):
    return {k:v[k] for k in ('x_sha256','d_sha256','source_rule','proper_pose','constraint_residual','projected_inf','projected_l2',
      'finger_N','finger_travel_mm','drive_torque_Nm','membrane_J','bending_J','contact_J','finger_J','total_potential_J','C_over_C0','amplitude_ratio')}


def thin(z,h,r):
    def official(n):return json.loads(member(z,n,r['outputs'][n]['sha256']))
    s=official('ritz_summary.json');p=official('progress.json');state_sha=h['original_state_sha256']
    check(p['file']=='states/'+state_sha+'.npz' and p['state_sha256']==state_sha and p['rule']=='g3t256'
          and s['producer_sha256']==p['model_contract']['producer_sha256']==h['original_driver_sha256']
          and s['parent']==p['origin'],'Wrong M12 restart')
    last=measured_state(member(z,p['file'],state_sha),p,1815)
    frame=s['target_frame'];arrays=frame['files']
    for key,width in [('W',1809),('H0',1815)]:
        total=sha256()
        for j in range(0,1815,256):
            b=arrays[f'{key}_rows_{j}']
            with np.load(BytesIO(member(z,b['path'],b['npz_sha256'])),allow_pickle=False) as f:
                a=f['values'];check(a.shape==(min(256,1815-j),width) and raw(a)==b['raw_sha256'],'Wrong measured frame block')
                total.update(np.ascontiguousarray(a).tobytes())
        check(total.hexdigest()==frame[key+'_sha256'],'Wrong measured full frame')
    b=arrays['A']
    with np.load(BytesIO(member(z,b['path'],b['npz_sha256'])),allow_pickle=False) as f:
        check(f['values'].shape==(6,1815) and raw(f['values'])==b['raw_sha256']==frame['A_sha256'],'Wrong upper controls')
    i=s['initial']
    return dict(state=last,frame=s['target_frame_identity'],initial_G5=observation(i['actual']),
          retained_1233_inf=i['retained_full_1233_inf'],new_576_inf=i['new_shell_576_inf'],
          last_G3=observation(p['observed']),signed_state_sha256=state_sha,target_allowed=1809,
          scope='The stored G3 iterate is a starting field. The archive contains no stationary enriched M12 result.')


def path(z,h,r):
    p=json.loads(member(z,'source_path_progress.json',r['outputs']['source_path_progress.json']['sha256']));rows={}
    def entity(name):return member(z,'path_objects/'+name,name.split('.')[0])
    for k,e in p['candidates'].items():
        row=dict(state=measured_state(entity(e['state']),e,4119),file=e['state'],completed=e['completed'],
                 source_rule=e['rule'],origin_x=e['seed_x'])
        if 'entry' in e:
            j=json.loads(entity(e['entry']));sp=j['spectrum']['spectrum'];v=sp['sorted_eigenvalues']
            check(len(v)==sp['dimension']==4113 and np.all(np.diff(v)>=0) and v[0]==sp['active_side_lowest']
                  and j['actual']['x_sha256']==e['x_sha256'] and j['actual']['d_sha256']==e['d_sha256'],'Wrong actual source field or spectrum')
            row.update(entry=e['entry'],observed=observation(j['actual']),spectrum={n:sp[n] for n in ('dimension','active_side_lowest','classification','tolerance')})
        rows[k]=row
    one=rows['1/source_predecessor']
    check(one['file']==h['positive_5deg_state'] and one['entry']==h['positive_5deg_entry']
          and one['origin_x']==rows['0/source_predecessor']['state']['x_sha256'] and one['spectrum']['classification']=='resolved_positive'
          and not rows['1/same_control_native']['completed'],'Wrong 5-degree chronological predecessor')
    return dict(original_finalized_nodes=list(p['nodes']),candidates=rows,
          scope='The original path pointer closed zero degrees. Its independently stored positive 5-degree chronological candidate is complete. The same-control native-seed attempt was unfinished.')


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--archives',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);a=ap.parse_args()
    result={}
    for name,read in [('H020_actual_M12_G3_to_G5',thin),('H060_actual_5deg_chronological',path)]:
        plan=BASE/'parameters'/('contact_'+name+'_handoff_4f20805d.json');h=json.loads(plan.read_bytes())
        rp=BASE/h['original_receipt'];zz=a.archives/(str(h['original_artifact_id'])+'.zip')
        check(digest(rp)==h['original_receipt_sha256'] and digest(zz)==h['original_zip_sha256'],'Wrong original producer or binary ZIP')
        r=json.loads(rp.read_bytes())
        with ZipFile(zz) as z:
            failure=json.loads(member(z,'failure_small.json',r['outputs']['failure_small.json']['sha256']))
            result[name]=dict(run_id=r['run_id'],case=r['case'],source=r['source_sha'],artifact=h['original_artifact_id'],
                 zip_sha256=h['original_zip_sha256'],parameter=str(plan.relative_to(BASE)),parameter_sha256=digest(plan),
                 original_status=r['solver_step'],original_exit=dict(type=failure['type'],message=failure['message']),**read(z,h,r))
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':main()
