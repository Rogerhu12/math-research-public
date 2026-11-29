"""Verify the entire natural R861 or R864 geometry checkpoint, fee journal and state."""
import argparse
import ast
from collections import Counter
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import struct
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space

HEAD='6e2bf4d8b3406733dd5566c43ad07d5d7c087516'
TOP='topics/visible-flex-new-mechanism/computations/'
CASES={
 '861':(46253049242,141315397827,'2026-11-29T11:16:53Z',15307563636,701799022,
        'ed0aa607b62f94921a09917e66f1ae54d12d0b5a9aad76df84471c4809981bc3',
        'request-r861-frozen-Enneper-normal-geodesics-and-physical-shell-20261129.json',
        '3350bb81c67179072e5235157b87b85fcb0433007fb381581009d50652cb4e63',51,52170,1,
        '01b147e40a20b645167ea71938d76b014c67307d3fdb7e0d754074203a50dcc5',
        'bfd67588c27be5c3ea237facefd20ed5da29445ba2a9fa517bcbdb07e522b3fe',
        60335,'fea41df15965574b5d694581c364a044a24ab9278a77c8654afe3d820091a2a5'),
 '864':(46253049343,141315398043,'2026-11-29T11:16:07Z',15308177784,741020054,
        '2eb6b8bb54c66397e43fb136260836737536cca6024857fba6796f1e1526da28',
        'request-r864-actual-physical-harmonic-shell-20261129.json',
        '8117e92741aa1e21e0a8226daa13b8f2eaa258dabfea602b8cb4f25a22f94313',62,129203,5,
        '4aa44fc8dfcf39faf1723dfbe5b93822ca88e69dc625213ea48b5b05988fa90c',
        '7487e9ef7e088adc5b096d3d96b2a3cc6b7e11fb16922be1cce5299ec5e3903c',
        34622,'caaae859be1d3aab2b0f85e6cdb99237f90d3823e0dbb5b9954d08d55ed2c104')}
ROOTS=('input-identity.json','checkpoint.json','partial-readout.json','final.json','cost.jsonl')


def plain(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(b):return dict(bytes=len(b),sha256=sha(b))
def write(p,x):p.write_text(plain(x)+'\n',encoding='utf8')


def paths(z):
    seen=set();rows=[]
    for i in z.infolist():
        k=i.filename;p=PurePosixPath(k)
        require(k not in seen and not p.is_absolute() and '..' not in p.parts and '\\' not in k and
                p.as_posix()==k.rstrip('/') and stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFDIR,stat.S_IFREG),
                'Unsafe or duplicate archive member '+k)
        seen.add(k);rows.append(dict(name=k,bytes=i.file_size,compressed=i.compress_size,crc=i.CRC,
                                     offset=i.header_offset,method=i.compress_type))
    return rows


def npz_header(raw):
    with ZipFile(io.BytesIO(raw)) as z:
        b=z.read('meta.npy')
    require(b[:6]==b'\x93NUMPY' and b[6:8] in (b'\x01\x00',b'\x02\x00',b'\x03\x00'),'Invalid NPY metadata.')
    n=2 if b[6]==1 else 4;start=8+n;end=start+int.from_bytes(b[8:start],'little')
    require(start<end<=len(b) and end-start<=2**20,'Invalid NPY declaration length.')
    desc=ast.literal_eval(b[start:end].decode('ascii').strip())
    require(desc['descr']=='|u1' and desc['shape']==(len(b)-end,) and not desc['fortran_order'],
            'Invalid R858 uint8 serialization.')
    return json.loads(b[end:])


def native_report(case,f,st):
    common=dict(identity=f['identity'],current_q=st['q_identity'],accepted=len(st['accepted']),
                completed=f.get('completed_schedule',False),mode=st['mode'],work=st.get('work'),
                validation=st.get('validation'),same_actual_map_independent=st.get('same_actual_map_independent'),
                physical=st.get('physical'),next=st['next'],unstarted=f.get('next_unstarted_unit'),
                new_units=f['new_scientific_units'],seconds=f['new_scientific_seconds'],wall=f['wall'],
                error=f.get('domain_or_operator_error'),true_material_interpolation=f.get('uniform_radius_proxy_error'),
                original_R859=f['donor_859'],original_R858=f['donor_858'],
                original_R851_units=f['donor_851']['original_final_units'],original_R857=f['donor_857'])
    if case=='861':common['true_material_total']=f.get('arclength_range')
    else:
        common['true_conformal_modulus']=f.get('true_conformal_modulus')
        common['true_target_area_over_2pi']=f.get('target_area_over_2pi_enclosure')
    return common


def inspect(case,source,out,z):
    data=CASES[case];directory=paths(z);names={r['name'] for r in directory}
    roots=[n[:-len('checkpoint.json')] for n in names if PurePosixPath(n).name=='checkpoint.json' and
           all(n[:-len('checkpoint.json')]+k in names for k in ROOTS)]
    require(len(roots)==1,'Ambiguous current geometry checkpoint.')
    base=roots[0];docs=out/'native';docs.mkdir()
    for n in ROOTS:
        with z.open(base+n) as a,(docs/n).open('xb') as b:shutil.copyfileobj(a,b,2**20)
    read=lambda n:json.loads((docs/n).read_bytes())
    inp=read('input-identity.json');cp=read('checkpoint.json');end=read('final.json')
    ident=sha(plain(inp).encode());report=native_report(case,end,cp)
    lit=plain(report).encode();terminal=pin(lit)
    require(terminal==dict(bytes=data[13],sha256=data[14]) and end['current']==cp==read('partial-readout.json')['current']
            and end['identity']==cp['identity']==ident==data[11] and report['error'] is None and
            report['new_units']==data[9] and report['accepted']==data[10] and
            cp['q_identity']==dict(dtype='<f8',shape=[346],sha256=data[12]) and
            sha(struct.pack('<346d',*cp['q']))==data[12] and
            sha(struct.pack('<10d',*cp['q'][-10:]))==inp['frozen']['sha256'] and
            report['completed']==(case=='864') and end['donor_859']['archive']==source['scope']['completed_r859_artifact']
            and end['donor_858']['artifact']==source['scope']['completed_r858_artifact'] and
            inp['bindings']==source['scope']['scientific_bindings'],'Current field, original parents or complete terminal differs.')
    run=str(data[0])+'-1';events=Counter();groups={};saved={};starts=Counter();stops=Counter();seconds=0.
    with (docs/'cost.jsonl').open('rb') as f:
        for line in f:
            r=json.loads(line);ev,kind,key=r['event'],r['kind'],r['key']
            name=kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz'
            require(r['run']==run and r['file']==name and ev in ('start','saved','failed'),'Changed native unit or job.')
            events[ev]+=1
            g=groups.setdefault(kind,{}).setdefault(ev,dict(rows=0,seconds=0.,bytes=0))
            g['rows']+=1;g['seconds']+=r.get('seconds',0.);g['bytes']+=r.get('bytes',0)
            if ev=='start':starts[name]+=1;continue
            seconds+=r['seconds'];stops[name]+=1
            if ev=='saved':
                require(name not in saved,'Duplicate saved scientific unit.')
                saved[name]=[kind,key,r['bytes'],r['seconds']]
    require(starts==stops and len(saved)==data[9] and math.isclose(seconds,end['new_scientific_seconds'],rel_tol=2e-12,abs_tol=1.e-7)
            and set(saved)=={n[len(base+'units/'):] for n in names if n.startswith(base+'units/') and not n.endswith('/')},
            'Incomplete scientific ledger or native operands.')
    if case=='861':
        kind,key=report['unstarted'];candidate=cp['next'][-1]
        require(kind=='R861_same_realized_work_chart_on_independent_labels_and_other_chart_change'
                and candidate['sha256']=='c3f4bd3750f828a894d07584b1e11f441b035e6c9288b051e9be6f3dee7cf6f1'
                and cp['next'][1]==[0,1,cp['q_identity'],2] and plain(candidate) in plain(key)
                and kind+'-'+sha(plain([ident,kind,key]).encode())+'.npz' not in saved,
                'Different actual candidate or already-paid material comparison.')
    else:require(cp['next'] is None and report['unstarted'] is None,'Unexpected unfinished R864 schedule.')
    hashes={}
    for i in sorted(z.infolist(),key=lambda x:x.header_offset):
        if i.is_dir():continue
        name=i.filename
        with z.open(i) as f:
            if name.startswith(base+'units/'):
                raw=f.read();filename=name[len(base+'units/'):];m=npz_header(raw)
                kind,key,size,secs=saved[filename]
                require(m['id']==ident and m['run']==run and m['kind']==kind and plain(m['key'])==plain(key) and
                        m['seconds']==secs and size==len(raw)==i.file_size,'Incorrect paid data '+filename)
                hashes[name]=pin(raw)
            else:
                h=hashlib.sha256();size=0
                for block in iter(lambda:f.read(2**20),b''):h.update(block);size+=len(block)
                require(size==i.file_size,'Incomplete member '+name)
                hashes[name]=dict(bytes=size,sha256=h.hexdigest())
    (docs/'complete-printed-terminal-without-lf.json').write_bytes(lit)
    write(out/'all-original-member-index.json',directory);write(out/'all-original-file-hashes.json',hashes)
    write(out/'complete-original-fee-groups.json',groups)
    return dict(native_root=base,identity=ident,accepted=data[10],completed=report['completed'],
                current=cp['q_identity'],printed_terminal=terminal,original_roots={n:hashes[base+n] for n in ROOTS},
                next=report['next'],unstarted=report['unstarted'],events=dict(events),native_units=len(saved),
                source_seconds=end['new_scientific_seconds'],source_wall=end['wall'],
                source_archive_io=end['successor_archive_seconds'],members=len(directory),files=len(hashes),
                expanded_bytes=sum(x['bytes'] for x in directory),whole_geometry_pass=report['physical']['sampled_physical_pass'],
                index=pin((out/'all-original-member-index.json').read_bytes()),
                inventory=pin((out/'all-original-file-hashes.json').read_bytes()),
                fee_groups=pin((out/'complete-original-fee-groups.json').read_bytes()),
                original_r851=report['original_R851_units'],original_r857=report['original_R857'],
                original_r858=report['original_R858'],original_r859=report['original_R859'])


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Public completed-byte I/O only.')
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    p.add_argument('--case',choices=CASES,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();data=CASES[a.case];start=time.monotonic()
    req=(Path(TOP)/data[6]).read_bytes();source=json.loads(req)
    require(sha(req)==data[7] and len(source['source_sha256'])==data[8],'Different original scientific request.')
    spec=dict(run_id=data[0],job_id=data[1],head_sha=HEAD,naturally_completed_at=data[2],
              expected_conclusion='success',artifact_id=data[3],artifact_bytes=data[4],artifact_sha256=data[5])
    dest=a.out;tmp=dest.with_name(dest.name+'.receiving')
    require(not dest.exists() and not tmp.exists(),'Occupied completed checkpoint output.');tmp.mkdir(parents=True)
    space(tmp,3*data[4]+2**30)
    transfer=receive(spec,tmp/'original.zip')
    with ZipFile(tmp/'original.zip') as z:observed=inspect(a.case,source,tmp,z)
    receipt=dict(source=spec,literal_request=pin(req),**observed,whole_transport=transfer,
                 old_logs_read=0,scientific_evaluations=0,administrative_seconds=time.monotonic()-start)
    raw=(plain(receipt)+'\n').encode();(tmp/'original-provider.json').write_bytes(raw);tmp.rename(dest)
    brief={k:receipt[k] for k in ('source','literal_request','identity','accepted','completed','current','unstarted','events',
          'native_units','source_seconds','source_wall','members','files','expanded_bytes','inventory','index','fee_groups','original_roots')}
    print('ORIGINAL_GEOMETRY_CHECKPOINT',plain(dict(provider_member=pin(raw),**brief)),flush=True)


if __name__=='__main__':main()
