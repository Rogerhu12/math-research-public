"""Receive the verified well from the completed numerical reader and check publication references."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

def receive(a):
    import read_a30_K81_M13_minimum_after_resuming_its_second_material_section_4f20805d as old
    p=old.signed([str(a.request),a.request_sha])
    old.archive.original(old.prior.common.BASE/p['reader'][0],p['reader'][1])
    reg=old.signed(p['reader_plan'])
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original.zip'
        old.archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            target=p['member']
            old.require(z.namelist().count(target)==1 and z.getinfo(target).file_size<100000,'Different numerical member')
            raw=z.read(target)
    d=json.loads(raw)
    old.require(d['archive']==reg['archive'] and d['producer_request']==reg['producer_request'] and
                (d['degree'],d['h_mm'],d['K'],d['M'],d['role'],d['accepted_pair'])==(30,.00365,81,13,'minimum',None),
                'Different minimum calculation')
    s={k:d[k] for k in 'degree h_mm K M role contract common_negative stage accepted_pair original_stops'.split()}
    s.update(reader_archive=p['archive'],physical_archive=d['archive'],member=target,bytes=len(raw),
             sha256=hashlib.sha256(raw).hexdigest(),accepted_minimum=None,minimum_stage=d.get('minimum_stage'))
    root=d['accepted_minimum']
    if root is not None:
        s['accepted_minimum']={k:root[k] for k in 'parent C_mm G5_state force_interval_N slope_interval_N_per_mm sign_bracket_mm by_rule'.split()}
    else:
        s['latest_measured_fixed_section']=d.get('latest_measured_fixed_section')
        for tag,step in d.get('latest_minimum_progress',{}).items():
            field=step['field']
            cursor={k:field[k] for k in ('C_mm','x_sha256','checkpoint_sha256','status')}
            s.setdefault('source_cursors',{})[tag]=dict(cursor,index=step['full_section'])
    return s


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('request','grid-dir','out'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args()
    a.out.mkdir(exist_ok=True,parents=True)
    def save(name,obj):
        (a.out/(name+'.json')).write_text(json.dumps(obj,allow_nan=False,separators=(',',':'))+'\n')
    try:
        a.grid_dir.mkdir(exist_ok=True,parents=True)
        save('a30_M13_minimum_at_00365',receive(a))
    except Exception as exc:
        save('minimum_read_stop',dict(type=type(exc).__name__,error=str(exc)))
    try:
        from inspect_completed_free_phase_registration_references_4f20805d import check
        check(a.out,'inspect_fifty_unchanged_publications_and_ten_empty_runtime_captures_4f20805d',
              'b4098f2e96ac021083564696cf7bdf5ec67ab08db91b51921f7734e84868a20c',publication=True)
    except Exception as exc:
        save('publication_audit_stop',dict(type=type(exc).__name__,error=str(exc)))
