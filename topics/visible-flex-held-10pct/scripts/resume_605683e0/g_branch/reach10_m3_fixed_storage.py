"""Restore the actual 121-state Jacobian base and its 122 by 40 disk, retaining all physical coefficients."""
import gc
import gzip
import json
import sys
import tempfile
import traceback
from pathlib import Path

import numpy as np
from scipy.integrate import _bvp

import reach10_m3_native_dn as dn
from reach10_m3_disk_joint import DESIGN
sys.path.insert(0,str(DESIGN))
import direct_csc_collocation as direct


def state(root,affine,terminal,req,live,events,expected):
    meta=dn.unique(root,'return.json');tail=dn.unique(affine,'state.npz').parent
    report=dn.read(meta);rr=report['complete_original_step'];file=meta.parent/rr['file']
    previous=dn.unique(terminal,'run.json')
    rec=dn.read(previous)
    print(json.dumps(dict(event='archived_exact_memory_failure',trace=rec.get('traceback'),raw=rr)),flush=True)
    if (rec.get('error')!='MemoryError()' or dn.hashfile(file)!=rr['sha256'] or rr['checkpoint_ordinal']!=1
            or report['scientific_source']!=req):raise ValueError('Different original frozen 40-mode J base')
    with np.load(file,allow_pickle=False) as z:
        actual=[z[k].copy() for k in ('x','y','p','pscale')]
    if not all(np.array_equal(a,b) for a,b in zip(actual,expected,strict=True)):
        raise ValueError('The complete previously attempted 121-state base has changed')
    ar=dn.read(tail/'return.json');pkt=tail/'packet.json.gz'
    raw=json.loads(gzip.decompress(pkt.read_bytes()))
    if (dn.hashfile(tail/'state.npz')!=ar['state_sha256'] or dn.hashfile(pkt)!=ar['packet_sha256']
            or raw['source']!=req or raw['request']!=dict(height=req['height'],jacobian=True,audit=True)
            or ar['full_height_jet_jacobian_shape']!=[122,40] or len(raw['response']['heightJetJacobian'])!=4880):
        raise ValueError('Different complete 64 by 44 disk or physical affine center')
    class First(live):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            with np.load(tail/'state.npz') as z:self.previous=z['b'].copy()
            self.calls=1;self.key=np.array(req['height']);self.value=raw['response']
            f=self.record_prefix.with_name(self.record_prefix.name+'_0001.json.gz');f.hardlink_to(pkt)
            out=events/'disk-0001-restored';out.mkdir()
            for f in (tail/'state.npz',pkt,tail/'return.json'):(out/f.name).hardlink_to(f)
            dn.publish(out)
    return actual,First


def mapped(fun,block,out):
    def calc(x,y,p):
        n,m=y.shape;k=len(p)
        def alloc(shape):
            with tempfile.TemporaryFile(dir=out) as f:return np.memmap(f,mode='w+',dtype=np.float64,shape=shape)
        dy=alloc((n,n,m));dp=alloc((n,k,m))
        for left in range(0,m,block):
            sl=slice(left,min(left+block,m))
            a,b=fun(x[sl],y[:,sl],p)
            dy[:,:,sl]=a;dp[:,:,sl]=b
            del a,b
            gc.collect()
        return dy,dp
    return calc


def install(fun,bc,x,y,p,opts,field):
    import f6curve_domain_newton as domain
    emit=lambda **kw:print(json.dumps(kw,allow_nan=False),flush=True)
    # Use a complete short original collocation system including actual full physical BC.
    # Do not force an artificial local state into a domain or an affine Jacobian.
    sl=slice(len(x)//2,len(x)//2+9);xx=x[sl];yy=y[:,sl];n,m=yy.shape;k=len(p);h=np.diff(xx)
    _,mid,*_=_bvp.collocation_fun(fun,yy,p,xx,h)
    ja,pa=opts['fun_jac'](xx,yy,p);jb,pb=opts['fun_jac'](xx[:-1]+.5*h,mid,p)
    bca,bcb,bcp=opts['bc_jac'](y[:,0],y[:,-1],p)
    ia,ib=_bvp.compute_jac_indices(n,m,k)
    old=_bvp.construct_global_jac(n,m,k,ia,ib,h,ja,jb,pa,pb.copy(),bca,bcb,bcp)
    new=direct.construct(n,m,k,None,None,h,ja,jb,pa,pb,bca,bcb,bcp,radial_block=8)
    if (not np.array_equal(old.data.view('u8'),new.data.view('u8')) or
            not np.array_equal(old.indptr,new.indptr) or not np.array_equal(old.indices,new.indices)):
        raise ValueError('The actual original CSC differs coefficientwise')
    emit(event='full_sample_CSC_identical',states=n,controls=k,rows=bcp.shape[0],original_samples=m,stored=old.nnz)
    original_factor=domain.splu
    def factor(A):
        before=A.nnz;A.eliminate_zeros()
        emit(event='same_original_SuperLU_start',whole_rows=A.shape[0],stored=before,nonzero=A.nnz)
        try:result=original_factor(A)
        except BaseException:
            emit(event='original_factor_exception',trace=traceback.format_exc());raise
        emit(event='same_original_SuperLU_return',factor_nonzeros=result.nnz)
        return result
    domain.splu=factor
    _,undo=direct.install(radial_block=8,record=lambda r:emit(event='complete_original_CSC',**r))
    def restore():
        domain.splu=original_factor
        undo()
    return restore
