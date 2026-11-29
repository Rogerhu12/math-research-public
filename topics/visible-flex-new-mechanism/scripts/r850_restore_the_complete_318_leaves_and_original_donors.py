"""Restore the complete R850 318-leaf allocation at the unchanged native scientific paths."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile
import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r850_read_second_complete_native_archive_and_costs import (SOURCE,IDENTITY,ROOTS,PRE,REQUEST,LEAF,
        analyze,check as require,inventory,plain,digest,binding,copy_member)
GIB=2**30


def write(path,obj):
    path.write_text(plain(obj)+'\n')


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
    import r811_receive_natural_R805_angular_material as angular
    import r827_restore_first_natural_cartesian_block as speed
    mapping={'angular':angular,'speed':speed}
    require(name in mapping,'unexpected historical administrative entry')
    module=mapping[name]
    module.CheckpointBytes=OriginalStream
    sys.argv=[module.__file__,*argv]
    module.main()


def capacity(a):
    """Put the large read-only angular donor on a separate runner volume when available."""
    cfg=json.loads(a.provider.read_bytes())
    total=cfg['original_uncompressed_bytes']
    run=cfg['source']['run_id']
    require(run==SOURCE['run_id'] and Path.cwd().resolve()==Path(os.environ['GITHUB_WORKSPACE']).resolve(),
            'unexpected runner or source')
    root=Path.cwd()
    angular=root/'r827-original-r805'
    require(not angular.exists() and not angular.is_symlink(),'angular donor exists before staging')
    previous=shutil.disk_usage(root).free
    required=51817703+21523247952+25472604979+18917191811+total+10*GIB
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



def official_native(pin,tmp):
    arc=tmp/'official-metadata.zip';debit=transport.receive(pin['metadata_allocation'],arc)
    with ZipFile(arc) as z:
        names=[r['name'] for r in inventory(z.infolist())]
        target=[n for n in names if PurePosixPath(n).name=='complete-r850-213-original-provider.json']
        require(len(target)==1,'ambiguous actual completed R850 native provider')
        raw=z.read(target[0]);rep=json.loads(raw)
        require(binding(raw)==pin['metadata_member'] and rep['source']==SOURCE and rep['total_leaves']==318 and
                rep['old_logs_read']==rep['science_evaluations']==0 and not rep['full_source_zip_hash_recomputed'] and
                rep['original_uncompressed_bytes']==pin['original_uncompressed_bytes'] and
                rep['source_request']==binding(Path(REQUEST).read_bytes()),'different official original document')
    return rep,raw,debit


def restore(a):
    import numpy as np
    p=json.loads(a.provider.read_bytes());start=time.monotonic()
    require(p['source']==SOURCE and a.state.name=='r850-paid-state' and not a.state.exists()
            and not a.state.is_symlink(),'different original source or occupied scientific output')
    stage=a.state.with_name(a.state.name+'.restoring');stage.mkdir(exist_ok=False)
    with TemporaryDirectory(prefix='r850-source-meta-',dir=stage.parent) as tmp:
        rep,raw,meta=official_native(p,Path(tmp))
    spec=dict(SOURCE,strong_etag=rep['strong_etag'])
    official=transport.verified_metadata(spec)
    with OrderedOriginal(spec) as rd,ZipFile(rd) as z:
        infos=z.infolist();idx=inventory(infos);iraw=plain(idx).encode()
        require(binding(iraw)==rep['inventory'] and len(idx)==rep['archive_members'] and
                digest(plain([x['name'] for x in idx]).encode())==rep['ordered_names_sha256'] and
                sum(x['bytes'] for x in idx)==rep['original_uncompressed_bytes'],'different whole original directory')
        free=transport.space(stage,rep['original_uncompressed_bytes']+6*GIB)
        rd.ordered();files={}
        for i in sorted(infos,key=lambda item:item.header_offset):
            f=stage/i.filename
            if i.is_dir():f.mkdir(exist_ok=True,parents=True);continue
            files[i.filename]=copy_member(z,i,f)
        transfer=rd.verify()
    require(all(files[n]==v for n,v in rep['documents'].items()),'changed original root or historical document')
    end,counts=analyze(stage,idx,rep['documents']);grp=plain(counts.pop('groups')).encode()
    require(binding(grp)==rep['cost_groups'] and counts==rep['counts'],'changed complete cost or real uncomputed entry')
    old=json.loads((stage/PRE/'all-original-member-hashes.json').read_bytes())
    for name,(length,sha) in old.items():
        if name.startswith('paid/'):
            require(files[name]==dict(bytes=length,sha256=sha),'changed prior physical array '+name)
    inp=json.loads((stage/'input-identity.json').read_bytes())
    for label,path in [('meridian',a.meridian),('cartesian',a.cartesian),('angular',a.angular),('speed',a.speed)]:
        require(digest((path/'completed-provider-receipt.json').read_bytes())==inp['settings']['receipts'][label],
                'changed original external donor '+label)
    checked=0
    with (stage/'cost.jsonl').open('rb') as journal:
        for line in journal:
            row=json.loads(line)
            if row['event']!='saved':continue
            with np.load(stage/'paid'/row['file'],allow_pickle=False) as data:
                declaration=json.loads(data['meta'].tobytes())
            require(plain(declaration['semantic'])==plain([IDENTITY,row['kind'],row['key']]),'different complete native science inputs')
            checked+=1
    require(checked==counts['events']['saved'],'incomplete native verification')
    history=stage/'previous-natural'/str(SOURCE['run_id']);history.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(stage/n,history/n)
    (history/'original-official-native-metadata.json').write_bytes(raw)
    (history/'full-original-inventory.json').write_bytes(iraw)
    (history/'all-original-cost-groups.json').write_bytes(grp)
    write(history/'all-original-member-hashes.json',{n:[p['bytes'],p['sha256']] for n,p in files.items()})
    for new,name in [(a.provider,'source.json'),(a.capacity_receipt,'capacity.json'),(a.bootstrap,'upload-bootstrap.json')]:
        shutil.copyfile(new,history/name)
    shutil.copytree(a.ancestor_state,history/'new-ancestor-administration')
    result=dict(official=official,original_metadata=meta,verified_whole_zip=transfer,read_roots=rep['documents'],
        real_leaves=318,parent_leaves=203,new_previous_leaves=115,retained_scientific_units=checked,
        frontier=end['next'],current_q=end['current']['q'],applied_debit=counts['this_run'],space=free,
        old_science_evaluations=0,new_science_evaluations=0,old_logs_read=0,administrative_seconds=time.monotonic()-start)
    write(history/'restored-checkpoint-receipt.json',result)
    stage.rename(a.state);transport.emit(result)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
            'public original-byte transport only')
    if sys.argv[1:2]==['prior']:prior(sys.argv[2],sys.argv[3:]);return
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='action',required=True)
    alloc=sub.add_parser('capacity');alloc.add_argument('--provider',required=True,type=Path);alloc.add_argument('--receipt',required=True,type=Path)
    rec=sub.add_parser('restore')
    for k in ('provider','state','meridian','cartesian','angular','speed','ancestor-state','bootstrap','capacity-receipt'):
        rec.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args()
    if a.action=='capacity':capacity(a)
    else:restore(a)


if __name__=='__main__': main()
