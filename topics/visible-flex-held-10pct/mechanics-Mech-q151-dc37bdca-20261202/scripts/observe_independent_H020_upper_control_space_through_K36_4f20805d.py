"""Measure a separate natural space; never identify it with the historical frame.  No equilibrium solve."""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA="q151-independent-H020-natural-chart-v1"
CASE="measure-H020-K12-through-K36-independent-admissible-chart"
OUTPUT="observed_H020_independent_natural_frame.json"
STORAGE=["scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py","c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"]
ORIGINAL=["scripts/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.py","48542cb87e8c183e802b716116b9f1ea13d9474b78fc8a73ca006cb4c8589db8"]
BASE_REQUEST=["parameters/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.json","d89bfe3b36b3741f9ac63ec35878700462bc189a4681e227a5011c6c01d8d830"]
OBSERVED=["results/runs/48530552693/extension-1-cache-H020-free295-original-K12-through-K36-native-frame/output/H020_free295_K12_to_K36_observed_original_natural_inputs.json","47c3184ab7c8e144ad08d0aa89c32b6c97292bb86a1f2795cafe4d056dc17b4a"]
TABLE=['K12','K16','phase16','bulk20','K20','bulk24','K24','K28','K32','K36']


def require(ok,reason):
    if not ok: raise ValueError(reason)


def signed_file(ref):
    path=(BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest()==ref[1],
            'Different fixed source '+ref[0])
    return path


def doc(ref):
    return json.loads(signed_file(ref).read_bytes())


def module(ref):
    path=signed_file(ref)
    value=importlib.import_module(path.stem)
    require(Path(value.__file__).resolve()==path,'Different source import '+path.name)
    return value


def entry():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def inputs(p):
    require(p['source']==ORIGINAL and p['observed']==OBSERVED and p['assembly_request']==BASE_REQUEST,
            'Unregistered natural chart')
    provider=module(ORIGINAL)
    prior,_=provider.request(BASE_REQUEST)
    root,manifest,expected=provider.registrations(prior)
    attempt=doc(OBSERVED)
    require(attempt['first_difference']==dict(stage='K12',fields=['A','W','H0']) and
            attempt['cache_ready'] is False and attempt['expected']==expected,
            'Different original-frame observations')
    return root,manifest,expected


def request(ref):
    import json
    p=doc(ref)
    require(p['schema']==SCHEMA and p['entry']==entry() and p['case']==CASE and
            p['storage']==STORAGE and p['assembly_request']==BASE_REQUEST and p['observed']==OBSERVED and
            p['source']==ORIGINAL,'Different independent frame request')
    path=signed_file(ref).with_name(Path(ref[0]).stem+'_job.json')
    j=[path.relative_to(BASE).as_posix(),sha256(path.read_bytes()).hexdigest()]
    require(doc(j)==dict(name=CASE,script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
            '--cache','{cache}','--grid-dir','{grid}','--out','{out}']),
            'Changed assembly CLI')
    return p,j




def direct_rows(shell,A):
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
    return direct,row_errors




def snapshot(a,label,sh,A,W,H,record,status,storage):
    from scipy.linalg import eigh,qr
    direct,err=direct_rows(sh,A)
    normalized=A/np.linalg.norm(A,axis=1)[:,None]
    nr=direct/np.linalg.norm(direct,axis=1)[:,None]
    n=sh.size
    checkA=np.linalg.matrix_rank(A)==6 and np.linalg.matrix_rank(direct)==6
    require(checkA and max(err)<2e-10,'Independent upper-patch calculation changed at '+label)
    probe={'physical_control_direct_row_relative':err.tolist(),'direct_raw':storage.raw(direct),
           'direct_rank':6,'constraint_rank':6}
    if W is not None:
        # Independent Cartesian upper-patch row space, not a second copy of W.
        Q=qr(nr.T,mode='full')[0][:,6:]
        qw=qr(W,mode='economic')[0]
        distance=float(np.linalg.norm(qw-Q@(Q.T@qw),ord=2))
        G=W.T@(H@W)
        gram=eigh((G+G.T)*.5,eigvals_only=True)
        leak=float(np.max(abs(normalized@W)))
        probe.update(allowed_dimension=W.shape[1],AW_normalized_inf=leak,
                     subspace_spectral_error=distance,measured_gram_extrema=[float(gram[0]),float(gram[-1])])
        require(W.shape==(n,n-6) and np.isfinite(gram).all() and gram[0]>0 and
                leak<1e-7 and distance<2e-8,'Different current admissible space at '+label)
        if label in ('K12','K36'):
            reduced=Q.T@((H+H.T)*.5)@Q
            eig,V=eigh((reduced+reduced.T)*.5)
            floor=max(1.e-10,float(eig[-1])*1.e-13)
            transform=(V.T@(Q.T@W))*np.sqrt(np.maximum(eig,floor))[:,None]
            sv=np.linalg.svd(transform,compute_uv=False)
            require(np.isfinite(sv).all() and sv[-1]>0,'No independent projection comparison')
            probe.update(projected_L2_to_independent_reference_bound=float(1/sv[-1]),
                         direct_spectrum_extrema=[float(eig[0]),float(eig[-1])],native_reference_floor=floor,
                         reference_metric_factor_singular_range=[float(sv[-1]),float(sv[0])])
    body=dict(stage=label,subspace=probe,native=status,
              historical_match=all(record['checks'][-1]['equal'].values()),physical_state=None)
    path=a.out/('H020_independent_natural_space_'+label+'.json')
    storage.save(path,body)
    return dict(sidecar=storage.file_ref(path,a.out),subspace=probe)




def assemble(a,root,manifest,expected,record,flush,storage):
    from contact_resume_4f20805d import freeze
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
    from contact_F15_append_direct_midphases_4f20805d import build,complete_allowed
    from contact_F15_ritz_order_map_4f20805d import coordinate_indices,nested_tangent
    from contact_F15_30deg_fine_4f20805d import raw
    for name,expected_hash in root['geometry'].items():
        require(storage.digest(a.cache/name)==expected_hash,'Different original geometric input '+name)
    start=time.monotonic()
    def guard():
        if time.monotonic()-start>120*60:
            raise TimeoutError('Original reference-only assembly budget')
    def step(name):
        record['stage']=name
        flush()
        guard()
    def observe(label,shell,A,W=None,N=None):
        H=shell.reference_stiffness()
        fields=dict(A=A,H0=H) if W is None else dict(A=A,W=W,H0=H)
        n=shell.size
        require(set(fields)==set(expected[label]) and A.shape==(6,n) and H.shape==(n,n)
                and (W is None or W.shape==(n,n-6)) and all(
                    v.dtype==np.float64 and np.isfinite(v).all() for v in fields.values()),
                'Unexpected native arrays at '+label)
        actual={k:raw(v) for k,v in fields.items()}
        match={k:v==expected[label][k] for k,v in actual.items()}
        row=dict(stage=label,coordinates=n,shapes={k:list(v.shape) for k,v in fields.items()},
                 raw=actual,registered=expected[label],equal=match,
                 elapsed_s=time.monotonic()-start,native_checks=None)
        record['checks'].append(row)
        if record["first_difference"] is None and not all(match.values()):
            record['first_difference']=dict(stage=label,fields=[k for k in match if not match[k]])
        flush()
        row['native_checks']=snapshot(a,label,shell,A,W,H,record,N,storage)
        flush()
        return fields
    def grid_proof(s):
        g=s.grid
        return dict(grid={k:raw(getattr(g,k)) for k in
            ('q','u','d','dq','dqq','side','w','polar','polq','polqq','y0')},
            B=[raw(v) for v in s.basis.B],H=[raw(v) for v in s.basis.H],
            extra=[raw(v) for v in s.basis.extra],weights=raw(s.weights))
    step('freeze original shell')
    with TemporaryDirectory(prefix='H020-natural-K36-') as td:
        previous=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,upstream=freeze(Path(td),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            import ritz_tangent
            modules=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
            require(modules['actual_files_match_signed'] and
                    all(storage.digest(frozen/name)==h for name,h in root['model'].items()),
                    'Different original model sources')
            record.update(loaded=modules,upstream=upstream,field_sources=root['geometry'],
                          frozen_commit=manifest['source_commit'],
                          dispatch={k:os.environ.get(k) for k in
                          ('NPY_DISABLE_CPU_FEATURES','NPY_ENABLE_CPU_FEATURES','OPENBLAS_CORETYPE',
                           'BLIS_ARCH_TYPE','MKL_DEBUG_CPU_TYPE','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS',
                           'OMP_NUM_THREADS','MKL_NUM_THREADS')})
            grid=a.grid_dir/'original_H020_free295_empty_grid'
            grid.mkdir(parents=True,exist_ok=True)
            require(not any(grid.iterdir()),'Nonempty first native grid')
            geometry=Q151Geometry.from_cache(a.cache)
            def base(k,geo):
                sh=FreeShell(a.cache,16,128,k,8,.2,grid_dir=grid)
                sh._geom=geo
                return sh
            def upper(sh):
                return sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
            step('K12')
            coarse=base(12,geometry)
            ex=Experiment(coarse,None,SimpleNamespace(end='free'))
            record['K12_inputs']=grid_proof(coarse)
            cur=observe('K12',coarse,ex.constraint_rows,ex.W)
            del ex
            step('K16')
            orig16=base(16,geometry)
            kept,added=coordinate_indices(coarse,orig16)
            A=upper(orig16)
            W,inc=nested_tangent(coarse,orig16,cur['A'],cur['W'],A,kept,added)
            cur=observe('K16',orig16,A,W,inc)
            del coarse
            step('phase16')
            tiled=TiledGeometry(geometry)
            orig16._geom=tiled
            fine=shared_shell(orig16)
            basis=build(orig16,fine,tiled,lambda _:guard())
            require((basis['old_size'],basis['fine_size'])==(831,843),'Different direct phase additions')
            record['phase_order']=basis['appended_order']
            record['phase_inputs']=grid_proof(fine)
            A=upper(fine)
            kept,added,W,inc=complete_allowed(orig16,fine,cur['A'],cur['W'],A)
            cur=observe('phase16',fine,A,W,inc)
            for k in (20,24,28,32,36):
                label='K%d'%k
                step(label)
                stem='contact_H020_phase_'+('' if k==20 else label+'_')+'radial_chart_4f20805d'
                chart=importlib.import_module(stem)
                require(Path(chart.__file__).resolve()==BASE/'scripts'/(stem+'.py'),
                        'Different radial chart source')
                old=fine
                plain=base(k,tiled)
                fine,kept,added=chart.enrich_radial_chart(old,plain)
                require(len(added)==204 and len(kept)==old.size and fine.size==51*k+27,
                        'Wrong Cartesian partition')
                if k<=24:
                    # The old direct-phase producers consumed only the A and H0 arrays
                    # of the separate 15-enrichment bulk. Its W was not an input.
                    bulk=observe('bulk%d'%k,plain,upper(plain))
                    registered_A,metric=chart.complete_native_metric(fine,cur['A'],cur['H0'],
                                                                    bulk['A'],bulk['H0'])
                    A=upper(fine)
                    require(max(np.linalg.norm(A-registered_A,axis=1)/
                                np.linalg.norm(registered_A,axis=1))<2.e-10,
                            'Different signed phase rows')
                    del bulk,registered_A
                else:
                    A=upper(fine)
                    require(max(np.linalg.norm(A[:,kept]-cur['A'],axis=1)/
                                np.linalg.norm(cur['A'],axis=1))<2.e-10,
                            'Different retained control rows')
                    metric=chart.complete_native_metric(fine,cur['A'],cur['H0'],guard)
                W,inc=nested_tangent(old,fine,cur['A'],cur['W'],A,kept,added)
                cur=observe(label,fine,A,W,dict(inclusion=inc,metric=metric))
                del plain
            return cur
        finally:
            sys.path.remove(str(frozen.resolve()))


def check_independent(record,expected):
    rows=record['checks']
    require([row['stage'] for row in rows]==TABLE and record['historical_input_is_required_for_original_replay'] is True,
            'Incomplete distinct natural assembly')
    matched=True
    for row in rows:
        label=row['stage']
        require(row['registered']==expected[label] and set(row['raw'])==set(expected[label]) and
                row['equal']=={k:(v==expected[label][k]) for k,v in row['raw'].items()},
                'Changed historical comparison')
        matched=matched and all(row['equal'].values())
        n=row['coordinates']
        data=row['native_checks']['subspace']
        require(data['direct_rank']==data['constraint_rank']==6 and
                max(data['physical_control_direct_row_relative'])<2e-10,
                'No direct six-row check')
        if 'W' in row['raw']:
            require(data['allowed_dimension']==n-6 and data['AW_normalized_inf']<1e-7 and
                    data['subspace_spectral_error']<2e-8 and data['measured_gram_extrema'][0]>0,
                    'Incomplete new frame checks')
    require((record['first_difference'] is None)==matched and
            record['registered_bytes_recovered']==matched and
            record['terminal_raw']==rows[-1]['raw'] and set(record['matrices'])=={'A','W','H0'} and
            all(v['raw_sha256']==record['terminal_raw'][k] for k,v in record['matrices'].items()),
            'Independent matrices do not match the actual assembly')


def run(a):
    storage=module(STORAGE)
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    a.out.mkdir(parents=True,exist_ok=True)
    record=dict(schema=SCHEMA,entry=entry(),plan=ref,case=os.environ['CASE'],
                run_id=os.environ['GITHUB_RUN_ID'],source_commit=os.environ['GITHUB_SHA'],
                attempt=os.environ['GITHUB_RUN_ATTEMPT'],stage='registered source checks',
                checks=[],first_difference=None,independent_ready=False,registered_bytes_recovered=None,
                historical_input_is_required_for_original_replay=True,
                old_K36_equilibrium_read=False,accepted_equilibrium_solves=0,
                deformed_material_integrations=0,new_stationarity_decisions=0)
    def flush():
        storage.save(a.out/OUTPUT,record)
    try:
        p,job=request(ref)
        require(record['case']==CASE,'Different requested job')
        root,manifest,expected=inputs(p)
        record.update(job=job,expected=expected,previous_diagnosis=p['observed'],input_source=p['source'])
        flush()
        result=assemble(a,root,manifest,expected,record,flush,storage)
        record['stage']='store independent natural frame'
        record['terminal_raw']={k:storage.raw(v) for k,v in result.items()}
        record['matrices']={k:storage.matrix_write(a.out,k,v) for k,v in result.items()}
        record['registered_bytes_recovered']=all(all(c['equal'].values()) for c in record['checks'])
        check_independent(record,expected)
        record.update(stage='independent natural space measured',independent_ready=True)
        flush()
    except Exception as exc:
        record.update(independent_ready=False,error_type=type(exc).__name__,error=str(exc)[:700],
                      traceback=traceback.format_exc()[-2600:])
        flush()
        raise


def open_independent(args,binding,guard):
    """The result is an independent metric, not the old arrays or an acceptance test."""
    storage=module(STORAGE)
    p,job=request(binding['plan'])
    require(job==binding['job'],'Different new natural archive job')
    _,_,expected=inputs(p)
    arc=binding['archive']
    require(set(arc)=={'run_id','source_commit','job_id','archive_name','archive_sha256',
                       'archive_id','archive_bytes'} and all(arc[k] for k in arc),
            'Incomplete archive binding')
    witness=doc(binding['report'])
    require(witness['schema']==SCHEMA and witness['entry']==entry() and
            witness['plan']==binding['plan'] and witness['job']==job and witness['case']==CASE and
            witness['run_id']==str(arc['run_id']) and witness['source_commit']==arc['source_commit'] and
            arc['archive_name']=='q151-extension-%d-%d-%s'%(arc['run_id'],int(witness['attempt']),CASE)
            and witness['independent_ready'] is True and witness['expected']==expected,
            'Different new natural archive receipt')
    check_independent(witness,expected)
    guard()
    path=storage.archive_to(binding,Path(args.grid_dir)/'verified_H020_K36_reference')
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())) and
                z.getinfo(OUTPUT).file_size==signed_file(binding['report']).stat().st_size<100000 and
                z.read(OUTPUT)==signed_file(binding['report']).read_bytes(),'Different cache container')
        out={}
        for key,width,height in [('A',1863,6),('W',1857,1863),('H0',1863,1863)]:
            guard()
            rec=witness['matrices'][key]
            require(rec['shape']==[height,width] and
                    [v['member'] for v in rec['parts']]==[
                       'reference_cache/%s_%d.npz'%(key,j) for j in range(0,height,64)],
                    'Different new native matrix layout')
            out[key]=storage.matrix_read(z,rec)
            require(storage.raw(out[key])==witness['terminal_raw'][key],'Different measured K36 matrix '+key)
    out['reference_receipt']=dict(provider=entry(),binding=binding,raw=witness['terminal_raw'],
         original_input_not_assumed=True,old_exact=witness['registered_bytes_recovered'],original_equilibrium_loaded=False,
         new_natural_actions=0,accepted_equilibrium_solves=0,deformed_material_integrations=0)
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
