"""Signed held-cycle coefficients and actual physical source anchors for the mixed-rule path workflow."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw


def archive(rec,folder):
    official=BASE/rec['receipt_path'];check(digest(official)==rec['receipt_sha256'],'Signed run receipt differs')
    info=json.loads(official.read_bytes())
    check(info['run_id']==str(rec['run']) and info['case']==rec['case'] and info['source_sha']==rec['source_sha']
          and info['solver_step']=='success','Wrong archived producer or unsuccessful result')
    folder.mkdir(parents=True,exist_ok=True);pack=folder/(str(rec['artifact_id'])+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(rec['artifact_id'])],check=True)
    check(pack.stat().st_size==rec['zip_bytes'] and digest(pack)==rec['zip_sha256'],'Wrong signed artifact')
    return info,ZipFile(pack)


def member(z,run,k):
    data=z.read(k);spec=run['outputs'][k]
    check(len(data)==spec['bytes'] and sha256(data).hexdigest()==spec['sha256'],'Signed member differs '+k)
    return data


def raw_arrays(z,run,k):
    with np.load(BytesIO(member(z,run,k)),allow_pickle=False) as d:
        values={name:d[name].copy() for name in d.files}
    check({n+'.npy':raw(v) for n,v in values.items()}==run['outputs'][k]['npy_raw_payload_sha256'],
          'Raw archive array differs '+k)
    return values


def native_fields(p,work):
    plan=BASE/p['native_plan']
    check(digest(plan)==p['native_plan_sha256'],'Native field plan differs')
    request=json.loads(plan.read_bytes());request['zip_bytes']=p['native_zip_bytes']
    run,pack=archive(request,work)
    with pack as z:
        cycle=json.loads(member(z,run,'cycle.json'));a=raw_arrays(z,run,'states.npz')
        check(cycle==json.loads(a['metadata'].item()) and len(cycle['states'])==len(a['x'])==len(a['d'])==145,
              'Missing original loaded fields or inconsistent native states')
        check(np.array_equal(a['theta_deg'],[s['theta_deg'] for s in cycle['states']]),'Native angular rows differ')
    return cycle,a['x'],a['d'],dict(receipt=request['receipt_sha256'],zip=request['zip_sha256'],
              raw_x=run['outputs']['states.npz']['npy_raw_payload_sha256']['x.npy'])


def anchor(q,work):
    run,pack=archive(q,work)
    with pack as z:
        sm=json.loads(member(z,run,q['summary_member']))
        check(run['outputs'][q['summary_member']]['sha256']==q['summary_sha256'] and sm['stage']=='complete'
              and sm['endpoint']==q['endpoint'] and run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256'],
              'Unmatched physical source endpoint')
        dem=q['detailed_member'];detail=json.loads(member(z,run,dem))
        expected=sm.get('result_sha256',sm.get('detailed_sha256'))
        check(run['outputs'][dem]['sha256']==expected and sm['final']==detail['final'],'Detailed equilibrium differs')
        arr=raw_arrays(z,run,q['endpoint']);x,d=arr['x'],arr['d'];m=json.loads(arr['metadata'].item())
        old=sm['final']
        check(raw(x)==q['x_sha256']==m['x_sha256']==old['x_sha256'] and raw(d)==m['d_sha256']
              and m['observed']==old and old['proper_pose'] and old['constraint_residual']<1.e-7
              and old['projected_inf']<=2.e-5,'Invalid actual source anchor')
        if q['kind']=='K16-spatial':
            k=m['model_contract'];base=k['parent_model_contract']
            wanted=dict(K=16,M=8,radial=base['parameters']['contact_radial'],angular=base['parameters']['contact_angular'],
                       penalty=base['parameters']['penalty'],theta_deg=base['theta_deg'],W_sha256=k['W_sha256'],A_sha256=k['A_sha256'])
            spec=sm['spectrum_head'];frame={};gs=None
        elif q['kind'] in ('K12-peak','K12-fine-finger','K12-penalty'):
            k=m['model_contract']
            if q['kind']=='K12-peak':
                base=k
                pars=base['original_source']['parameters']
                wanted=dict(K=12,M=8,radial=pars['contact_radial'],angular=pars['contact_angular'],penalty=pars['penalty'],
                            theta_deg=base['theta_deg'],W_sha256=base['actual_W_sha256'],A_sha256=base['actual_A_sha256'])
                refs=sm['frame_identity']['current_reference_arrays'];spec=sm['spectrum_head']
            else:
                base=k['parent_contract']
                if q['kind']=='K12-penalty':
                    check(sm['unchanged_material_contact']['new_penalty']==k['penalty']==2*base['penalty'] and
                          k['contact_radial']==base['contact_radial'] and k['contact_angular']==base['contact_angular'],
                          'Doubled-penalty anchor changed its material finger quadrature')
                    base=base['parent_contract']
                wanted=dict(K=12,M=8,radial=k['contact_radial'],angular=k['contact_angular'],penalty=k['penalty'],
                            theta_deg=base['theta_deg'],W_sha256=k['W_sha256'],A_sha256=k['A_sha256'])
                refs=detail['terminal_coordinate_arrays'];spec=sm['spectrum']
            def loadarr(zinfo):
                k=zinfo['path']
                check(run['outputs'][k]['sha256']==zinfo['npz_sha256'],'Physical array member differs '+k)
                v=raw_arrays(z,run,k)['values']
                check(raw(v)==zinfo['raw_sha256'] and list(v.shape)==zinfo['shape'],'Physical vector differs '+k)
                return v
            frame={n:loadarr(v) for n,v in refs.items()}
            t=detail.get('terminal_gradient_arrays')
            gs=loadarr(t['files']['shell_gradient']) if t else None
            if t and q['kind']=='K12-penalty':
                frame['parent_contact_gradient']=loadarr(t['files']['contact_gradient'])
                frame['parent_projected_total']=loadarr(t['files']['projected_total'])
            if t:check(t['x_sha256']==raw(x) and t['d_sha256']==raw(d) and t['W_sha256']==wanted['W_sha256'],
                       'Saved source gradient belongs to a different field')
        else:raise ValueError('Unknown source anchor format')
        check(spec['classification'] in ('resolved_positive','positive_by_same_field_matrix_bound') and
              wanted==q['registered_control'],'Anchor target space, pose, contact, angle, spectrum or frame differs')
    return x,d,old,spec,wanted,frame,gs


def K12_backup(work):
    path=BASE/'parameters/contact_F15_nonstationary_surface_peak80_G5_4f20805d.json'
    check(digest(path)=='6e6177b9b0d2dd936e79be714fc0e3c885ff9bf01450dbcef1c16225eea5d163','Original frame registration differs')
    run,z=archive(json.loads(path.read_bytes()),work)
    with z:
        return {k:raw_arrays(z,run,'reference_arrays/'+k+'.npz')['values'] for k in ('A','W','H0')}
