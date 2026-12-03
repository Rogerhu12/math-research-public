"""Assemble the complete constrained G3/G5 Koiter tangent of one signed nested full90 equilibrium."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import zipfile

import numpy as np
from scipy.linalg import eigh

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as v1
from amplitude_radial_finish_4f20805d import ChartBlock


def fetch_members(a,which,names,tmp):
    # --producer/--resume take RUN/ATTEMPT/CASE/ARTIFACT_ID/ZIP_SHA256.
    run,attempt,case,num,zipsha=which.split('/')
    if not run.isdigit() or not attempt.isdigit() or not num.isdigit() or len(zipsha)!=64:
        raise ValueError('Expected run/attempt/case/artifact/SHA-256')
    receipt=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    off=json.loads(receipt.read_bytes())
    if str(off['run_id'])!=run or off['case']!=case:
        raise ValueError('Producer receipt belongs to another case')
    dest=tmp/(run+'-'+case)
    dest.mkdir(exist_ok=True)
    arc=dest/(num+'.zip')
    subprocess.run([sys.executable,str(a.base.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                    '--out',str(dest),num],check=True)
    if v1.sha(arc)!=zipsha:
        raise ValueError('Artifact checksum differs')
    with zipfile.ZipFile(arc) as z:
        for name in names:
            field=off['outputs'][name]
            data=z.read(name)
            if len(data)!=field['bytes'] or hashlib.sha256(data).hexdigest()!=field['sha256']:
                raise ValueError('Member differs from Actions run receipt: '+name)
            p=dest/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
    return dest,dict(run=run,attempt=attempt,case=case,artifact=num,ZIP_SHA256=zipsha,
                     receipt_sha256=v1.sha(receipt),members={name:off['outputs'][name]['sha256'] for name in names})


def partial_save(path,sig,count,H,fd,skew_bound,kernel_probe_peak):
    tmp=path.with_suffix('.tmp')
    with tmp.open('wb') as f:
        np.savez_compressed(f,contract=sig,processed=count,H_upper=H[np.triu_indices(len(H))],
                            fd=fd,skew_bound=skew_bound,kernel_probe_peak=kernel_probe_peak)
    tmp.replace(path)


def summarize(paths,target):
    docs={}
    for p in paths:
        r=json.loads(p.read_bytes())
        key=r['K'],r['order']
        if key in docs or not r.get('complete'):
            raise ValueError('Expected exactly one complete spectrum per space and quadrature')
        docs[key]=r
    levels=tuple(sorted({k for k,g in docs}))
    if levels not in ((21,25),(17,21,25)) or set(docs)!={(k,g) for k in levels for g in (3,5)}:
        raise ValueError('Expected complete G3/G5 pairs for K21/K25, or for K17/K21/K25')
    parents={r['producer_document_sha256'] for r in docs.values()}
    if len(parents)!=1:
        raise ValueError('Spectra belong to different equilibrium collections')
    def compare(pair):
        a,b=pair
        out={}
        for key in ('lambda_min','lambda_max'):
            x,y=a[key],b[key]
            delta=abs(x-y)
            out[key]=dict(coarse=x,fine=y,absolute_difference=delta,
                          relative_to_abs_fine=delta/abs(y) if y else None,
                          passes_2pct=delta<=.02*abs(y) if y else None)
        return out
    rows=[]
    for k in levels:
        a,b=docs[k,3],docs[k,5]
        if a['x_sha256']!=b['x_sha256']:
            raise ValueError('Radial spectra do not use the same coefficient vector')
        rows.append(dict(K=k,x_sha256=a['x_sha256'],G3_G5=compare((a,b)),
            both_numerically_positive=all(r['classification']=='positive_on_entire_section'
                                         for r in (a,b)),coarse_negative=a['negative_count'],
            fine_negative=b['negative_count']))
    across=[dict(from_K=k,to_K=l,fine_space_comparison=compare((docs[k,5],docs[l,5])))
            for k,l in zip(levels,levels[1:])]
    payload=dict(schema='q151-full90-complete-tangent-comparison-v1',computed_K=list(levels),
                 K17_spectrum_available=(17 in levels),radial=rows,spatial=across,
                 physical_reference='Original 48x128 natural material Hessian, restricted to each fixed-C registered section',
                 spectrum_SHA256={p.name:v1.sha(p) for p in paths})
    target.parent.mkdir(parents=True,exist_ok=True)
    v1.save(target,payload)


def run(a,tmp):
    start=time.monotonic()
    state_name='states/'+('K17_exact.npz' if a.K==17 else f'K{a.K}_corrected.npz')
    if a.producer:
        base,src=fetch_members(a,a.producer,['nested_full90.json',state_name],tmp)
    else:
        base=a.local_states
        src=dict(local_input=True)
    docpath=base/'nested_full90.json'
    report=json.loads(docpath.read_bytes())
    if report['schema']!=nested.SCHEMA or report['inputs']['original_corrected_x_sha256']!=nested.K17_DIGEST:
        raise ValueError('Invalid signed full90 trajectory')
    level=next(r for r in report['levels'] if r['K']==a.K)
    if not level['radial_pass']:
        raise ValueError('Requested state failed its independent radial stationarity check')
    state=base/state_name
    if level.get('checkpoint_sha256') and v1.sha(state)!=level['checkpoint_sha256']:
        raise ValueError('Richer-state checkpoint SHA differs')
    x=nested.checked_x(state,level['x_sha256'],level.get('contract_sha256'))
    # The old compact parent and solver are never relaxed by this readback.
    a.case='full90'
    doc,row,_,origin,physical=v1.signed_source(a,tmp)
    if origin!=report['inputs']['source'] or physical['input_sha256']!=report['inputs']['inputs']:
        raise ValueError('Original physical inputs do not match the nested run')
    for n,h in report['inputs']['source_files'].items():
        if v1.sha(Path(__file__).with_name(n))!=h:
            raise ValueError('Use the solver revision which defines these coefficients: '+n)
    shell=nested.make_shell(a,doc,17)
    if a.K!=17:
        shell=nested.nested_shell(shell,a.K)
    shell._geom=v1.Q151Geometry.from_cache(a.cache)
    solver=v1.PathSolver(shell,nested.SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    D=solver.control(90.,True)[6]
    if x.shape!=(shell.size,):
        raise ValueError('Coefficient dimension differs')
    off,rows=shell.projected_equator(np.deg2rad(90.))
    if max(abs(shell.gauge@x))>1.e-8 or max(abs(off+rows@x-[doc['C0_mm'],0.]))>1.e-8:
        raise ValueError('Corrected field left its original material section')
    idx=0 if a.order==3 else 1
    rule=v1.RadialRule(shell._geom,*v1.RULES[idx])
    if rule.meta!=report['inputs']['rules'][idx]:
        raise ValueError('Quadrature axes differ from the equilibrium run')
    ref=D.T@(shell.reference_stiffness()@D)
    ref=(ref+ref.T)/2
    ref_values=eigh(ref,eigvals_only=True)
    if ref_values[0]<=0:
        raise ValueError('Full reference metric is not positive on the registered constrained section')
    dim=D.shape[1]
    v=np.arange(1,dim+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    Z/=np.linalg.norm(Z,axis=0)
    probes=D@Z
    eps=1.e-4
    chunks=[]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            n=len(rule.axes[chart][0])
            for j in range(0,n,a.chunk):
                chunks.append((chart,side,slice(j,min(n,j+a.chunk))))
    public=dict(schema='q151-full90-complete-material-section-tangent-v1',K=a.K,M=5,order=a.order,
                C_mm=doc['C0_mm'],h_mm=.6,alpha_deg=90.,x_sha256=level['x_sha256'],producer=src,
                producer_document_sha256=v1.sha(docpath),checkpoint_sha256=v1.sha(state),
                numerator='Complete nonlinear Koiter tangent on all registered fixed-C modes',
                denominator='Natural-state material Koiter Hessian on common 48x128 compact reference integration',
                tangent_dimension=dim,physical_coefficients=shell.size,positive_weight_rule=rule.meta,
                reference_min=float(ref_values[0]),reference_max=float(ref_values[-1]),
                reference_sha256=v1.digest(ref),tangent_coordinates_sha256=v1.digest(D),kernel_sha256=v1.sha(Path(v1.__file__)),
                readback_source_sha256=v1.sha(Path(__file__)),complete=False,status='assembling')
    if a.kernel=='separable':
        from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
        public['assembly_helper_sha256']=v1.sha(Path(__file__).with_name('koiter_block_tangent_kernel_4f20805d.py'))
    public['assembly_kernel']=a.kernel
    m=level['coarse' if a.order==3 else 'fine']
    public['stationary_input_projected_inf']=m['projected_inf']
    if m['projected_inf']>v1.GATE:
        raise ValueError('Spectrum is not being evaluated at a stationary input')
    sig=nested.signature(dict(K=a.K,x=level['x_sha256'],order=a.order,axes=rule.meta,
                              physical=physical['input_sha256'],source=public['readback_source_sha256'],
                              chunk=a.chunk,kernel=a.kernel,helper=public.get('assembly_helper_sha256'),reference=public['reference_sha256'],tangent=public['tangent_coordinates_sha256'],probe_step=eps))
    name=f'full90_K{a.K}_G{a.order}'
    target=a.out/(name+'.json')
    partial=a.out/'states'/(name+'_partial.npz')
    partial.parent.mkdir(exist_ok=True)
    if a.resume:
        rdir,_=fetch_members(a,a.resume,['states/'+partial.name],tmp)
        import shutil
        shutil.copyfile(rdir/'states'/partial.name,partial)
    done=0
    H=np.zeros((dim,dim))
    fd=np.zeros((dim,2))
    skew_bound=0.
    kernel_probe_peak=0.
    if partial.exists():
        with np.load(partial,allow_pickle=False) as za:
            if str(za['contract'])!=sig:
                raise ValueError('Partial Hessian is for another field, subspace, implementation or rule')
            done=int(za['processed'])
            upper=za['H_upper']
            if upper.shape!=(dim*(dim+1)//2,) or not 0<=done<=len(chunks):
                raise ValueError('Invalid partial triangular matrix')
            ij=np.triu_indices(dim)
            H[ij]=upper;H[ij[::-1]]=upper
            fd=za['fd'].copy();skew_bound=float(za['skew_bound'])
            kernel_probe_peak=float(za['kernel_probe_peak'])
    public.update(contract_sha256=sig,total_chunks=len(chunks),processed_chunks=done)
    v1.save(target,public)
    # Only dense products at batch boundaries. The persistent matrix uses one
    # triangle; the full stress-dependent HVP is evaluated for every actual DOF.
    for first in range(done,len(chunks),a.batch):
        end=min(first+a.batch,len(chunks))
        raw=np.zeros((shell.size,shell.size if a.kernel=='separable' else dim))
        fraw=np.zeros((shell.size,2))
        for chart,side,part in chunks[first:end]:
            one=ChartBlock(rule,chart,side,part)
            q=v1.SplitQuadrature(shell,one,False)
            block,=list(q.blocks())
            s=block[0]
            if a.kernel=='separable':
                local=cartesian_tangent(s,x)
                check_vec=probes[:,(part.start//a.chunk)%2]
                direct=s.hessian_action(x)(check_vec)
                rel=float(np.linalg.norm(local@check_vec-direct)/max(np.linalg.norm(direct),np.finfo(float).tiny))
                if not np.isfinite(rel) or rel>2.e-8:
                    public.update(status='analytic_block_probe_failed',chart=chart,side=side,first_ring=part.start,
                                  block_probe_relative=rel if np.isfinite(rel) else None)
                    v1.save(target,public)
                    raise ValueError('Tiled Hessian differs from the independent production scalar HVP')
                kernel_probe_peak=max(kernel_probe_peak,rel)
                raw+=local
            else:
                action=s.hessian_action(x)
                for j in range(dim):
                    raw[:,j]+=action(D[:,j])
            for j in range(2):
                dy=eps*probes[:,j]
                fraw[:,j]+=(s.energy_gradient(x+dy)[1]-s.energy_gradient(x-dy)[1])/(2*eps)
        red=(D.T@raw)@D if a.kernel=='separable' else D.T@raw
        skew_bound+=float(np.linalg.norm(red-red.T))
        H+=(red+red.T)/2
        fd+=D.T@fraw
        partial_save(partial,sig,end,H,fd,skew_bound,kernel_probe_peak)
        public['processed_chunks']=end
        public['wall_seconds']=time.monotonic()-start
        if public['wall_seconds']>=60*a.minutes and end<len(chunks):
            public.update(status='partial_saved',partial_sha256=v1.sha(partial))
            v1.save(target,public)
            return
        v1.save(target,public)
    vals,V=eigh(H,ref)
    scale=max(1.,np.linalg.norm(H))
    symerr=skew_bound/scale
    action=H@Z
    ferr=np.linalg.norm(action-fd,axis=0)/np.maximum(1.,np.linalg.norm(action,axis=0))
    dz=V[:,0]
    residual=float(np.linalg.norm(H@dz-vals[0]*(ref@dz))/max(1.,np.linalg.norm(H@dz)))
    tol=1.e-7
    passed=bool(symerr<=1.e-7 and np.max(ferr)<=2.e-5 and residual<=1.e-7)
    classification=('kernel_check_failed' if not passed else
           'negative_direction' if vals[0]<-tol else 'positive_on_entire_section' if vals[0]>tol else 'near_zero_unresolved')
    public.update(analytic_block_probe_peak=(kernel_probe_peak if a.kernel=='separable' else None),
        analytic_block_probes=(len(chunks) if a.kernel=='separable' else 0),complete=True,status='assembled',classification=classification,negative_count=int(np.sum(vals<-tol)),
        near_zero_count=int(np.sum(abs(vals)<=tol)),lambda_min=float(vals[0]),lambda_max=float(vals[-1]),
        lowest_generalized_eigenvalues=vals[:min(10,len(vals))].tolist(),eigenvalues_sha256=v1.digest(vals),
        symmetric_H_sha256=v1.digest(H),symmetry_relative_upper_bound=symerr,probe_epsilon=eps,
        independent_energy_gradient_FD_relative=ferr.tolist(),lowest_pair_relative_residual=residual)
    if vals[0]<-tol and passed:
        mode=a.out/'states'/(name+'_negative_mode.npz')
        np.savez_compressed(mode,dx=D@dz,x_sha256=level['x_sha256'],lambda_min=vals[0])
        public['negative_mode_npz_sha256']=v1.sha(mode)
    v1.save(target,public)
    if partial.exists():
        partial.unlink()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--summary',nargs='+',type=Path)
    p.add_argument('--available-levels',default='17,21,25',help='For a native-start collection use 21,25 when freezing independent spectrum checks')
    p.add_argument('--make-jobs',action='store_true',help='Generate six exact spectrum cases for a returned, SHA-identified producer')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--archive',type=Path,help='Original K17 amplitude/phase source archive')
    p.add_argument('--producer',help='Numerical output run/attempt/case/artifact/zip-sha256')
    p.add_argument('--local-states',type=Path,help='Use the local nested solver output directory')
    p.add_argument('--resume',help='Previous spectrum run/attempt/case/artifact/zip-sha256')
    p.add_argument('--K',type=int,choices=nested.LEVELS)
    p.add_argument('--order',type=int,choices=(3,5))
    p.add_argument('--kernel',choices=('scalar','separable'),default='scalar')
    p.add_argument('--chunk',type=int,default=16)
    p.add_argument('--batch',type=int,default=8)
    p.add_argument('--minutes',type=float,default=270.)
    a=p.parse_args()
    if a.make_jobs:
        fields=(a.producer or '').split('/')
        if len(fields)!=5 or any(not fields[i].isdigit() for i in (0,1,3)) or len(fields[4])!=64 or any(c not in '0123456789abcdef' for c in fields[4]):
            p.error('An actual run/attempt/case/artifact/zip-sha256 is required to freeze the spectrum batch')
        available=tuple(map(int,a.available_levels.split(',')))
        if available not in ((17,21,25),(21,25)):
            p.error('Available complete equilibrium levels must be 17,21,25 or 21,25')
        jobs=[dict(name=f'full90-source-tangent-K{k}-G{order}',script=Path(__file__).name,
                   args=['--cache','{cache}','--grid-dir','{grid}','--out','{out}','--producer',
                         a.producer,'--K',str(k),'--order',str(order),'--kernel','separable','--minutes','270'])
              for k in available for order in (3,5)]
        a.out.parent.mkdir(parents=True,exist_ok=True)
        v1.save(a.out,dict(schema='q151-full90-source-tangent-job-list-v1',producer=a.producer,jobs=jobs))
        return
    if a.summary:
        summarize(a.summary,a.out)
        return
    if (not a.cache or not a.grid_dir or not a.K or not a.order or
        bool(a.local_states)==bool(a.producer) or not 1<=a.chunk<=16 or a.batch<1 or a.minutes<=0):
        p.error('Expected cache, grid-dir, one state source, K, order and positive partial-work counts')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='full90-spectrum-',dir=a.grid_dir) as tmp:
        run(a,Path(tmp))


if __name__=='__main__':
    main()
