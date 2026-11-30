"""Keep original q20 fixed-g partials in radial blocks and the original global J in direct CSC."""
import hashlib
import json
import os
from pathlib import Path
import resource
import sys
import tempfile
import traceback

import numpy as np
from scipy.integrate import _bvp

HERE=Path(__file__).resolve()
sys.path.insert(0,str(HERE.parents[2]/'resume_20261128/design'))
import direct_csc_collocation as direct
from cone_newton_trace import install as trace_newton, observe_object


def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def event(out,kind,**fields):
    row=dict(event=kind,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**fields)
    with (out/'storage-events.jsonl').open('a') as log:
        log.write(json.dumps(row,allow_nan=False)+'\n')
    print(json.dumps(row,allow_nan=False),flush=True)


def partials(owner,x,y,p,folder):
    # Upstream AdaptFlow handles its Fourier derivatives in groups of 64 radial points.
    # Preserve those exact group boundaries, including the final short group.
    n,m=y.shape; k=len(p)
    def mapped(shape):
        with tempfile.TemporaryFile(dir=folder) as f:
            return np.memmap(f,dtype=np.float64,mode='w+',shape=shape)
    state=mapped((n,n,m)); controls=mapped((n,k,m))
    for lo in range(0,m,64):
        sl=slice(lo,min(m,lo+64))
        a,b=owner(x[sl],y[:,sl],p)
        state[:,:,sl]=a
        controls[:,:,sl]=b
    return state,controls


def independent_check(obj,x,y,p,coupling,packet,out):
    """Test the unchanged physical prefix on original material samples and a complete local J."""
    r=packet['response']
    full=obj.bridge.sigma*obj.q*y[obj.iz:,-1]
    if not np.array_equal(full,packet['request']['height']):raise ValueError('Changed physical inlet')
    obj.tail=coupling.AffineTailForInnerBVP(full,r,obj.M)
    # Include two whole/partial internal Fourier batches; exercise all columns and both BC endpoints.
    pick=slice(len(x)//2,len(x)//2+67)
    xx=x[pick]; yy=y[:,pick]; n,m=yy.shape; k=len(p); h=np.diff(xx)
    xm=xx[:-1]+.5*h
    _,ym,_,_=_bvp.collocation_fun(obj.fun,yy,p,xx,h)
    orig=obj.fun_jac(xx,yy,p); split=partials(obj.fun_jac,xx,yy,p,out)
    mid=obj.fun_jac(xm,ym,p); sm=partials(obj.fun_jac,xm,ym,p,out)
    def identical(a,b):return (a.shape==b.shape and a.dtype==b.dtype and np.array_equal(a.view('u8'),b.view('u8')))
    for a,b in zip((*orig,*mid),(*split,*sm)):
        if not identical(a,b):raise ValueError('A physical partial changed with radial storage')
    ba,bb,bp=obj.bc_jac(y[:,0],y[:,-1],p)
    ij=_bvp.compute_jac_indices(n,m,k)
    a=_bvp.construct_global_jac(n,m,k,*ij,h,orig[0],mid[0],orig[1],mid[1].copy(),ba,bb,bp)
    b=direct.construct(n,m,k,None,None,h,split[0],sm[0],split[1],sm[1],ba,bb,bp,radial_block=16)
    if not (identical(a.data,b.data) and np.array_equal(a.indptr,b.indptr) and np.array_equal(a.indices,b.indices)):
        raise ValueError('Direct CSC differs from every original stored coefficient')
    # The transfer does not delete any nonzero, including subnormal values.
    kept=int(np.count_nonzero(b.data))
    b.eliminate_zeros()
    if b.nnz!=kept or (a!=b).nnz:raise ValueError('Exact-zero storage cleanup changed J')
    return dict(actual_nodes=len(x),state_rows=n,control_rows=k,sample_nodes=m,angles=obj.nt,
                boundary_shape=list(bp.shape),old_stored_entries=a.nnz,numerical_nonzeros=b.nnz,
                full_CSC_data_sha256=hashlib.sha256(a.data).hexdigest(),
                old_and_mapped_partials_bitwise=True,original_SciPy_and_direct_CSC_bitwise=True,
                original_physical_height_equal=True)


def install(obj,out):
    import f6curve_domain_newton as domain
    original_factor=domain.splu
    def factor(matrix):
        stored=matrix.nnz
        matrix.eliminate_zeros()
        event(out,'same_SuperLU_start',stored=stored,nonzero=matrix.nnz)
        try:result=original_factor(matrix)
        except BaseException:
            event(out,'actual_factor_exception',trace=traceback.format_exc());raise
        event(out,'same_SuperLU_return',L_U_nonzeros=result.nnz)
        return result
    domain.splu=factor
    hashes,_=direct.install(radial_block=16,record=lambda row:event(out,'complete_direct_CSC',**row))
    event(out,'original_SciPy_CSC_sources',hashes=hashes)
    trace=trace_newton(out/'Newton-diagnostic')
    observe_object(obj,trace)
    original_event=trace.event
    def report(**row):
        original_event(**row)
        if row['event'] in ('accepted_original_newton_step','original_newton_base'):
            f=trace.dest/row['field']
            event(out,'actual_prefix_newton_step' if 'iteration' in row else 'actual_prefix_mesh_base',
                  file=f.name,sha256=digest(f),nodes=len(trace.mesh),iteration=row.get('iteration'),alpha=row.get('alpha'))
    trace.event=report
    owner=obj.fun_jac
    def mapped(x,y,p):
        event(out,'physical_partial_start',points=len(x))
        try:return partials(owner,x,y,p,out)
        except BaseException:
            event(out,'actual_partial_exception',trace=traceback.format_exc());raise
    obj.fun_jac=mapped
