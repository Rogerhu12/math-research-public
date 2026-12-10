"""Store whole independent H060 tile outputs in an atomic bounded bank and read their original bytes."""
from io import BytesIO
import json
from pathlib import Path
import re
import time
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

ENGINE=['scripts/preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d.py',
        'e6b2d29c646af544ef89ecc7b0f33031e3258b14ea76526d06daca093d46284e']
tiles=io.module(ENGINE)
SCHEMA=tiles.SCHEMA+'/original-banks-v1'
INDEX='H060_verified_material_lane_index.json'
PRIVATE='H060_material_bank_staging'
PER_BANK=32
MAX_BODY=4400000
MAX_FILE=5000000
BANK_NAME=re.compile(r'material_banks/span_([0-9]{4})_tile_([0-9]{4})\.npz\Z')


def complement(lane, covered):
    lo,hi=lane
    intervals=[]
    for l,r in sorted(covered):
        io.require(type(l) is type(r) is int and 151<=l<r<=4436,'Invalid recorded covered interval')
        l,r=max(lo,l),min(hi,r)
        if l>=r:
            continue
        if intervals and l<=intervals[-1][1]:
            intervals[-1][1]=max(intervals[-1][1],r)
        else:
            intervals.append([l,r])
    start=lo
    pending=[]
    for l,r in intervals+[[hi,hi]]:
        while start<l:
            stop=min(start+128,l)
            pending.append([start,stop])
            start=stop
        start=max(start,r)
    return intervals,pending


def bank_name(first,index):
    return 'material_banks/span_%04d_tile_%04d.npz'%(first,index)


def canonical_key(i):
    return 'original_tile_%04d'%i


def read_bank(data,ref,expected):
    tiles.check_ref(ref)
    io.require(0<len(data)==ref[1]<MAX_FILE and tiles.sha(data)==ref[2] and BANK_NAME.fullmatch(ref[0]),
               'Different complete contribution bank')
    with np.load(BytesIO(data),allow_pickle=False) as z:
        info=json.loads(z['metadata'].item())
        first,stop=info['covered']
        io.require(info['schema']==SCHEMA and info['owner']==expected and info['section']==expected['section'] and
                   type(first) is type(stop) is int and expected['section'][0]<=first<stop<=expected['section'][1]
                   and 0<stop-first<=PER_BANK and ref[0]==bank_name(expected['section'][0],first)
                   and len(info['members'])==stop-first and set(z.files)-{'elapsed'}==
                   {'metadata',*(canonical_key(i) for i in range(first,stop))},
                   'Different bank identity or ordinal sequence')
        timing=None
        if 'elapsed' in z.files:
            try:
                t=z['elapsed']
                if (t.shape==(stop-first,3) and t.dtype==np.float64 and tiles.raw(t)==info.get('elapsed_raw')
                        and np.isfinite(t).all() and np.all(t>=0.) and np.all(np.diff(t,axis=0)>=0.)):
                    timing=dict(first=t[0].tolist(),last=t[-1].tolist(),count=len(t))
            except (ValueError,TypeError,KeyError,OverflowError):
                pass
        members={}
        for i,reg in enumerate(info['members'],first):
            tiles.check_ref(reg)
            buf=z[canonical_key(i)]
            io.require(reg[0]==tiles.tile_name(i) and buf.dtype==np.uint8 and buf.shape==(reg[1],)
                       and 0<reg[1]<MAX_FILE,'Different original tile storage')
            value=buf.tobytes()
            io.require(tiles.sha(value)==reg[2],'Different original whole tile bytes')
            members[reg[0]]=value
    return info,members,timing


def verify_tile(value,key,layout,mask,parent,index):
    with np.load(BytesIO(value),allow_pickle=False) as bank:
        metadata=json.loads(bank['metadata'].item())
    owner=metadata['owner']
    io.require(owner['index']==index and owner['parent']==parent and owner['input_valid']==mask and
               owner['group_identity_sha256']==key and owner['angular']==layout['angular'],
               'Different independently measured tile physical owner')
    original=tiles.open_tile(value,owner,layout['size'])
    return owner,original


class BankWriter(tiles.TileProducer):
    def __init__(self,root,parent,section,execution,clock,commit,stop_after,identity):
        self.output=Path(root)
        self.section=section
        self.clock,self.commit,self.stop_after=clock,commit,stop_after
        self.identity=identity
        self.pending=[]
        self.times=[]
        self.pending_bytes=0
        self.reason=None
        self.section_clock=clock['section']
        self.sealed={}
        private=self.output/PRIVATE/('span_%04d'%section[0])
        super().__init__(private,parent,*section,execution)

    def begin(self,checkpoint,key,state,done,stream):
        super().begin(checkpoint,key,state,done,stream)
        io.require(self.index['schedule']==self.identity['schedule'] and
                   self.index['group_identity_sha256']==self.identity['key'] and
                   self.index['input_valid']==self.identity['valid'],'Different original stream at section entry')
        self.owner=dict(execution=self.execution,parent=self.parent,section=self.section,schedule=self.index['schedule'],
                        group_identity_sha256=self.index['group_identity_sha256'],input_valid=self.base_valid,
                        runtime=self.index['runtime'],original_helper=ENGINE)

    def existing(self,key,stream,i,state):
        if i in self.sealed:
            self.index['files'].append(self.sealed[i])
            return True
        return super().existing(key,stream,i,state)

    def register(self,ref):
        i=self.first+len(self.index['files'])
        io.require(ref[0]==tiles.tile_name(i),'Different tile ordinal before banking')
        if self.pending and self.pending_bytes+ref[1]>MAX_BODY:
            self.flush()
        now=time.monotonic()
        self.index['files'].append(ref)
        self.pending.append(ref)
        self.pending_bytes+=ref[1]
        self.times.append([now-self.clock['begin'],now-self.clock['inputs'],now-self.section_clock])
        if len(self.pending)==PER_BANK or now>=self.stop_after[0] or now>=self.stop_after[1]:
            self.flush()
        if now>=self.stop_after[0] or now>=self.stop_after[1]:
            self.reason='lane_time' if now>=self.stop_after[0] else 'section_time'
            raise tiles.ContributionsSaved()

    def flush(self):
        if not self.pending:
            return
        first=int(Path(self.pending[0][0]).stem.split('_')[-1]);stop=first+len(self.pending)
        ref_name=bank_name(self.first,first)
        target=self.output/ref_name
        arrays={}
        for i,ref in enumerate(self.pending,first):
            data=(self.root/ref[0]).read_bytes()
            io.require(len(data)==ref[1] and tiles.sha(data)==ref[2] and ref[0]==tiles.tile_name(i),
                       'Different already measured tile before banking')
            arrays[canonical_key(i)]=np.frombuffer(data,dtype=np.uint8)
        times=np.asarray(self.times,dtype=np.float64)
        info=dict(schema=SCHEMA,owner=self.owner,section=self.section,covered=[first,stop],
                  members=self.pending,elapsed_raw=tiles.raw(times))
        def pack(out):
            np.savez(out,metadata=np.array(tiles.encoded(info).decode()),elapsed=times,**arrays)
        tiles.atomic(target,pack)
        ref=[ref_name,target.stat().st_size,io.digest(target)]
        body=target.read_bytes()
        checked,original,_=read_bank(body,ref,self.owner)
        io.require(checked==info and len(original)==stop-first,'Incomplete verified bank')
        self.commit(ref,[first,stop],self.owner)
        for row in self.pending:
            (self.root/row[0]).unlink()
        self.pending,self.times,self.pending_bytes=[],[],0

    def finish(self):
        self.flush()
        io.require(len(self.index['files'])==self.stop-self.first,'Incomplete span reported complete')
        self.reason='section_complete'
        raise tiles.ContributionsSaved()


class MemberView:
    def __init__(self,zipfile,bank_ref,owner,shared):
        self.zip=zipfile
        self.bank_ref=bank_ref
        self.owner=owner
        self.shared=shared

    def read(self,name):
        if self.shared.get('view') is not self:
            self.shared.clear()
            _,values,_=read_bank(self.zip.read(self.bank_ref[0]),self.bank_ref,self.owner)
            self.shared.update(view=self,values=values)
        return self.shared['values'][name]

