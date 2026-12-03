"""Check physical upper-patch controls and the full Koiter tangent when basis bytes differ across producers."""
import inspect
import os
from pathlib import Path
import sys
import tempfile

import numpy as np
from scipy.linalg import eigh, qr
from contact_F15_30deg_fine_4f20805d import check,digest,raw


def loaded_sources(frozen,source,classes,preloaded):
    import scipy
    rows={}
    for cls in classes:
        file=Path(inspect.getfile(cls)).resolve()
        name=file.name
        rows[cls.__name__]=dict(module=cls.__module__,loaded_file=str(file),actual_sha256=digest(file),
                                 frozen_file=str((frozen/name).resolve()),signed_sha256=source.get(name))
    for name,sha in source.items():
        mod=sys.modules.get(Path(name).stem)
        if mod is not None:
            p=Path(inspect.getfile(mod)).resolve()
            rows['module:'+mod.__name__]=dict(module=mod.__name__,loaded_file=str(p),actual_sha256=digest(p),
                                              frozen_file=str((frozen/name).resolve()),signed_sha256=sha)
    out=dict(files=rows,preexisting_schema_modules=preloaded,python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,
             thread_settings={k:os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS','OPENBLAS_CORETYPE','OMP_NUM_THREADS','MKL_NUM_THREADS')})
    try:
        from threadpoolctl import threadpool_info
        out['loaded_numeric_libraries']=[{k:lib.get(k) for k in ('internal_api','prefix','version','num_threads','architecture')}
                                         for lib in threadpool_info()]
    except ImportError:
        out['loaded_numeric_libraries']=None
    out['actual_files_match_signed']=all(v['actual_sha256']==v['signed_sha256'] for v in rows.values())
    return out


def preserve_arrays(out,arrays):
    folder=out/'reference_arrays';folder.mkdir(exist_ok=True)
    result={}
    for key,value in arrays.items():
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as tmp:
            p=Path(tmp.name);np.savez_compressed(tmp,values=value);tmp.flush();os.fsync(tmp.fileno())
        dest=folder/(key+'.npz');p.replace(dest)
        result[key]=dict(path=str(dest.relative_to(out)),npz_sha256=digest(dest),raw_sha256=raw(value),shape=list(value.shape))
    return result


def reference_chart(shell,A,W,source,out):
    from q151_ritz import D
    grid=shell.grid
    ids=np.flatnonzero((grid.d<=.1*D)&(grid.side>0))
    weight=shell.weights[ids].copy();weight/=weight.sum()
    points=grid.y0[0,ids]
    center=points-np.sum(weight[...,None]*points,axis=(0,1))
    directions=[np.broadcast_to(v,points.shape) for v in np.eye(3)]
    directions.extend(np.cross(v,center) for v in np.eye(3))
    b=shell.basis
    phi=b.B[0][ids,None,:,:]*b.H[0][None,:,:,None]
    face=[]
    for v in directions:
        f=v*weight[...,None]
        base=np.einsum('rumj,ruc->mjc',phi,f,optimize=False).ravel()
        extra=[float(np.sum(column[0,ids]*f)) for column in b.extra]
        face.append(np.r_[base,extra])
    direct=np.array(face)
    row_errors=np.linalg.norm(A-direct,axis=1)/np.linalg.norm(A,axis=1)
    norm=A/np.linalg.norm(A,axis=1)[:,None]
    direct_norm=direct/np.linalg.norm(direct,axis=1)[:,None]
    q=qr(direct_norm.T,mode='full')[0][:,6:]
    qw=qr(W,mode='economic')[0]
    subspace=float(np.linalg.norm(qw-q@(q.T@qw),ord=2))
    H=shell.reference_stiffness()
    reduced=q.T@((H+H.T)/2)@q
    eig,V=eigh((reduced+reduced.T)/2)
    floor=max(1.e-10,float(eig[-1])*1.e-13)
    rot=(V.T@(q.T@W))*np.sqrt(np.maximum(eig,floor))[:,None]
    singular=np.linalg.svd(rot,compute_uv=False)
    lo,hi=float(singular[-1]),float(singular[0])
    actualA,actualW=raw(A),raw(W)
    data=dict(original_A_sha256=source['A_sha256'],original_W_sha256=source['W_sha256'],actual_A_sha256=actualA,
              actual_W_sha256=actualW,A_bytes_equal=actualA==source['A_sha256'],W_bytes_equal=actualW==source['W_sha256'],
              A_shape=list(A.shape),W_shape=list(W.shape),A_rank=int(np.linalg.matrix_rank(A)),W_rank=int(np.linalg.matrix_rank(W)),
              physical_control_direct_row_relative=row_errors.tolist(),AW_normalized_inf=float(np.max(abs(norm@W))),
              subspace_spectral_error=subspace,native_reference_floor=floor,reference_metric_factor_singular_range=[lo,hi],
              projected_L2_to_independent_reference_bound=float(1/lo) if lo>0 else None,
              immutable_parent_frame_arrays_available=False,
              current_reference_arrays=preserve_arrays(out,dict(A=A,W=W,H0=H)))
    data['physical_controls_reconstructed']=bool(A.shape==(6,627) and W.shape==(627,621) and data['A_rank']==6 and
             data['W_rank']==621 and max(row_errors)<2.e-10 and data['AW_normalized_inf']<1.e-7 and subspace<2.e-8
             and 0<lo<=hi and np.isfinite([lo,hi]).all())
    return data


def source_replay(old,oldg,new,newg,probes):
    energy=['membrane_J','bending_J','shell_J','min_area_ratio']
    compare={k:dict(old=old[k],new=new[k],abs_difference=abs(old[k]-new[k])) for k in energy}
    for k,v in old['quadrature_strain_extrema'].items():
        actual=new['quadrature_strain_extrema'][k]
        compare[k]=dict(old=v,new=actual,abs_difference=abs(v-actual))
    delta=float(np.linalg.norm(newg-oldg))
    reference=float(np.linalg.norm(oldg))
    return dict(full_raw_coefficient_count=len(oldg),original_raw_gradient_sha256=raw(oldg),new_raw_gradient_sha256=raw(newg),
                raw_gradient_l2_abs=delta,original_raw_gradient_l2=reference,physical_scalar_replay=compare,
                current_cartesian_energy_gradient_probes=probes,
                passed=delta<=1.e-8+2.e-7*reference and all(v['abs_difference']<=2.e-11+2.e-7*abs(v['old'])
                                                          for v in compare.values()))
