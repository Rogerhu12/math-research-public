"""Resolve each #223 continuation from its own complete archive and its original incoming history."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE = Path(__file__).resolve().parents[1]
FILES = {
    'contact_H020_fixed_sync_H040_soft_free_639_archive_search_4f20805d.py':
        ('376323cceb3325fad012abd94f77d0926fec46b0ad6ded4bf7aa66297d2f9a1c',
         'contact_H020_fixed_sync_H040_soft_free_selected_material_and_allocated_tiles_4f20805d.py',
         '449850f3218ebbb5832e364cd47d403ce02b94426ef562b224988c7a4c43b56c', 'run'),
    'contact_H040_fixed_sync_639_original_pad_rules_and_current_G5_search_4f20805d.py':
        ('a52679123da4d9e9a802730279dd5a3921775b48a2908df58ebca3e6ebcdaf35',
         'contact_H040_fixed_sync_639_original_pad_rules_and_current_G5_search_4f20805d.py',
         'a52679123da4d9e9a802730279dd5a3921775b48a2908df58ebca3e6ebcdaf35', 'main'),
    'contact_H060_639_measured_prefix_retained_cartesian_source_4f20805d.py':
        ('80ced79179cb4fbee30612baa38eec6e65909c2dcc3cd2ed295a80e025a0aad3',
         'contact_H060_639_measured_prefix_retained_cartesian_source_4f20805d.py',
         '80ced79179cb4fbee30612baa38eec6e65909c2dcc3cd2ed295a80e025a0aad3', 'run'),
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(args):
    nested = args.plan is not None
    option = '--plan' if nested else '--resume'
    key = option[2:]
    saved = getattr(args,key).read_bytes()
    check(digest(saved)==getattr(args,key+'_sha256'), 'Different archive registration')
    plan=json.loads(saved)
    reg=plan['actual_archive'] if nested else plan
    entry,sha=reg['producer_entry']
    name=Path(entry).name
    prior,program,worker_sha,method=FILES[name]
    worker=importlib.import_module(Path(program).stem)
    check(entry=='scripts/'+name and sha==prior==digest((BASE/entry).read_bytes())
          and digest(Path(worker.__file__).read_bytes())==worker_sha and reg['run_id']==47567689222
          and reg['source_commit']=='7292920f73fff8b9999dbd0751e2939a747d70af'
          and reg['archive_bytes']==reg['zip_bytes'] and 'accepted_count' not in reg
          and 'pointer_sha256' not in reg
          and digest(Path(transport.__file__).read_bytes())=='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491',
          'Different chronological producer, field transport or receiving entry')
    parent_path,expected=reg['producer_request']
    raw=(BASE/parent_path).read_bytes()
    check(digest(raw)==expected,'Different original incoming request')
    original=json.loads(raw)
    parent=original['actual_archive'] if nested else original
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=args.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    if not archive.is_file() or archive.stat().st_size!=reg['archive_bytes'] or digest(archive.read_bytes())!=reg['archive_sha256']:
        transport.archive_download(reg,archive)
    check(archive.stat().st_size==reg['archive_bytes'] and digest(archive.read_bytes())==reg['archive_sha256'],
          'Different original archive')
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate source member')
        pointer=z.read('source_path_progress.json')
        doc=json.loads(pointer)
        old=json.loads(z.read('actual_original_chronological_prefix_from_archive.json'))
        known=parent['accepted_count']
        nodes=doc['nodes']
        rows=old['nodes']
        check(old['archive_id']==parent['archive_id'] and old['archive_sha256']==parent['archive_sha256']
              and old['case']==parent['case'] and len(rows)==known
              and doc['request_sha256']==parent['source_registration_sha256']==reg['source_registration_sha256']
              and doc['physical_model']==parent['physical_model']==reg['physical_model']
              and doc['schema']=='q151-held-source-path-progress-v1'
              and sorted(map(int,nodes))==list(range(len(nodes))) and known<=len(nodes)<145
              and all(nodes[i]==node for i,node in parent['previous_nodes'].items()),
              'Different original material, chronological prefix or control request')
        previous={}
        for i,row in enumerate(rows):
            idx=str(i)
            node=nodes[idx]
            c=doc['candidates'][idx+'/'+node['selected']]
            check(row['index']==i and row['source_step_sha256']+'.json'==node['summary']
                  and row['detail_sha256']+'.json'==node['detail'] and c['completed']
                  and row['endpoint']=='path_objects/'+c['state'] and row['x_sha256']==c['x_sha256']
                  and row['d_sha256']==c['d_sha256'] and (i==0 or row['source_predecessor']==rows[i-1]['endpoint']),
                  'Different accepted incoming state '+idx)
            previous[idx]=node
        reg.update(previous_nodes=previous,accepted_count=len(nodes),pointer_sha256=digest(pointer),
                   physical_model=doc['physical_model'],producer_output_bytes=sum(m.file_size for m in z.infolist()))
    if nested:
        plan['parent']=dict(last_accepted_index=len(nodes)-1,physical_model=reg['physical_model'],zip_bytes=reg['archive_bytes'])
        plan['parent_producer']=sha
        plan['producer_output_bytes']=reg['producer_output_bytes']
    args.out.mkdir(parents=True,exist_ok=True)
    path=args.out/'resolved_223_original_chronological_registration.json'
    path.write_text(json.dumps(plan,indent=2,allow_nan=False)+'\n')
    resolved=digest(path.read_bytes())
    setattr(args,key,path)
    setattr(args,key+'_sha256',resolved)
    if not nested:
        return getattr(worker,method)(args)
    # The H6 profile selector builds its child command from the current argv.
    before=sys.argv[:]
    try:
        sys.argv[sys.argv.index(option)+1]=str(path)
        sys.argv[sys.argv.index(option+'-sha256')+1]=resolved
        return getattr(worker,method)(args)
    finally:
        sys.argv[:]=before


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parents=parser.add_mutually_exclusive_group(required=True)
    for name in ('plan','resume'):
        parents.add_argument('--'+name,type=Path)
        parser.add_argument('--'+name+'-sha256')
    parser.add_argument('--registration',type=Path)
    parser.add_argument('--registration-sha256')
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        issue=dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:])
        (args.out/'failure_original_archive.json').write_text(json.dumps(issue,indent=2)+'\n')
        raise
