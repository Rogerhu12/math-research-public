"""Recover the completed physical readback of the H010 5-degree field from its original ZIP."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


def registered(pair):
    return json.loads(source.original(source.BASE/pair[0], pair[1]))


def recover(reg, out, grid):
    producer = registered(reg['producer_request'])
    job = registered(reg['original_job'])
    source.original(source.BASE/reg['producer_entry'][0],reg['producer_entry'][1])
    source.require(job['name']==reg['case'] and reg['producer_request'][1] in job['args'] and
                   Path(reg['producer_entry'][0]).name==job['script'] and producer['field']['iteration']==225,
                   'Different original 5 degree readback')
    out.mkdir(parents=True,exist_ok=True)
    grid.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=grid) as folder:
        path = Path(folder)/'original.zip'
        source.archive_download(reg,path)
        with ZipFile(path) as z:
            source.require(len(z.namelist())==len(set(z.namelist())), 'Duplicate source archive members')
            output = {}
            for name in ('coordinate_replay.json','first_phase_chord_result.json','incomplete.json'):
                if name in z.namelist():
                    raw = z.read(name)
                    document = json.loads(raw)
                    output[name] = dict(bytes=len(raw), sha256=source.digest(raw), value=document, raw=raw)
            source.require(output,'Original output has no recoverable readback')
    measurements = output.get('first_phase_chord_result.json')
    public = {k: dict(bytes=v['bytes'],sha256=v['sha256']) for k,v in output.items()}
    record = dict(run_id=reg['run_id'],job_id=reg['job_id'],case=reg['case'],source=reg['source_commit'],
                  archive_id=reg['archive_id'],original_zip_sha256=reg['archive_sha256'],members=public,
                  stationary=None,source_result_available=bool(measurements),source_blocks_integrated=0)
    if measurements:
        value = measurements['value']
        source.require(value['field']==producer['field'] and value['contract']==producer['contract'] and
                       value['original_producer']==producer['producer'] and value['h_mm']==.1 and value['degree']==5 and
                       value['physical_dimension']==3010 and value['allowed']==3003 and
                       value['coordinate_replay']==output['coordinate_replay.json']['value'] and
                       value['field_iterations_added']==value['natural_integrals_added']==value['material_source_blocks_integrated']==0,
                       'Different field, linear constraints or source replay')
        source.require(set(value['source'])=={'G3','G5_256'} and
                       value['both_sources_stationary']==all(v['both_projections_and_controls_pass'] for v in value['source'].values()),
                       'Different stationarity result')
        record['stationary'] = value['both_sources_stationary']
        record['field_sha256'] = value['field']['x_sha256']
        record['source_projected_inf'] = {k:v['projected_inf'] for k,v in value['source'].items()}
    for name,item in output.items():
        (out/name).write_bytes(item['raw'])
    source.save(out/'original_readback_members.json',record)
    print(json.dumps(record,separators=(',',':'),allow_nan=False), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    plan = registered([args.registration,args.sha256])
    previous = registered(plan['two_archives_job'])
    source.original(source.BASE/plan['two_archives_entry'][0],plan['two_archives_entry'][1])
    source.require(previous['script']==Path(plan['two_archives_entry'][0]).name, 'Different independent archive readers')
    try:
        recover(plan['completed_readback'],args.out/'H010_first_phase_225',args.grid_dir)
    finally:
        previous_args = [str(args.grid_dir) if v=='{grid}' else str(args.out) if v=='{out}' else v
                         for v in previous['args']]
        subprocess.run([sys.executable,str(source.BASE/plan['two_archives_entry'][0]),*previous_args],
                       cwd=source.BASE,check=True)


if __name__=='__main__':
    main()
