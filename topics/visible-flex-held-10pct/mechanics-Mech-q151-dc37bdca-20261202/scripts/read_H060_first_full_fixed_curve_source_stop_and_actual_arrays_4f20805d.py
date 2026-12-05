"""Read the numerical stop and original partial source arrays from the 30-degree fixed-C calculation."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


def member(z,name):
    raw=z.read(name)
    return raw,dict(bytes=len(raw),sha256=source.digest(raw))


def collect(z,p,plan):
    names=set(z.namelist())
    source.require(len(names)==len(z.namelist()),'Duplicate case archive member')
    failures={}
    supplied={}
    groups={}
    actual={}
    for name in sorted(names):
        if name.endswith('/') or name.count('/')>4:
            continue
        if (Path(name).name.startswith(('incomplete','failure')) and name.endswith('.json')):
            raw,spec=member(z,name)
            data=json.loads(raw)
            failures[name]=dict(**spec,record=data)
        if name in ('curve_identity.json','H060_30_full_fixed_curve_adjacent_material.json',
                    'original_predictor_support.json','explicit_native_coordinate_frame.json','archived_frame_replay.json'):
            raw,spec=member(z,name)
            data=json.loads(raw)
            spec['keys']=list(data)
            if name=='curve_identity.json':
                inp=data['inputs']
                source.require(inp['h_mm']==.6 and inp['degree']==30 and inp['plan']==p['physical_plan'][1] and
                               (inp['physical'],inp['fixed_directions'])==(3009,3001),'Different material control field')
                spec.update(contract=data['contract'],original_fields=inp['original_fields'])
            elif name.startswith('H060_30_'):
                source.require(data['degree']==30 and data['h_mm']==.6 and data['input_count']==25,'Different original fixed controls')
                spec.update(contract=data['contract'],pending=data['pending'],measured=list(data['results']))
            supplied[name]=spec
        if re.fullmatch(r'embedded_sources/G[35]_(cursor|received)\.json',name):
            raw,spec=member(z,name)
            groups[name]=dict(**spec,record=json.loads(raw))
        if re.fullmatch(r'embedded_sources/G[35]\.npz',name):
            raw,spec=member(z,name)
            with np.load(BytesIO(raw),allow_pickle=False) as f:
                count=int(f['done'])
                contract=str(f['contract'])
                arrays={k:dict(shape=list(f[k].shape),sha256=source.digest(np.ascontiguousarray(f[k]).tobytes()))
                        for k in f.files if k not in ('done','contract')}
            total=328 if 'G3' in name else 556
            source.require(0<=count<=total and len(contract)==64,'Incomplete accumulator identity')
            groups[name]=dict(**spec,contract=contract,done=count,total=total,arrays=arrays)
        if re.fullmatch(r'fields/i[0-9]{2}/(progress|result)\.json',name):
            raw,spec=member(z,name)
            data=json.loads(raw)
            deg=int(name.split('/')[1][1:])
            source.require(deg in plan['priority'],'Unknown material control sequence')
            doc={k:data[k] for k in ('contract','iteration','field','source_G3_status','source_stationarity_pass') if k in data}
            if 'field' in doc:
                f=doc['field'];raw_field,packet=member(z,f['member'])
                source.require(packet['sha256']==f['npz_sha256'],'Different saved coefficient field')
                with np.load(BytesIO(raw_field),allow_pickle=False) as state:
                    x=state['x']
                    source.require(x.shape==(3009,) and source.digest(np.ascontiguousarray(x).tobytes())==f['x_sha256'],
                                   'Different saved joined-coordinate field')
            actual[name]=dict(**spec,measured=doc)
    source.require(failures or actual or groups,'The original archive contains no recognized numerical state or stop')
    return dict(source=p['archive'],controls=dict(h_mm=.6,degree=30,positive_or_full_fixed_controls=plan['priority']),
        original_stop=failures,completed_setup=supplied,source_cursors=groups,field_records=actual,
        archive_member_count=len(names),top_level=sorted({key.split('/')[0] for key in names}),
        material_integrations_in_this_read=0)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    p=json.loads(source.original(source.BASE/a.registration,a.sha256))
    plan=json.loads(source.original(source.BASE/p['physical_plan'][0],p['physical_plan'][1]))
    job=json.loads(source.original(source.BASE/p['original_job'][0],p['original_job'][1]))
    source.require(job['name']==p['archive']['case'] and job['script']==Path(p['physical_entry'][0]).name and
                   p['physical_plan'][1] in job['args'] and plan['degree']==30 and plan['h_mm']==.6,
                   'Different original fixed-amplitude request')
    for name,checksum in [p['physical_entry'],*p['readers']]:
        source.original(source.BASE/name,checksum)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'fields.zip'
        source.archive_download(p['archive'],path)
        with ZipFile(path) as archive:
            result=collect(archive,p,plan)
    source.save(a.out/'actual_H060_fixed30_original_stop_and_source_cursors.json',result)
    print(json.dumps(dict(failure=list(result['original_stop']),cursors=list(result['source_cursors']),
                          measured=list(result['field_records']))),flush=True)


if __name__=='__main__':
    main()
