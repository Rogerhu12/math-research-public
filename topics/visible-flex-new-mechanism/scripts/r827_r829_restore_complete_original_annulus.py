"""Restore an entire R827 or R829 scientific checkpoint and the original exact continuation."""
import argparse
from collections import Counter
import importlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
import r827_r829_complete_natural_records as source


GIB=2**30
require=source.check
plain=source.plain
digest=source.digest
ROOTS=('terminal.json','continuation.json','input-identity.json','cost.jsonl','original-parent-costs-and-independent-frontiers.json')
RUNS={46230665764:('r827-paid-state',46223294760),46230994758:('r829-paid-state',46223294760)}


def write(path,obj):
    path.write_text(plain(obj)+'\n',encoding='utf8')


class OriginalStream(io.RawIOBase):
    """Provide the original readers' ordered-hash interface using eight checked 206 streams."""
    def __init__(self,spec):
        super().__init__()
        self.reader=OrderedOriginal(spec)
        self.length=self.reader.length
        self.ordered=self.reader.h
        self.receipt=None

    @property
    def hashed(self):return self.reader.hashed
    @property
    def etag(self):return self.reader.directory.etag
    @property
    def ranges(self):return self.reader.dir_ranges+self.reader.successful
    @property
    def bytes_received(self):return self.reader.dir_bytes+self.reader.hashed
    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.reader.tell()
    def seek(self,offset,whence=0):return self.reader.seek(offset,whence)
    def read(self,size=-1):return self.reader.read(size)

    def hash_until(self,offset):
        if self.reader.work is None:
            self.reader.ordered()
        if offset==self.length:
            self.receipt=self.reader.verify()

    def close(self):
        self.reader.close()
        super().close()


def prior(name,argv):
    mapping={'angular':'r811_receive_natural_R805_angular_material',
             'speed':'r827_restore_first_natural_cartesian_block'}
    require(name in mapping,'unexpected historical administrative entry')
    module=importlib.import_module(mapping[name])
    module.CheckpointBytes=OriginalStream
    sys.argv=[module.__file__,*argv]
    module.main()


def capacity(a):
    """Put the large read-only angular donor on a separate runner volume when available."""
    cfg=json.loads(a.provider.read_bytes())
    total=cfg['original_uncompressed_bytes']
    run=cfg['source']['run_id']
    require(run in RUNS and Path.cwd().resolve()==Path(os.environ['GITHUB_WORKSPACE']).resolve(),
            'unexpected runner or source')
    root=Path.cwd()
    angular=root/'r827-original-r805'
    require(not angular.exists() and not angular.is_symlink(),'angular donor exists before staging')
    previous=shutil.disk_usage(root).free
    required=21523247952+25472604979+total+10*GIB
    if run==46230994758:
        required+=18917191811
    locations={}
    alt=Path('/mnt')
    if alt.is_dir() and alt.stat().st_dev!=root.stat().st_dev and shutil.disk_usage(alt).free>=25472604979+9*GIB:
        target=alt/('annulus-native-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1'))
        require(not target.exists() and not target.is_symlink(),'secondary runner path is occupied')
        subprocess.run(['sudo','-n','/usr/bin/install','-d','-m','0700','-o',str(os.getuid()),
                        '-g',str(os.getgid()),str(target)],check=True)
        locations['angular']=str(target/'r827-original-r805');required-=25472604979
    else:
        locations['angular']=str(angular)
    removed=[]
    protected=(root,Path(sys.executable).resolve(),Path(os.environ['RUNNER_TEMP']).resolve())
    for s in ('/usr/local/lib/android/sdk','/usr/share/dotnet','/opt/ghc','/usr/share/swift','/opt/hostedtoolcache/CodeQL',
              '/usr/local/.ghcup','/usr/local/share/chromium','/opt/google/chrome'):
        if shutil.disk_usage(root).free>=required:break
        p=Path(s)
        if not p.is_dir() or p.is_symlink() or p.resolve()!=p or p.stat().st_dev!=root.stat().st_dev:continue
        require(all(not x.is_relative_to(p) and not p.is_relative_to(x) for x in protected),'protected runner path')
        subprocess.run(['sudo','-n','/usr/bin/rm','-r','--one-file-system','--',s],check=True)
        removed.append(s)
    now=shutil.disk_usage(root).free
    require(now>=required,'insufficient actual single-copy source, output, scientific growth and upload space')
    with Path(os.environ['GITHUB_ENV']).open('a') as env:
        env.write('ANNULUS_ANGULAR_BYTES='+locations['angular']+'\n')
    write(a.receipt,dict(initial_free=previous,measured_free=now,minimum_free=required,locations=locations,
                         unused_runner_toolchains_removed=removed,scientific_files_removed=0))


def original_metadata(cfg,tmp):
    meta=tmp/'metadata.zip'
    receipt=transport.receive(cfg['metadata_allocation'],meta)
    with ZipFile(meta) as z:
        names=[x['name'] for x in source.inventory(z.infolist())]
        found=[n for n in names if PurePosixPath(n).name=='metadata-receipt.json' and
               'native' not in PurePosixPath(n).parts]
        require(len(found)==1,'expected one official top-level receipt')
        raw=z.read(found[0]);native=json.loads(raw)
        require(source.binding(raw)==cfg['metadata_member'] and native['source']==cfg['source'] and
                native['uncompressed_bytes']==cfg['original_uncompressed_bytes'] and
                native['scientific_evaluations']==native['old_log_reads']==0 and not native['full_zip_sha256_recomputed'],
                'different original metadata')
    return native,raw,receipt


def check_arrays(stage, files, native, donors):
    import numpy as np
    spec=native['source']
    inp=json.loads((stage/'input-identity.json').read_bytes())
    old='previous-natural/46223294760/' if spec['run_id']==46230665764 else (
        'administrative-input/r829-genuine-r827-byte-receipt-'+str(spec['run_id'])+'/')
    oldfiles=json.loads((stage/old/'all-original-member-hashes.json').read_bytes())
    original={n:v for n,v in oldfiles.items() if n.startswith('paid/') and n.endswith('.npz')}
    require(len(original)==17044,'wrong number of original R827 donor arrays')
    if spec['run_id']==46230665764:
        require(all(files.get(n)==v for n,v in original.items()),'inherited R827 array differs')
    else:
        observed=json.loads((donors['speed']/'staged-member-sha256.json').read_bytes())
        require(observed==oldfiles,'different entire previous R827 source and paid arrays')
    receipts=inp['settings']['receipts']
    require(set(receipts)==set(donors),'different original native donor interfaces')
    for role,directory in donors.items():
        require(digest((directory/'completed-provider-receipt.json').read_bytes())==receipts[role],
                'changed complete donor receipt '+role)
    seen=Counter()
    with (stage/'cost.jsonl').open('rb') as cost:
        for line in cost:
            row=json.loads(line)
            if row['event']!='saved':continue
            with np.load(stage/'paid'/row['file'],allow_pickle=False) as z:
                meta=json.loads(z['meta'].tobytes())
            require(plain(meta['semantic'])==plain([spec['identity'],row['kind'],row['key']]),
                    'typed original scientific object differs from its journal '+row['file'])
            seen[row['kind']]+=1
    require(dict(seen)==native['original']['saved_by_kind'],'different saved scientific objects')
    return seen


def restore(a):
    cfg=json.loads(a.provider.read_bytes())
    native_spec=cfg['source']
    run=native_spec['run_id']
    require(run in RUNS and a.state.name==RUNS[run][0] and not a.state.exists() and not a.state.is_symlink(),
            'incorrect or occupied scientific state')
    require(source.binding(Path(native_spec['original_request']).read_bytes())==native_spec['original_request_pin'] and
            a.bootstrap.is_file() and a.capacity_receipt.is_file() and a.administration.is_dir(),'missing source or donor records')
    donors=dict(meridian=a.meridian,cartesian=a.cartesian,angular=a.angular)
    if a.speed:donors['speed']=a.speed
    require((run==46230994758)==bool(a.speed),'incorrect additional R827 ancestor')
    start=time.monotonic()
    stage=a.state.with_name(a.state.name+'.restoring')
    stage.mkdir(exist_ok=False)
    with TemporaryDirectory(prefix='complete-annulus-meta-',dir=stage.parent) as tmp:
        native,metadata_bytes,metadata_debit=original_metadata(cfg,Path(tmp))
    spec=dict(native_spec,naturally_completed_at=native_spec['completed_at'],strong_etag=native['strong_etag'])
    official=transport.verified_metadata(spec)
    with OrderedOriginal(spec) as reader,ZipFile(reader) as z:
        entries=z.infolist();idx=source.inventory(entries)
        iraw=plain(idx).encode()
        require(source.binding(iraw)==native['full_member_index'] and len(idx)==native['archive_members'] and
                digest(plain([x['name'] for x in idx]).encode())==native['ordered_names_sha256'] and
                sum(x['bytes'] for x in idx)==native['uncompressed_bytes'],'different original ZIP inventory')
        cap=transport.space(stage,native['uncompressed_bytes']+6*GIB)
        reader.ordered()
        files={}
        for e in sorted(entries,key=lambda x:x.header_offset):
            path=stage/e.filename
            if e.is_dir():
                path.mkdir(parents=True,exist_ok=True)
                continue
            pin=source.copy_member(z,e,path)
            files[e.filename]=[pin['bytes'],pin['sha256']]
        debit=reader.verify()
    require(all(files[n]==[p['bytes'],p['sha256']] for n,p in native['native_documents'].items()),
            'changed native or historical document')
    end,statistics,prefixes=source.analyze(stage,idx,native_spec)
    gr=plain(statistics.pop('groups')).encode()
    require(source.binding(gr)==native['cost_groups'] and plain(statistics)==plain(native['original']) and
            prefixes==native['unchanged_earlier_journals'],'changed complete fee journal or frontier')
    arrays=check_arrays(stage,files,native,donors)
    hist=stage/'previous-natural'/str(run);hist.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(stage/n,hist/n)
    (hist/'complete-official-metadata-receipt.json').write_bytes(metadata_bytes)
    (hist/'all-original-member-index.json').write_bytes(iraw)
    (hist/'all-original-cost-groups.json').write_bytes(gr)
    write(hist/'all-original-member-hashes.json',files)
    shutil.copyfile(a.provider,hist/'authenticated-source.json')
    shutil.copytree(a.administration,hist/'new-ancestor-administration')
    shutil.copyfile(a.bootstrap,hist/'new-upload-bootstrap.json')
    shutil.copyfile(a.capacity_receipt,hist/'allocated-space.json')
    receipt=dict(source=official,received=debit,metadata=metadata_debit,all_paid_native_arrays=sum(arrays.values()),
                 saved_by_kind=dict(arrays),free_space=cap,actual_current=end['current'],exact_next=end['next'],
                 old_science_evaluations=0,new_science_evaluations=0,old_logs_read=0,
                 administrative_seconds=time.monotonic()-start)
    write(hist/'restored-checkpoint-receipt.json',receipt)
    stage.rename(a.state)
    transport.emit(receipt)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
            'public original-byte transport only')
    if sys.argv[1:2]==['prior']:
        prior(sys.argv[2],sys.argv[3:]);return
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='action',required=True)
    prep=sub.add_parser('capacity')
    prep.add_argument('--provider',required=True,type=Path)
    prep.add_argument('--receipt',required=True,type=Path)
    rec=sub.add_parser('restore')
    for k in ('provider','state','meridian','cartesian','angular','administration','bootstrap','capacity-receipt'):
        rec.add_argument('--'+k,required=True,type=Path)
    rec.add_argument('--speed',type=Path)
    a=ap.parse_args()
    if a.action=='capacity':capacity(a)
    else:restore(a)


if __name__=='__main__':main()
