"""Read the three archived chronological grip paths and the independent 80-degree source state."""
import argparse
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as older
import read_H060_fixed_free_4197_material_faces_and_source_cursor_from_265_4f20805d as source80

require=older.require
CASES={
    'H020_soft_sync':(.2,'compliant','synchronous','compliant-sync',632,2,128,17),
    'H060_soft_sync':(.6,'compliant','synchronous','H060-compliant-sync',632,2,128,23),
    'H080_fixed_free':(.8,'fixed','free_yaw','H080-fixed-free',633,0,256,14),
}


def ancestry(cfg,reg,source,model,nodes,directory):
    key=cfg['key']
    h,waist,lower,fixture,allowed,springs,penalty,first=CASES[key]
    require(source['accepted_count']==first and source['physical_model']==model and model['fixture']==fixture and
            source['allowed_shell']==allowed and model['spring_coordinates']==springs,'Different original grip model')
    if key=='H020_soft_sync':
        require(model['h_mm']==h and model['shell']==639 and model['contact']==[96,3072,penalty] and
                reg['initial_finger_travel_mm']==[0,0] and reg['target_index']==144,'Different H020 synchronous grip')
    else:
        require(model['shape_dimension']==639 and model['allowed_shell']==allowed and model['pad']==[96,3072,penalty,1]
                and reg.get('initial_fixed_gap_travels_mm',reg.get('initial_spring_travel_mm'))==[0,0],
                'Different actual H060 or H080 grip')
    path=directory/'earlier_measured_path.zip'
    older.source.archive.archive_download(source,path)
    try:
        with ZipFile(path) as before:
            hist,ref=older.checked.recorded(before,'source_path_progress.json')
            prev=hist['nodes']
            require(ref['sha256']==source['pointer_sha256'] and hist['physical_model']==model and
                    hist['request_sha256']==cfg['registration'][1] and
                    sorted(map(int,prev))==list(range(first)) and all(nodes.get(k)==v for k,v in prev.items()),
                    'Different previously accepted physical history')
            selected=hist['candidates'][str(first-1)+'/'+prev[str(first-1)]['selected']]
            require('path_objects/'+selected['state']==source['last_accepted_endpoint'] and
                    set(source['unfinished_candidates'])=={k for k,v in hist['candidates'].items() if v['index']==first}
                    and all(all(hist['candidates'][k].get(n)==v for n,v in c.items())
                            for k,c in source['unfinished_candidates'].items()),
                    'Different previously received endpoint or same-control candidates')
    finally:
        path.unlink(missing_ok=True)
    return first,dict(archive_id=source['archive_id'],archive_sha256=source['archive_sha256'],
                      pointer=ref,prior_count=first,last_endpoint=source['last_accepted_endpoint'])


def paths(a):
    src=inspect.getsource(older.originals)
    begin="    if key=='H020_soft_sync':"
    end='    require(first<=incoming_count<=count,'
    selected='    for i in sorted(selected):'
    require(all(src.count(k)==1 for k in (begin,end,selected)),'Changed chronological reader')
    src=src[:src.index(begin)]+'    incoming_count,incoming_reference=ancestry(cfg,reg,resume,model,nodes,folder.parent)\n'+src[src.index(end):]
    # Include any actual physical response saved in the new part of the path as well as the extrema.
    src=src.replace(selected,'    selected.update(range(first,count))\n'+selected)
    env=dict(older.originals.__globals__,CASES=CASES,ancestry=ancestry)
    exec(compile(src,str(Path(__file__).resolve())+'::actual_266','exec'),env)
    p=older.previous.signed([str(a.plan),a.plan_sha256])
    require(all(older.source.checksum((older.previous.BASE/k).read_bytes())==v for k,v in p['operators'].items()),
            'Different chronological archive readers')
    baseline=older.previous.signed(p['published_loads'])
    jobs=[older.previous.signed(case['producer_job']) for case in p['cases']]
    require(len(jobs)==3 and {c['key'] for c in p['cases']}==set(CASES),'Different three measured grips')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    found={};errors={}
    with patch.object(older,'CASES',CASES),patch.object(older,'originals',env['originals']):
        for case in p['cases']:
            k=case['key'];s=case['archive']
            require(s['source_commit']==p['source_commit'] and
                s['archive_name']=='q151-extension-'+str(s['run_id'])+'-1-'+case['job'],'Different physical archive')
            try:
                with TemporaryDirectory(dir=a.grid_dir) as tmp:
                    found[k]=older.receive(case,jobs,baseline,a,Path(tmp))
                older.compact.compact(a.out/'measured_grip_counts_and_stops.json',found)
            except Exception as exc:
                import traceback
                errors[k]=dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-2200:])
    if errors:
        older.compact.compact(a.out/'unread_grip_archives.json',errors)
        raise RuntimeError('A grip archive could not be fully read')


def main(a):
    p=older.previous.signed([str(a.plan),a.plan_sha256])
    require(older.source.checksum(Path(source80.__file__).read_bytes())==p['source80_reader'],
            'Different 80-degree original source reader')
    # Preserve independent outcomes even when one archive has a schema or transport error.
    failed=[]
    for name,read in [('H060_fixed80',lambda:source80.run(SimpleNamespace(out=a.out/'H060_fixed80',grid_dir=a.grid_dir),p['source80'])),
                       ('three_paths',lambda:paths(a))]:
        try:read()
        except Exception as exc:
            import traceback
            failed.append(dict(part=name,type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-2200:]))
    if failed:
        a.out.mkdir(parents=True,exist_ok=True)
        older.compact.compact(a.out/'original_data_recovery_errors.json',failed)
        raise RuntimeError('An original archive could not be fully read')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
