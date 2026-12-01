"""Assemble the original physical band after releasing the nonlinear solver's memory."""
import fcntl
import hashlib
import importlib.util
import json
import mmap
import os
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix

import use_direct_journal_io as io


def sha(p):
    with Path(p).open('rb') as f:
        return io.streamed(f)


def load(path,label):
    spec=importlib.util.spec_from_file_location(label,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def capture(linear,journal,scripts,args,handoff=True):
    root=journal.root
    z=root/'native-input.npz';meta=root/'native-input.json'
    it=sorted(linear.factors)
    if not meta.exists():
        data=dict(nodes=linear.nodes,pm=linear.basis.pm,zm=linear.basis.zm,modes=linear.basis.modes,
                  keys=np.array(it),lower=np.stack([linear.factors[k][0] for k in it]),
                  upper=np.stack([linear.factors[k][1] for k in it]))
        for key,m in [('B0',linear.B0),('B1',linear.B1)]:
            m=m.tocsr(copy=False)
            data.update({key+'_'+n:getattr(m,n) for n in ('data','indices','indptr')})
        tmp=root/'native-input.partial'
        with tmp.open('wb') as f:np.savez_compressed(f,**data)
        os.replace(tmp,z)
        j=dict(key=root.name,sig=linear.sig,hashes=[linear.hashes[i] for i in range(len(linear.hashes))],
               source_dir=str(linear.dir),pack_hash=sha(z),scripts=str(scripts),worker=str(Path(__file__).resolve()),
               shape=linear.shape,nb=linear.basis.nb,na=linear.basis.na,N=linear.N,block=linear.block,
               bandwidth=linear.bandwidth,raw_argv=args)
        tmp=root/'native-input.json.partial'
        tmp.write_text(json.dumps(j,sort_keys=True));os.replace(tmp,meta)
    m=json.loads(meta.read_text())
    if m['key']!=root.name or m['sig']!=linear.sig or m['pack_hash']!=sha(z) or m['raw_argv']!=args:
        raise ValueError('Different physical assembly capture')
    if not handoff:return
    print('continuing original radial eight-row contractions in the standalone memory budget',root.name,flush=True)
    os.execv(sys.executable,[sys.executable,'-u',str(Path(__file__).resolve()),str(root)])


def authenticate_binding(argv):
    def arg(k):
        return Path(argv[argv.index(k)+1])
    result=arg('--out')
    f=Path(str(result)+'.initial-binding.json')
    if f.exists() and not result.exists():
        b=json.loads(f.read_text())
        if b['field_sha256']!=sha(arg('--initial-field')) or b['actual_old_result_sha256']!=sha(arg('--initial-result')) or b['actual_transfer_receipt_sha256']!=sha(arg('--transfer-receipt')):
            raise ValueError('Rejected inconsistent unfinished warm binding')
        os.replace(f,f.with_name('before-native-assembly-'+sha(f)+'.json'))


def main():
    root=Path(sys.argv[1]);jmod=load(io.SOURCE,'journal_for_lower_rss')
    jmod.handle_sha=io.streamed;jmod.GROUP=32
    m=json.loads((root/'native-input.json').read_text())
    if root.name!=m['key'] or sha(root/'native-input.npz')!=m['pack_hash']:raise ValueError('Different input')
    scripts=Path(m['scripts'])
    gram=load(scripts/'2ecf-m12-complete-gram-assembly-only.py','frozen_assembly_lean')
    j=jmod.Journal(root.parent,root.name)
    gate=(root/'lock').open('a+b')
    fcntl.flock(gate,fcntl.LOCK_EX)
    jmod.attach_assembly(gram,j)
    old_load=gram.load_helper
    def get_helper(path):
        obj=old_load(path);obj.positive_exponential_moment=io.single_copy_moment
        return obj
    gram.load_helper=get_helper

    class NP:
        def __getattr__(self,key):return getattr(np,key)
        def zeros(self,shape,*a,**kw):
            if kw=={'order':'F'} and shape==(6*m['na'],m['shape'][1]):return j.open(shape)
            return np.zeros(shape,*a,**kw)
        def isfinite(self,x,*a,**kw):
            if x is j.data:
                for i in range(0,x.shape[1],256):
                    if not np.isfinite(x[:,i:i+256]).all():return False
                    x._mmap.madvise(mmap.MADV_DONTNEED)
                return True
            return np.isfinite(x,*a,**kw)
    gram.np=NP()
    ext=load(scripts/'3f95_r262_external_training.py','original_frozen_batch_column')
    class Linear:
        def get(self,i):
            if self.last!=i:
                with np.load(Path(m['source_dir'])/f'batch-{i:04d}.npz',allow_pickle=False) as f:
                    if int(f['index'])!=i or str(f['binding'])!=m['sig']:raise ValueError('Foreign batch')
                    v={k:f[k] for k in ('Xs','Xt','bb','weight')}
                if [ext.digest(a) for a in v.values()]!=m['hashes'][i]:raise ValueError('Changed jet array')
                self.record=v;self.last=i
            return self.record
    l=Linear();l.last=None
    l.shape=tuple(m['shape']);l.bandwidth=m['bandwidth'];l.N=m['N'];l.block=m['block']
    with np.load(root/'native-input.npz',allow_pickle=False) as z:
        l.nodes=z['nodes']
        l.basis=SimpleNamespace(pm=z['pm'],zm=z['zm'],modes=z['modes'],nb=m['nb'],na=m['na'])
        lo,hi=z['lower'],z['upper']
        l.factors={int(k):(a,b) for k,a,b in zip(z['keys'],lo,hi)}
        for key in ('B0','B1'):
            setattr(l,key,csr_matrix(tuple(z[key+'_'+n] for n in ('data','indices','indptr')),shape=(len(l.nodes),m['nb'])))
    for k in ('Xs','Xt','bb','weight'):setattr(l,k,ext.BatchColumn(l,k))
    original_flush=j.flush
    def flush():
        original_flush()
        j.data._mmap.madvise(mmap.MADV_DONTNEED)
        os.posix_fadvise(j.file.fileno(),0,0,os.POSIX_FADV_DONTNEED)
    j.flush=flush
    result=gram.CompleteGramNormalAssemblyOnly(l)
    if result.receipt['assembled_points']!=l.N*len(l.nodes) or j.done!=len(l.nodes):
        raise ValueError('Incomplete true native Gram')
    print('standalone worker verified all original physical rows',j.done,flush=True)
    gate.close()
    if '--only-assemble' in sys.argv:return
    argv=m['raw_argv'];authenticate_binding(argv)
    os.execv(sys.executable,[sys.executable,'-u',*argv])


if __name__=='__main__':main()
