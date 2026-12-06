"""Read the actual affine M11 branch states, source cursors and any connected root pair at 60 degrees."""
import hashlib
import inspect
import io
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as common

archive,require=common.original,common.require


def collector(chord):
    require(hashlib.sha256(Path(common.__file__).read_bytes()).hexdigest()=='906ef128d9495501d4bfa20ffe83ff9ecb7f222a2e8a543b7704970f7ffe5857',
            'Changed original archive state reader')
    def affine_state(z,row,order,C,p):
        m=archive.read_state(z,row,order,C,p)
        with np.load(io.BytesIO(z.read(row['state'])),allow_pickle=False) as data:
            require(data['x'][-1]==chord,'Different affine chord at this measured endpoint')
        return m
    body=inspect.getsource(common.collect).replace('M11','M9').replace('M13','M11')
    edits=[
        ("physical['work_receipt']","physical['added_work']",2),
        ("report_name = 'connected_M11_pair.json'","report_name = 'a60_actual_affine_connected_M11_pair.json'",1),
        ("r['actual_source']","r['measured_work']",1),
        ("r['measured_M9_pair']","r['original_pair']",1),
        ("work['common_M9_middle_G5']","work['common_M9_middle']",1),
        ("r['angle_deg'] == p['degree'] == 90","r['angle_deg'] == p['degree'] == 60 and (r['K'],r['M'])==(65,11) and r['affine_chord']==chord",1),
        ("work['actual_natural_reference']","work['coordinate_contract']['natural_sha256']",1),
        ("m['angle_deg'] == 90","m['angle_deg'] == 60",1),
        ("m['M'] == 13","m['M'] == 11",2),
        ("5304","4525",2),
        ("5296","4516",3),
        ("v['M11_saddle_minus_well']","v['M11_saddle_minus_minimum']",1),
        ("v['retained_M9_barrier_J']","v['original_M9_barrier_J']",1),
        ("v['endpoint_responses'][role]","v['endpoint_responses'][old]",1),
    ]
    for old,new,count in edits:
        require(body.count(old)==count,'Different actual source-reader interface '+old)
        body=body.replace(old,new)
    scope=dict(common.collect.__globals__,chord=chord,original=SimpleNamespace(read_state=affine_state))
    exec(compile(body,__file__+'::affine_M11','exec'),scope)
    return scope['collect']


def run(a,p):
    job=common.read_registered(p['producer_job'])
    archive.original(common.BASE/p['producer_entry'][0],p['producer_entry'][1])
    physics=common.read_registered(p['producer_request'])
    formal=common.read_registered(physics['added_work'])
    request=common.read_registered(physics['work_request'])
    pair=common.read_registered(request['pair'])['a60_affine']
    chord=pair['affine_chord_coordinate']
    require((p['old_native_columns'],p['added_columns'],p['fixed_section_dimension'])==(3745,780,4516)
            and physics['h_mm']==p['h_mm']==formal['h_mm']==pair['h_mm'] and formal['native_h_mm']==.028
            and formal['physical']==4525 and formal['fixed_CS']==4516 and formal['old_physical']==3745
            and (physics['angle_deg'],physics['K'])==(60,65) and p['degree']==formal['angle_deg']==pair['degree']==60
            and formal['affine_chord_coordinate']==chord and formal['common_M9_middle']==pair['common_middle_G5'],
            'Different source wall, retained affine section, or neighboring angular space')
    collect=collector(chord)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original60.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            result=collect(z,p,job,physics,formal,pair)
    result['affine_chord_coordinate']=chord
    result['degree']=60
    result['scope']='The terminal affine coefficient is fixed throughout this displacement-space and wall comparison.'
    groups={}
    for kind in ('source_cursors','latest_states'):
        for name,entry in result.pop(kind,{}).items():
            groups.setdefault(Path(name).parts[1],{}).setdefault(kind,{})[name]=entry
    result['source_records']={}
    for node,entry in sorted(groups.items()):
        where=a.out/'M11_original_sections'
        where.mkdir(exist_ok=True)
        path=where/(node+'.json')
        archive.save(path,entry)
        result['source_records'][node]=dict(member=str(path.relative_to(a.out)),bytes=path.stat().st_size,
                                            sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    archive.save(a.out/'actual_a60_M11_affine_pair_and_source_cursors.json',result)
    return result

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args=parser.parse_args()
    request=common.read_registered([str(args.request),args.request_sha])
    run(args,request)
