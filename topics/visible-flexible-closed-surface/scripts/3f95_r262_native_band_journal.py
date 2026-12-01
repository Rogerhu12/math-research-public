"""Journal unmodified native band additions on a named, preallocated physical disk file.

The solver still uses one complete native LAPACK band. Every committed restart is
checked against the SHA of the entire physical band. The journal only saves the
column range which the next group of rows can touch.
"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import mmap
import os
from pathlib import Path
import runpy
import sys
import subprocess
import threading

import numpy as np

NATIVE_SHA = 'c77ef0af6ad5e26c271b8a8ec5f7bf94c2313850d32bd795925a570698039bd4'
ASSEMBLY_SHA = '63e7e92d774919dbf4970ac7c1f27eec990fc5cf9b63237c2f6cd7574b05be86'
GROUP = 128
METRICS = ('maximum_imaginary','maximum_real','maximum_asymmetry','covariance_points',
           'alias_pairs','largest_temporary','timing')


def handle_sha(f):
    f.seek(0)
    return hashlib.file_digest(f,'sha256').hexdigest()


def sha(p):
    with Path(p).open('rb') as f:
        return handle_sha(f)


def atomic(path, data):
    temp = path.with_suffix('.writing')
    with temp.open('w') as f:
        json.dump(data,f,sort_keys=True,allow_nan=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp,path)
    directory=os.open(path.parent,os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


class Journal:
    def __init__(self, folder, key):
        self.root = folder/key
        self.root.mkdir(parents=True,exist_ok=True)
        self.state = self.root/'state.json'
        self.pending = self.root/'pending.json'
        self.undo = self.root/'undo.bin'
        self.band = self.root/'physical.bin'
        self.shape = self.data = self.file = None

    def erase(self):
        for p in (self.pending,self.undo,self.state,self.band):
            p.unlink(missing_ok=True)

    def open(self,shape):
        self.shape = tuple(shape)
        old = json.loads(self.state.read_text()) if self.state.exists() else {}
        if old.get('status') != 'assembly':
            self.erase()
            old = {}
        size = int(np.prod(shape))*8
        self.file = self.band.open('r+b' if old else 'w+b')
        if not old:
            os.posix_fallocate(self.file.fileno(),0,size)
        if os.fstat(self.file.fileno()).st_size!=size:
            raise IOError('Incorrect physical band length')
        self.data = np.memmap(self.file,mode='r+',shape=shape,order='F',dtype=np.float64)
        self.data._mmap.madvise(mmap.MADV_RANDOM)
        if not old:
            self.done = 0
            self.stats = None
            atomic(self.state,self.record())
        else:
            if old['shape']!=list(shape):
                raise ValueError('Different native band shape')
            self.done = old['done']
            self.stats = old['stats']
            if self.pending.exists():
                saved = json.loads(self.pending.read_text())
                if saved['start']==self.done:
                    begin,end = saved['cols']
                    if self.undo.stat().st_size != (end-begin)*shape[0]*8 or sha(self.undo)!=saved['hash']:
                        raise IOError('Incomplete saved boundary block')
                    if begin<end:
                        snapshot=np.memmap(self.undo,mode='r',shape=(shape[0],end-begin),order='F',dtype=np.float64)
                        self.data[:,begin:end]=snapshot
                        del snapshot
                    self.flush()
                elif saved['stop']!=self.done:
                    raise ValueError('Mismatched native journal interval')
            if sha(self.band)!=old['sha256']:
                raise IOError('Committed physical matrix identity mismatch after recovery')
            self.pending.unlink(missing_ok=True)
            self.undo.unlink(missing_ok=True)
        return self.data

    def flush(self):
        self.data.flush()
        os.fsync(self.file.fileno())

    def record(self):
        return dict(status='assembly',done=self.done,stats=self.stats,
                    shape=self.shape,sha256=sha(self.band))

    def begin(self,start,stop,lo,hi):
        if self.pending.exists() or start!=self.done or not (0<=lo<=hi<=self.shape[1]):
            raise ValueError('Wrong assembly interval or active columns')
        temp=self.undo.with_suffix('.writing')
        with temp.open('wb') as f:
            self.data[:,lo:hi].T.tofile(f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp,self.undo)
        atomic(self.pending,dict(start=start,stop=stop,cols=[lo,hi],hash=sha(self.undo)))

    def commit(self,stop,stats):
        if not self.pending.exists():
            if stop!=self.done:
                raise ValueError('Unjournaled physical rows')
            return
        p=json.loads(self.pending.read_text())
        if stop!=p['stop'] or self.done!=p['start']:
            raise ValueError('Different committed row range')
        self.flush()
        self.done=stop
        self.stats=stats
        rec=self.record()
        atomic(self.state,rec)
        self.pending.unlink()
        self.undo.unlink()
        print(json.dumps(dict(native_rows_committed=stop,band_sha256=rec['sha256'])),flush=True)

    def factoring(self):
        if self.pending.exists():
            raise ValueError('Uncommitted update before native factorization')
        atomic(self.state,dict(status='factoring',done=self.done,shape=self.shape))


def interval_columns(linear,left,stop,nc):
    slices=[op[left:stop].tocsr(copy=False).indices for op in (linear.B0,linear.B1)]
    present=[a for a in slices if a.size]
    if not present:
        return 0,0
    return nc*min(int(a.min()) for a in present),nc*(1+max(int(a.max()) for a in present))


def attach_assembly(a,j):
    path=Path(a.__file__)
    if sha(path)!=ASSEMBLY_SHA:
        raise ValueError('Different physical Gram assembly')
    a._journal=j
    a._journal_columns=interval_columns
    a._journal_group=GROUP
    original=path.read_text()
    loop='        for left in range(0,len(linear.nodes),self.block):\n'
    end='        if not np.all(np.isfinite(self.normal_band))'
    if original.count(loop)!=1 or original.count(end)!=1:
        raise ValueError('Different native assembly control points')
    values=', '.join(METRICS)
    addition=(
        '        if _journal.stats is not None:\n'
        '            '+values+' = _journal.stats\n'
        '        group = self.block*max(1,_journal_group//self.block)\n'
        '        for left in range(_journal.done,len(linear.nodes),self.block):\n'
        '            if left%group==0:\n'
        '                _journal.commit(left,['+values+'])\n'
        '                stop=min(left+group,len(linear.nodes))\n'
        '                lo,hi=_journal_columns(linear,left,stop,nc)\n'
        '                _journal.begin(left,stop,lo,hi)\n')
    original=original.replace(loop,addition).replace(end,
        '        _journal.commit(len(linear.nodes), ['+values+'])\n'+end)
    exec(compile(original,str(path),'exec'),a.__dict__)


def fixture(folder):
    from scipy.sparse import csr_matrix
    import tempfile
    from types import SimpleNamespace
    with tempfile.TemporaryDirectory(dir=folder) as scratch:
        seed=np.random.default_rng(3856);n,nb,nc=91,21,3;shape=(18,nb*nc)
        ix=np.arange(n)//6
        a=np.zeros((n,nb));a[np.arange(n),ix]=1;a[np.arange(n),ix+2]=2
        linear=SimpleNamespace(B0=csr_matrix(a),B1=csr_matrix(a/3).tocsc())
        weights=seed.normal(size=(n,18,nc*3))
        def apply(target,i):
            base=nc*ix[i];target[:,base:base+nc*3]+=weights[i]
        reference=np.zeros(shape,order='F')
        for i in range(n): apply(reference,i)
        for cut in (0,5,16,17,63,90):
            j=Journal(Path(scratch),str(cut))
            target=j.open(shape)
            for left in range(0,n,16):
                stop=min(left+16,n);j.begin(left,stop,*interval_columns(linear,left,stop,nc))
                for i in range(left,stop):
                    apply(target,i)
                    if i==cut:break
                if i==cut:break
                j.commit(stop,[stop])
            target.flush();del target
            j.data=None;j.file.close()
            j=Journal(Path(scratch),str(cut));target=j.open(shape)
            for left in range(j.done,n,16):
                stop=min(left+16,n);j.begin(left,stop,*interval_columns(linear,left,stop,nc))
                for i in range(left,stop):apply(target,i)
                j.commit(stop,[stop])
            if target.tobytes(order='F')!=reference.tobytes(order='F'):
                raise ArithmeticError('Restart changed physical packed matrix')
            j.factoring();del target;j.data=None;j.file.close()
            j=Journal(Path(scratch),str(cut));target=j.open(shape)
            if np.any(target):raise ArithmeticError('Incomplete factor reused as a physical Gram')
            del target;j.data=None;j.file.close()
        print(json.dumps({'interruptions':6,'first_to_last_all_native_rows':n,'identical_F_order_bytes':int(np.prod(shape))*8}))


def main():
    p=argparse.ArgumentParser(add_help=False);p.add_argument('--scripts',type=Path);p.add_argument('--fixture',type=Path)
    args,tail=p.parse_known_args()
    if args.fixture:
        args.fixture.mkdir(exist_ok=True,parents=True)
        return fixture(args.fixture)
    s=args.scripts.resolve()
    native=s/'3f95_r262_paged_original_lapack.py'
    if sha(native)!=NATIVE_SHA:raise ValueError('Changed native DPB producer')
    spec=importlib.util.spec_from_file_location('r262_original_paged_journal',native)
    n=importlib.util.module_from_spec(spec);spec.loader.exec_module(n)
    tokens=[];index=0
    while index<len(tail):
        k=tail[index];v=tail[index+1];index+=2
        if k=='--out':continue
        value=Path(v)
        tokens.append([k,sha(value) if value.is_file() else v])
    tokens.extend([(p.name,sha(p)) for p in sorted(s.glob('*.py'))])
    tokens.extend([('self',sha(__file__)),('numpy',np.__version__)])
    import scipy
    tokens.append(('scipy',scipy.__version__))
    key=hashlib.sha256(json.dumps(tokens,sort_keys=True).encode()).hexdigest()
    j=Journal(Path(os.environ['R262_PAGED_WORK']),key)
    lock=(j.root/'lock').open('a+b')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    class Persistent(n.SharedBand):
        def allocate(self,shape):
            self.close();self.stop.clear()
            j.data=None
            self.data=j.open(shape)
            self.file=j.file
            self.thread=threading.Thread(target=self.guard,daemon=True)
            self.thread.start()
            return self.data
    n.SharedBand=Persistent
    original_module=n.module
    def module(scripts,name):
        m=original_module(scripts,name)
        if name=='3f95_r262_stream_linear.py':
            prior=m.bounded_band_check
            def wrap(core,counters):
                prior(core,counters)
                old=core.load
                def load(label,path):
                    obj=old(label,path)
                    if label=='m12_complete_Gram_assembly_only':
                        old_np=obj.np
                        attach_assembly(obj,j)
                        obj.np=old_np
                    return obj
                core.load=load
                return core
            m.bounded_band_check=wrap
        return m
    n.module=module
    old_solve=n.solve
    def solve(core,h,bands,lam,gradient):
        j.factoring()
        return old_solve(core,h,bands,lam,gradient)
    n.solve=solve
    try:
        n.main()
        j.erase()
    finally:
        lock.close()

def lineage():
    script=Path(__file__).resolve()
    original=script.with_name('3f95_r262_paged_lineage.py')
    call=subprocess.run
    def run(cmd,*args,**kwargs):
        if len(cmd)>2 and Path(cmd[2]).name=='3f95_r262_paged_original_lapack.py':
            cmd=list(cmd)
            cmd[2]=str(script)
        return call(cmd,*args,**kwargs)
    subprocess.run=run
    sys.argv.remove('--lineage')
    sys.argv[0]=str(original)
    try:
        runpy.run_path(str(original),run_name='__main__')
    finally:
        subprocess.run=call


if __name__=='__main__':
    if '--lineage' in sys.argv:
        lineage()
    else:
        main()

