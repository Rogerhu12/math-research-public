"""Publish the two original fine-history tables from the completed archived readback."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H010_H080_actual_fine_free_phase_prefixes_4f20805d as previous

source, require=previous.source,previous.require


def run(a,p):
    read=lambda spec:source.archive.original(previous.BASE/spec[0],spec[1])
    require(hashlib.sha256(Path(previous.__file__).read_bytes()).hexdigest()==p['producer_entry'][1],
            'Different fine-history reader')
    original_plan=json.loads(read(p['producer_request']))
    job=json.loads(read(p['producer_job']))
    require(job['name']==p['case'] and p['producer_request'][1] in job['args'] and
            job['script']==Path(p['producer_entry'][0]).name,'Different fine-history job')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    audit={}
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original-short-read.zip'
        source.archive.archive_download(p,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Repeated readback member')
            def get(name):
                raw=z.read(name)
                spec=dict(member=name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
                audit[name]=spec
                return raw
            def emit(name,raw):
                destination=a.out/name
                destination.parent.mkdir(parents=True,exist_ok=True)
                destination.write_bytes(raw)
            summary_bytes=get('actual_two_wall_fine_histories.json')
            summary=json.loads(summary_bytes)
            require(set(summary)=={q['label'] for q in original_plan['cases']},
                    'The combined previous reader did not finish both cases')
            for case in original_plan['cases']:
                label=case['label']
                filename=label+'/actual_fine_history.json'
                raw=get(filename)
                record=json.loads(raw)
                head=summary[label]
                count=record['accepted_points']
                require(audit[filename]['sha256']==head['source_sha256'] and
                        (record['archive_id'],record['archive_sha256'],record['h_mm'],record['required_points'])==
                        (case['archive_id'],case['archive_sha256'],case['h_mm'],145) and
                        record['actual_terminal']==head['actual_terminal'] and count==head['accepted_points'] and
                        record['cycle_complete']==head['complete']==(count==145) and 0<=count<=145,
                        'Different realized prefix or original source')
                emit(filename,raw)
                if not count:
                    continue
                dataset=label+'/original_phase_history.csv'
                text=get(dataset)
                require(record['evidence']['phase_history.csv']['sha256']==audit[dataset]['sha256'],
                        'Different original fine-history CSV')
                rows=previous.table(text)
                previous.check_rows(rows,previous.schedule(2.5),72)
                require(len(rows)==count and record['actual_terminal']['index']==count-1 and
                        record['actual_terminal']['degree']==float(rows[-1]['degree']),
                        'Different actual terminal angle')
                if count>1:
                    fields=label+'/accepted_field_sources.csv'
                    entries=list(csv.DictReader(io.StringIO(get(fields).decode())))
                    require(len(entries)==count-1 and all(int(row['index'])==i and
                            row['parent']==('' if i==1 else entries[i-2]['document']) and
                            row['document']==rows[i]['document_sha256'] and
                            all(len(row[k])==64 for k in ('x','field_npz','G3','G5','node','document'))
                            for i,row in enumerate(entries,1)), 'Different source table for the realized fields')
                for group in record['comparisons']:
                    comparison=get(label+'/'+group+'.csv')
                    lines=list(csv.DictReader(io.StringIO(comparison.decode())))
                    require(len(lines)==sum(v['compared'] for v in record['comparisons'][group].values()),
                            'Different number of original quantitative comparisons')
                emit(dataset,text)
            emit('actual_two_wall_fine_histories.json',summary_bytes)
    source.archive.save(a.out/'signed_short_read_member_receipt.json',dict(
        archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],members=audit))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--registration',type=Path,required=True)
    ap.add_argument('--sha256',required=True)
    ap.add_argument('--grid-dir',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    run(args,json.loads(source.archive.original(args.registration,args.sha256)))
