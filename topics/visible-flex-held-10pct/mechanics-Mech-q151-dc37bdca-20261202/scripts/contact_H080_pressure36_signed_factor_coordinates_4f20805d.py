"""Recover the retained bulk/local coordinate product from signed factors and measure its roundoff."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_F15_native_frame_replay_4f20805d import preserve_arrays


def checked_frame(W,A,m,out,guard):
    old=m['bulk_frame']['W'];C=m['coupling'];L=m['added'];H=m['bulk_frame']['H0']
    n,k=old.shape;ref=m['contract'];expected=m['source_contract']['physical_W']
    check((n,k)==(2967,2961) and C.shape==(k,36) and L.shape==(36,36)
          and raw(old)==ref['old_W_sha256'] and raw(L)==ref['local_W_sha256'] and raw(C)==ref['local_coupling_sha256']
          and np.array_equal(W[:n,:k],old) and not np.any(W[n:,:k]) and np.array_equal(W[n:,k:],L) and
          np.linalg.matrix_rank(L)==36,'Different signed factors or admitted dimensions')
    rec=dict(scope='Current discrete operator reconstructed from the signed natural factors. The original writer stored only the hash of the assembled matrix.',
             original_combined_sha256=expected,default_combined_sha256=raw(W),original_W=raw(old),coupling=raw(C),
             local_map=raw(L),A=raw(A),H0=raw(H),dispatch_trials=[],owner=[raw(m['x']),raw(m['d']),expected])
    original_cross=W[:n,k:].copy()
    report=out/'retained_frame_replay.json'
    source=out/'retained_frame';source.mkdir(exist_ok=True)
    if report.is_file():
        saved=json.loads(report.read_bytes());v=saved['combined_cross']
        path=source/v['path'];check(saved['owner']==rec['owner'] and digest(path)==v['npz_sha256'],'Different saved frame transport')
        with np.load(path,allow_pickle=False) as z:cross=z['values'].copy()
        check(cross.shape==(n,36) and raw(cross)==v['raw_sha256'],'Different saved bulk/local product')
        W[:n,k:]=cross
        check(raw(W)==saved['current_combined_sha256'],'Previously signed dense matrix could not be restored')
    elif raw(W)!=expected:
        # Compare raw hashes only. A dispatch candidate becomes authoritative solely on a complete-byte match.
        for sign in (0.,-0.):
            trial=original_cross.copy();trial[trial==0.]=sign;W[:n,k:]=trial
            actual=raw(W);rec['dispatch_trials'].append(dict(zero_sign=float(np.signbit(sign)),sha256=actual))
            if actual==expected:break
        if raw(W)!=expected:
            try:
                import numpy._core._multiarray_umath as np_core
                features=np_core.__cpu_features__
            except (AttributeError,ImportError):
                features={}
            candidates=[]
            if features.get('AVX2') and features.get('FMA3'):candidates+=['Haswell','Zen']
            if features.get('AVX'):candidates+=['Sandybridge']
            if features.get('SSE42'):candidates+=['Nehalem']
            if features.get('AVX512F') and features.get('AVX512BW'):candidates+=['SkylakeX']
            with tempfile.TemporaryDirectory(prefix='q151-frame-product-',dir=out) as temp:
                temp=Path(temp);np.save(temp/'W.npy',old,allow_pickle=False);np.save(temp/'C.npy',C,allow_pickle=False)
                code=("import numpy as np;w=np.load('W.npy',allow_pickle=False);c=np.load('C.npy',allow_pickle=False);"
                      "np.save('product.npy',(-w)@c,allow_pickle=False)")
                for core in candidates:
                    guard()
                    env={k:v for k,v in os.environ.items() if k in ('PATH','LANG','LC_ALL','LD_LIBRARY_PATH')}
                    env.update(OPENBLAS_CORETYPE=core,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
                    try:
                        attempt=subprocess.run([sys.executable,'-I','-c',code],cwd=temp,env=env,stdout=subprocess.DEVNULL,
                                               stderr=subprocess.DEVNULL,timeout=60,check=False)
                        status=attempt.returncode
                    except (OSError,subprocess.TimeoutExpired) as exc:
                        rec['dispatch_trials'].append(dict(core=core,error=type(exc).__name__));continue
                    if status:
                        rec['dispatch_trials'].append(dict(core=core,returncode=status));continue
                    v=np.load(temp/'product.npy',allow_pickle=False)
                    check(v.dtype==np.float64 and v.shape==(n,36) and np.isfinite(v).all(),'Invalid independent reference product')
                    W[:n,k:]=v;actual=raw(W);rec['dispatch_trials'].append(dict(core=core,returncode=0,sha256=actual))
                    if actual==expected:break
            if raw(W)!=expected:W[:n,k:]=original_cross
    # All possible differences in the dense materialization are confined to this 2967 by 36 product.
    # The defining real-linear factorization, literal old 2961 columns and the 36x36 full-rank lower block are unchanged.
    product=W[:n,k:];D=np.empty_like(product)
    ext=np.asarray(C,dtype=np.longdouble);summed_abs=np.abs(old)@np.abs(C)
    unit=np.finfo(np.float64).eps/2;gamma=(2*k*unit)/(1-2*k*unit)
    for start in range(0,n,48):
        guard();part=slice(start,min(start+48,n))
        precise=(-np.asarray(old[part],dtype=np.longdouble))@ext
        D[part]=np.asarray(np.asarray(product[part],dtype=np.longdouble)-precise,dtype=np.float64)
    ue=float(np.finfo(np.longdouble).eps/2);gamma_extended=(2*k*ue)/(1-2*k*ue)
    bound=((gamma+gamma_extended)/(1-gamma))*summed_abs
    # Historical sources gave no individual bits for this block. This is a forward error bound for the signed dot-product formula,
    # under the stated finite IEEE operations, and not a comparison to archival product entries that do not exist.
    check(np.all(np.isfinite(D)) and np.all(abs(D)<=bound+np.finfo(float).tiny),
          'Dense product disagrees with the signed factors beyond floating-point dot-product resolution')
    energy_error=D.T@(H@D);rowerr=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(rowerr<1e-7,'Different retained physical polar constraints')
    source_obs=[('g5t1024',m['fields']['shell_gradient'],m['summary']['final']),
                ('g5t2048',m['independent_shell_gradient'],m['independent_observed'])]
    actual_checks={}
    for name,gs,obs in source_obs:
        f=m['fields'];work=gs+f['contact_gradient'];head=old.T@work[:n]
        by_factors=np.r_[head,L.T@work[n:]-C.T@head,f['contact_travel_gradient']+m['d']]
        by_matrix=np.r_[W.T@work,f['contact_travel_gradient']+m['d']]
        check(np.allclose(by_matrix,by_factors,rtol=2e-7,atol=2e-8) and
              abs(max(abs(by_matrix))-obs['projected_inf'])<2e-8 and
              np.isclose(np.linalg.norm(by_matrix),obs['projected_l2'],rtol=2e-7,atol=2e-8),
              'Different full held virtual work on original '+name)
        if name=='g5t1024':check(np.allclose(by_matrix,f['projected_total'],rtol=2e-7,atol=2e-8),'Different archived full 2999-vector')
        actual_checks[name]=dict(dense_vs_factor_max_abs=float(max(abs(by_matrix-by_factors))),source_projected_inf=obs['projected_inf'],
                measured_projected_inf=float(max(abs(by_matrix))),measured_projected_l2=float(np.linalg.norm(by_matrix)),
                dense_projected_sha256=raw(by_matrix),factor_projected_sha256=raw(by_factors))
    directions=[]
    for freq in (.307,.913,1.665):
        v=np.cos(freq*(1+np.arange(k+36)));v/=np.linalg.norm(v)
        truth=np.r_[old@(v[:k]-C@v[k:]),L@v[k:]];dense=W@v
        err=float(np.linalg.norm(dense-truth)/np.linalg.norm(truth))
        check(err<2e-8,'Different physical tangent direction for signed coordinate factors')
        directions.append(err)
    rec.update(current_combined_sha256=raw(W),matches_original_combined_bytes=raw(W)==expected,
               method='original assembly bytes matched' if raw(W)==expected else 'same signed real-linear factor map with independently measured dense rounding',
               working_extended_mantissa=int(np.finfo(np.longdouble).nmant),largest_element_roundoff_bound=float(np.max(bound)),
               maximum_observed_difference_from_extended_precision=float(np.max(abs(D))),
               maximum_column_natural_squared_error=float(np.max(np.abs(np.diag(energy_error)))),physical_row_inf=rowerr,
               max_abs_cross_change_from_default=float(np.max(abs(product-original_cross))),
               actual_source_virtual_work=actual_checks,directional_relative_errors=directions,
               retained_bulk_directions=k,new_local_directions=36,independent_spring_directions=2)
    if report.is_file():
        rec['combined_cross']=saved['combined_cross']
        return saved
    rec['combined_cross']=preserve_arrays(source,{'bulk_local_cross':product.copy()})['bulk_local_cross']
    save(report,rec)
    return rec
