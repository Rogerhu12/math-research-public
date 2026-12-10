"""Read the retained 13-step TOTAL components and preserve an unsupported pressure-36 reference.

No accepted shell field is integrated or optimized. The original M24 checkpoint
files are copied exactly and assembled algebraically. Contact is read twice at
the identical saved x/d with the original LoadedControl.read. The proposed
36 natural blocks are saved before their identities are compared. They never
replace original signed blocks or become an accepted reference automatically.
"""
import argparse
from contextlib import ExitStack
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
import urllib.request
from zipfile import ZipFile

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-return310-saved-TOTAL-pressure36-input-observation-v1'
OUTPUT='H080_return310_saved_TOTAL_and_original_pressure36_scale_observations.json'
PROVIDER=['scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py',
          'c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183']
PROVIDER_REQUEST=['parameters/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.json',
                  'f4b25eac3585567bfc2757f658c35170c12fdc1239ac0eac38b3e19152c885cd']
DIRECT=['scripts/contact_H080_return310_continue_in_the_original_3599_frame_from_preserved_blocks_4f20805d.py',
        '03f66533044e8692758ea2a167359476a83010eaed27f0f01fefaa7b7c129c7f']
CONTROL=['scripts/contact_source_predict_correct_4f20805d.py',
         '63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63']
MATH=["scripts/diagnose_H080_return310_original_pressure36_scale_on_saved_TOTAL_4f20805d.py","a8e03eabbc9d6f411f6cab64d8669e0314c8e3b9266d3776f7aeadfc4e5cc49f"]
PEAK=['scripts/contact_H040_strain_peak_material_windows_4f20805d.py',
      'c1ded65f5cfba3b6f9b5711f0cc39a274ad3abb16de72e0d963072e49b9c422b']
CASE='inspect-H080-return310-original-pressure36-scale'


def require(ok,message):
    if not ok:
        raise ValueError(message)


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def plain(value):
    if isinstance(value,np.generic):
        return plain(value.item())
    if isinstance(value,np.ndarray):
        require(value.size<=128,'Array body belongs in its numerical container')
        return plain(value.tolist())
    if isinstance(value,dict):
        return {str(k):plain(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):
        return [plain(v) for v in value]
    return value


def save(path,value):
    body=(json.dumps(plain(value),sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    require(len(body)<100000,'Oversized complete observation')
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.writing')
    temporary.write_bytes(body)
    temporary.replace(path)


def file_ref(path,root):
    return dict(member=path.relative_to(root).as_posix(),bytes=path.stat().st_size,sha256=digest(path))


def array_file(path,root,arrays):
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.writing')
    with temporary.open('wb') as output:
        np.savez_compressed(output,**arrays)
    require(temporary.stat().st_size<5000000,'Oversized actual observation container')
    with np.load(temporary,allow_pickle=False) as check:
        require(set(check.files)==set(arrays) and all(
            check[k].dtype==v.dtype and check[k].shape==v.shape and raw(check[k])==raw(v)
            for k,v in arrays.items()),'Changed observation container round trip')
    temporary.replace(path)
    return dict(**file_ref(path,root),arrays={k:dict(shape=list(v.shape),dtype=str(v.dtype),raw=raw(v))
                                            for k,v in arrays.items()})


def registration(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=io.doc(request)
    require(p['schema']==SCHEMA and p['entry']==[HERE.relative_to(BASE).as_posix(),digest(HERE)] and
            p['implementations']==dict(provider=PROVIDER,direct=DIRECT,control=CONTROL,mathematics=MATH,peaks=PEAK)
            and p['provider_request']==PROVIDER_REQUEST and p['case']==CASE,
            'Different input observation registration')
    for ref in p['implementations'].values():
        io.signed(ref)
    require((Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE and
            os.environ['CASE']==CASE,'Different actual task or case')
    jobpath=Path(request[0]).with_name(Path(request[0]).stem+'_job.json')
    expected=dict(name=CASE,script=HERE.name,args=[
        '--plan','{task}/'+request[0],'--plan-sha256',request[1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}'])
    body=(BASE/jobpath).read_bytes()
    require(json.loads(body)==expected,'Different actual input-only job')
    master_name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    require(Path(master_name).name==master_name and master_name.endswith('.json'),'Different workflow request')
    master=BASE/'parameters'/master_name
    require([row for row in json.loads(master.read_bytes())['jobs'] if row['name']==CASE]==[expected],
            'The observation is not the unique registered job')
    return p,dict(request=request,job=[jobpath.as_posix(),sha256(body).hexdigest()],
        run_id=int(os.environ['GITHUB_RUN_ID']),run_attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
        source_commit=os.environ['GITHUB_SHA'],case=CASE)


def receive_current(a,p,direct,prior):
    q=direct.signed(p['inner_request'])
    require(p['inner_request']==direct.BASE_INPUT and p['current']==direct.FIRST and
            prior['case']=='H080_sync310' and prior['restored'] and prior['origin']==direct.marker(q) and
            prior['archive_read_complete'] is True and prior['archive']==q['continued_archive']
            and len(prior['accepted_field']['history'])==13,'Different saved current field')
    arc=prior['archive']
    path=a.grid_dir/'current_13_step_source.zip'
    transport=io.module(io.doc(PROVIDER_REQUEST)['implementations']['TRANSPORT'])
    if not path.is_file() or path.stat().st_size!=arc['archive_bytes'] or digest(path)!=arc['archive_sha256']:
        transport.archive_download(arc,path)
    require(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],
            'Different complete current physical archive')
    observed=prior['current_measured_sources']['g5t4096']['g5t4096']
    state=prior['accepted_field']['state']['source']
    where='fields/'+'_'.join(prior['current_x_d'])+'/g5t4096'
    with ZipFile(path) as bank:
        require(len(bank.namelist())==len(set(bank.namelist())),'Duplicate current archive members')
        data=direct.from_zip(bank,state[0],state[2])
        require(len(data)==state[1] and state[0]=='accepted_material_field.npz','Different accepted container')
        with np.load(BytesIO(data),allow_pickle=False) as saved:
            x,d=saved['x'].copy(),saved['d'].copy()
        measured=json.loads(direct.from_zip(bank,where+'/observed.json'))['actual']
        require({k:measured[k] for k in observed['actual']}==observed['actual'],
                'Different complete current source record')
        arrays={}
        for filename,count,signature,payload in observed['force_members']:
            name=where+'/reference_arrays/'+filename
            value=direct.from_zip(bank,name,signature)
            require(len(value)==count,'Different current force container length')
            with np.load(BytesIO(value),allow_pickle=False) as saved:
                require(set(saved.files)=={'values'},'Different current force payload')
                array=saved['values'].copy()
            require(raw(array)==payload and np.isfinite(array).all(),'Different current measured force')
            arrays[filename.removesuffix('.npz')]=array
        pending=[row for row in prior['search']['current_or_pending_material']
                 if row['role']=='trial' and row['uniform']['remaining']>0]
        require(len(pending)==1 and pending[0]['uniform']['done']==1172 and
                pending[0]['uniform']['total']==2218,'Different retained short-trial cursor')
        trial=pending[0]
        relative,count,digest_expected=trial['uniform']['source']
        name='fields/'+trial['x']+'_'+trial['d']+'/'+trial['rule']+'/'+relative
        require(len(direct.from_zip(bank,name,digest_expected))==count,
                'Changed original pending material trial')
    require([raw(x),raw(d)]==prior['current_x_d'] and x.shape==(3606,) and d.shape==(2,) and
            np.array_equal(d,np.zeros(2)) and set(arrays)=={'shell_gradient','projected_total'} and
            arrays['shell_gradient'].shape==(3606,) and arrays['projected_total'].shape==(3599,),
            'Different exact current coordinates or saved forces')
    return q,x,d,arrays,observed['actual'],dict(archive=arc,state=state,force_members=observed['force_members'],
        current_source_prefix=where,old_physical_contact_array_recorded=False,
        saved_shell_gradient_raw=raw(arrays['shell_gradient']),saved_projected_TOTAL_raw=raw(arrays['projected_total']),
        accepted_steps=13,pending_uniform_unchanged=True,
        pending_original_member=name,pending_bytes=count,pending_sha256=digest_expected,
        pending_done=1172,pending_total=2218,new_equilibria=0,new_shell_integrations=0)


def retained_m24(a,provider,docs,ancestor,kept,added,A,source_record):
    folder=a.out/'retained_M24'/'natural_frame'
    record=json.loads((folder/'frame.json').read_bytes())
    require(record['owner']==docs['M24_frame']['owner'] and record['A']==raw(A)==docs['M24_frame']['A'],
            'Different complete original M24 checkpoint owner or controls')
    n=3555
    H=np.empty((n,n),dtype=np.float64)
    H[np.ix_(kept,kept)]=ancestor['H']
    cursor=0
    for part in record['chunks']:
        begin,end=part['begin'],part['end']
        require(begin==cursor and end==min(begin+32,len(added)),'Different retained natural-column order')
        block=io.module(provider.M24).restore_matrix(folder,part['values'])
        require(block.shape==(end-begin,n),'Different natural-column checkpoint shape')
        H[:,added[begin:end]]=block.T
        cursor=end
    require(cursor==576 and 'added_allowed' in record,'Incomplete actually completed M24 checkpoint')
    block=H[np.ix_(added,added)]
    H[np.ix_(added,added)]=(block+block.T)*.5
    H[np.ix_(added,kept)]=H[np.ix_(kept,added)].T
    new=io.module(provider.M24).restore_matrix(folder,record['added_allowed'])
    old=np.zeros((n,ancestor['W'].shape[1]),dtype=np.float64)
    old[kept]=ancestor['W']
    W=np.column_stack((old,new))
    actual={k:raw(v) for k,v in (('A',A),('W',W),('H0',H))}
    expected={k:docs['M24_frame'][k] for k in actual}
    require(actual==expected==source_record['M24_actual']==source_record['M24_expected'] and
            W.shape==(3555,3548) and new.shape==(3555,576),
            'The retained M24 matrices are not the already completed originals')
    return W,H,dict(actual=actual,expected=expected,checkpoint_files_preserved=True,
        new_M24_natural_actions=0,new_M24_eigensolves=0,parent_H_raw=raw(ancestor['H']),
        parent_W_raw=raw(ancestor['W']),checkpoint_frame=file_ref(folder/'frame.json',a.out))


def peak_inputs(a,direct,zips,q):
    wide_request=direct.signed(direct.WIDE)
    require(wide_request['operators'].get(PEAK[0])==PEAK[1],
            'Different original measured peak-window implementation')
    for name,signature in wide_request['operators'].items():
        io.signed([name,signature])
    wide_plan=direct.signed(wide_request['parent_plan'])
    wide=direct.signed(direct.PRIOR12)
    report=direct.signed(q['frame_report'])
    field=direct.signed(q['frame_receipt'])
    left,middle,right=(zips[i] for i in direct.IDS)
    for bank in (left,middle,right):
        require(len(bank.namelist())==len(set(bank.namelist())),'Duplicate preserved peak input')
    body=direct.from_zip(left,'field/control_rows/actual_seven_rows.npz',
                         wide_plan['members']['field/control_rows/actual_seven_rows.npz'])
    with np.load(BytesIO(body),allow_pickle=False) as bank:
        A3591=bank['rows'].copy()
    def document(bank,name,refs):
        spec=refs[name]
        data=direct.from_zip(bank,name,spec['sha256'])
        require(len(data)==spec['bytes'],'Different original peak document length')
        return json.loads(data)
    middle_progress=document(middle,'peak_field/progress.json',wide_request['members'])
    owner=middle_progress['model_contract']['parent']
    twelve,index12=direct.saved_blocks(middle,'new_natural_frame',owner,
        ('cross','small','top','local'),required=wide_request['members'])
    require(index12['info']==wide['natural_frame'] and
            middle_progress['model_contract']['A']==report['source']['previous_A'] and
            middle_progress['model_contract']['W']==report['source']['previous_W'] and
            middle_progress['model_contract']['H0']==report['source']['previous_H0'],
            'Different inherited 12-column source identity')
    progress=document(right,'peak_field/progress.json',field['signed_members'])
    terminal=document(right,'peak_field/terminal.json',field['signed_members'])
    model=progress['model_contract']
    require(model['parent']==report['source']==field['source'] and model['source']=='g5t2048' and
            terminal['origin']==progress['origin'] and
            terminal['operator']==report['operator']==field['actual_field']['operator'] and
            terminal['endpoint_sha256']==report['endpoint']==field['actual_field']['sha256'] and
            terminal['final']==report['current']==progress['observed'],
            'Different retained three-column physical source')
    three,index3=direct.saved_blocks(right,'new_natural_frame',report['source'],
                                    ('cross','small','top','local'))
    work,work_index=direct.saved_blocks(right,'new_material_work',report['source'],('g','gram','source_map'))
    require(index3['info']==report['native_frame'] and not index3['info']['common_native_metric'] and
            index3['info']['native_schur_eigenvalues']==[0.,0.,0.] and not three['top'].any() and
            np.array_equal(three['local'],work['source_map']),'Different saved three-column source map')
    require(A3591.shape==(7,3591) and twelve['top'].shape==(3591,12) and twelve['local'].shape==(12,12) and
            three['top'].shape==(3603,3) and three['local'].shape==(3,3),
            'Different actual physical row and column order')
    return A3591,twelve,three,owner,report,model,dict(twelve_identity=index12,three_identity=index3,
        fine_gram_raw=raw(work['gram']),source_map_raw=raw(work['source_map']))


def same_point_read(a,p,direct,bulk,geometry,parameters,A3591,W0,twelve,three,owner,report,
                    x,d,gs,stored,pressure_reference):
    from contact_cycle_4f20805d import Contact,Experiment
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    peak_module=io.module(PEAK)
    PeakWindows,JoinedWindows=peak_module.PeakWindows,peak_module.JoinedWindows
    control=io.module(CONTROL)
    original=owner['original_windows'];wide=owner['added_windows'];narrow=report['source']['added_windows']
    require(original==pressure_reference['owner']['patches'] and len(original)==2 and
            len(wide)==4 and len(narrow)==1 and original+wide==report['source']['original_windows'],
            'Different literal 36, 12 and 3 physical windows')
    foot=JoinedWindows(JoinedWindows(Footprints(original),PeakWindows(wide)),PeakWindows(narrow))
    shell=augmented_shell(bulk,foot)
    require(shell.size==3606 and foot.size==51,'Different actual physical displacement space')
    contact=augmented_contact(Contact(bulk,96,3072,10.),shell,foot)

    # This diagnostic coordinate system uses physical unit pressure columns.
    # It is never called the original 36-column normalization or natural H0.
    W36=np.block([[W0,np.zeros((3555,36))],
                  [np.zeros((36,3548)),np.eye(36)]])
    W12=np.block([[W36,twelve['top']],
                  [np.zeros((12,3584)),twelve['local']]])
    W=np.block([[W12,three['top']],
                [np.zeros((3,3596)),three['local']]])
    A=np.column_stack((A3591,np.zeros((7,15))))
    require(W.shape==(3606,3599) and A.shape==(7,3606),'Different diagnostic full span')
    normalized=A/np.linalg.norm(A,axis=1)[:,None]
    leakage=float(np.max(np.abs(normalized@W)))
    require(leakage<1e-7,'Diagnostic columns violate the original physical controls')
    def whiten(rows):
        reference=A if len(rows)==7 else A[:6]
        require(rows.shape==reference.shape and
                max(np.linalg.norm(rows-reference,axis=1)/np.linalg.norm(reference,axis=1))<2e-10,
                'Different original mean pose or synchronous yaw')
        return W if len(rows)==7 else None
    shell.whitener=whiten
    try:
        experiment=Experiment(shell,None,parameters)
    finally:
        del shell.whitener
    experiment.W=W;experiment.Wrel=None;experiment.constraint_rows=A
    # The full original natural H0 is unavailable. No reference_stiffness or
    # tangent/spectrum/optimization call is made by this observer.
    shell._reference=None
    contract=sha256(json.dumps(dict(observer=p['entry'],current=p['current'],
        pressure_columns='physical coordinate unit columns; original normalization unavailable',
        original_W0=raw(W0),twelve=raw(twelve['local']),three=raw(three['local'])),
        sort_keys=True,separators=(',',':')).encode()).hexdigest()
    ctrl=control.LoadedControl(shell,experiment,contact,W,parameters,np.deg2rad(310.),contract)
    ctrl.refine_contact_switch=True
    calls=[]
    actual_value=contact.value
    def recorded_value(xx,theta,dd,penalty):
        require(raw(xx)==raw(x) and raw(dd)==raw(d) and theta==np.deg2rad(310.) and penalty==256.,
                'Observer attempted another physical contact state')
        result=actual_value(xx,theta,dd,penalty)
        energy,gc,gd,moment,stats=result
        calls.append(dict(energy=float(energy),gc=gc.copy(),gd=gd.copy(),moment=float(moment)))
        return result
    contact.value=recorded_value
    class NoMaterialTraversal:
        def evaluate(self,xx):
            raise ValueError('No shell evaluation is authorized by this input observer')
    measured_rule=control.ShellRule(NoMaterialTraversal(),'g5t4096')
    measured_rule.bind_signed(x,1000*stored['shell_J'],gs,dict(stored))
    try:
        first=ctrl.read(measured_rule,x,d)
        second=ctrl.read(measured_rule,x,d)
    finally:
        contact.value=actual_value
    require(measured_rule.traversals==0 and measured_rule.hits==len(calls)==2,
            'Unexpected material or contact evaluation count')
    totals=[gs+item['gc'] for item in calls]
    known12=np.vstack((twelve['top'],twelve['local'],np.zeros((3,12))))
    known3=np.vstack((three['top'],three['local']))
    require(known12.shape==(3606,12) and known3.shape==(3606,3),'Different saved known columns')
    require(raw(first[1])==raw(W.T@totals[0]) and raw(second[1])==raw(W.T@totals[1]),
            'Different measured TOTAL projection arithmetic')
    record=dict(original_operator=stored['operator_identity'],diagnostic_operator=ctrl.operator_identity,
        diagnostic_A_raw=raw(A),diagnostic_W_raw=raw(W),normalized_control_times_diagnostic_W=leakage,
        numerical_role='Different diagnostic coordinates in the same physical space; not the old pressure W or H0',
        old_physical_contact_array=None,old_physical_TOTAL_array=None,
        same_saved_shell_gradient_used_twice=True,new_shell_integrations=0,new_equilibria=0,
        signed_rule_hits=measured_rule.hits,material_traversals=measured_rule.traversals,
        contact_calls=2,original_response=stored,live_response=first[2],repeated_response=second[2],
        repeat_contact_raw_equal=raw(calls[0]['gc'])==raw(calls[1]['gc']),
        repeat_contact_travel_raw_equal=raw(calls[0]['gd'])==raw(calls[1]['gd']),
        repeat_TOTAL_raw_equal=raw(totals[0])==raw(totals[1]),
        repeat_contact_max_absolute=float(np.max(np.abs(calls[0]['gc']-calls[1]['gc']))),
        repeat_contact_l2=float(np.linalg.norm(calls[0]['gc']-calls[1]['gc'])),
        potential_difference_from_stored_J=float(first[2]['total_potential_J']-stored['total_potential_J']),
        repeat_potential_difference_J=float(second[2]['total_potential_J']-first[2]['total_potential_J']),
        potential_relative_to_stored=abs(first[2]['total_potential_J']-stored['total_potential_J'])/
                                     max(abs(stored['total_potential_J']),np.finfo(float).tiny),
        finger_difference_from_stored_N=(np.asarray(first[2]['finger_N'])-stored['finger_N']).tolist(),
        source_bounds_supported=False,stationarity_decision=None,case_acceptance=None)
    arrays=dict(x=x,d=d,shell_gradient=gs,live_contact=calls[0]['gc'],repeated_contact=calls[1]['gc'],
        live_contact_travel=calls[0]['gd'],repeated_contact_travel=calls[1]['gd'],
        live_TOTAL=totals[0],repeated_TOTAL=totals[1],known_twelve_columns=known12,known_three_columns=known3)
    return totals[0],known12,known3,record,arrays


def run(a):
    p,execution=registration(a)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    provider=io.module(PROVIDER);direct=io.module(DIRECT);mathematics=io.module(MATH)
    original_request=provider.settings(PROVIDER_REQUEST)
    require(p['cache']['constructor_request']==PROVIDER_REQUEST and
            p['resource_minutes']==original_request['resource_minutes']==40 and
            p['original_reference']==original_request['source_tables']['pressure_reference'],
            'Different original input budget or cache owner')
    docs,sources=provider.documents(original_request)
    report=dict(schema=SCHEMA,entry=p['entry'],execution=execution,current=p['current'],cache=p['cache'],
        original_source_documents=sources,stage='restore literal measured inputs',
        accepted_deformed_field_integrations=0,new_equilibrium_solves=0,new_M24_natural_actions=0,
        natural_reference_restored=False,source_bounds_supported=False,stationarity_decision=None,
        case_wide_acceptance=None,pressure_reference_status='unavailable original floating point blocks')
    save(a.out/OUTPUT,report)
    start=time.monotonic()
    def guard():
        if time.monotonic()-start>=60*p['resource_minutes']:
            raise TimeoutError('All saved observations and natural input blocks remain preserved')
    runtime=SimpleNamespace(cache=a.cache,grid_dir=a.grid_dir/'physical_inputs',
                            out=a.grid_dir/'runtime_receipts')
    runtime.grid_dir.mkdir(parents=True,exist_ok=True);runtime.out.mkdir(parents=True,exist_ok=True)
    retained=SimpleNamespace(grid_dir=a.grid_dir/'M24_download',out=a.out/'retained_M24')
    retained.grid_dir.mkdir(parents=True,exist_ok=True);retained.out.mkdir(parents=True,exist_ok=True)
    try:
        path=provider.archive_to(p['cache'],retained.grid_dir/'previous_cache')
        with ZipFile(path) as bank:
            cache=provider.cache_record(bank,p['cache'])
            require(cache['M24_actual']==cache['M24_expected'] and
                    cache['M24_operator_payloads_identical'] and cache['M24_A_raw_identical'] and
                    cache['accepted_equilibrium_solves']==cache['accepted_deformed_field_integrations']==0,
                    'Different actual completed original M24 input cache')
        report['literal_M24_restore']=provider.restore_partial(dict(original_request,continued=p['cache']),retained)
        require(report['literal_M24_restore']['restored_files']==75,'Different actual M24 inventory count')
        rebuilt=provider.checkpoint_index(retained.out)
        require(rebuilt==cache['natural_checkpoint_index'],'Changed reassembled complete M24 inventory')
        report['retained_M24_index']=file_ref(retained.out/provider.INDEX,a.out)
        prior=direct.signed(p['current'])
        q,x,d,current,observed,report['current_input']=receive_current(a,p,direct,prior)
        paths=direct.originals(a)
        ancestor=provider.phase_parent(runtime,docs)
        report['stage']='reassemble existing M24 bytes and read the identical physical contact'
        save(a.out/OUTPUT,report)
        with provider.frozen_bulk(runtime,docs,ancestor['root'],guard) as (bulk,kept,added,old,geometry):
            control_folder=runtime.grid_dir/'literal_M24_controls'
            control_folder.mkdir(parents=True,exist_ok=True)
            control_archive=control_folder/'15953569350.zip'
            if not control_archive.exists():
                shutil.copyfile(paths[15953569350],control_archive)
            A0,A3555,control_receipt=provider.literal_M24_controls(runtime,docs,kept,added)
            W0,H0,m24=retained_m24(a,provider,docs,ancestor,kept,added,A3555,cache)
            require(bulk.size==3555 and len(bulk.basis.extra)==27,'Different actual M24 shell')
            bulk._reference=H0
            report['M24']=m24
            parameters=SimpleNamespace(**cache['physical'])
            require((parameters.h,parameters.end,parameters.gap,parameters.contact_radial,
                parameters.contact_angular,parameters.penalty,parameters.radius,parameters.gtol)==
                (.8,'sync','fixed',48,1536,128.,10.,2e-5),'Different original physical fixture')
            parameters.contact_radial,parameters.contact_angular,parameters.penalty=96,3072,256.
            with ExitStack() as stack:
                zips={i:stack.enter_context(ZipFile(path)) for i,path in paths.items()}
                A3591,twelve,three,owner,wide_report,model,peak_proof=peak_inputs(a,direct,zips,q)
                require(np.array_equal(A3591[:,:3555],A3555) and not np.any(A3591[:,3555:]) and
                        model['W']==prior['frame_A_W'][1] and
                        model['A']==prior['frame_A_W'][0] and
                        raw(np.column_stack((A3591,np.zeros((7,15)))))==prior['frame_A_W'][0],
                        'Different actual retained frame source')
                require(all(model[key]==prior['fine_direction_model'][key] for key in ('A','W','H0')) and
                        peak_proof['fine_gram_raw']==prior['fine_direction_model']['g5t2048_gram']['raw'] and
                        peak_proof['source_map_raw']==prior['fine_direction_model']['source_map']['raw'] and
                        raw(three['local'])==prior['fine_direction_model']['local']['raw'] and
                        raw(three['top'])==prior['fine_direction_model']['top']['raw'],
                        'Different approved twelve or three-column provenance')
                report['peak_blocks']=peak_proof
                total,known12,known3,replay,arrays=same_point_read(a,p,direct,bulk,geometry,parameters,
                    A3591,W0,twelve,three,owner,wide_report,x,d,current['shell_gradient'],observed,
                    docs['pressure_reference'])
            arrays['stored_original_projected_TOTAL']=current['projected_total']
            report['actual_arrays']=array_file(a.out/'saved_same_point_arrays.npz',a.out,arrays)
            report['same_point_replay']=replay
            projected12=known12.T@total;projected3=known3.T@total
            report['known_original_columns']=dict(
                twelve_raw=raw(known12),three_raw=raw(known3),
                twelve_projection_raw=raw(projected12),three_projection_raw=raw(projected3),
                twelve_projection=projected12.tolist(),three_projection=projected3.tolist(),
                twelve_difference_from_saved_inf=float(np.max(abs(projected12-current['projected_total'][3584:3596]))),
                three_difference_from_saved_inf=float(np.max(abs(projected3-current['projected_total'][3596:3599]))))
            report['stage']='actual saved-field algebra before the missing natural pressure blocks'
            diagnostics=mathematics.diagnose(W0,H0,total,docs['pressure_reference'],current['projected_total'])
            save(a.out/'original_pressure36_scale_diagnostics.json',diagnostics)
            report['scale_diagnostics']=file_ref(a.out/'original_pressure36_scale_diagnostics.json',a.out)
            save(a.out/OUTPUT,report)
            guard()
            from contact_material_footprint_ritz_4f20805d import Footprints
            from contact_footprint_shell_embedding_4f20805d import augmented_shell
            foot=Footprints(docs['pressure_reference']['owner']['patches'])
            shell=augmented_shell(bulk,foot)
            mats,info=io.module(provider.PRESSURE).frame(shell,bulk,foot,A3555,W0,H0,None,guard)
            require(set(mats)=={'cross','small','local','top'},'Different calculated pressure block set')
            # Each completed actual block is stored before any comparison. It
            # is not relabelled as an old array even if a later identity matches.
            saved={}
            for name,value in mats.items():
                if value is None:
                    saved[name]=None
                    continue
                require(value.dtype==np.dtype('float64') and np.isfinite(value).all(),
                        'Nonfinite newly computed natural pressure block')
                saved[name]=array_file(a.out/'unsupported_pressure36'/(name+'.npz'),a.out,{'values':value})
            actual={name:raw(value) if value is not None else None for name,value in mats.items()}
            expected={name:ref['raw_sha256'] for name,ref in docs['pressure_reference']['arrays'].items()}
            pressure=dict(original_reference=p['original_reference'],
                status='Computed natural input; unsupported as the original pressure normalization',
                arrays=saved,actual_raw=actual,original_raw=expected,
                raw_equal={name:actual[name]==expected[name] for name in expected},
                actual_info=info,original_info=docs['pressure_reference']['info'],
                original_G_lift_eigenvectors_recovered=False,
                cache_ready_for_original_physical_resume=False,source_bounds_supported=False)
            save(a.out/'unsupported_pressure36'/'identity.json',pressure)
            report.update(stage='complete same-point observations and preserved unsupported natural blocks',
                unsupported_pressure36=file_ref(a.out/'unsupported_pressure36'/'identity.json',a.out),
                original_pressure_blocks_recovered=False)
    except Exception as error:
        report.update(error_type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-7000:])
        raise
    finally:
        deliveries=[]
        for name in ('H080_cache_actual_frozen_model.json','H080_cache_literal_M24_controls.json'):
            source=runtime.out/name
            if source.is_file():
                body=source.read_bytes()
                require(len(body)<100000,'Oversized complete input proof')
                target=a.out/'input_deliveries'/name
                target.parent.mkdir(parents=True,exist_ok=True)
                if target.exists():
                    require(target.read_bytes()==body,'Different existing actual input proof')
                else:
                    target.write_bytes(body)
                deliveries.append(file_ref(target,a.out))
        report['actual_input_proofs']=deliveries
        report['elapsed_seconds']=time.monotonic()-start
        report['original_stationarity_threshold']=2e-5
        report['new_scientific_gate']=False
        save(a.out/OUTPUT,report)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    provider=io.module(PROVIDER)
    transport=provider.module(provider.TRANSPORT);limits=provider.module(provider.RATE)
    require(provider.digest(Path(transport.recover.__file__))==limits.ORIGINAL_SHA256,
            'Different original credential and metadata helper')
    original_open=urllib.request.OpenerDirector.open
    waiter=limits.RateWait(original_open,time.time()+limits.WAIT_BUDGET_SECONDS)
    def limited_open(opener,fullurl,*values,**options):
        return waiter.open(opener,fullurl,*values,**options)
    with patch.object(urllib.request.OpenerDirector,'open',limited_open):
        run(args)


if __name__=='__main__':
    main()
