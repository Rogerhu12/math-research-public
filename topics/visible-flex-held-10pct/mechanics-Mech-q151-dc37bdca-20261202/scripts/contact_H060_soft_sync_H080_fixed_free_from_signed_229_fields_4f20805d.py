"""Continue the two held histories at the exact fields in their registered batch 229 archives."""
import argparse
from hashlib import sha256
import json
import sys
from pathlib import Path
from zipfile import ZipFile

import contact_H060_soft_sync_H080_fixed_free_archive_early_G5_4f20805d as soft_sync
import contact_H080_fixed_free_from_measured_G5_candidate_second_search_block_4f20805d as fixed_free
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

ROOT=Path(__file__).resolve().parents[1]
WORKERS={
    'H060-compliant-sync':(soft_sync,'975f8088eadb1aa0e25821f5fe2a61f307624967a91f4d57934b24c28831d16e',632,2),
    'H080-fixed-free':(fixed_free,'146e661c6bad2962d5815cab049b1c82c1b35b89bd90b237376aaecf3da542be',633,0),
}


def digest(data):
    return sha256(data).hexdigest()


def run(a):
    require=soft_sync.check
    raw=a.resume.read_bytes()
    require(digest(raw)==a.resume_sha256,'Different original archive request')
    reg=json.loads(raw)
    model=reg['physical_model']
    worker,expected,dimension,springs=WORKERS[model['fixture']]
    require(digest(Path(worker.__file__).read_bytes())==expected and
            digest(Path(transport.__file__).read_bytes())=='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491' and
            reg['producer_entry']==['scripts/'+Path(worker.__file__).name,expected] and
            reg['source_commit']=='ac3e4b463056e566170bf967a5deaec2b17ed9b3' and reg['run_id']==47584571911 and
            (model['allowed_shell'],model['spring_coordinates'],model['source_rule'])==(dimension,springs,'g5t512') and
            'accepted_count' not in reg and 'pointer_sha256' not in reg and reg['zip_bytes']==reg['archive_bytes'],
            'Different history, source rule or producer')
    request,request_hash=reg['producer_request']
    parent_bytes=(ROOT/request).read_bytes()
    require(digest(parent_bytes)==request_hash,'Changed original producer registration')
    parent=json.loads(parent_bytes)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    target=a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    if not target.is_file() or target.stat().st_size!=reg['archive_bytes'] or digest(target.read_bytes())!=reg['archive_sha256']:
        transport.archive_download(reg,target)
    require(target.stat().st_size==reg['archive_bytes'] and digest(target.read_bytes())==reg['archive_sha256'],
            'Different official archive')
    with ZipFile(target) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate archived member')
        pointer_raw=z.read('source_path_progress.json')
        pointer=json.loads(pointer_raw)
        inherited=reg['previous_nodes']
        nodes=pointer['nodes']
        require(pointer['schema']=='q151-held-source-path-progress-v1' and
                pointer['physical_model']==model==parent['physical_model'] and
                pointer['request_sha256']==reg['source_registration_sha256']==a.registration_sha256 and
                sorted(map(int,nodes))==list(range(len(nodes))) and
                sorted(map(int,inherited))==list(range(parent['accepted_count'])) and
                all(nodes.get(k)==v for k,v in inherited.items()) and
                len(inherited)<=len(nodes)<145,'Different actual predecessor or numerical source')
        reg.update(accepted_count=len(nodes),pointer_sha256=digest(pointer_raw),physical_model=pointer['physical_model'],
                   producer_output_bytes=sum(e.file_size for e in z.infolist()),
                   original_archive_request_sha256=a.resume_sha256)
    a.out.mkdir(parents=True,exist_ok=True)
    resolved=a.out/'resolved_229_original_archive.json'
    resolved.write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
    a.resume,a.resume_sha256=resolved,digest(resolved.read_bytes())
    original_args=sys.argv
    actual_args=list(original_args)
    actual_args[actual_args.index('--resume')+1]=str(resolved)
    actual_args[actual_args.index('--resume-sha256')+1]=a.resume_sha256
    try:
        sys.argv=actual_args
        return worker.run(a)
    finally:
        sys.argv=original_args


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    raise SystemExit(run(parser.parse_args()))
