"""Continue a retained native cycle whose first original-prefix continuation also reached its time budget."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import traceback
from zipfile import ZipFile

import numpy as np
import contact_resume_4f20805d as original
import contact_resume_measured_original_4f20805d as measured
from contact_archive_audit_4f20805d import npy_hashes

check = original.check
restore_first = original.restore
lineage = {}


def restore_second(tmp, manifest, parent, case, cache, archives):
    spec = parent['second_generation']
    first_manifest = original.BASE / spec['ancestral_manifest']
    check(original.sha(first_manifest)==spec['ancestral_manifest_sha256'], 'Different first native continuation manifest')
    registered = json.loads(first_manifest.read_bytes())
    first = registered['parents'][case]
    check(manifest['source_commit']==registered['source_commit'] and
          manifest['source_files_sha256']==registered['source_files_sha256'] and
          manifest['source_fields_sha256']==registered['source_fields_sha256'], 'Changed frozen native model')
    for key in ('parameters','n_shell_dofs','planned_loaded_count','cycle_args','wrapper_request','original_job'):
        check(parent[key]==first[key], 'Different actual original recipe '+key)
    first_tmp = tmp/'ancestor'
    first_tmp.mkdir()
    archives = archives or (tmp/'archives')
    archives.mkdir(exist_ok=True,parents=True)
    older = restore_first(first_tmp, registered, first, case, cache, archives)
    receipt = original.BASE / parent['run_receipt_path']
    check(original.sha(receipt)==parent['run_receipt_sha256'], 'Different second producer receipt')
    run = json.loads(receipt.read_bytes())
    check(run['run_id']==manifest['run_id'] and run['attempt']==manifest['attempt'] and
          run['source_sha']==spec['source_sha'] and run['case']==spec['case'] and
          run['job']==spec['original_job'] and run['script_sha256']==spec['script_sha256'] and
          run['solver_step']=='failure' and run['source_recovery']=='success' and
          run['outputs']==parent['outputs'] and run['source_fields_sha256']==manifest['source_fields_sha256'],
          'Different intervening native continuation')
    pack = archives/(str(parent['artifact_id'])+'.zip')
    if not pack.exists():
        fetcher=original.BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'
        subprocess.run([sys.executable,str(fetcher),'--out',str(archives),str(parent['artifact_id'])],check=True)
    check(pack.stat().st_size==parent['artifact_bytes'] and original.sha(pack)==parent['zip_sha256'],
          'Different second-generation binary artifact')
    dest = tmp/'parent'
    dest.mkdir()
    with ZipFile(pack) as z:
        members=[info.filename for info in z.infolist() if not info.is_dir()]
        check(sorted(members)==sorted(run['outputs']),'Different intervening artifact members')
        for name in members:
            check(Path(name).name==name,'Expected flat native output')
            data=z.read(name);signed=run['outputs'][name]
            check(len(data)==signed['bytes'] and sha256(data).hexdigest()==signed['sha256'],
                  'Different signed native member '+name)
            if name=='states.npz':
                check(npy_hashes(data)==signed['npy_raw_payload_sha256'],'Different NPY native arrays')
            (dest/name).write_bytes(data)
    replay=json.loads((dest/'contact_resume.json').read_bytes())
    wrapper=json.loads((dest/'contact_run.json').read_bytes())
    check(replay['identity']==spec['signed_parent_identity'] and replay['stage']=='checkpointed incomplete continuation' and
          replay['wrapper_exit_code']==124 and replay['wrapper_status']==wrapper['status']=='time budget exhausted' and
          wrapper['request']==first['wrapper_request'] and wrapper['stage']=='cycle' and
          wrapper['loaded_count']==parent['loaded_count'] and wrapper['releases_saved']==parent['releases_saved'] and
          wrapper['cycle_sha256']==original.sha(dest/'cycle.json') and
          wrapper['state_archive_sha256']==original.sha(dest/'states.npz'),
          'The actual interrupted native cycle or its recorded first-generation identity differs')
    check(replay['identity']['manifest_sha256']==spec['ancestral_manifest_sha256'] and
          replay['identity']['artifact_id']==first['artifact_id'] and replay['identity']['zip_sha256']==first['zip_sha256'] and
          replay['identity']['parent_receipt_sha256']==first['run_receipt_sha256'] and
          replay['parent_replay_sha256']==original.sha(dest/'contact_resume_parent_replay.json'),
          'The signed original native parent was replaced')
    verified=original.prefix(older,dest,first,final=True)
    signed=replay['final']
    for key in ('original_rows_unchanged','saved_rows','saved_releases','verified_json_mirror','prefix_verified',
                'continued_parent_links','release_parent_links','parent_last_index','parent_last_x_sha256','parent_last_d_sha256'):
        check(verified[key]==signed[key],'Reconstructed native ancestry disagrees on '+key)
    links=signed['continued_parent_links']
    check(signed['original_rows_unchanged']==first['loaded_count'] and len(links)==spec['continued_links_count'] and
          signed['saved_rows']==parent['loaded_count'] and signed['saved_releases']==parent['releases_saved'] and
          links[-1]['index']==parent['last_index'] and links[-1]['x_sha256']==spec['final_x_sha256'] and
          links[-1]['d_sha256']==spec['final_d_sha256'],'Wrong last genuine load row')
    with np.load(dest/'states.npz',allow_pickle=False) as f:
        check(original.raw(f['x'][-1])==spec['final_x_sha256'] and original.raw(f['d'][-1])==spec['final_d_sha256'],
              'The actual last coordinate vector differs')
    lineage.update(original_run=registered['run_id'],original_job=spec['ancestral_job_id'],
                   original_zip=first['zip_sha256'],retained_first=first['loaded_count'],
                   intervening_run=run['run_id'],intervening_job=parent['source_job_id'],
                   intervening_zip=parent['zip_sha256'],retained_second=parent['loaded_count'],
                   verified_additional_parent_links=len(links),saved_releases=parent['releases_saved'],
                   original_raw_NPY_members=len(first['outputs']['states.npz']['npy_raw_payload_sha256']),
                   intervening_raw_NPY_members=len(parent['outputs']['states.npz']['npy_raw_payload_sha256']),
                   replayed_last_index=parent['last_index'],last_x_sha256=spec['final_x_sha256'],
                   last_d_sha256=spec['final_d_sha256'],next_index=parent['next_index'])
    return dest


def main():
    out=Path(sys.argv[sys.argv.index('--out')+1])
    original.restore=restore_second
    try:
        return measured.main()
    except Exception as exc:
        out.mkdir(parents=True,exist_ok=True)
        original.save(out/'contact_second_generation_failure.json',dict(type=type(exc).__name__,message=str(exc)[:500],
            frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
    finally:
        original.restore=restore_first
        if lineage:
            out.mkdir(parents=True,exist_ok=True)
            original.save(out/'contact_second_generation_lineage.json',lineage)


if __name__=='__main__':sys.exit(main())
