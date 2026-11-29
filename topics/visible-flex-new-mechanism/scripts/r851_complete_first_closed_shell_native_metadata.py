"""Receive the complete naturally finished R851 package and extract original geometric inputs."""
import argparse
from collections import Counter,defaultdict
import hashlib
import json
import math
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
import struct
import tempfile
import time
import zipfile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO,receive,require,space

SOURCE=dict(run_id=46235399877,job_id=141260189708,head_sha="da01bafbb5de8a7138458e0ea3bde3c150f195a6",
            naturally_completed_at="2026-11-29T07:09:50Z",expected_conclusion="success",
            artifact_id=15300347526,artifact_bytes=5438952107,
            artifact_sha256="475d5834b3252d40cb222f5c29675b06642ff7342ac7d7039f57f622fcadf54b")
PARENT_REQUEST="5d25600e621bda104d79027125f74983ef0ab84cc1308477e61b2d349bb08a8e"
FP="88b9cfebb4fa9bc0e8a0dea84a6456b08b765a426f452a69f56dec0c351863a4"
NET_KEY=[97,97,4,12]
NET="physical_tangent_shoulder_complete_control_net"
FINAL_Q="fb8f5f9469f51572798428c4836af95aaaa9c368a300a3f7e37b1f058213e76f"
LAST_ACCEPTED="7a48d8d92fc1a3dd41f1b13a82d0ecef15f82295efef5d1e325447fbe4c26da5"
FROZEN="95ac895c2d04215f7817c233f7d8405ad0737b5f82bb980e02e229d9055e2622"


def plain(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def name(kind,key):
    return kind+'-'+sha(plain([FP,kind,key]).encode())+'.npz'


def safe(x):
    n=x.filename;p=PurePosixPath(n)
    require(p.parts and not p.is_absolute() and '..' not in p.parts and '\\' not in n and not x.flag_bits&1
            and p.as_posix()==n.rstrip('/') and stat.S_IFMT(x.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
            'unsafe or ambiguous original file')
    return n


def f64(v):
    a=np.ascontiguousarray(v,dtype='<f8')
    return dict(dtype='<f8',shape=list(a.shape),sha256=sha(a.tobytes()))


def getmeta(f):
    f.seek(0)
    with zipfile.ZipFile(f) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and 'meta.npy' in names,'different native NumPy container')
        with z.open('meta.npy') as m:
            arr=np.lib.format.read_array(m,allow_pickle=False)
        require(arr.dtype==np.dtype('uint8') and arr.ndim==1,'bad source metadata representation')
        return json.loads(arr.tobytes())


def native_array(z,ref):
    require(isinstance(ref,dict) and set(ref)=={'@'},'expected a native original array reference')
    return z[str(ref['@'])]


def select(kind,k,final):
    curr=final['current'];q=curr['q_identity']
    if kind in (NET,'literal_radial_Hermite_coefficients_and_primitive','true_scaled_outer_material_radial_jets'):
        return True
    if kind=='exact_nested_all_old_columns':
        return k[0]==[4,5,2] and k[1]==[6,7,3] and k[2]['sha256']==LAST_ACCEPTED
    if kind in ('complete_material_coordinates','literal_world_field_and_radial_basis'):
        return k[0]==[6,7,3]
    if kind in ('marked_world_six_and_all_actual_gram','full_closed_body_readout_and_active_rows',
                'closed_mesh_and_both_normals','whole_closed_mesh_at_fixed_material_labels'):
        return k[1]==q
    return False


def verify_selected(f,m,k,final,metrics):
    kind=m['kind'];d=m['data'];c=final['current']
    if kind not in (NET,'exact_nested_all_old_columns','whole_closed_mesh_at_fixed_material_labels'):
        return
    f.seek(0)
    with np.load(f,allow_pickle=False) as z:
        if kind==NET:
            require(k==NET_KEY and len(d['rays'])==97,'different original physical-ray control net')
            pts=native_array(z,d['points']);cs=native_array(z,d['coefficients']);outer=native_array(z,d['outer_material'])
            az=native_array(z,d['sample_azimuths'])
            require(pts.ndim==1 and pts[0]==0. and pts[-1]==.82 and np.all(pts[1:]>pts[:-1])
                    and cs.shape==(49,6,len(pts)-1,2) and cs.dtype.kind=='c'
                    and outer.shape[0]==1 and outer.shape[1]>=4 and az.shape==(97,)
                    and np.isfinite(cs).all() and np.isfinite(outer).all(),'different finite tensor topology or values')
            metrics['control_net']=dict(key=k,filename=name(kind,k),coefficients=dict(shape=list(cs.shape),
                dtype=cs.dtype.str,sha256=sha(np.ascontiguousarray(cs).tobytes())),points=f64(pts),
                sample_azimuths=f64(az),actual_outer_material=f64(outer))
        elif kind=='exact_nested_all_old_columns':
            require(f64(native_array(z,d))==c['q_identity'],'final installed vector is not the retained exact prolongation')
            metrics['last_prolongation']=dict(key=k,filename=name(kind,k),result=c['q_identity'])
        else:
            tag=next(v for v in c['material_meshes'] if v['alpha']==k[3])
            require(f64(native_array(z,d['vertices']))==tag['vertices'] and
                    len(native_array(z,d['faces']))==tag['triangle_count'] and d['alpha']==tag['alpha'],
                    'different original fixed-label whole shell')
            metrics['final_meshes'].append(dict(key=k,filename=name(kind,k),**tag))


def scan(z,root,request,config):
    entries=z.infolist();names=[safe(x) for x in entries]
    require(len(names)==len(set(names)),'duplicate native member')
    name_set=set(names)
    roots=[n[:-len('input-identity.json')] for n in names
           if (n=='input-identity.json' or n.endswith('/input-identity.json'))]
    roots=[p for p in roots if {p+'cost.jsonl',p+'checkpoint.json',p+'final.json',p+'frozen-metric.json'}<=name_set]
    require(len(roots)==1,'ambiguous original native R851 root');pre=roots[0]
    read=lambda k:z.read(pre+k)
    finalraw=read('final.json')
    require(len(finalraw)==22502 and finalraw.endswith(b'\n') and
            sha(finalraw)== 'dfc51afd100bc12b5b070e08ca541924bf8f30d9972c2656a2ae496b2c87e1da' and
            sha(finalraw[:-1])=='07044fbe391ef381dd971cd07e9e00be3f2ccd2e06de89e35b5a41fa6cd804f2',
            'native final and complete original stdout do not match')
    final=json.loads(finalraw);c=final['current'];ident=json.loads(read('input-identity.json'));frozen=json.loads(read('frozen-metric.json'))
    want=dict(science=request['scope']['scientific_bindings'],config_sha=sha(config))
    require(ident==want and sha(plain(ident).encode())==FP==final['identity'] and
            json.loads(read('checkpoint.json'))==c and final['completed_schedule'] and not final['continuous_qualification'] and
            len(c['accepted'])==16 and len(c['levels'])==4 and len(c['material_meshes'])==5 and c['next_trial'] is None,
            'different source, final schedule, material or native state')
    require(f64(c['q'])==c['q_identity']==dict(dtype='<f8',shape=[346],sha256=FINAL_Q) and
            c['accepted'][-1]['q']==c['levels'][2]['q']==dict(dtype='<f8',shape=[166],sha256=LAST_ACCEPTED) and
            c['accepted'][-1]['stage']==2 and c['levels'][3]['q']==c['q_identity'] and c['stage']==3 and
            f64(frozen['coefficients'])==f64(c['q'][-10:])==c['frozen']==frozen['identity']==
            dict(dtype='<f8',shape=[10],sha256=FROZEN),'different frozen ten coefficients, last acceptance or 346-state')
    starts=Counter();ends=Counter();events=Counter();saved={};failed=[];by=defaultdict(lambda:dict(start=0,saved=0,failed=0,seconds=0.))
    total=0.
    costraw=read('cost.jsonl')
    for line in costraw.splitlines():
        row=json.loads(line);k=row['kind'];key=row['key'];event=row['event'];nm=name(k,key)
        require(event in ('start','saved','failed'),'unknown event')
        events[event]+=1;by[k][event]+=1
        if event=='start':starts[nm]+=1;continue
        require(row['file']==nm and math.isfinite(row['seconds']) and row['seconds']>=0,'bad original cost key')
        ends[nm]+=1;total+=row['seconds'];by[k]['seconds']+=row['seconds']
        if event=='failed':failed.append(row);continue
        require(nm not in saved,'duplicate saved object');saved[nm]=row
    require(starts==ends and len(saved)==10540==final['new_units'] and total==final['scientific_seconds'],
            'complete cost events or original accumulation do not reconcile')
    records={};outrows={};metrics={'final_meshes':[]}
    tempdir=root.parent
    for ent in sorted(entries,key=lambda e:e.header_offset):
        n=ent.filename
        if ent.is_dir():
            records[n]=dict(bytes=0,crc32=ent.CRC,directory=True)
            continue
        rel=n[len(pre):] if n.startswith(pre) else None
        is_unit=rel is not None and rel.startswith('units/') and rel.endswith('.npz')
        row=None
        if is_unit:
            base=rel[len('units/'):]
            require('/' not in base and base in saved,'unreceipted original unit: '+str(rel))
            row=saved[base]
        retain=row is None or select(row['kind'],row['key'],final)
        dst=root/rel if rel is not None and retain else None
        if dst:dst.parent.mkdir(parents=True,exist_ok=True)
        h=hashlib.sha256();size=0
        with tempfile.SpooledTemporaryFile(max_size=2**20,dir=tempdir) as spool:
            with z.open(ent) as f:
                for v in iter(lambda:f.read(2**20),b''):
                    size+=len(v);h.update(v);spool.write(v)
            require(size==ent.file_size,'different uncompressed source size')
            rec=dict(bytes=size,sha256=h.hexdigest(),crc32=ent.CRC)
            if row is not None:
                m=getmeta(spool)
                require(m['id']==FP and m['kind']==row['kind'] and m['key']==row['key'] and
                        m['seconds']==row['seconds'] and m['run']==row['run'] and size==row['bytes'],
                        'unmatched original payload, raw count or exclusive cost: '+rel)
                if retain:
                    verify_selected(spool,m,row['key'],final,metrics)
                    outrows[rel]=dict(kind=m['kind'],key=m['key'],**rec)
            if dst:
                spool.seek(0)
                with dst.open('xb') as f:shutil.copyfileobj(spool,f,2**20)
            records[n]=rec
    require({p[len(pre+'units/'):] for p in records if p.startswith(pre+'units/') and p.endswith('.npz')}==saved.keys(),
            'original journal and complete stored unit paths disagree')
    require('control_net' in metrics and 'last_prolongation' in metrics and len(metrics['final_meshes'])==5,
            'missing actual control net, final expansion or physical endpoints')
    require(any(v['kind']=='literal_radial_Hermite_coefficients_and_primitive' for v in outrows.values()) and
            any(v['kind']=='true_scaled_outer_material_radial_jets' for v in outrows.values()),'missing original dyadic material')
    pin=lambda n:{k:records[pre+n][k] for k in ('bytes','sha256')}
    return records,outrows,dict(member_prefix=pre,members=len(records),uncompressed_bytes=sum(x['bytes'] for x in records.values()),
                native_units=len(saved),original_run_events=dict(events),original_failed_rows=failed,
                cost_by_kind=dict(by),all_costs=pin('cost.jsonl'),native_final=pin('final.json'),
                original_state={n:pin(n) for n in ('input-identity.json','frozen-metric.json','checkpoint.json')},
                source_identity=FP,official_frozen=c['frozen'],last_genuine_acceptance=c['accepted'][-1],
                actual_complete_final_vector=c['q_identity'],selected=metrics,
                parent_scientific_seconds=total,parent_archive_io_seconds=final['archive_io_seconds'],
                parent_wall_seconds=final['wall_seconds'],new_science=0,old_log_requests=0)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--request',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'administrative receiver requires the public source')
    raw=a.request.read_bytes();r=json.loads(raw);path=r['common_parameters']['config'];config=Path(path).read_bytes()
    require(sha(raw)==PARENT_REQUEST and len(r['source_sha256'])==18 and
            sha(config)==r['source_sha256'][path],'different actual R851 request or configuration')
    start=time.monotonic();tmp=a.out.with_name(a.out.name+'.receiving')
    require(not a.out.exists() and not tmp.exists(),'ambiguous existing R851 receipt')
    tmp.mkdir(parents=True);archive=tmp/'full-original.zip';receipt=receive(SOURCE,archive)
    small=tmp/'native-input';small.mkdir()
    with zipfile.ZipFile(archive) as z:
        space(small,max(x.file_size for x in z.infolist())+2*2**30)
        inv,sel,report=scan(z,small,r,config)
    for filename,data in [('all-original-member-inventory.json',inv),('selected-original-units.json',sel)]:
        b=plain(data).encode()+b'\n';(small/filename).write_bytes(b)
        report[filename]=dict(bytes=len(b),sha256=sha(b))
    report.update(source=SOURCE,transport=receipt,request_sha256=PARENT_REQUEST,
                  original_control_net=sel['units/'+report['selected']['control_net']['filename']],
                  selected_native_units=len(sel),administrative_wall_seconds=time.monotonic()-start)
    data=plain(report)+'\n';(small/'complete-r851-natural-provider.json').write_text(data,encoding='utf8')
    tmp.rename(a.out)
    summary={k:v for k,v in report.items() if k not in ('original_failed_rows','cost_by_kind','selected','last_genuine_acceptance')}
    summary['native_provider_bytes']=len(data.encode());summary['native_provider_sha256']=sha(data.encode())
    summary['source_net']=report['selected']['control_net'];summary['selected_meshes']=len(report['selected']['final_meshes'])
    print('R851_NATURAL_FULL_METADATA',plain(summary),flush=True)


if __name__=='__main__':main()
