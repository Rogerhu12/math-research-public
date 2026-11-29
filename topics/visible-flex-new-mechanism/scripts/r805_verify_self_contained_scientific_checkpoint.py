"""Verify a complete scientific result using only its new official checkpoint archive."""
import argparse
import json
import os
import hashlib
import shutil
import struct
from zipfile import ZipFile, ZipExtFile
from pathlib import Path

from r754_ranged_zip import api
from visible_independent_nested_checkpoint_capsule import Capsule,ROOT,require
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal

def restore_files(path,files,open_source):
    for name,pin in files.items():
        # All caller lists originate in the authenticated complete envelope.
        dest=path/name;dest.parent.mkdir(parents=True,exist_ok=True)
        h=hashlib.sha256();size=0
        with open_source(name) as src,dest.open('xb') as writer:
            for block in iter(lambda:src.read(2**20),b''):
                writer.write(block);h.update(block);size+=len(block)
        require(dict(bytes=size,sha256=h.hexdigest())==pin,'different restored file '+name)


class ForwardMember:
    """The nested ZIP stream is consumed once in physical order."""
    def __init__(self,source):
        self.source=source;self.offset=0

    def read(self,count):
        if count<=0:return b''
        data=self.source.read(count);self.offset+=len(data)
        return data

    def seekable(self):return False

    def advance(self,offset):
        require(offset>=self.offset,'overlapping historical member extents')
        while self.offset<offset:
            require(self.read(min(offset-self.offset,2**20)),'incomplete historical member extent')


def recover_original(stream,directory,files,target,length):
    raw=ForwardMember(stream);restored=set()
    for entry in sorted(directory.infolist(),key=lambda z:z.header_offset):
        n=entry.filename
        if n not in files:continue
        raw.advance(entry.header_offset)
        header=raw.read(30)
        sig,_,flags,method,_,_,_,_,_,nbytes,extra=struct.unpack('<4s5H3I2H',header)
        require(sig==b'PK\x03\x04' and not flags&1 and method==entry.compress_type,'different inherited ZIP structure')
        actual=raw.read(nbytes).decode('utf-8' if flags&0x800 else 'cp437')
        require(actual==n and len(raw.read(extra))==extra,'different inherited physical name')
        restore_files(target,{n:files[n]},lambda _:ZipExtFile(raw,'r',entry))
        restored.add(n)
    require(restored==set(files),'incomplete inherited native namespace')
    raw.advance(length)
    require(not stream.read(1),'unexpected bytes after complete historical ZIP')


def materialize(capsule,external,target):
    """Restore all three usable native roots from only the most recent official artifact."""
    from visible_independent_nested_checkpoint_capsule import safe
    logical={**capsule.inherited,**capsule.current}
    need=sum(row['bytes'] for row in logical.values())
    copies={}
    for case,source in external.items():
        pre='external-donors/'+case+'/received-documents/'
        docs={n[len(pre):]:p for n,p in capsule.current_hashes.items() if n.startswith(pre)}
        safe(docs)
        need+=sum(p['bytes'] for p in docs.values());copies[case]=docs
    r796_map=json.loads(capsule.directory.read('external-donors/r796/received-documents/staged-member-sha256.json'))
    paid={n:dict(bytes=p[0],sha256=p[1]) for n,p in r796_map.items() if n.startswith('paid/')}
    safe(list(paid))
    need+=sum(p['bytes'] for p in paid.values())+external['r796']['source']['artifact_bytes']
    require(not target.exists(),'materialization destination already exists')
    target.parent.mkdir(parents=True,exist_ok=True)
    require(shutil.disk_usage(target.parent).free>need+2**31,'insufficient space for complete physical rehydration')
    tmp=target.with_name(target.name+'.restoring');tmp.mkdir(exist_ok=False)
    tempdonor=tmp/'verified-temporary-Cartesian.zip'
    destinations={}
    for name,value in capsule.current.items():
        destinations['current/'+name]=(tmp/'r805-paid-state',name,value)
    for case,docs in copies.items():
        root=tmp/('r805-original-'+case);base='external-donors/'+case+'/received-documents/'
        for name,value in docs.items():destinations[base+name]=(root,name,value)
    raw796=external['r796']['member']
    destinations[raw796]=(tmp,tempdonor.name,capsule.current_hashes[raw796])
    with OrderedOriginal(capsule.spec) as transport,ZipFile(transport) as outer:
        entries=outer.infolist();transport.ordered()
        for entry in sorted(entries,key=lambda z:z.header_offset):
            name=entry.filename
            if name==ROOT:
                with outer.open(entry) as stream:
                    recover_original(stream,capsule.old,capsule.inherited,tmp/'r805-paid-state',entry.file_size)
            elif name in destinations:
                where,relative,pin=destinations.pop(name)
                restore_files(where,{relative:pin},lambda _:outer.open(entry))
        require(not destinations,'missing requested physical donor or checkpoint files')
        require(transport.verify()['sha256']==capsule.whole['sha256'],'different complete source during materialization')
    # The R791 received-documents tree already includes its full decoded donor.
    with ZipFile(tempdonor) as archive:
        entries=archive.namelist();safe(entries)
        require(len(set(entries))==len(entries) and set(paid)<=set(entries),'different physical donor inventory')
        restore_files(tmp/'r805-original-r796',paid,archive.open)
    tempdonor.unlink()
    (tmp/'restoration-on-this-volume.json').write_text(json.dumps(dict(
        scientific_paths=len(logical),full_cartesian_paid=len(paid),official_whole=capsule.whole),sort_keys=True)+'\n')
    tmp.rename(target)


def verify_result(args):
    pin=dict(bytes=100152128269,sha256='39a6b76b6eedf24b7a14975b8d3cfdc5810370c21efab9e043a3add4ab4e049e')
    if args.source is not None:
        original=json.loads(args.source.read_bytes())
        require(pin==dict(bytes=original['artifact_bytes'],sha256=original['artifact_sha256']),'different historical artifact')
    with api('/actions/artifacts/'+args.artifact) as f:meta=json.load(f)
    spec=dict(run_id=meta['workflow_run']['id'],head_sha=meta['workflow_run']['head_sha'],artifact_id=int(args.artifact),
              artifact_bytes=meta['size_in_bytes'],artifact_sha256=args.sha.removeprefix('sha256:'))
    c=Capsule(spec,pin)
    try:
        manifest=json.loads(c.directory.read('checkpoint-map.json'))
        if manifest.get('audit_passed') is False:
            args.out.write_text(json.dumps(dict(independent_source=spec,whole=c.whole,
                archive_preserved=True,preparation_audit_passed=False,error=manifest.get('original_audit_error')),sort_keys=True)+'\n')
            raise ValueError('The complete new and original artifacts were preserved with an unqualified native-state audit')
        with c.open('previous-natural/46258927886/receipt/original-metadata.json') as src:metadata=src.read()
        if args.original_metadata is not None:require(metadata==args.original_metadata.read_bytes(),'different archived provenance')
        old_receipt=json.loads(metadata)
        external={}
        for case in ('r791','r796'):
            prefix='external-donors/'+case+'/'
            declared=json.loads(c.directory.read(prefix+'official-source.json'))
            member=prefix+'archive/original-checkpoint.zip'
            observed=c.current_hashes[member]
            require(observed==dict(bytes=declared['artifact_bytes'],sha256=declared['artifact_sha256']),
                    'missing or changed full external scientific original '+case)
            external[case]=dict(member=member,source=declared)
        require(external['r791']['source']['artifact_id']==15287128004 and external['r796']['source']['artifact_id']==15289584468,
                'different external original archives')
        require(len(c.old.infolist())==old_receipt['archive_members'],'different original archive directories')
        # The full inner and outer SHA plus exact native index binds all old and current payloads.
        # Reopen additional physical paths using only the new official archive.
        names=sorted(n for n in c.inherited if n.startswith('paid/') and n.endswith('.npz'))
        require(len(names)>=old_receipt['fees']['saved'],'missing an inherited paid file')
        chosen=[names[k] for k in (0,len(names)//2,len(names)-1)]
        for n in ('input-identity.json','cost.jsonl','continuation.json','terminal.json'):
            if n in c.current or n in c.inherited:chosen.append(n)
        add=sorted(n for n in c.current if n.startswith('paid/') and n.endswith('.npz'))
        if add:chosen.extend((add[0],add[-1]))
        reads={}
        with open(os.devnull,'wb') as discard:
            for n in chosen:
                c.copy(n,discard);reads[n]=(c.current if n in c.current else c.inherited)[n]
        result=dict(whole_official_new=c.whole,independent_source=spec,original=pin,
                    complete_external_sources=external,original_member=ROOT,original_members=len(c.old.infolist()),original_compression=c.inner.entry.compress_type,
                    inherited_paths=len(c.inherited),current_paths=len(c.current),actual_rereads=reads,
                    current_official_archive_contains_complete_original=True,science=0)
        if args.materialize is not None:
            materialize(c,external,args.materialize)
            result['complete_physical_copy']=str(args.materialize)
        args.out.write_text(json.dumps(result,sort_keys=True)+'\n')
        print('COMPLETE_ORIGINAL_AND_NEW_NATIVE_STATE',json.dumps(result,sort_keys=True))
    finally:c.close()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('source','original-metadata','materialize'):p.add_argument('--'+name,type=Path)
    p.add_argument('--out',type=Path,required=True)
    for name in ('artifact','sha'):p.add_argument('--'+name,required=True)
    verify_result(p.parse_args())
