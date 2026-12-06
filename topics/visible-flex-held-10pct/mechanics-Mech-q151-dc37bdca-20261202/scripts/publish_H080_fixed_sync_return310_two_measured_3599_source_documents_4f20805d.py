"""Publish the two original small numerical JSONs from the completed 3599-coordinate readback."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H080_fixed_sync_return310_actual_3599_field_and_adjacent_surfaces_4f20805d as reader


def main(a):
    raw_plan=a.plan.read_bytes()
    reader.require(sha256(raw_plan).hexdigest()==a.plan_sha256,'Different readback request')
    p=json.loads(raw_plan)
    physical=json.loads(reader.signed(p['original_registration']).read_bytes())
    job=json.loads(reader.signed(p['original_job']).read_bytes())
    require=reader.require
    arc=p['archive']
    require(job['script']==Path(reader.__file__).name and p['original_registration'][1] in job['args'] and
            arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
            p['members']==[reader.REPORT,'actual_3599_field_and_source_members.json'] and arc['archive_bytes']<100000,
            'Different original 3599 readback')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'published.zip'
        reader.archive_download(arc,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Duplicate scientific member')
            raw={name:z.read(name) for name in p['members']}
    report,proof=(json.loads(raw[name]) for name in p['members'])
    original_raw=raw[reader.REPORT]
    require(all(0<len(b)<100000 for b in raw.values()) and proof['archive']==physical['archive'] and
            proof['signed_members'][reader.REPORT]==dict(bytes=len(original_raw),sha256=sha256(original_raw).hexdigest())
            and report['stage']==proof['stage'] and report['source']==proof['source'] and
            report['allowed_dimensions']==[3596,3599] and report['physical_dimensions']==[3603,3606] and
            proof['new_source_integrations']==proof['new_equilibria']==0,'Different original physical comparison')
    for name,value in raw.items():
        (a.out/name).write_bytes(value)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);main(ap.parse_args())
