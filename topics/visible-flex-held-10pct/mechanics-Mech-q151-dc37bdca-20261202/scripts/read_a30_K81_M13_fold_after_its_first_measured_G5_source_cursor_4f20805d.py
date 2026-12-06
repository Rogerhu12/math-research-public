"""Read the continued K81/M13 fold and its actual source, coordinate and predecessor records."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_measured_fold_and_native_frame_in_the_same_archive_4f20805d as prior


archive,signed,require=prior.archive,prior.signed,prior.require


def receive(a,p):
    job=signed.read_registered(p['resumed_job'])
    request=signed.read_registered(p['resumed_request'])
    original=signed.read_registered(request['physical_registration'])
    first=signed.read_registered(request['measured_report'])
    previous_native=signed.read_registered(request['native'])
    archive.original(signed.BASE/p['resumed_worker'][0],p['resumed_worker'][1])
    require(request['case']=='K81_M13' and Path(p['resumed_worker'][0]).name==job['script'] and
            p['resumed_request'][1] in job['args'] and request['contract']==first['contract'] and
            request['progress']['phase']=='full_section' and previous_native['complete'] and
            p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],
            'Different original material continuation')
    physical=signed.read_registered(original['producer_request'])
    original_job=signed.read_registered(original['producer_job'])
    archive.original(signed.BASE/original['producer_entry'][0],original['producer_entry'][1])
    entry=dict(original)
    for key in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','archive_name','source_commit'):
        entry[key]=p['archive'][key]
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        src=Path(folder)/'original_source.zip'
        archive.archive_download(p['archive'],src)
        with ZipFile(src) as z:
            names=set(z.namelist())
            require(len(names)==len(z.infolist()),'Duplicate original source member')
            stops={name:json.loads(z.read(name)) for name in
                   ('incomplete.json','failure_small.json','physical_stop.json') if name in names}
            marker='actual_original_material_continuation.json'
            if marker not in names:
                return dict(stops=stops,source=p['archive'],stage='initial source restoration not recorded')
            raw=z.read(marker)
            start=json.loads(raw)
            require(start['source']==original and start['physical_contract']==request['contract'] and
                    start['starting_source']==request['progress'] and start['original_report']==request['measured_report']
                    and start['restored_material_members']>0,'Different initial K81 parent or source coverage')
            result=prior.collector()(z,physical,entry,original_job)
            require(result['contract']==request['contract'] and result['M']==13 and result['K']==81
                    and result['degree']==30 and result['fixed_C_S']==6592,'Different continued fold space')
            if result['trials']:
                expected=request['progress']['parent']
                require(any(row['order']==3 and row['npz_sha256']==expected['state_sha256'] and
                            row['x_sha256']==expected['x_sha256'] and row['h_mm']==expected['incoming_h_mm'] and
                            row['C_mm']==expected['C_mm'] for row in result['trials']),
                        'The resumed G5 source has a different measured G3 predecessor')
            result['existing_native_frame']=request['native']
            result['restoration']=dict(member=marker,sha256=hashlib.sha256(raw).hexdigest(),details=start)
            result['original_stops']=stops
    for key in ('source_cursors','initial_sections','trials','measured_centers'):
        rows=result.pop(key)
        if isinstance(rows,list):
            rows={str(i+1).zfill(2):row for i,row in enumerate(rows)}
        folder=a.out/key
        folder.mkdir(exist_ok=True)
        files={}
        for label,data in rows.items():
            path=folder/(label.replace('/','_')+'.json')
            archive.save(path,data)
            detail=path.read_bytes()
            files[label]=dict(member=path.relative_to(a.out).as_posix(),bytes=len(detail),
                              sha256=hashlib.sha256(detail).hexdigest())
        result[key]=files
    return result


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    args=cli.parse_args()
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    result=receive(args,signed.read_registered([str(args.request),args.request_sha]))
    archive.save(args.out/'actual_K81_M13_fold_after_original_G5_source.json',result)
