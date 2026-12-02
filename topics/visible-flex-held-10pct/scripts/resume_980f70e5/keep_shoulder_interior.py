"""Recover the keep shoulder's full 32 fixed-metric height variations from its authenticated original rows."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import sys
import tarfile
import zipfile
from paid_keep_cap import KEEP_SHA,KEEP_TAR,KEEP_REPORT,TARGET


def sha(p):
    with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()


def read(p):return json.loads(p.read_bytes())


def write(p,obj):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n');tmp.replace(p)


def prepare(a):
    source=a.archive;assert sha(source)==KEEP_SHA;work=a.work;work.mkdir(exist_ok=True,parents=True)
    with zipfile.ZipFile(source) as zz:
        raw=zz.read('checkpoint-columns.json');assert hashlib.sha256(raw).hexdigest()==KEEP_REPORT
        c=json.loads(raw);assert c['target']==TARGET and c['phase']=='columns' and c['parent_center_artifact']=='15589554169'
        path=work/'paid-columns.tar.gz'
        with zz.open('checkpoint-columns.tgz') as q,path.open('wb') as o:shutil.copyfileobj(q,o,1<<20)
    assert sha(path)==KEEP_TAR
    paths=['annulus/field-001.npz','annulus/geometry-001.json','annulus/history.json','shoulder/regular-port-48.json','shoulder/dirichlet-001/state.npz','shoulder/dirichlet-001/physical.npz','shoulder/dirichlet-001/summary.json','shoulder-only/shoulder-only.json','shoulder-bound/shoulder-dn.npz','shoulder-bound/shoulder-dn.json']
    with tarfile.open(path,'r:gz') as tf:
        members={str(PurePosixPath(m.name)):m for m in tf if str(PurePosixPath(m.name)) in paths}
        for n in paths:
            m=members[n];assert m.isfile() or m.islnk(),n
            dest=work/'keep'/n;dest.parent.mkdir(parents=True,exist_ok=True)
            with tf.extractfile(m) as q,dest.open('wb') as o:shutil.copyfileobj(q,o,1<<20)
    h={n:sha(work/'keep'/n) for n in paths}
    for name,token in h.items():
        if name in c['small_receipts']:assert c['small_receipts'][name]==token
    sh=read(work/'keep/shoulder/dirichlet-001/summary.json');one=read(work/'keep/shoulder-only/shoulder-only.json');bound=read(work/'keep/shoulder-bound/shoulder-dn.json')
    assert h['annulus/field-001.npz']==one['field']==sh['angular_source_field'] and h['annulus/geometry-001.json']==one['geometry']==sh['angular_geometry_file']
    assert h['shoulder/regular-port-48.json']==sh['port_file_sha256'] and h['shoulder/dirichlet-001/state.npz']==one['state']==sh['raw_sha256']
    assert h['shoulder/dirichlet-001/physical.npz']==one['physical']==sh['quintic_sha256'] and h['shoulder-bound/shoulder-dn.npz']==bound['packet'] and bound['source_one_sided']==one['packet']
    (a.out/'checkpoint-columns.json').write_bytes(raw);write(a.out/'restored.json',dict(zip=KEEP_SHA,inner=KEEP_TAR,report=KEEP_REPORT,files=h))
    path.unlink()


def recover(a):
    import numpy as np
    from scipy.integrate import _bvp
    from shoulder_only_dn import source_identity,install_recorded,audit,attach,blocks,solve_columns
    work=a.work;ck=work/'keep';shoulder=ck/'shoulder/dirichlet-001';field=ck/'annulus/field-001.npz';geometry=ck/'annulus/geometry-001.json'
    restored=read(a.out/'restored.json');assert restored['report']==KEEP_REPORT and all(sha(ck/k)==v for k,v in restored['files'].items())
    proof=read(ck/'shoulder-only/shoulder-only.json');bound=read(ck/'shoulder-bound/shoulder-dn.json');H,sh,ident=source_identity(field,geometry,shoulder)
    assert all(proof[k]==v for k,v in ident.items()) and proof['rows']==68417 and proof['columns']==32
    install_recorded(shoulder.parent/'regular-port-48.json',sh['port_file_sha256']);_,obj,flow,_=audit.read_field(a.source.resolve(),shoulder);attach(obj,H)
    with np.load(shoulder/'state.npz') as z:x,y,p=(z[k] for k in ('x','y','p'))
    assert flow is obj.flow(p[0]) and flow is obj.flow(p[0]+1e-6)
    h=np.diff(x);n=obj.n;m=len(H)
    def fun(at,state,pars):return np.column_stack([obj.fun(at[j:j+16],state[:,j:j+16],pars) for j in range(0,len(at),16)])
    res,mid,fn,fm=_bvp.collocation_fun(fun,y,p,x,h);bc=obj.bc(y[:,0],y[:,-1],p);spline=_bvp.create_spline(y,fn,x,h)
    rms=float(np.max(_bvp.estimate_rms_residuals(fun,spline,x,h,p,1.5*res/h,fm)))
    assert rms<=sh['tolerance'] and np.max(abs(bc))<=sh['tolerance'] and n*len(x)+m==68417
    boundary=obj.bc_jac(y[:,0],y[:,-1],p);rhs=np.zeros((n+m,m));rhs[-m:]=np.diag(1/obj.bcweights);empty=np.empty((len(h),n,0));factors=work/'stream-qr'
    ep,params,err,back,signature=solve_columns(lambda:blocks(obj,x,y,p,mid,boundary),boundary,rhs,empty,factors,persistent=True)
    states=np.load(factors/'directions.npy',mmap_mode='r');assert states.shape==(len(x),n,m) and np.array_equal(states[-1],ep)
    assert np.isfinite(states).all() and max(back)<2e-12 and max(err)<1e-8
    with np.load(ck/'shoulder-bound/shoulder-dn.npz') as z:
        assert z['source_one_sided'].item()==proof['packet'] and np.array_equal(z['H'],H)
        eps=[float(np.max(np.abs(u-v)/np.maximum(1.,abs(v)))) for u,v in ((ep,z['endpoint']),(params,z['parameters']))]
    eye=float(np.max(abs(-obj.q*ep[obj.iz:]-np.eye(m))));same=signature==proof['original_interval_rows_sha256']
    assert bound['original_interval_rows_sha256']==proof['original_interval_rows_sha256']
    assert max(eps)<2e-8 and eye<2e-6
    # The independent old two-jet endpoint and the new audited raw equations are both retained, including any platform roundoff difference in the raw Jacobian bytes.
    dest=a.out/'all-interior-directions.npz';np.savez_compressed(dest,x=x,physical_s=obj.chart(x,p[0])[0],H=H,base_parameters=p,node_state_dH=np.asarray(states),parameters_dH=params,endpoint_dH=ep,original_absolute_rows=err,original_backward_rows=back,field=ident['field'],metric=ident['annular_metric'],raw_state=ident['state'],physical_polynomial=ident['physical'])
    from inspect import getfile
    source_ids={Path(getfile(q)).name:sha(Path(getfile(q))) for q in (solve_columns,blocks,source_identity,attach,audit.read_field)}
    write(a.out/'interior-return.json',dict(source=sha(Path(__file__)),row_sources=source_ids,restored=sha(a.out/'restored.json'),original_keep_artifact='15604015282',original_return=sha(ck/'shoulder-only/shoulder-only.json'),bound_return=sha(ck/'shoulder-bound/shoulder-dn.json'),original_bound_packet=bound['packet'],field=ident['field'],metric=ident['annular_metric'],raw_state=ident['state'],physical_polynomial=ident['physical'],original_rows=68417,coordinate_shape=list(states.shape),source_QR_signature=proof['original_interval_rows_sha256'],new_QR_signature=signature,identical_original_matrix_bytes=same,base_rms=rms,base_boundary_max=float(np.max(abs(bc))),max_original_tangent_residual=max(err),max_original_tangent_backward=max(back),relative_endpoint_and_control_vs_paid=eps,imposed_H_derivative_identity_error=eye,directions=sha(dest),scope='All native raw shoulder node and parameter variations for the actual prescribed physical H at this fixed metric. Recovered by one balanced original-row QR. Cartesian tensor and joint seam corrections require their own checked conversion.'))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--stage',choices=('restore','recover'),required=True);ap.add_argument('--work',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--archive',type=Path);ap.add_argument('--source',type=Path);ap.add_argument('--watch-rules',action='store_true');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if a.watch_rules:
        from fresh_return_pipeline import watched_stage
        watched_stage(Path(__file__));return
    (prepare if a.stage=='restore' else recover)(a)
if __name__=='__main__':main()
