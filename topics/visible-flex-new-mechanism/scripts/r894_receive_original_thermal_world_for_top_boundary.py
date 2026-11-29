"""Receive the actual R892 cap and verify the five entire ordered native expense ledgers."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

from completed_artifact_prefetch_20261128 import receive,require
from r885_complete_named_scientific_operands import aid,put,raw,sha,unpack
from r891_separator_support_and_whole_radial_target import SUPPORT
from r892_two_free_material_maps_and_all_traces import labels
from r892_complete_cap_material_and_heat_observations import address


ROOT=Path('r894-top-paid-state')
TOPIC=Path('topics/visible-flex-new-mechanism')
SOURCE=dict(run_id=46280652383,job_id=141401818889,head_sha='1b84f34d50b91068d8c8acfa658dedbc9cced963',
            expected_conclusion='success',naturally_completed_at='2026-11-29T15:54:22Z',
            artifact_id=15317584103,artifact_bytes=2522370342,
            artifact_sha256='b69abe9cd762ee1a15612c1a9171cd6ba88cdc3b416068b9667b8b7c2dd092ee')
OLD=TOPIC/'computations/request-r892-whole-thermal-shell-and-frozen-three-component-material-20261129.json'
NATIVE=TOPIC/'computations/r892-actual69-complete-three-metric-and-thermal-world-return-20261129.json'


def unique(names,suffix):
    hits=[n for n in names if n==suffix or n.endswith('/'+suffix)]
    if len(hits)!=1:raise ValueError('expected one complete native '+suffix)
    return hits[0]


def audit(z,spec,folder):
    names=z.namelist()
    if len(names)!=len(set(names)):raise ValueError('duplicate original archive paths')
    parts={k:z.read(unique(names,k)) for k in ('final.json','checkpoint.json','cost.jsonl')}
    full=json.loads(parts['final.json']);st=json.loads(parts['checkpoint.json'])
    require(full['identity']==spec['identity'] and full['current']['q']==st['q'],'different final or saved q')
    if spec['kind'] in ('r891','r892'):
        require(st['q']==full['current']['q'] and st['labels']==full['current']['labels'],
                'different complete spatial coordinate order')
    if spec['kind']=='r892':require(full['current']==st,'different complete R892 checkpoint')
    fees=[json.loads(line) for line in parts['cost.jsonl'].splitlines()]
    units={Path(n).stem:n for n in names if Path(n).parent.name=='units' and n.endswith('.npz')}
    ids={row[0] for row in fees}
    require(len(fees)==len(ids)==len(units)==spec['new_units'] and set(units)==ids and
            full['new_units']==len(fees) and sum(row[2] for row in fees)==full['exclusive_scientific_ns']==spec['exclusive_ns'],
            'charged scientific units differ in '+spec['kind'])
    for name,data in parts.items():(folder/(spec['kind']+'-'+name)).write_bytes(data)
    return st,full,fees,units,dict(source=spec,units=len(fees),exclusive_ns=spec['exclusive_ns'],
               documents={k:dict(bytes=len(v),sha256=sha(v)) for k,v in parts.items()})


def receive_all():
    source_request=OLD.read_bytes();published=NATIVE.read_bytes()
    require(len(source_request)==20363 and sha(source_request)=='cda137a6805b78bdb1894ad1b60ca3441c849ca8088e5254a8849a5ecbcf5306'
            and len(published)==12799 and sha(published)=='151ae0ae7399dc7a3d99c35121d8e35148c3dce3167ad68eba8f74bd3bb0f8b3',
            'different R892 actual source request or published endpoint')
    req=json.loads(source_request);term=json.loads(published)
    source=dict(kind='r892',identity=term['identity'],new_units=1184,exclusive_ns=75688461410,
                size=SOURCE['artifact_bytes'],sha256=SOURCE['artifact_sha256'])
    cfgpath=Path(req['common_parameters']['config'])
    require(sha(cfgpath.read_bytes())==req['source_sha256'][str(cfgpath)] and len(req['source_sha256'])==69,
            'different original R892 scientific input')
    cfg=json.loads(cfgpath.read_bytes())
    scope=req['scope']
    table={p['kind']:p for p in [source,scope['r891_complete'],scope['r890_complete'],*scope['originals']]}
    parents={'r892':['r891'],'r891':['r890'],'r890':['r885','r888'],'r885':[],'r888':[]}
    out=ROOT/'originals';out.mkdir(parents=True,exist_ok=True)
    whole=out/'r892.zip';transport=receive(SOURCE,whole);put(out/'official-whole-receipt.json',transport)
    reports={};coords={}
    with TemporaryDirectory(dir=out.parent) as temp:
        def visit(tag,path):
            spec=table[tag]
            with ZipFile(path) as z:
                st,full,fees,units,receipt=audit(z,spec,out)
                reports[tag]=receipt
                if tag in ('r891','r892'):
                    qq=np.asarray(st['q'],dtype='<f8');ls=[tuple(l) for l in st['labels']]
                    require(len(ls)==len(qq)==len(set(ls)),'ambiguous complete scientific control vector')
                    coords[tag]=(ls,qq)
                if tag=='r892':
                    short=dict(full);short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','mesh')}
                    require(raw(short)+b'\n'==published and st['selected']=='thermal_on_actual_R891' and not st['accepted']
                            and st['frozen'] is None and len(st['q'])==35,'different original thermal world or printed projection')
                    parent=st['parent']['original_controls']
                    retained=address(ls,qq)
                    matching=[]
                    for tok,kind,ns,err in fees:
                        if kind!='entire_physical_operator_full_QR_and_singular_spectrum' or err:continue
                        with np.load(io.BytesIO(z.read(units[tok])),allow_pickle=False) as f:
                            m=json.loads(f['meta'].tobytes())
                            require(sha(raw([full['identity'],kind,m['key']]))==m['id']==tok and
                                    m['identity']==full['identity'] and m['kind']==kind and m['scientific_ns']==ns,
                                    'stored QR object did not match its native fee')
                            if m['key'][0]==retained:
                                require(m['value']['complete_labels']==st['labels'],'actual operator order differs')
                                matching.append(tok)
                    require(len(matching)==1,'could not identify one paid complete operator for this q')
                    receipt.update(old_original_controls=parent,source_ordered_full_operator=matching[0],
                                   selected=st['selected'],material_frozen=False,level=st['level'])
                for other in parents[tag]:
                    spec1=table[other];member=unique(z.namelist(),'originals/'+other+'.zip')
                    inherited=json.loads(z.read(unique(z.namelist(),'originals/'+other+'-receipt.json')))
                    require(inherited['pins']==spec1,'different completed predecessor record '+other)
                    f=Path(temp)/(other+'.zip');digest=hashlib.sha256()
                    with z.open(member) as stream,f.open('xb') as dest:
                        for data in iter(lambda:stream.read(4<<20),b''):
                            dest.write(data);digest.update(data)
                    require(f.stat().st_size==spec1['size'] and digest.hexdigest()==spec1['sha256'],
                            'different actual nested complete archive '+other)
                    visit(other,f);f.unlink()
        visit('r892',whole)
    ls,q=coords['r892'];base,bq=coords['r891']
    require(reports['r892']['old_original_controls']==[list(map(list,base)),aid(bq)],
            'R892 source did not retain this entire R891 state')
    lookup=dict(zip(base,bq,strict=True))
    expected=labels(*cfg['levels'][reports['r892']['level']])
    expected+= [k for k,v in lookup.items() if k[0] in SUPPORT and v and k not in expected]
    require(ls==expected,'recorded chosen space differs from the actual R892 label generator')
    state=dict(actual_request=sha(source_request),actual_r892_q=aid(q),actual_r891_q=aid(bq),reports=reports,
               scope='entire official cap, all five complete archive ledgers, and actual spatial controls',
               old_physical_units_recomputed=0)
    put(out/'five-complete-sources.json',state)
    return state


if __name__=='__main__':receive_all()
