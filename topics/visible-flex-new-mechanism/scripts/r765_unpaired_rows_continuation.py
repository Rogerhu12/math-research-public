"""R765 exact five-jet continuation after the first unpaired twist row's return-arity failure.

The 45 original files and their saved arrays are unchanged. The scientific amendment reads
the full CSR from the three-component return value of the original R763 local Jacobian.
"""
import argparse
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path
import struct
import sys
import time
import zipfile


RUN='46190302168-1'
INPUT='2552523a80a81de99ae27fe4653d440978991dfb032c976775b7e8b300b820ba'
ARTIFACT=15282492086
SIZE=131986191
SHA='b7e6f6157dcbe1f8e4c62b62a02d89e6cc26f51c715247fbc8d3b4271824822a'
TERMINAL='0704cadf3a20b02bde0d23e270811e3155cbfe8d299ff3ee0eaf89f51c5e0a1d'
Q='590c32e3f2fc17a506940ccc73f6c4362607221aa47241c1845847adc9a6f31a'
ROWS='63ff5bd4587f63f855ddcec45f7b0e7a1363d9542f1c57c7f5c6aba8e92dc7b6'
ERROR="ValueError('too many values to unpack (expected 2)')"
HERE=Path(__file__).resolve().parent


def plain(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def file_sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()


def check(value,message):
    if not value:
        raise ValueError(message)


class First:
    def __init__(self,root,archive):
        from r760_gauss_occurrence_continuation import atomic,write_json
        self.root=root
        check(archive.stat().st_size==SIZE and file_sha(archive)==SHA,'different naturally completed R765 checkpoint')
        self.z=zipfile.ZipFile(archive);names=self.z.namelist()
        check(len(names)==len(set(names)),'duplicate first R765 member name')
        def doc(name):
            obj=self.z.getinfo(name)
            check(obj.file_size<=32*2**20,'excessive R765 administrative document')
            raw=self.z.read(name)
            return raw,json.loads(raw)
        b,old=doc('input-identity.json')
        check(sha(plain(old).encode())==INPUT and len(old['sha256'])==45,'different frozen 45-source R765 calculation')
        for name,stamp in old['sha256'].items():
            check(Path(name).name==name and file_sha(HERE/name)==stamp,'changed original R765 source: '+name)
        fname=Path(__file__).name
        self.input={**old,'sha256':{**old['sha256'],fname:file_sha(HERE/fname)}}
        self.child=sha(plain(self.input).encode())
        tb,tr=doc('terminal.json');sb,s=doc('continuation.json')
        self.qid=dict(dtype='<f8',shape=[439],sha256=Q)
        target=dict(kind='r765_complete_physical_row_block',run=RUN,
                    key=[.002,3,1,self.qid,'R760',dict(dtype='<i8',shape=[72],sha256=ROWS)])
        check(sha(tb)==TERMINAL and tr['input_identity']==INPUT and tr['run']==RUN and
              tr['error']==ERROR and tr['active_operation']==target,'different R765 first natural failure')
        check([s[k] for k in ('accepted','phase_index','degree','iteration','line')]==[0,1,3,0,0]
              and len(s['records'])==1 and s['current']['phase']==.002 and s['current']['q']==self.qid and
              s['r765_selected_at']==[.002,3] and s['r765_nested_controls'] is True,'different original phase/control state')
        for name in ('q','current_q'):
            check(len(s[name])==439 and sha(struct.pack('<439d',*s[name]))==Q,'different original numerical control bytes')
        self.members={};self.counts=Counter();failed=[];self.seen_hash={}
        cbytes=self.z.read('cost.jsonl')
        for raw in cbytes.splitlines():
            row=json.loads(raw)
            if row['event']=='failed':
                failed.append(row)
            if row['event']!='saved':
                continue
            kind,key=row['kind'],row['key'];token=plain([kind,key])
            name=kind+'-'+sha(plain([INPUT,kind,key]).encode())+'.npz'
            check(row['file']==name and token not in self.members and self.z.getinfo('paid/'+name).file_size==row['bytes'],
                  'different first R765 paid object or cost receipt')
            self.members[token]='paid/'+name;self.counts[kind]+=1
        actual={x for x in names if x.startswith('paid/') and not x.endswith('/')}
        expected={k:v['saved'] for k,v in tr['all_archived_cost'].items() if 'started' in v}
        check(actual==set(self.members.values()) and dict(self.counts)==expected and len(actual)==465 and
              self.counts['r765_complete_physical_row_block']==121 and self.counts['tsqr_svd']==1 and
              self.counts['r765_complete_augmented_operator']==1,'different original complete object set')
        check(len(failed)==1 and all(failed[0][k]==target[k] for k in ('run','kind','key'))
              and plain([target['kind'],target['key']]) not in self.members,'the exact missing row was already saved')
        self.memo=root/'r765-first-checkpoint-overlay.json'
        memo=dict(parent_identity=INPUT,child_identity=self.child,run=RUN,artifact_id=ARTIFACT,
                  original_full_zip_sha256=SHA,initial_original_terminal_sha256=TERMINAL,
                  original_continuation_sha256=sha(sb),original_cost_sha256=sha(cbytes),
                  original_all_cost=tr['all_archived_cost'],saved_members=len(actual),saved_by_kind=dict(self.counts),
                  exact_first_missing=target,original_wall_seconds=tr['this_allocation_wall_seconds'],
                  original_archive_seconds=tr['this_allocation_archive_seconds'],scientific_units_for_transfer=0)
        if self.memo.exists():
            check(json.loads(self.memo.read_bytes())==memo and
                  json.loads((root/'input-identity.json').read_bytes())==self.input,'changed prior recovery overlay')
            return
        # Preserve all auxiliary scientific indices, import logs, occurrence maps, warm
        # selections and past charges. The original 465 immutable NPZ remain inside
        # the exact received ZIP, accessed by their original identity and original bytes.
        for name in names:
            if name.endswith('/') or name.startswith('paid/') or name in ('input-identity.json','terminal.json'):
                continue
            pp=Path(name)
            check(not pp.is_absolute() and '..' not in pp.parts and pp.as_posix()==name and '\\' not in name,
                  'invalid historical R765 path')
            out=root/pp
            raw=self.z.read(name)
            if out.exists():
                check(out.read_bytes()==raw,'different existing original administrative member: '+name)
            else:
                atomic(out,raw)
        atomic(root/'previous-terminals'/(RUN+'.json'),tb)
        atomic(root/'previous-terminals'/(RUN+'-input-identity.json'),b)
        write_json(root/'input-identity.json',self.input);write_json(self.memo,memo)

    def member(self,kind,key):
        return self.members.get(plain([kind,key]))

    def read(self,engine,kind,key,name):
        import numpy as np
        raw=self.z.read(name)
        with np.load(io.BytesIO(raw),allow_pickle=False) as a:
            head=json.loads(a['meta'].tobytes())
            check(head['semantic']==json.loads(plain([INPUT,kind,key])),'different original R765 numerical receipt')
            result=engine.Pack.decode(head['tree'],a)
        stamp=sha(raw)
        prev=self.seen_hash.setdefault(name,stamp)
        check(prev==stamp,'changed original R765 numerical bytes')
        return result,stamp,len(raw)


def backed_paid(engine,base,first):
    class Backed(base):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            check(self.identity==first.child,'runtime input does not equal the declared one-file recovery')

        def filename(self,kind,key):
            path=super().filename(kind,key)
            source=first.member(kind,key)
            if path.is_file() or source is None:
                return path
            return zipfile.Path(first.z,at=source)

        def get(self,kind,key,compute):
            source=first.member(kind,key)
            if source is None or super().filename(kind,key).is_file():
                return super().get(kind,key,compute)
            before=time.monotonic()
            value,stamp,size=first.read(engine,kind,key,source)
            dt=time.monotonic()-before;self.io+=dt
            if self.current is not None and hasattr(self,'import_time'):
                self.import_time+=dt
            self.now['reused_first_R765_'+kind]+=1
            self.append('r765-first-object-imports.jsonl',dict(kind=kind,key=key,parent=INPUT,
                    member=source,sha256=stamp,original_bytes=size,archive_seconds=dt))
            return value
    return Backed


def main():
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_RUN_ID','').isdigit() and
          os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public','public Actions required')
    p=argparse.ArgumentParser(add_help=False)
    p.add_argument('--first-r765-zip',required=True);known,rest=p.parse_known_args()
    p=argparse.ArgumentParser(add_help=False);p.add_argument('--state',default='r765-paid-state')
    state,_=p.parse_known_args(rest)
    at=time.monotonic();first=First(Path(state.state),Path(known.first_r765_zip))
    from scipy.sparse import csr_matrix,hstack
    import r765_augmented_instruments as ops
    import r765_original_objects as old
    import r765_paired_continuation as entry
    untouched=ops.complete_block
    def correct(primary,other,q,z,y,aux,paired,which):
        if paired is not None:
            return untouched(primary,other,q,z,y,aux,paired,which)
        full,old_channels,twist_channels=ops.twist.local_jacobian(primary,q,z,aux)
        check(old_channels.shape==(9,len(primary.r),3) and twist_channels.shape==(2,len(primary.r),3) and
              full.shape==(3*len(primary.r),len(q)+len(z)),'different original R763 differential dimensions')
        return hstack((full,csr_matrix((full.shape[0],len(y)))),format='csr')
    bind=old.bound_paid
    def upgraded(engine,base,receipt,archive):
        return bind(engine,backed_paid(engine,base,first),receipt,archive)
    ops.complete_block=correct;old.bound_paid=upgraded
    entry.FILES=(*entry.FILES,Path(__file__).name)
    print('R765_ORIGINAL_OVERLAY '+plain(dict(original=INPUT,child=first.child,members=len(first.members),
          attachment_seconds=time.monotonic()-at,transported_scientific_units=0)),flush=True)
    sys.argv=[sys.argv[0],*rest]
    try:
        entry.main()
    finally:
        first.z.close()


if __name__=='__main__':
    main()
