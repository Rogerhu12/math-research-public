"""Independently reopen the original and continued fixed-gap sync archives, without a shell solve."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import numpy as np

from contact_resume_4f20805d import prefix


STEM='contact_fixed_free_sync_completed_4f20805d'
PLAN='abb9284bcf3e62a9bc810ba40132c7beab14240b99ddb1ee09acc9ae9ee9fc47'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def raw(arr):
    return digest(np.ascontiguousarray(arr).tobytes())


def restore(a,work,tag,src):
    root=a.archives if a.archives else work
    if not a.archives:
        fetch=a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(fetch),'--out',str(root),str(src['archive_id'])],check=True)
    zip_path=root/(str(src['archive_id'])+'.zip')
    check(digest(zip_path.read_bytes())==src['zip_sha256'],tag+' archive SHA differs')
    case=a.base/'results/runs'/str(src['run'])/('extension-1-'+src['case'])
    receipt=(case/'run.json').read_bytes()
    check(digest(receipt)==src['receipt_sha256'],tag+' run receipt differs')
    rec=json.loads(receipt)
    out=work/tag
    out.mkdir()
    with ZipFile(zip_path) as z:
        names=[n for n in z.namelist() if not n.endswith('/')]
        check(len(names)==len(set(names)) and set(names)==set(rec['outputs']),tag+' ZIP member names differ')
        for name in names:
            data=z.read(name)
            member=rec['outputs'][name]
            check(len(data)==member['bytes'] and digest(data)==member['sha256'],tag+' member differs '+name)
            if name=='states.npz':
                with np.load(io.BytesIO(data),allow_pickle=False) as states:
                    payload={k+'.npy':raw(states[k]) for k in states.files}
                check(payload==member['npy_raw_payload_sha256'],tag+' raw NPY payloads differ')
            if name in ('states.npz','cycle.json','contact_resume.json','contact_resume_parent_replay.json','readback.json.gz'):
                (out/name).write_bytes(data)
    return out,dict(archive=src['archive_id'],archive_sha256=src['zip_sha256'],
                    run_receipt_sha256=src['receipt_sha256'],verified_zip_members=len(names),
                    verified_npz_sha256=rec['outputs']['states.npz']['sha256'],verified_raw_payload_hashes=payload)


def audit(a,parent,child):
    mf=json.loads((a.base/'parameters/contact_resume_parents_4f20805d.json').read_bytes())
    chain=prefix(parent,child,mf['parents']['contact-h060-fixed-sync-L2'],final=True)
    replay=json.loads((child/'contact_resume_parent_replay.json').read_bytes())
    producer=json.loads((child/'contact_resume.json').read_bytes())
    check(producer['stage']=='completed' and chain==producer['final'],'Rebuilt physical chain differs from producer')
    check(chain['saved_rows']==145 and chain['saved_releases']==10 and chain['original_rows_unchanged']==87,
          'Unexpected physical prefix or coverage')
    doc=json.loads((child/'cycle.json').read_bytes())
    rb=json.loads(gzip.decompress((child/'readback.json.gz').read_bytes()))
    check(rb['all_requested_fields_read'] and rb['cycle_sha256']==digest((child/'cycle.json').read_bytes())
          and rb['state_archive_sha256']==digest((child/'states.npz').read_bytes()),'Independent readback uses other inputs')
    fields={(r['group'],r['index']):r for r in rb['records']}
    check(len(fields)==len(rb['records'])==155,'Incomplete or repeated field readbacks')
    outputs={}
    with np.load(child/'states.npz',allow_pickle=False) as z,np.load(parent/'states.npz',allow_pickle=False) as old:
        check(replay['index']==86 and replay['x_sha256']==raw(old['x'][-1])==raw(z['x'][86])
              and replay['d_sha256']==raw(old['d'][-1])==raw(z['d'][86]),'Replayed endpoint differs from array bytes')
        for group,key,dk,values in [('loaded','x','d',doc['states']),('release','release_x','release_d',doc['releases'])]:
            tab=a.base/'results'/(STEM+'_sync_'+group+'.csv')
            with tab.open(newline='') as f:
                rows=list(csv.DictReader(f))
            check(len(rows)==len(values)==len(z[key])==len(z[dk]),'Table does not cover the stored coefficient states')
            passed=0
            for i,(metric,published) in enumerate(zip(values,rows)):
                x,d=z[key][i],z[dk][i]
                field=fields[group,i]
                check(np.isfinite(x).all() and np.isfinite(d).all() and
                      raw(x)==field['coefficient_raw_sha256']==published['independent_x_sha256'],'Per-field binary SHA differs')
                check((published['independent_2pct']=='true')==field['passes_discrete_2pct'] and
                      abs(float(published['theta_deg'])-metric['theta_deg'])<1e-9,'Table control or gate differs')
                if group=='release':
                    link=chain['release_parent_links'][i]
                    check(link['source_index']==int(published['source_or_control_index'])==int(z['release_from_index'][i])
                          and link['hand']==published['control']==str(z['release_hand'][i]) and
                          link['source_x_sha256']==raw(z['x'][link['source_index']]) and link['d_sha256']==raw(d),
                          'Released field, hand, finger travel or loaded parent differs')
                else:
                    check(i==int(published['source_or_control_index']) and np.count_nonzero(d)==0,'Loaded fixed gap differs')
                for name in ('total_potential_J','total_J','membrane_J','bending_J','contact_J','finger_J',
                             'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','projected_C_mm',
                             'projected_amplitude_ratio','mid_abs','surface_abs','exterior_min','exterior_max',
                             'interior_min','interior_max'):
                    val=metric.get(name)
                    check(published[name]=='' if val is None else float(published[name])==val,'Tabulated result differs '+name)
                for j,side in enumerate(('plus','minus')):
                    for name in ('outward_center_force_N','pressure_normal_force_N'):
                        val=metric['fingers'][j][name] if j<len(metric['fingers']) else None
                        value=published[side+'_'+name]
                        check(value=='' if val is None else float(value)==val,'Tabulated finger reaction differs')
                passed+=int(field['passes_discrete_2pct'])
            outputs[group]=dict(binary_states=len(rows),matched_independent_field_SHA=len(rows),passes=passed,
                                fails=len(rows)-passed,matched_signed_curve_sha256=digest(tab.read_bytes()))
    check(outputs['loaded']['passes']==41 and outputs['release']['passes']==10,'Independent gate count differs')
    return dict(unchanged_prefix=87,rebuilt_continuation_links=len(chain['continued_parent_links']),
                rebuilt_release_links=len(chain['release_parent_links']),decoded_groups=outputs,
                parent_replay_x_sha256=replay['x_sha256'],native_inconclusive_loaded_indices=(
                chain['original_inconclusive_spectrum_indices']+chain['appended_inconclusive_spectrum_indices']))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archives',type=Path,help='Optional directory with both Actions ZIPs named by artifact ID')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    plan=(a.base/'parameters'/(STEM+'.json')).read_bytes()
    check(digest(plan)==PLAN,'The pinned input plan differs')
    refs=json.loads(plan)['artifacts']
    with tempfile.TemporaryDirectory() as temp:
        parent,pa=restore(a,Path(temp),'parent',refs['parent'])
        child,ch=restore(a,Path(temp),'sync',refs['sync'])
        checks=audit(a,parent,child)
    a.out.mkdir(parents=True,exist_ok=True)
    result=dict(schema='q151-sync-binary-array-reaudit-v1',independently_read_new_sync_npz=True,source_sha256=digest(Path(__file__).read_bytes()),
                parent=pa,child=ch,array_checks=checks,scope='Direct binary and parent/readback integrity; no new equilibrium or convergence claim.')
    (a.out/'contact_fixed_sync_binary_reaudit_4f20805d.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
