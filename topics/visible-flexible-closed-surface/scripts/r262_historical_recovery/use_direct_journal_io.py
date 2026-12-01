"""Read authenticated large journal files outside the filesystem page cache."""
import argparse
import hashlib
import importlib.util
import mmap
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve()
SOURCE=HERE.parent/'runtime-topic/scripts/3f95_r262_native_band_journal.py'
if not SOURCE.is_file():
    SOURCE=HERE.parent.parent/'3f95_r262_native_band_journal.py'


def streamed(h):
    h.seek(0)
    name=Path(h.name)
    size=os.fstat(h.fileno()).st_size
    if name.name!='physical.bin' or size<1<<20:
        return hashlib.file_digest(h,'sha256').hexdigest()
    chunk=2<<20
    digest=hashlib.sha256()
    with mmap.mmap(-1,chunk) as buf:
        try:
            fd=os.open(name,os.O_RDONLY|os.O_DIRECT)
            try:
                for off in range(0,size,chunk):
                    length=min(chunk,size-off)
                    mv=memoryview(buf)[:length]
                    try:
                        if os.preadv(fd,[mv],off)!=length:
                            raise IOError('Incomplete direct read')
                        digest.update(mv)
                    finally:
                        mv.release()
            finally:
                os.close(fd)
            return digest.hexdigest()
        except OSError:
            digest=hashlib.sha256()
            h.seek(0)
            off=0
            while block:=h.read(chunk):
                digest.update(block)
                os.posix_fadvise(h.fileno(),off,len(block),os.POSIX_FADV_DONTNEED)
                off+=len(block)
            return digest.hexdigest()


def single_copy_moment(spectrum,frequency,N):
    import numpy as np
    wrapped=np.mod(frequency,N)
    index=np.minimum(wrapped,N-wrapped)
    values=spectrum[:,index]
    np.conjugate(values,out=values,where=(wrapped<=N//2)[None,...,None,None])
    if len(values)==1:
        values=np.lib.stride_tricks.as_strided(values,shape=values.shape,strides=(values.nbytes,*values.strides[1:]))
    return values


def main():
    import numpy as np
    if '--fixture' in sys.argv:
        import tempfile
        with tempfile.TemporaryDirectory(dir=HERE.parent) as d:
            p=Path(d)/'physical.bin'
            p.write_bytes(os.urandom((5<<20)+2048))
            with p.open('rb') as f:
                actual=streamed(f)
                f.seek(0)
                assert actual==hashlib.file_digest(f,'sha256').hexdigest()
        import numpy as np
        rng=np.random.default_rng(1729)
        for k in (1,4,8):
            z=rng.normal(size=(k,129,3,3))+1j*rng.normal(size=(k,129,3,3))
            z[:,0,0,0]=complex(-0.,-0.)
            q=rng.integers(-400,400,(37,37));wrap=q%256;index=np.minimum(wrap,256-wrap)
            original=np.where((wrap<=128)[None,...,None,None],z[:,index].conj(),z[:,index])
            new=single_copy_moment(z,q,256)
            assert original.strides==new.strides and original.tobytes()==new.tobytes()
            a=rng.normal(size=(37,3))+1j*rng.normal(size=(37,3))
            b=rng.normal(size=(37,3))+1j*rng.normal(size=(37,3))
            contract=lambda f:np.einsum('ic,sijcd,jd->sij',a,f,b,optimize=True)
            assert contract(original).tobytes()==contract(new).tobytes()
        print('exact direct-read SHA on five MiB plus a 2048-byte trailing sector')
        return
    spec=importlib.util.spec_from_file_location('r262_native_journal',SOURCE)
    j=importlib.util.module_from_spec(spec);spec.loader.exec_module(j)
    import keep_native_factor
    keep_native_factor.install(importlib.util,j,sys.modules[__name__])
    if '--out' in sys.argv and Path(sys.argv[sys.argv.index('--out')+1]).parent.name in ('h2-c2-m48-03','h2-c2-m48-g12-04r1'):
        import keep_actual_trial
        target=Path(os.environ.get('R262_NATIVE_TRIAL_CHECKPOINTS',HERE.parent/'original-native-paged'/Path(sys.argv[sys.argv.index('--out')+1]).parent.name))
        keep_actual_trial.install(importlib.util,target)
    untouched_argv=[str(HERE),*sys.argv[1:]]
    if os.environ.get('R262_DETACHED_NATIVE_OBSERVER')=='1' and '--out' in sys.argv:
        stage=Path(sys.argv[sys.argv.index('--out')+1]).parent.name
        if stage in ('h2-c2-m48-03','h2-c2-m48-g12-04r1'):
            import detached_native_observer
            detached_native_observer.install(importlib.util,j,untouched_argv)
    j.handle_sha=streamed
    j.GROUP=32
    if '--grid' in sys.argv and 'm48-g12-04' in sys.argv[sys.argv.index('--grid')+1]:
        old_journal_init=j.Journal.__init__
        def disk_journal(self,folder,key):
            persistent_root=Path(os.environ.get('R262_HISTORICAL_PERSISTENT_BANDS',HERE.parent/'original-native-band-disk'))
            logical=folder/key
            if persistent_root.is_dir() and persistent_root.resolve()!=folder.resolve() and not logical.exists():
                disk=persistent_root/key
                disk.mkdir(exist_ok=True)
                logical.symlink_to(disk,target_is_directory=True)
            old_journal_init(self,folder,key)
        j.Journal.__init__=disk_journal
    before=j.attach_assembly
    def attach(a,journal):
        before(a,journal)
        loader=a.load_helper
        def helper(path):
            original=loader(path)
            original.positive_exponential_moment=single_copy_moment
            return original
        a.load_helper=helper
        original_init=a.CompleteGramNormalAssemblyOnly.__init__
        def init(self,linear,*args,**kw):
            import json
            if keep_native_factor.resume(self,journal,len(linear.nodes)):
                return
            if linear.shape[1]>=100000:
                record=json.loads(journal.state.read_text()) if journal.state.exists() else {}
                if record.get('status')!='assembly' or record.get('done',0)<len(linear.nodes):
                    import lean_native_assembly as lean
                    lean.capture(linear,journal,SOURCE.parent,untouched_argv)
            if hasattr(linear.residual,'_mmap'):
                linear.residual._mmap.madvise(mmap.MADV_DONTNEED)
            previous=a.np
            class FiniteChunks:
                def __getattr__(self,name):
                    return getattr(previous,name)
                def isfinite(self,value,*more,**options):
                    if not more and not options and isinstance(value,np.memmap) and value.ndim==2 and value.nbytes>=1<<26:
                        for start in range(0,value.shape[1],256):
                            if not np.isfinite(value[:,start:start+256]).all():
                                return False
                            value._mmap.madvise(mmap.MADV_DONTNEED)
                        return True
                    return previous.isfinite(value,*more,**options)
            a.np=FiniteChunks()
            try:
                original_init(self,linear,*args,**kw)
                state=json.loads(journal.state.read_text())
                if state['status']!='assembly' or state['done']!=len(linear.nodes):
                    raise ValueError('Incomplete unregularized physical assembly')
                j.atomic(journal.root/'complete-physical-assembly.json',dict(original_band=state,original_assembly=self.receipt))
            finally:
                a.np=previous
        a.CompleteGramNormalAssemblyOnly.__init__=init
    j.attach_assembly=attach
    native_flush=j.Journal.flush
    def flush(self):
        native_flush(self)
        self.data._mmap.madvise(mmap.MADV_DONTNEED)
        os.posix_fadvise(self.file.fileno(),0,0,os.POSIX_FADV_DONTNEED)
    j.Journal.flush=flush
    if '--lineage' not in sys.argv:
        return j.main()
    previous=subprocess.run
    def run(cmd,*args,**kw):
        if len(cmd)>2 and Path(cmd[2])==SOURCE:
            cmd=[*cmd[:2],str(HERE),*cmd[3:]]
        return previous(cmd,*args,**kw)
    subprocess.run=run
    try:
        j.lineage()
    finally:
        subprocess.run=previous


if __name__=='__main__':
    main()
