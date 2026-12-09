"""Read the force arrays already written by the two original H080 replay jobs.

This reader does not construct a frame, evaluate contact, integrate material,
or propose or accept a field. Missing replay energy scalars stay unavailable.
"""
import argparse
import ast
from hashlib import sha256
from io import BytesIO
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import sys
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    env=os.environ.copy()
    env.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)

import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-saved-same-point-replay-force-array-readback-v1'
OBSERVER=['scripts/diagnose_H080_neighbour_same_point_physical_replay_4f20805d.py',
          '2dcaf47efd3d966cc449b83dc870020304d23b14cd65ad6102a8f661dc5469c6']
PHYSICAL=['scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py',
          '94635f17e070d51e985b8bba8cfce8f8b8d6e3703af5b930b636c326c6f64cd9']
FRAME=['scripts/contact_H080_neighbour_new_allowed_coordinates_in_the_signed_material_basis_4f20805d.py',
       'e47288258c1ac3e9b98c99517a9886f0ae7ec1f5224b4c55226cb107f780139d']
TRANSPORT=['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
           'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
ORIGIN='H080_neighbour_readonly_replay_origin.json'
STOP='H080_neighbour_same_point_replay_stop.json'
ARRAY_FILE='same_point_saved_and_replayed_forces.npz'
RESULT='H080_neighbour_saved_same_point_force_array_readback.json'
ARRAYS=('x','d','shell_gradient','saved_contact','saved_contact_travel',
        'saved_physical','saved_travel','live_contact','live_contact_travel',
        'live_physical','live_travel','live_projected','repeated_contact',
        'repeated_contact_travel','repeated_physical','repeated_travel','repeated_projected')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def digest(path):
    value=sha256()
    with Path(path).open('rb') as stream:
        while block:=stream.read(4000000):
            value.update(block)
    return value.hexdigest()


def local(ref):
    require(isinstance(ref,(list,tuple)) and len(ref)==2,'Invalid signed source reference')
    path=(BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and path.is_file(),'Missing signed source '+ref[0])
    data=path.read_bytes()
    require(0<len(data)<100000 and sha256(data).hexdigest()==ref[1],
            'Different whole signed source '+ref[0])
    return path,data


def signed(ref):
    return json.loads(local(ref)[1])


def plain(value):
    if isinstance(value,np.generic):
        return plain(value.item())
    if isinstance(value,dict):
        require(all(isinstance(k,str) for k in value),'Non-string observation key')
        return {k:plain(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):
        return [plain(v) for v in value]
    if value is None or isinstance(value,(str,bool,int)):
        return value
    if isinstance(value,float):
        require(np.isfinite(value),'Nonfinite observation scalar')
        return value
    raise TypeError('Unexpected non-scalar observation value '+type(value).__name__)


def write(path,data):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.partial')
    temporary.write_bytes(data)
    temporary.replace(path)


def save(path,value):
    data=(json.dumps(plain(value),sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    require(len(data)<100000,'Oversized whole observation report')
    write(path,data)


def source(name,data):
    return dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest())


def loaded_transport():
    path,_=local(TRANSPORT)
    spec=importlib.util.spec_from_file_location('_q151_saved_replay_archive_transport',path)
    require(spec is not None and spec.loader is not None,'Cannot load signed archive transport')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    limits=module.signed_module(module.RATE)
    recovery=BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'
    require(recovery.is_file() and digest(recovery)==limits.ORIGINAL_SHA256,
            'Different official metadata helper')
    meta_spec=importlib.util.spec_from_file_location('_q151_saved_replay_official_metadata',recovery)
    require(meta_spec is not None and meta_spec.loader is not None,'Cannot load official metadata helper')
    metadata=importlib.util.module_from_spec(meta_spec)
    meta_spec.loader.exec_module(metadata)
    return module,metadata


def original_difference():
    path,body=local(OBSERVER)
    tree=ast.parse(body.decode('utf-8'),filename=str(path))
    nodes=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='difference']
    require(len(nodes)==1,'Missing original array-comparison function')
    scope=dict(np=np,raw=raw,io=SimpleNamespace(require=require))
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path)+'::saved_array_comparison','exec'),scope)
    return scope['difference']


def original_stiffness():
    path,body=local(FRAME)
    tree=ast.parse(body.decode('utf-8'),filename=str(path))
    calls=[node for node in ast.walk(tree) if isinstance(node,ast.Call) and
           isinstance(node.func,ast.Attribute) and node.func.attr=='require' and
           len(node.args)>=2 and isinstance(node.args[1],ast.Constant) and
           node.args[1].value=='Different fixture or original tolerance']
    require(len(calls)==1,'Missing original fixture assertion')
    expected=ast.parse("(params.h,params.end,params.gap,params.finger_stiffness,params.gtol,params.radius)==(.8,'free','compliant',1.,2e-5,10.)",
                       mode='eval').body
    require(ast.dump(calls[0].args[0],include_attributes=False)==ast.dump(expected,include_attributes=False),
            'Different original stiffness and fixture assertion')
    values=ast.literal_eval(calls[0].args[0].comparators[0])
    return float(values[3])


def member(archive,basename,expected=None):
    all_names=archive.namelist()
    require(len(all_names)==len(set(all_names)),'Duplicate original diagnostic archive member')
    found=[]
    for name in all_names:
        path=PurePosixPath(name)
        require(not path.is_absolute() and '..' not in path.parts and '\\' not in name,
                'Unsafe original diagnostic archive member')
        if not archive.getinfo(name).is_dir() and path.name==basename:
            found.append(name)
    require(len(found)==1,'Missing or ambiguous saved observation member '+basename)
    name=found[0]
    size=archive.getinfo(name).file_size
    require(0<size<(5000000 if basename==ARRAY_FILE else 100000),'Oversized original observation member')
    data=archive.read(name)
    require(len(data)==size,'Different original observation member size')
    identity=source(name,data)
    if expected is not None:
        require(identity['bytes']==expected['bytes'] and identity['sha256']==expected['sha256'],
                'Different signed original observation member '+basename)
    return data,identity


def load_arrays(data):
    with np.load(BytesIO(data),allow_pickle=False) as bank:
        require(len(bank.files)==len(ARRAYS) and set(bank.files)==set(ARRAYS),
                'Different complete saved force-array inventory')
        arrays={name:bank[name].copy() for name in ARRAYS}
    require(arrays['x'].ndim==1 and arrays['d'].shape==(2,),'Different original physical point layout')
    physical=('shell_gradient','saved_contact','saved_physical','live_contact','live_physical',
              'repeated_contact','repeated_physical')
    travel=('saved_contact_travel','saved_travel','live_contact_travel','live_travel',
            'repeated_contact_travel','repeated_travel')
    require(all(arrays[name].shape==arrays['x'].shape for name in physical) and
            all(arrays[name].shape==arrays['d'].shape for name in travel),
            'Different physical or travel force-vector layout')
    require(arrays['live_projected'].ndim==1 and
            arrays['live_projected'].shape==arrays['repeated_projected'].shape,
            'Different repeated projected-force layout')
    require(all(value.dtype==np.dtype('float64') and np.isfinite(value).all()
                for value in arrays.values()),'Non-finite or non-original float64 saved force arrays')
    return arrays


def source_binding(saved,physical,arrays):
    require(saved['schema']=='q151-H080-neighbour-coordinate-readback-v1' and
            saved['archive_read_complete'] is True and saved['old_field']==physical['current'],
            'Different complete original physical readback')
    coordinates=saved['coordinates']
    current=saved['current']
    observed=current['actual']
    archive=saved['original_archive']
    continued=physical['continued']
    require(archive==continued['archive'] and saved['physical']==continued['plan'] and
            saved['physical_job']==continued['job'],'Different signed parent archive, plan or job')
    require(coordinates['schema']=='q151-H080-explicit-neighbour-coordinates-v1' and
            coordinates['degree']==physical['degree'] and
            observed['operator_identity']==coordinates['operator'] and
            observed['source_rule']=='g5t4096',
            'Different saved degree, coordinate registration or material source')
    require(saved['execution']==[archive['run_id'],archive['job_id'],archive['source_commit']],
            'Different saved original physical execution')
    require(arrays['x'].shape==(sum(coordinates['physical_rows']),) and
            arrays['live_projected'].shape==(sum(coordinates['allowed_columns'])+2,),
            'Different stored physical or projected coordinate dimension')
    expected=dict(x=observed['x_sha256'],d=observed['d_sha256'],
        shell_gradient=observed['shell_gradient'],saved_contact=observed['contact_gradient'],
        saved_physical=observed['physical_total'],saved_travel=observed['travel_total'])
    require(current['x']==expected['x'] and current['d']==expected['d'] and
            current['shell_gradient']==expected['shell_gradient'],
            'Inconsistent original readback point registration')
    seen={key:raw(arrays[key]) for key in expected}
    require(seen==expected and arrays['d'].tolist()==observed['finger_travel_mm'],
            'Stored force arrays do not belong to the signed original readback point')
    registered=current['source']
    require(len(registered)==3 and type(registered[1]) is int and registered[1]>0 and
            registered[0]=='search/states/'+registered[2]+'.npz',
            'Different signed saved-state container registration')
    return dict(schema=saved['schema'],source_archive_read_complete=saved['archive_read_complete'],
        physical=saved['physical'],physical_job=saved['physical_job'],
        original_execution=saved['execution'],original_archive=archive,
        original_state_container_registration=registered,original_state_container_reopened=False,
        saved_accepted_new_steps=current['accepted_new_steps'],
        old_field=saved['old_field'],source_rule=observed['source_rule'],
        saved_coordinate_registration={key:coordinates[key] for key in
            ('A','H0','Q','operator','physical_rows','allowed_columns','degree')},
        expected_saved_raw=expected,observed_saved_raw=seen,saved_raw_bindings_verified=True,
        contact_travel_independent_raw_registration=None,
        contact_travel_source='The signed original diagnostic NPZ; no independent gd raw in the original readback',
        current_live_frame_identity_independently_recovered=None,
        old_physical_archive_downloaded=False,
        saved_observation_context={key:observed[key] for key in
            ('total_potential_J','original_scale_stationary','optimizer_projected_inf')})



def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=signed(request)
    entry=[HERE.relative_to(BASE).as_posix(),digest(HERE)]
    require(p['schema']==SCHEMA and p['entry']==entry and p['case']==os.environ['CASE'] and
            p['observer']==OBSERVER and p['archive_transport']==TRANSPORT and
            p['stiffness_source']==FRAME,
            'Different registered force-array-only readback')
    q=signed(p['diagnostic_request'])
    physical=signed(q['physical_plan'])
    require(q['entry']==OBSERVER and q['worker']==PHYSICAL and q['physical_plan']==p['physical_plan'] and
            q['read_only'] is True and q['new_material_integrations_allowed']==0 and
            physical['entry']==PHYSICAL and physical['frame_worker']==FRAME and
            physical['degree']==p['degree'] and physical['continued']['readback']==p['saved_readback'],
            'Different original diagnostic or physical source registration')
    saved=signed(p['saved_readback'])
    stiffness=original_stiffness()
    require(stiffness==p['stiffness_N_per_mm'],'Different registered original finger stiffness')
    archive=p['archive']
    execution=p['original_execution']
    require(archive['run_id']==execution['run_id'] and archive['job_id']==execution['job_id'] and
            archive['source_commit']==execution['source_commit'] and
            archive['archive_name']=='q151-extension-'+str(execution['run_id'])+'-'+str(execution['attempt'])+'-'+q['case'] and
            execution['case']==q['case'],'Different actual diagnostic archive owner')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    transport,metadata=loaded_transport()
    job=metadata.metadata('/actions/jobs/'+str(archive['job_id']))
    require(job['id']==archive['job_id'] and job['run_id']==archive['run_id'] and
            job['head_sha']==archive['source_commit'] and job['name']==q['case'] and
            job['status']=='completed','Different actual original observation job')
    steps={step['number']:step for step in job['steps']}
    require(steps[7]['conclusion']=='failure' and steps[10]['conclusion']=='success' and
            steps[11]['conclusion']=='success','Different original saved diagnostic execution')
    target=a.grid_dir/('saved_replay_'+str(archive['archive_id'])+'.zip')
    if target.exists():
        require(target.is_file() and target.stat().st_size==archive['archive_bytes'] and
                digest(target)==archive['archive_sha256'],'Different cached original diagnostic ZIP')
        waited=0.
        delivery='verified_existing_original_diagnostic_zip'
    else:
        waited=transport.download_backup(archive,target)
        delivery='downloaded_original_diagnostic_zip'
    require(target.is_file() and target.stat().st_size==archive['archive_bytes'] and
            digest(target)==archive['archive_sha256'],'Different complete original diagnostic ZIP')
    with ZipFile(target) as bank:
        origin_bytes,origin_ref=member(bank,ORIGIN,p['origin'])
        stop_bytes,stop_ref=member(bank,STOP,p['stop'])
        array_bytes,array_ref=member(bank,ARRAY_FILE)
    origin,stop=json.loads(origin_bytes),json.loads(stop_bytes)
    expected_execution={key:execution[key] for key in ('run_id','attempt','source_commit','case')}
    require(origin['entry']==OBSERVER and origin['request']==p['diagnostic_request'] and
            origin['execution']==expected_execution and origin['failed_original_execution']==q['previous_failure'],
            'Different original observation origin')
    require(stop['type']=='TypeError' and stop['error']=='Object of type bool is not JSON serializable' and
            stop['new_accepted_fields']==0 and stop['new_equilibria']==0,
            'Different original JSON serialization stop')
    arrays=load_arrays(array_bytes)
    binding=source_binding(saved,physical,arrays)
    compare=original_difference()
    differences={key:compare(arrays['saved_'+key],arrays['live_'+key])
                 for key in ('contact','contact_travel','physical','travel')}
    repeated={key:compare(arrays['live_'+key],arrays['repeated_'+key])
              for key in ('contact','contact_travel','physical','travel','projected')}
    force_arithmetic={}
    for prefix in ('saved','live','repeated'):
        composed=arrays['shell_gradient']+arrays[prefix+'_contact']
        travel=arrays[prefix+'_contact_travel']+stiffness*arrays['d']
        force_arithmetic[prefix]=dict(
            physical_equals_shell_plus_contact=raw(composed)==raw(arrays[prefix+'_physical']),
            travel_equals_contact_travel_plus_stiffness_times_d=raw(travel)==raw(arrays[prefix+'_travel']),
            physical=compare(arrays[prefix+'_physical'],composed),
            travel=compare(arrays[prefix+'_travel'],travel))
    total_changes=dict(
        physical_change_vs_contact_change=compare(
            arrays['live_contact']-arrays['saved_contact'],
            arrays['live_physical']-arrays['saved_physical']),
        travel_change_vs_contact_travel_change=compare(
            arrays['live_contact_travel']-arrays['saved_contact_travel'],
            arrays['live_travel']-arrays['saved_travel']))
    array_rows={name:dict(shape=list(value.shape),dtype=value.dtype.str,
                         raw_sha256=raw(value),elements=int(value.size))
                for name,value in arrays.items()}
    write(a.out/ARRAY_FILE,array_bytes)
    execution_now=dict(run_id=int(os.environ['GITHUB_RUN_ID']),
        attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),source_commit=os.environ['GITHUB_SHA'],
        case=os.environ['CASE'])
    result=dict(schema=SCHEMA,entry=entry,request=request,execution=execution_now,degree=p['degree'],
        original_observer=OBSERVER,original_diagnostic_request=p['diagnostic_request'],
        original_execution=execution,actual_original_job={k:job.get(k) for k in
            ('id','run_id','name','head_sha','status','conclusion','started_at','completed_at')},
        actual_original_steps=[steps[n] for n in (7,10,11,12) if n in steps],
        original_archive=archive,original_origin=origin,original_origin_member=origin_ref,
        original_stop=stop,original_stop_member=stop_ref,source_binding=binding,
        physical_plan=p['physical_plan'],saved_readback=p['saved_readback'],
        source_fixed_git=p['source_fixed_git'],
        stiffness_N_per_mm=stiffness,stiffness_source=FRAME,
        force_array_member=array_ref,retained_force_array_member=source(ARRAY_FILE,array_bytes),
        arrays=array_rows,differences=differences,repeated_live_evaluation=repeated,
        stored_force_arithmetic=force_arithmetic,total_force_change_decomposition=total_changes,
        exact_original_force_checks=dict(
            physical_total=differences['physical']['bytes_equal'],
            travel_total=differences['travel']['bytes_equal']),
        all_original_equalities_hold=None,energy_comparison=None,
        projected_saved_force_comparison=None,original_scale_recomputed=None,
        unavailable=dict(energy='Replay energy scalars were not saved in the original NPZ',
            original_projected_force='The NPZ has live and repeated projections, but no saved projection or W',
            original_scale='No original matrix or force-bound oracle is loaded by this force-array reader'),
        archive_delivery=delivery,actual_rate_wait_seconds=waited,
        material_traversals=0,contact_evaluations=0,frame_constructions=0,new_equilibria=0,
        new_directions=0,new_accepted_fields=0,scientific_acceptance=None,
        numpy_version=np.__version__,dispatch={k:os.environ.get(k) for k in DISPATCH},
        scope='Read actual stored force arrays and compare finite arithmetic only; no replacement state or force is accepted.')
    save(a.out/RESULT,result)
    print('Read complete original force arrays for '+str(p['degree'])+' degrees; no material or contact evaluation',flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/'H080_saved_replay_force_array_readback_stop.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-8000:],
                  material_traversals=0,contact_evaluations=0,frame_constructions=0,
                  new_equilibria=0,new_accepted_fields=0))
        raise
