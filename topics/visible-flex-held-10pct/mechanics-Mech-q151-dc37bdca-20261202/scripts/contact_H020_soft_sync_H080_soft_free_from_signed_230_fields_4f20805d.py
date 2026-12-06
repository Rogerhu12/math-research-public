"""Restore each batch 230 compliant history at the last accepted field in its own archive."""
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import contact_H020_soft_sync_H080_soft_free_saved_current_material_after_220_4f20805d as history
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]
CASES={
    'compliant-sync':(.2,632,'contact-H020-soft-sync-measured-55-and-next-field-to-first-return'),
    'H080-compliant-free':(.8,633,'contact-H080-soft-free-measured-100-and-next-field-to-first-return'),
}


def main():
    require,digest=history.require,history.digest
    args=list(sys.argv)
    resume=args.index('--resume')+1
    sha=args.index('--resume-sha256')+1
    registration=args[args.index('--registration-sha256')+1]
    grid=Path(args[args.index('--grid-dir')+1])
    out=Path(args[args.index('--out')+1])
    data=Path(args[resume]).read_bytes()
    require(digest(data)==args[sha], 'Different receiving request')
    reg=json.loads(data)
    model=reg['physical_model']
    h,allowed,name=CASES[model['fixture']]
    require(model.get('h_mm',h)==h,'Different wall thickness')
    source=Path(history.__file__)
    require(digest(source.read_bytes())=='c95e2db594a5b4b522fe7f0f4a1443516cfa597c123e081b67532a33e3d49084' and
            digest(Path(transport.__file__).read_bytes())=='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491' and
            reg['producer_entry']==['scripts/'+source.name,digest(source.read_bytes())] and
            reg['source_commit']=='f3f13a141a5ef6e964c795845823e866e05bbe86' and reg['run_id']==47585025169 and
            reg['case']==name and model['allowed_shell']==allowed and model['spring_coordinates']==2 and
            model['source_rule']=='g5t512' and reg['zip_bytes']==reg['archive_bytes'] and
            'accepted_count' not in reg and 'pointer_sha256' not in reg,
            'Different original fixture, source or archive')
    filename,expected=reg['producer_request']
    parent_bytes=(BASE/filename).read_bytes()
    require(digest(parent_bytes)==expected,'Changed original numerical request')
    parent=json.loads(parent_bytes)
    grid.mkdir(parents=True,exist_ok=True)
    path=grid/('original_'+str(reg['archive_id'])+'.zip')
    if not path.is_file() or path.stat().st_size!=reg['archive_bytes'] or digest(path.read_bytes())!=reg['archive_sha256']:
        transport.archive_download(reg,path)
    require(path.stat().st_size==reg['archive_bytes'] and digest(path.read_bytes())==reg['archive_sha256'],
            'Changed official numerical ZIP')
    with ZipFile(path) as saved:
        require(len(saved.namelist())==len(set(saved.namelist())),'Duplicate archived member')
        raw=saved.read('source_path_progress.json')
        ptr=json.loads(raw)
        previous=reg['previous_nodes']
        nodes=ptr['nodes']
        require(ptr['schema']=='q151-held-source-path-progress-v1' and ptr['physical_model']==model==parent['physical_model']
                and ptr['request_sha256']==reg['source_registration_sha256']==registration
                and sorted(map(int,previous))==list(range(parent['accepted_count']))
                and sorted(map(int,nodes))==list(range(len(nodes))) and len(previous)<=len(nodes)<145
                and all(nodes.get(k)==v for k,v in previous.items()),'Different stationary parent chain or control')
        reg.update(accepted_count=len(nodes),pointer_sha256=digest(raw),physical_model=ptr['physical_model'],
                   producer_output_bytes=sum(i.file_size for i in saved.infolist()),original_archive_request_sha256=args[sha])
    out.mkdir(parents=True,exist_ok=True)
    resolved=out/'resolved_230_own_compliant_registration.json'
    resolved.write_text(json.dumps(reg,indent=2,allow_nan=False)+'\n')
    previous_args=sys.argv
    args[resume],args[sha]=str(resolved),digest(resolved.read_bytes())
    try:
        sys.argv=args
        return history.main()
    finally:
        sys.argv=previous_args


if __name__=='__main__':
    main()
