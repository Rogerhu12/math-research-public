"""Read an uploaded one-hand release at the true 45-degree H060 fixed/free chronological state."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download,require
from contact_F15_30deg_fine_4f20805d import raw,save

def digest(body):
    return sha256(body).hexdigest()

def main(a):
    require(digest(a.plan.read_bytes())==a.plan_sha256,'Changed registered read-only request')
    p=json.loads(a.plan.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    def registered(key):
        name,sha=p[key]
        data=(a.base/name).read_bytes()
        require(digest(data)==sha,'Different original '+key)
        return data
    original=json.loads(registered('original_request'))
    job=json.loads(registered('original_job'))
    require(digest(registered('original_entry'))==original['successor_implementations'][job['script']]
            and all(digest((a.base/'scripts'/n).read_bytes())==s for n,s in p['read_sources'].items()),
            'Different released model or original data reader')
    args=job['args'];kind=p['hand'];spec=p['archive']
    require(kind in ('waist','polar') and args[args.index('--release-hand')+1]==kind and
        args[args.index('--resume-sha256')+1]==p['original_request'][1] and
        args[args.index('--plan-sha256')+1]==original['physical_plan_sha256'] and
        spec['archive_name']=='q151-extension-'+str(spec['run_id'])+'-1-'+job['name'],
        'The released hand and its numerical producer differ')
    dest=a.grid_dir/('release-'+str(spec['archive_id'])+'.zip')
    archive_download(spec,dest)
    with ZipFile(dest) as z:
        names=z.namelist(); members={}
        require(len(names)==len(set(names)),'Duplicate release member')
        def read(name):
            b=z.read(name);members[name]=dict(bytes=len(b),sha256=digest(b));return b
        def doc(name):return json.loads(read(name))
        root='release_source/009-'+kind+'/'
        parent=doc('release_parent_replay.json')
        source=original['release_parent']
        require(parent['source']==source and parent['model']==original['physical_model'] and
                parent['hand']==kind and parent['loaded_index']==9 and parent['loaded_theta_deg']==45 and
                parent['new_parent_shell_traversals']==0 and parent['held_operator']==source['operator'],
                'Different held parent, source force or selected hand')
        progress=doc(root+'progress.json')
        origin=progress['origin']
        require(progress['schema']=='q151-true-held-source-release-v1' and origin['parent_index']==9 and
                origin['theta_deg']==45 and origin['release']==kind and origin['physical']==parent['model'] and
                (origin['loaded_x'],origin['loaded_fingers'],origin['parent_endpoint'])==
                (source['x_sha256'],source['d_sha256'],source['endpoint']),'Release is from a different parent')
        extra=0 if kind=='waist' else 6
        attempts={}
        for label,trial in progress['attempts'].items():
            state=read(root+trial['state'])
            require(digest(state)+'.npz'==trial['state'],'Changed state member')
            with np.load(BytesIO(state),allow_pickle=False) as f:
                x,e=f['x'],f['extra']
                require(x.shape==(4131,) and e.shape==(extra,) and (raw(x),raw(e))==
                    (trial['x_sha256'],trial['extra_sha256']) and np.isfinite(x).all() and np.isfinite(e).all(),
                    'Different released shell or additional pose coordinates')
            row=dict(x=trial['x_sha256'],extra=trial['extra_sha256'],state=trial['state'],gradient_inf=trial['projected_inf'])
            if 'final' in trial:
                ob=trial['final']
                require(ob['x_sha256']==row['x'] and ob['extra_sha256']==row['extra'] and ob['operator_identity']==origin['operator']
                        and ob['source_rule']=='g5t512' and ob['proper_pose'] and ob['constraint_residual']<1e-7
                        and ob['projected_inf']<=2e-5,'Wrong completed release trial')
                row['observed']=ob
            if 'spectrum' in trial:
                s=trial['spectrum']
                eigen=np.asarray(s['complete_eigenvalues'],float)
                require(s['dimension']==4125+extra==eigen.size and np.isfinite(eigen).all() and
                        np.all(np.diff(eigen)>=0) and eigen[0]==s['smallest'] and s['shell_coordinates']==4125 and
                        s['finger_coordinates']==0 and s['pose_coordinates']==extra and len(s['mode_checks'])==2,
                        'Different complete deformation spectrum')
                mode=read(root+trial['lowest_mode'])
                require(digest(mode)+'.npz'==trial['lowest_mode'],'Different lowest deformation mode')
                with np.load(BytesIO(mode),allow_pickle=False) as f:
                    require(f['mode'].shape==eigen.shape and np.isfinite(f['mode']).all(),'Different mode dimension')
                row['spectrum']={k:s[k] for k in s if k!='complete_eigenvalues'}
                row['spectrum']['eigenvalues_sha256']=raw(eigen)
                row['spectrum']['first_eight']=eigen[:8].tolist()
                row['spectrum']['last']=float(eigen[-1])
                row['spectrum']['lowest_mode_member']=trial['lowest_mode']
            attempts[label]=row
        result=dict(archive=spec,actual_parent=parent,release_origin=origin,stage=progress['stage'],
            attempts=attempts,complete=bool(progress.get('complete')),new_equilibria=0,new_integrals=0)
        if progress.get('complete'):
            summary=doc('source_releases_summary.json')
            row,=summary['states']; chosen=progress['chosen']; selected=attempts[chosen]
            ob=progress['observed']
            require(progress['stationary'] and selected['observed']==ob and
                selected['spectrum']['classification']==progress['spectrum_classification'] and
                set(progress['source_axes'])=={'radial_probe','angular_probe'} and row['state']==selected['state'] and
                row['hand']==kind and row['index']==9 and row['complete'] and row['projected_inf']==ob['projected_inf'],
                'Different measured terminal release or independently reported state')
            result.update(chosen=chosen,observed=ob,source_axes=progress['source_axes'],shape=progress['shape'],
                fine_faces=progress['fine_faces'],radial_faces=progress['radial_faces'],angular_faces=progress['angular_faces'],
                peaks=progress['peaks'],face_grid=progress['face_grid'],spectrum=progress['spectrum_classification'])
        result['raw_members']=members
        save(a.out/'actual_H060_one_hand_release_at_45.json',result)
        print('ACTUAL_RELEASE_AT_45 '+json.dumps(dict(hand=kind,complete=result['complete'],stage=result['stage'],
            estimates=[(k,v['gradient_inf'],v.get('spectrum',{}).get('smallest')) for k,v in attempts.items()],
            selected=result.get('chosen'),source_axis_results={k:v['stationary'] for k,v in result.get('source_axes',{}).items()},
            amplitude=result.get('observed',{}).get('amplitude_ratio'),source=members[root+'progress.json']),
            separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    main(parser.parse_args())
