"""Read the actual continued 60-degree fold, including incomplete numerical source cursors."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a60_actual_affine_coupled_fold_trials_and_source_cursors_4f20805d as source

archive,require=source.archived,source.require


def registered(spec):
    return json.loads(archive.original(source.BASE/spec[0],spec[1]))


def run(a,p):
    for name,sha in p['operators'].items():
        archive.original(source.BASE/name,sha)
    previous=registered(p['continuation_request'])
    physical=registered(previous['source_request'])
    first=registered(previous['source_archive_registration'])
    before=registered(previous['measured_source_read'])
    prior=registered(first['source_branch'])
    paired=registered(first['accepted_endpoints'])['a60_affine']
    job=registered(p['job'])
    require(job['name']==p['case'] and job['script']==Path(p['continuation_entry'][0]).name and
            job['args'][job['args'].index('--request-sha')+1]==previous['source_request'][1] and
            first['producer_request_sha256']==previous['source_request'][1] and
            before['archive_contract']==previous['physical_contract'] and len(before['trials'])==previous['accepted_trial_count']==6 and
            before['trials'][-1]['npz_sha256']==previous['last_complete'] and previous['partial_index']['completed']==192,
            'Different signed 60-degree coupled-fold continuation')
    archive.original(source.BASE/p['continuation_entry'][0],p['continuation_entry'][1])
    cfg=dict(first,**{key:p[key] for key in ('run_id','job_id','source_commit','archive_id','archive_sha256','archive_bytes')})
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as temporary:
        path=Path(temporary)/'actual_fold.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Repeated archived member')
            if 'identity.json' not in names:
                failure={n:json.loads(z.read(n)) for n in ('incomplete.json','failed.json') if n in names}
                result=dict(status='original_physical_identity_absent',failures=failure,centers={},trials=[],
                            source_cursors=source.cursors(z),local_fold_h_mm=None)
            else:
                result=source.read(z,cfg,physical,prior,paired)
                require(result['archive_contract']==previous['physical_contract'],'Different material contract')
                if 'actual_report' in result:
                    actual=result['trials']
                    require(len(actual)>=len(before['trials']) and all(
                        found['npz_sha256']==old['npz_sha256'] and found['x_sha256']==old['x_sha256'] and
                        found['source']==old['source'] for old,found in zip(before['trials'],actual)),
                        'Different starting six real fold sections')
                if 'continued_from_measured_sixty_degree_center.json' in names:
                    receipt=json.loads(z.read('continued_from_measured_sixty_degree_center.json'))
                    result['continued_parent']=receipt
    folder=a.out/'measured_source_sections'
    folder.mkdir(parents=True,exist_ok=True)
    def retain(label,doc):
        path=folder/(label+'.json')
        archive.save(path,doc)
        raw=path.read_bytes()
        return dict(member=path.relative_to(a.out).as_posix(),sha256=archive.digest(raw),bytes=len(raw))
    trials=[]
    for i,t in enumerate(result.pop('trials'),1):
        pointer=retain('trial-'+str(i).zfill(2),t)
        trials.append(dict(pointer,order=t['order'],state=t['npz_sha256'],x=t['x_sha256'],h_mm=t['h_mm'],C_mm=t['C_mm'],
                           relaxed_r_N=t['relaxed_r_N'],k_N_per_mm=t['k_N_per_mm'],parent=t['parent'][0],
                           source_index=t['source'],source_blocks=t['source_blocks']))
    result['trials']=trials
    cursors={}
    for c in result.pop('source_cursors',[]):
        k=Path(c['path']).parts[1]
        cursors.setdefault(k,[]).append(c)
    result['source_cursors_by_node']={k:retain(k+'-cursors',v) for k,v in cursors.items()}
    result['continuation_request']=p['continuation_request']
    result['original_read']=previous['measured_source_read']
    result['original_seventh_G3_prefix']=previous['partial_index']
    result['actual_archive']={k:p[k] for k in ('run_id','job_id','source_commit','archive_id','archive_sha256','archive_bytes')}
    archive.save(a.out/'a60_actual_affine_fold_after_six_measured_G3_sections.json',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    run(args,registered([args.registration,args.sha256]))
