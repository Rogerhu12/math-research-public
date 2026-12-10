"""Select each historical stage only by its full registered natural matrix identities. No trial, equilibrium or deformed material calculation."""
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
SCHEMA="q151-original-H020-staged-exact-operator-inputs-v1"
CASE="recover-H020-verified-K16-native-configuration-after-the-K12-original"
OUTPUT="observed_H020_exact_natural_frame_by_stage.json"
ORIGINAL=["scripts/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.py","48542cb87e8c183e802b716116b9f1ea13d9474b78fc8a73ca006cb4c8589db8"]
BASE_REQUEST=["parameters/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.json","d89bfe3b36b3741f9ac63ec35878700462bc189a4681e227a5011c6c01d8d830"]
CONTROLS=["results/runs/48538077440/extension-1-observe-H020-K12-to-K24-control-columns-and-origin-of-raw-differences/output/observed_H020_original_F15_and_phase_control_columns.json","90e73c2434927012bac9f0e52a77fa304181188a8b71145a2f5eecc1e6938942"]
MEASURED=["results/runs/48538204851/extension-1-measure-H020-K12-through-K36-independent-admissible-chart/output/observed_H020_independent_natural_frame.json","b4b7d44c68c709c56557f761d47f973b5bb512f8e80ad1a4a6661c78890456be"]
STORAGE=["scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py","c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"]
PROFILES={"K12":["current"],"K16":["current"],"phase16":["avx2_both"],"bulk20":["avx2_both"],"K20":["current"],"bulk24":["avx2_both"],"K24":["current"],"K28":["current","avx2_both"],"K32":["current","avx2_both"],"K36":["current","avx2_both"]}
TABLE=["K12","K16","phase16","bulk20","K20","bulk24","K24","K28","K32","K36"]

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


def get_request(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p,job=request(ref)
    prior=module(ORIGINAL)
    sources,_=prior.request(BASE_REQUEST)
    root,manifest,expected=prior.registrations(sources)
    diag=doc(MEASURED)
    tests=doc(CONTROLS)
    require(os.environ['CASE']==CASE and diag['independent_ready'] is True and
            diag['expected']==expected and not diag['registered_bytes_recovered'] and
            tests['complete'] and not tests['eligible_for_old_force_gate'],'Different measured input conditions')
    matched={t['name']:[n for n,v in t['target_matches'].items() if v[0]] for t in tests['controls']}
    require(all(set(matched[k])==set(v) for k,v in
                [('current',['K12','K16','K20','K24']),('avx2_both',['phase16','bulk20','bulk24'])]),
            'Different per-stage registration')
    return ref,p,job,root,manifest,expected


def cached(folder,label,expected,store):
    arrays={}
    for key,value in expected[label].items():
        path=folder/(label+'_'+key+'.npy')
        matrix=np.load(path,allow_pickle=False)
        require(matrix.dtype==np.float64 and store.raw(matrix)==value and
                np.isfinite(matrix).all(),'Unverified incoming '+label+' '+key)
        arrays[key]=matrix
    return arrays


def save_exact(folder,label,expected,store,arr):
    require(set(arr)==set(expected[label]),'Incomplete matrix set')
    for key,x in arr.items():
        require(x.dtype==np.float64 and store.raw(x)==expected[label][key],
                'Unregistered matrix '+label+' '+key)
        np.save(folder/(label+'_'+key+'.npy'),x,allow_pickle=False)
    cached(folder,label,expected,store)


def request(ref):
    p=doc(ref)
    require(p==dict(schema=SCHEMA,case=CASE,entry=entry(),source=ORIGINAL,
            storage=STORAGE,observed_controls=CONTROLS,metric_request=BASE_REQUEST,
            measured_natural=MEASURED,profiles=PROFILES,order=TABLE,preserved=p['preserved']) and
            set(p['preserved'])=={'K12','controls','embedded'},
            'Different numerical replay request')
    path=signed_file(ref).with_name(Path(ref[0]).stem+'_job.json')
    j=[path.relative_to(BASE).as_posix(),sha256(path.read_bytes()).hexdigest()]
    require(doc(j)==dict(name=CASE,script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
            '--cache','{cache}','--grid-dir','{grid}','--out','{out}']),'Different replay CLI')
    return p,j


def import_verified(a,p,folder,expected,storage):
    """Load whole archived matrix members only after verifying both source and target."""
    from io import BytesIO
    receipts={}
    for family,spec in p['preserved'].items():
        reg=doc(spec['plan'])
        require(reg['entry']==spec['entry'] and signed_file(spec['entry']).is_file(),
                'Different archived reference provider')
        binding=spec['binding'];e=binding['original_execution'];arc=binding['archive']
        require(e['case']==reg['case'] and e['attempt']==1 and
                all(e[k]==arc[k] for k in ('source_commit','run_id','job_id')) and
                arc['archive_name']=='q151-extension-%d-1-%s'%(e['run_id'],e['case']) and
                all(binding['original_step_conclusions'][k]=='success' for k in ('7','10','11')),
                'Different natural reference source')
        path=storage.archive_to(binding,a.grid_dir/('import_'+family))
        with ZipFile(path) as bank:
            require(len(bank.namelist())==len(set(bank.namelist())),'Duplicate native archive member')
            name,size,h=spec['report_member']
            require(name==Path(spec['report'][0]).name and bank.getinfo(name).file_size==size<100000
                    and h==spec['report'][1] and bank.read(name)==signed_file(spec['report']).read_bytes(),
                    'Different native report')
            report=doc(spec['report'])
            require(report.get('complete',family=='controls') and report['request']==spec['plan'] and
                    report.get('entry',spec['entry'])==spec['entry'],
                    'Different reference report origin')
            if family=='controls':
                require(report['new_geometry_evaluations']==report['new_stiffness_assemblies']==0,
                        'Different control extraction')
                for stage in ('K16','K20','K24','K28','K32'):
                    item=report['cases']['H020_'+stage]['recovered']
                    with np.load(BytesIO(storage.read_member(bank,item)),allow_pickle=False) as nz:
                        require(nz.files==['values'],'Different measured controls')
                        value=nz['values'].copy()
                    require(list(value.shape)==item['shape'] and value.shape[0]==6 and
                            value.dtype==np.float64 and np.isfinite(value).all() and
                            storage.raw(value)==item['raw']==expected[stage]['A'],'Different measured '+stage)
                    np.save(folder/(stage+'_A.npy'),value,allow_pickle=False)
                continue
            if family=='K12':
                require(report['all_original_inputs_recovered'] and report['equilibrium_solves']==0,
                        'K12 original matrices missing')
                items={'K12':report['matrices']}
            elif family=='embedded':
                require(report['new_HVPs']==report['new_material_integrations']==report['new_equilibrium_solves']==0,
                        'Different embedded historical matrices')
                items={st:report['stages'][st]['matrices'] for st in ('phase16','bulk20','bulk24')}
            else:
                raise ValueError('Unknown input family')
            for stage,available in items.items():
                arrays={}
                for key in expected[stage]:
                    info=available[key]
                    if family=='K12':
                        m=info['member']
                        require(info['equal'] and m['raw']==expected[stage][key],'Different natural K12 input')
                        data=storage.read_member(bank,m)
                        with np.load(BytesIO(data),allow_pickle=False) as nz:
                            require(nz.files==['values'],'Unexpected K12 payload')
                            value=nz['values'].copy()
                    else:
                        if not info['original']:continue
                        m=info['exported']
                        block=json.loads(storage.read_member(bank,m,100000))
                        value=storage.matrix_read(bank,block)
                    require(value.dtype==np.float64 and storage.raw(value)==expected[stage][key]
                            and np.isfinite(value).all(),'Different '+stage+' '+key)
                    np.save(folder/(stage+'_'+key+'.npy'),value,allow_pickle=False)
                    arrays[key]=list(value.shape)
                receipts[stage]=dict(stage=stage,profile='preserved',shapes=arrays,
                    coordinates=arrays['H0'][0],registered=expected[stage],
                    raw={k:expected[stage][k] for k in arrays},equal={k:True for k in arrays})
    return receipts



def check_higher(a,p,folder,expected,storage):
    # The observed K36 chart supplies candidates only, never a replacement scale.
    ref=p['preserved']['embedded']
    reader=module(ref['entry'])
    original=doc(ref['plan'])
    require(original['registered']==expected,'Unrelated natural inputs')
    values,by,_=reader.read_terminal(a,original,lambda:None)
    data=values['A']
    A32=np.load(folder/'K32_A.npy',allow_pickle=False)
    kept=reader.indices(32,27)
    candidates={}
    for name,columns,sub in (('old32_and_measured_new204',kept,A32),
                             ('measured_regular_and_old27',kept[-27:],A32[:,-27:])):
        test=data.copy()
        test[:,columns]=sub
        digest=storage.raw(test)
        candidates[name]=dict(raw=digest,original=digest==expected['K36']['A'])
        if digest==expected['K36']['A']:
            np.save(folder/'K36_A.npy',test,allow_pickle=False)
            storage.matrix_write(a.out,'recovered_K36_control',test)
    for k in (20,24,28,32,36):
        ind=reader.indices(k,27)
        block=values['H0'][np.ix_(ind,ind)]
        require(storage.raw(block)==by['K%d'%k]['raw']['H0'],'Unmatched original retained submatrix')
        np.save(folder/('observed_K%d_H0.npy'%k),block,allow_pickle=False)
    return candidates




def child(a):
    ref,p,job,root,manifest,expected=get_request(a)
    storage=module(STORAGE)
    label=a.child
    folder=a.grid_dir/'literal_natural_stage_matrices'
    out=folder/(label+'_attempt_'+a.profile+'.json')
    before=time.monotonic()
    record=dict(stage=label,profile=a.profile,registered=expected[label],raw={},
                complete=False,equal={},ready=False,threads={k:os.environ.get(k) for k in
                ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS',
                 'OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})
    def flush():
        record.update(elapsed_s=time.monotonic()-before)
        storage.save(out,record)
    flush()
    try:
        execute_stage(a,root,manifest,expected,record,flush,storage,folder)
    except Exception as e:
        record.update(error=str(e)[:700],traceback=traceback.format_exc()[-2000:])
        flush()
        raise


def execute_stage(a,root,manifest,expected,record,flush,storage,folder):
    label=a.child
    def observe(sh,A,W=None,detail=None):
        h0=sh.reference_stiffness()
        arrays=dict(A=A,H0=h0) if W is None else dict(A=A,W=W,H0=h0)
        n=sh.size
        require(set(arrays)==set(expected[label]) and A.shape==(6,n) and h0.shape==(n,n) and
                (W is None or W.shape==(n,n-6)) and all(v.dtype==np.float64 and
                np.isfinite(v).all() for v in arrays.values()),'Invalid natural arrays')
        vals={k:storage.raw(v) for k,v in arrays.items()}
        match={k:(v==expected[label][k]) for k,v in vals.items()}
        record.update(coordinates=n,raw=vals,equal=match,
                      shapes={k:list(v.shape) for k,v in arrays.items()},complete=True,native_checks=detail)
        flush()
        if all(match.values()):
            save_exact(folder,label,expected,storage,arrays)
            record.update(ready=True)
            flush()
    def test_A(A):
        actual=storage.raw(A)
        record.update(raw=dict(A=actual),equal=dict(A=actual==expected[label]['A']))
        flush()
        return actual==expected[label]['A']

    def parent_data(parent,sh):
        st=cached(folder,parent,expected,storage)
        sh._reference=st['H0']
        record['consumed_parent']=dict(stage=parent,raw=expected[parent])
        return st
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
            grid=a.grid_dir/('original_natural_grid_'+a.profile)
            grid.mkdir(parents=True,exist_ok=True)
            require(record['profile']==a.profile,'Different natural source profile')
            geometry=Q151Geometry.from_cache(a.cache)
            def base(k,geo):
                sh=FreeShell(a.cache,16,128,k,8,.2,grid_dir=grid)
                sh._geom=geo
                return sh
            def upper(sh):
                A=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side>0))[:,None])
                source=folder/(label+'_A.npy')
                record['live_A']=storage.raw(A)
                if source.exists():
                    measured=np.load(source,allow_pickle=False)
                    rel=np.linalg.norm(measured-A,axis=1)/np.linalg.norm(measured,axis=1)
                    require(storage.raw(measured)==expected[label]['A'] and max(rel)<2.e-10,
                            'Different original upper controls')
                    record['control_max_relative']=float(max(rel))
                    A=measured
                return A
            if label=='K12':
                sh=base(12,geometry)
                if not test_A(upper(sh)):return
                ex=Experiment(sh,None,SimpleNamespace(end='free'))
                return observe(sh,ex.constraint_rows,ex.W)
            if label=='K16':
                old=base(12,geometry)
                sh=base(16,geometry)
                A=upper(sh)
                if not test_A(A):return
                state=parent_data('K12',old)
                kept,added=coordinate_indices(old,sh)
                native=sh.reference_stiffness()
                record['actual_reference']=storage.raw(native)
                flush()
                if record['actual_reference']!=expected[label]['H0']:
                    record['equal']['H0']=False
                    record['raw']['H0']=record['actual_reference']
                    flush()
                    return
                W,meta=nested_tangent(old,sh,state['A'],state['W'],A,kept,added)
                return observe(sh,A,W,meta)
            tiled=TiledGeometry(geometry)
            if label.startswith('bulk'):
                sh=base(int(label[-2:]),tiled)
                A=upper(sh)
                if not test_A(A):return
                return observe(sh,A)
            origin=base(16,tiled)
            fine=shared_shell(origin)
            basis=build(origin,fine,tiled,lambda _:guard())
            require((basis['old_size'],basis['fine_size'])==(831,843),'Different direct phase additions')
            record['phase_order']=basis['appended_order']
            if label=='phase16':
                A=upper(fine)
                if not test_A(A):return
                fine._reference=np.load(folder/'phase16_H0.npy',allow_pickle=False)
                require(storage.raw(fine._reference)==expected[label]['H0'],'Different embedded phase stiffness')
                state=parent_data('K16',origin)
                kept,added,W,inc=complete_allowed(origin,fine,state['A'],state['W'],A)
                return observe(fine,A,W,inc)
            target=int(label[1:])
            for k in range(20,target+1,4):
                guard()
                stem='contact_H020_phase_'+('' if k==20 else 'K%d_'%k)+'radial_chart_4f20805d'
                chart=importlib.import_module(stem)
                require(Path(chart.__file__).resolve()==BASE/'scripts'/(stem+'.py'),
                        'Different radial chart source')
                old=fine
                plain=base(k,tiled)
                fine,kept,added=chart.enrich_radial_chart(old,plain)
                require(len(added)==204 and len(kept)==old.size and fine.size==51*k+27,
                        'Wrong Cartesian partition')
            A=upper(fine)
            if not test_A(A):return
            state=parent_data('phase16' if target==20 else 'K%d'%(target-4),old)
            candidate=np.load(folder/('observed_'+label+'_H0.npy'),allow_pickle=False)
            candidate[np.ix_(kept,kept)]=state['H0']
            record['retained_metric_candidate']=storage.raw(candidate)
            if record['retained_metric_candidate']==expected[label]['H0']:
                fine._reference=candidate
                metric={'original_H0_from_verified_restriction':True,'new_natural_actions':0}
            elif target<=24:
                key='bulk%d'%target
                bulk=cached(folder,key,expected,storage)
                record['bulk']=dict(stage=key,raw=expected[key])
                A0,metric=chart.complete_native_metric(fine,state['A'],state['H0'],bulk['A'],bulk['H0'])
                require(max(np.linalg.norm(A-A0,axis=1)/np.linalg.norm(A0,axis=1))<2.e-10,
                        'Different phase control rows')
            else:
                require(max(np.linalg.norm(A[:,kept]-state['A'],axis=1)/
                            np.linalg.norm(state['A'],axis=1))<2.e-10,'Different retained control rows')
                metric=chart.complete_native_metric(fine,state['A'],state['H0'],guard)
            record['actual_reference']=storage.raw(fine.reference_stiffness())
            if record['actual_reference']!=expected[label]['H0']:
                record['raw']['H0']=record['actual_reference']
                record['equal']['H0']=False
                flush()
                return
            W,inc=nested_tangent(old,fine,state['A'],state['W'],A,kept,added)
            return observe(fine,A,W,dict(inclusion=inc,metric=metric))
        finally:
            sys.path.remove(str(frozen.resolve()))

def verify(record,expected):
    rows=record['checks']
    require([v['stage'] for v in rows]==TABLE and record['first_difference'] is None,
            'Missing original frame stage')
    for row in rows:
        expect=expected[row['stage']]
        require(row['registered']==row['raw']==expect and row['equal']=={k:True for k in expect},
                'Unverified original input')
    require(record['terminal_raw']==expected['K36'] and
            set(record['matrices'])=={'A','W','H0'} and
            all(v['raw_sha256']==record['terminal_raw'][k] for k,v in record['matrices'].items()),
            'Incomplete registered terminal frame')


def run(a):
    import subprocess
    storage=module(STORAGE)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    ref,p,job,root,manifest,expected=get_request(a)
    features=np._core._multiarray_umath.__cpu_features__
    cpu={k:bool(features.get(k)) for k in ('AVX','AVX2','FMA3','AVX512F')}
    record=dict(schema=SCHEMA,entry=entry(),plan=ref,job=job,case=CASE,features=cpu,
                run_id=os.environ['GITHUB_RUN_ID'],source_commit=os.environ['GITHUB_SHA'],
                attempt=os.environ['GITHUB_RUN_ATTEMPT'],stage='verified original frame inputs',
                checks=[],attempted=[],expected=expected,first_difference=None,cache_ready=False,
                old_K36_equilibrium_read=False,accepted_equilibrium_solves=0,
                deformed_material_integrations=0,new_stationarity_decisions=0)
    folder=a.grid_dir/'literal_natural_stage_matrices'
    folder.mkdir()
    def flush():
        storage.save(a.out/OUTPUT,record)
    try:
        flush()
        # The earlier AVX2 route on preserved geometry was measured at K16.
        # Do not repeat that failed stiffness construction on the same dispatch.
        prior=doc(["results/runs/48569903776/extension-1-recover-H020-staged-reference-with-exact-K12-controls-and-embedded-blocks/output/observed_H020_exact_natural_frame_by_stage.json","bc8be214a42e694b7a06f219d91bcabc93c3d07f46dc77b9f46a8788027616b8"])
        k12=doc(p['preserved']['K12']['report'])
        require(prior['features']['AVX512F'] is False and
                prior['first_difference']['stage']=='K16' and
                prior['attempted'][0]['equal']=={'A':True,'H0':False} and
                k12['runtime']['AVX512F'] and k12['all_original_inputs_recovered'],
                'Unexpected historical matrix dispatch')
        if not cpu['AVX512F']:
            record.update(stage='no matching K16 native dispatch',skipped=True,
                          new_HVPs=0,new_reference_stiffness_assemblies=0)
            flush()
            return
        provided=import_verified(a,p,folder,expected,storage)
        record['retained_sources']=p['preserved']
        record['K36_control_candidates']=check_higher(a,p,folder,expected,storage)
        record['preserved_successes']={}
        flush()
        for stage in TABLE:
            if stage in provided and set(expected[stage])==set(provided[stage]['raw']):
                cached(folder,stage,expected,storage)
                record['checks'].append(provided[stage])
                flush()
                continue
            record['stage']=stage
            flush()
            chosen=None
            for profile in PROFILES[stage]:
                if profile=='avx2_both' and not (cpu['AVX2'] and cpu['FMA3']):continue
                env=dict(os.environ)
                if profile=='avx2_both':
                    env['OPENBLAS_CORETYPE']='Haswell'
                    if cpu['AVX512F']:env['NPY_DISABLE_CPU_FEATURES']='AVX512F'
                args=[sys.executable,str(HERE),'--child',stage,'--profile',profile]
                for z in ('plan','plan_sha256','cache','grid_dir','out'):
                    args+=['--'+z.replace('_','-'),str(getattr(a,z))]
                trial=subprocess.run(args,env=env,timeout=1200,check=False)
                path=folder/(stage+'_attempt_'+profile+'.json')
                row=json.loads(path.read_bytes())
                require(row['stage']==stage and row['profile']==profile and
                        row['registered']==expected[stage],'Wrong stage receipt')
                detail=a.out/('original_natural_'+stage+'_'+profile+'.json')
                storage.save(detail,row)
                record['attempted'].append(dict(stage=stage,profile=profile,
                    status=trial.returncode,raw=row['raw'],equal=row['equal'],
                    ready=row['ready'],receipt=storage.file_ref(detail,a.out)))
                flush()
                require(trial.returncode==0,'Stopped during '+stage+': '+str(row.get('error')))
                if row['ready']:
                    require(row['complete'] and row['raw']==expected[stage] and
                            all(row['equal'].values()),'Unverified original input '+stage)
                    cached(folder,stage,expected,storage)
                    chosen={k:row[k] for k in ('stage','profile','registered','raw','equal','shapes','coordinates')}
                    break
            if chosen is None:
                record['first_difference']=dict(stage=stage,matched_complete_input=False)
                flush()
                raise ValueError('No registered input for '+stage+' on this runner')
            if stage!='K36':
                actual=cached(folder,stage,expected,storage)
                index={key:storage.matrix_write(a.out,'stage_'+stage+'_'+key,v) for key,v in actual.items()
                       if key=='W' or (key=='H0' and stage!='phase16')}
                dest=a.out/('retained_'+stage+'_natural_outputs.json')
                storage.save(dest,index)
                record['preserved_successes'][stage]=storage.file_ref(dest,a.out)
            record['checks'].append(chosen)
            flush()
        result=cached(folder,'K36',expected,storage)
        record['terminal_raw']={k:storage.raw(v) for k,v in result.items()}
        record['matrices']={k:storage.matrix_write(a.out,k,v) for k,v in result.items()}
        verify(record,expected)
        record.update(stage='original K36 native inputs recovered',cache_ready=True)
        flush()
    except Exception as exc:
        record.update(cache_ready=False,error=str(exc)[:750],traceback=traceback.format_exc()[-2200:])
        flush()
        raise

def open_reference(args,binding,guard):
    """Verified arrays only; the consuming solver supplies its own current measured state."""
    storage=module(STORAGE)
    p,job=request(binding['plan'])
    require(job==binding['job'],'Different original natural archive job')
    _,_,expected=module(ORIGINAL).registrations(doc(BASE_REQUEST))
    arc=binding['archive']
    require(set(arc)=={'run_id','source_commit','job_id','archive_name','archive_sha256',
                       'archive_id','archive_bytes'} and all(arc[k] for k in arc),
            'Incomplete archive binding')
    witness=doc(binding['report'])
    require(witness['schema']==SCHEMA and witness['entry']==entry() and
            witness['plan']==binding['plan'] and witness['job']==job and witness['case']==CASE and
            witness['run_id']==str(arc['run_id']) and witness['source_commit']==arc['source_commit'] and
            arc['archive_name']=='q151-extension-%d-%d-%s'%(arc['run_id'],int(witness['attempt']),CASE)
            and witness['cache_ready'] is True and witness['expected']==expected,
            'Different original natural archive receipt')
    verify(witness,expected)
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
                    'Different original native matrix layout')
            out[key]=storage.matrix_read(z,rec)
            require(storage.raw(out[key])==expected['K36'][key],'Different original K36 matrix '+key)
    out['reference_receipt']=dict(provider=entry(),binding=binding,raw=expected['K36'],
         registered_K36_input=module(ORIGINAL).TERMINAL,original_equilibrium_loaded=False,
         new_natural_actions=0,accepted_equilibrium_solves=0,deformed_material_integrations=0)
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--child',choices=TABLE)
    parser.add_argument('--profile',choices=['current','avx2_both'])
    a=parser.parse_args()
    if a.child is None:run(a)
    else:child(a)
