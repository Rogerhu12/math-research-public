"""Continue the saved 48-step H080 sync657 field using its actual W and physical columns.

The original natural matrix is unavailable and is never substituted by the
saved proposal model. No old equilibrium or completed material source is run.
"""
import argparse
import ast
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
import importlib
import inspect
from io import BytesIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from textwrap import dedent
from time import monotonic
import traceback
from types import FunctionType,SimpleNamespace
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-sync657-saved-basis-positive32-v1'
ORIGIN='H080_657_saved_basis_positive32_origin.json'
RESTORED='H080_657_saved_basis_original_workspace.json'
STOP='H080_657_saved_basis_positive32_stop.json'
INPUTS='saved_basis_physical_inputs'
CORE=["scripts/continue_H080_sync657_in_its_saved_allowed_basis_from_positive32_sources_4f20805d.py","7a990c7c80e4d2ebdbf015869854705f402d55bc3aa297ebd14ff6269a073abc"]
ORIGINAL=['scripts/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.py',
          '2e9bf0f4465596f40456efad17e5f44c346544a5864dcad2e002a718e614dfd2']
READER=['scripts/read_H080_sync657_saved_arrays_and_actual_full_W_after_completed_positive16_32_4f20805d.py',
        '79a3df064db9c3e33fad4189c43bc6c2f01e4e6fe3f0f0ce739961397916fe5d']
INNER=['scripts/contact_H080_soft_sync90_657_membrane_directions_after_loading_the_frozen_parent_4f20805d.py',
       '8fe0906636faf79fc147bdbcf6f18b1193b85135939eb2e88e2d893eb0854a55']
INNER_PLAN=['parameters/contact_H080_soft_sync90_657_membrane_directions_after_loading_the_frozen_parent_4f20805d.json',
            'c08862f376e1c8d42b55368359ded47bb1c1b04bf182812e9b28e3993dbd2ca6']
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
GEOMETRY=['scripts/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.py',
          'b8fb3cfb5d9b4f3e6bbb41583948756082c5c979061aba598ee4825533b5a337']
GEOMETRY_PLAN=['parameters/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.json',
               'd1c3da873d711a2838d56f8f791932fa296268aa4cf0ec459a3bc76df84a6e51']
W_LOADER=['scripts/materialize_verified_H080_original_sync_bases_from_the_588_array_archive_4f20805d.py',
          '97132e20661b628cc980a9c6a384a1e0bb9cbb9b3e35e8553a62ebee52013daf']
W_REQUEST=['parameters/materialize_verified_H080_original_sync_bases_from_the_588_array_archive_4f20805d.json',
           '60f0afd76559653e505f26eed48445996039e90f7b38d132eca8cc13c0ba3f66']
CAPTURE=['results/runs/47350839421/extension-1-contact-H060-soft-free-out270-checked-phase-saved-G5-readback-spectrum/output/captured_native/capture.json',
         '800623b57c056e7a8238c6802e3b61c43e2a3956d338da25d266685fa4fd4442']
PARAMETER_EVIDENCE=['results/runs/48409837361/extension-1-rebuild-H080-original-sync627-and-639-natural-inputs/output/H080_original_sync627_and_639_natural_input_recovery.json',
                    '4f4be49407d2e1a5a437dadefa16306068b9dceb71bc48347b1887bc9ced5902']
FREEZE=['scripts/contact_resume_4f20805d.py','568040f50e6ad9d3f4b41917fb1f43285489abb738967ad0be2894c7e408d4c7']
MANIFEST=['parameters/contact_resume_parents_4f20805d.json','761faf751922a01555dd26e94760d409fb72555779c6400b00e9802c4b3dbaae']
LOADED=['scripts/contact_F15_native_frame_replay_4f20805d.py','2ad95f338e762dfc8ebd8e3cdf01616ebad7981c66a0cea9ef7c0b7289d87210']
INSTALL=['scripts/contact_H080_fixed_free50_phase_parent_4f20805d.py','c32f47523c183f0a6ff387269d144b92b6b270e9bd4490bec4a4b2903161e87a']
SHARED=['scripts/contact_common_phase_carrier_fields_4f20805d.py','0ed47fd24da0de712c694d1a3823393b3d35912147988fc12b00877e48c6c5ae']
PHASE=['scripts/contact_F15_append_direct_midphases_4f20805d.py','5f67dafa80a576746212e409a0d7d229c95bc10148c53f347c85912bd908d1c4']
WINDOWS=['scripts/contact_H040_strain_peak_material_windows_4f20805d.py','c1ded65f5cfba3b6f9b5711f0cc39a274ad3abb16de72e0d963072e49b9c422b']
FOOTPRINT=['scripts/contact_material_footprint_ritz_4f20805d.py','5d30576c8f63d93b647ea86f4b7fbabb5c5021dc810534a1048d01b7ad0828d6']
RINGS=['scripts/contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d.py','34dbf7a906ecfe7405fe18a51c6919e0472b9af312ddcbf9c2c8b027680e70f8']
EMBED=['scripts/contact_footprint_shell_embedding_4f20805d.py','eb3d743a3afa7c40126c38d7df7eef9365208bbb291151a9b8c07b9c32e16ae2']
STREAM=['scripts/contact_parent_stream_rule_4f20805d.py','20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
PHASE_STREAM=['scripts/contact_material_phase_on_pressure_footprints_4f20805d.py','f2de63bcf5509350f95e25f211dcaee7c44e7f6c441da32da348a106f6268622']
FOOTPRINT_STREAM=['scripts/contact_footprint_source_tangent_4f20805d.py','f2938b8eaf98f0c70a95357be39cb53a9ed942ff376906af903026b4c6835b3a']
CONTROL=['scripts/contact_source_predict_correct_4f20805d.py','63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63']
CURVATURE=['scripts/contact_H080_soft_sync90_shared_surface_curvature_at_the_accepted_positive_material_field_4f20805d.py',
           'bee0a6fa856b6272e9814ba774e2d5bf23f79cb04574217b5833a6eaeb302ef0']
CURVATURE_PLAN=['parameters/contact_H080_soft_sync90_shared_surface_curvature_at_the_accepted_positive_material_field_4f20805d.json',
                'fe2500dd4c3767d8e0f49fc6be2f2b042665058613a0de9d86cfc8ae134601db']
SOURCE_RECIPE=['parameters/H080_soft_sync_out90_positive_material_subdomains_at_the_measured_field_4f20805d.json',
               'ee3e43d05e596284395d42a6461b7a1d8f04d229e8d05c968db87dd7ee109171']
PRESSURE=['scripts/contact_H080_soft_sync_actual_90_hand_and_surface_peaks_in_a_larger_material_space_4f20805d.py',
          '128bf5bfc34313674d98a274d569430e822dcf00883eedc4d81b5d46b0a49014']
CAPTURE_STORAGE={"schema":"q151-H080-captured-container-publication-v1","maximum_published_npz_bytes_exclusive":5000000,"large_member_storage":"Complete original geometry ZIP in runtime grid/cache or memory only","large_member_body_exported":False,"byte_or_array_fragmentation":False,"all84_original_container_and_array_signatures_required":True}
METHODS=[FREEZE,MANIFEST,LOADED,INSTALL,SHARED,PHASE,WINDOWS,FOOTPRINT,RINGS,EMBED,
         STREAM,PHASE_STREAM,FOOTPRINT_STREAM,CONTROL,CURVATURE,INNER,PRESSURE]


def check(ok,message):
    if not ok:raise ValueError(message)


def signed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and path.is_file() and not path.is_symlink(),'Missing signed input '+ref[0])
    body=path.read_bytes()
    check(0<len(body)<100000 and sha256(body).hexdigest()==ref[1],'Different signed input '+ref[0])
    return body


def module(ref):
    signed(ref)
    value=importlib.import_module(Path(ref[0]).stem)
    check(Path(value.__file__).resolve()==(BASE/ref[0]).resolve() and
          sha256(Path(value.__file__).read_bytes()).hexdigest()==ref[1],'Different executed implementation')
    return value


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def execution():
    return dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE'])


def request(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(ref))
    check(p['schema']==SCHEMA and p['entry']==actual() and p['core']==CORE and
          p['case']==os.environ['CASE'] and (a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.) and
          p['orders']==[16,32] and p['primary_order']==32 and p['initial_radius']==1.e-8 and
          p['physical_implementations']==METHODS and p['captured_native']==CAPTURE and
          p['native_parameter_evidence']==PARAMETER_EVIDENCE and p['W_input_library']==W_LOADER and
          p['W_input_request']==W_REQUEST and p['source_recipe']==SOURCE_RECIPE and
          p['original_inner']==INNER and p['original_inner_plan']==INNER_PLAN and
          p['same_point_tolerance_source']==INNER and
          p['geometry_materializer']==GEOMETRY and p['geometry_materialization']==GEOMETRY_PLAN and
          p['captured_container_storage']==CAPTURE_STORAGE and p['natural_reference'] is None,'Different separately registered saved-basis physical entry')
    for r in METHODS+[CAPTURE,PARAMETER_EVIDENCE,W_LOADER,W_REQUEST,SOURCE_RECIPE,CURVATURE_PLAN,
                      GEOMETRY,GEOMETRY_PLAN,CORE,ORIGINAL,READER,INNER_PLAN]:
        signed(r)
    return ref,p


def safe(name):
    path=Path(name)
    check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name,'Unsafe retained member')
    return path


def write(path,body):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        check(path.read_bytes()==body,'An actual input would be overwritten');return
    temp=path.with_name(path.name+'.partial');temp.write_bytes(body);temp.replace(path)


def resumed_files(a,p,request_ref,core):
    if a.resume is None:
        check(a.resume_sha256 is None,'Missing continuation reference');return None
    rr=[a.resume.resolve().relative_to(BASE).as_posix(),a.resume_sha256]
    prior=json.loads(signed(rr))
    check(prior['schema']==SCHEMA+'/restore' and prior['entry']==p['entry'] and
          prior['plan']==request_ref and prior['initial_point']==p['current_point'] and
          prior['retained_inventory_sha256']==p['retained_inventory_sha256'] and
          prior['original_members_unchanged'] is True and prior['natural_reference'] is None,
          'Different actual saved-basis continuation')
    table=[]
    for r in prior['inventory_pages']:
        path=a.resume.parent/safe(r[0]);body=path.read_bytes()
        check(path.parent.resolve()==a.resume.parent.resolve() and len(body)==r[1] and
              sha256(body).hexdigest()==r[2],'Different complete continuation page')
        page=json.loads(body);check(page['schema']==SCHEMA+'/inventory-page','Different inventory schema')
        table.extend(page['members'])
    check(table==sorted(table) and len({r[0] for r in table})==len(table)==prior['members'] and
          sha256(core.encoded(table)).hexdigest()==prior['inventory_sha256'],'Different full continuation inventory')
    arc=prior['archive'];pack=a.grid_dir/'continued_saved_basis_epoch.zip'
    module(TRANSPORT).original_download(prior['execution_binding'],pack)
    check(pack.stat().st_size==arc['archive_bytes'] and sha256(pack.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different actual continuation ZIP')
    with ZipFile(pack) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Repeated actual ZIP member')
        mark=json.loads(z.read(ORIGIN));body=z.read(ORIGIN)
        check([ORIGIN,len(body),sha256(body).hexdigest()]==prior['origin'] and
              mark['entry']==p['entry'] and mark['request']==request_ref and
              mark['execution']=={k:prior['execution_binding']['original_execution'][k]
                                  for k in ('run_id','attempt','source_commit','case')},
              'Different true preceding execution')
        for row in table:
            path=safe(row[0])
            check(path.parts[0] in (core.FOLDER,INPUTS,'middle_membrane_657') and
                  path.suffix in ('.npz','.json','.jsonl'),'Unregistered continuation file kind')
            body=z.read(row[0])
            check(len(body)==row[1] and sha256(body).hexdigest()==row[2],'Changed complete continuation member')
            write(a.out/path,body)
    return dict(receipt=rr,archive=arc,restored_members=len(table),inventory_sha256=prior['inventory_sha256'])


def original_workspace(a,p,core,original,inner,doc,r,resumed):
    previous=original.prior.plan(p['prior_plan'])
    old=original.prior.legacy.plan(previous['legacy_plan'])
    check(old['inner_worker']==INNER and old['inner_plan']==INNER_PLAN and
          r['entry']==INNER and r['plan']==INNER_PLAN and r['work_members']==740 and
          r['inventory_sha256']==p['retained_inventory_sha256'],
          'Different signed original workspace')
    proof=None
    if not (a.out/inner.WORK).exists():
        opts=copy(a);opts.resume=BASE/p['restore'][0];opts.resume_sha256=p['restore'][1]
        q=json.loads(signed(INNER_PLAN))
        check(inner.restore_work(opts,q,INNER_PLAN)==p['restore'],'Different literal old restore')
        with ZipFile(a.grid_dir/'resume657.zip') as z:
            proof=original.prior.prior_origin(z,r,previous,p['prior_plan'],p['restore'])
    else:
        check(resumed is not None,'Unexpected original workspace without verified continuation')
    names=sorted(path.relative_to(a.out).as_posix() for path in (a.out/inner.WORK).rglob('*')
                 if path.is_file() and path.name!='surface_source_trials.jsonl')
    records=[core.ref(a.out/name,a.out) for name in names]
    check(len(records)==740 and sha256(core.encoded(records)).hexdigest()==p['retained_inventory_sha256'],
          'Different immutable original 740 members')
    original.retained_current(inner,a.out,doc,r)
    core.save(a.out/RESTORED,dict(schema=SCHEMA+'/original-workspace',archive=r['archive'],
        restore=p['restore'],members=740,inventory_sha256=p['retained_inventory_sha256'],
        prior_producer_checked=proof,via_actual_continuation=resumed,old_members_unchanged=True))
    return records


def completed_sources(a,p,core,original):
    folder=a.out/INPUTS/'completed_positive_16_32'
    doc=json.loads(signed(p['completed_actual']));needed=[p['completed_actual_member']]
    for n,item in doc['positive_sources']['orders'].items():
        for key in ('shell_gradient','projected_total'):
            r=item['arrays'][key]
            name=(Path(original.FOLDER)/'g5t512'/('order_'+n)/safe(r['path'])).as_posix()
            needed.append([name,None,r['npz_sha256']])
    inherited=all((folder/safe(r[0])).is_file() and
                  sha256((folder/r[0]).read_bytes()).hexdigest()==r[2] for r in needed)
    if not inherited:
        got=module(READER).completed_observation(a,p,original)
        write(folder/p['completed_actual_member'][0],signed(p['completed_actual']))
        for row in got['vector_members']:
            write(folder/safe(row[0]),(got['vector_root']/row[0]).read_bytes())
        core.save(folder/'original_delivery.json',dict(actual=p['completed_actual'],
            archive=got['archive'],execution=got['executed'],original_zip_fully_verified=True))
    check((folder/p['completed_actual_member'][0]).read_bytes()==signed(p['completed_actual']),
          'Different preserved completed observation')
    for name,_,sig in needed:
        check(sha256((folder/name).read_bytes()).hexdigest()==sig,'Different completed material vector')
    return dict(actual=doc,vector_root=folder,archive=p['completed_observation']['archive'])


def original_capture_archive(p,grid_dir):
    target=Path(grid_dir)/'original_geometry_15857421710.zip'
    delivery=module(GEOMETRY).materialize(GEOMETRY_PLAN,p['geometry_original'],target,
                                          Path(grid_dir)/'preserved_geometry_materialization')
    check(delivery['original']==p['geometry_original'] and delivery['original_zip_bytes_verified'] is True,
          'Different preserved original geometry')
    check(target.is_file() and target.stat().st_size==p['geometry_original']['archive_bytes'],
          'Different complete original geometry ZIP size')
    digest=sha256()
    with target.open('rb') as source:
        for block in iter(lambda:source.read(1048576),b''):digest.update(block)
    check(digest.hexdigest()==p['geometry_original']['archive_sha256'],
          'Different complete original geometry ZIP bytes')
    return target,delivery


def captured_inputs(a,p,core,np):
    folder=a.out/INPUTS/'native'
    check(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),
          'The original geometry ZIP must remain outside published output')
    body=signed(CAPTURE);cap=json.loads(body)
    check(len(cap['arrays'])==84 and p['captured_container_storage']==CAPTURE_STORAGE,
          'Different original physical input inventory or storage')
    rows=[['captured_native/capture.json',len(body),CAPTURE[1]]]
    exported=rows.copy();external=[];arrays={}
    target,delivery=original_capture_archive(p,a.grid_dir)
    with ZipFile(target) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Repeated captured geometry member')
        check(z.read(rows[0][0])==body,'Different complete original capture manifest')
        write(folder/rows[0][0],body)
        for key,r in cap['arrays'].items():
            name=safe(r['path']).as_posix();info=z.getinfo(name)
            check(not info.is_dir() and info.file_size>0,'Missing complete original captured member '+name)
            path=folder/name
            if info.file_size<5000000 and path.is_file():
                value=path.read_bytes()
            else:
                value=z.read(name)
            check(len(value)==info.file_size and sha256(value).hexdigest()==r['npz_sha256'],
                  'Different original captured container '+key)
            with np.load(BytesIO(value),allow_pickle=False) as f:
                v=f['values'].copy()
            check(list(v.shape)==r['shape'] and v.dtype.str==r['dtype'] and
                  core.raw(v)==r['raw_sha256'] and np.isfinite(v).all(),
                  'Different captured physical array '+key)
            arrays[key]=v
            reference=[name,len(value),r['npz_sha256']]
            rows.append(reference)
            if len(value)<5000000:
                write(path,value);exported.append(reference)
            else:
                check(not path.exists(),'Large original captured NPZ must not be published')
                external.append(dict(array=key,archive=p['geometry_original'],member=name,
                    bytes=len(value),sha256=r['npz_sha256'],shape=r['shape'],dtype=r['dtype'],
                    raw_sha256=r['raw_sha256'],storage='Complete original geometry ZIP only',
                    body_exported=False,fragmented=False))
    for name,h in cap['owner']['source_geometry'].items():
        file=a.cache/safe(name)
        check(file.is_file() and sha256(file.read_bytes()).hexdigest()==h,'Different original natural geometry')
    if not (folder/'original_geometry_delivery.json').is_file():
        core.save(folder/'original_geometry_delivery.json',delivery)
    core.save(folder/'verified_original_84_arrays.json',dict(capture=CAPTURE,members=rows,
        original_geometry=p['geometry_original'],count=84,all_container_shape_dtype_raw_verified=True,
        members_are_original_source_identities=True,exported_members=exported,external_members=external,
        storage_policy=CAPTURE_STORAGE,large_member_bodies_exported=False,fragmented_original_containers=False),True)
    return cap,arrays,rows

@contextmanager
def frozen_context(a,p):
    for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS'):
        os.environ[key]='1'
    evidence=json.loads(signed(PARAMETER_EVIDENCE))
    native=evidence['native_parameters'];model=native['model']
    check(native['original_cycle']==dict(bytes=576117,sha256='62d531a9c96b2d5463ea2d603a50e8846264e5c0fc8324bd9f46ed652cef037e'),
          'Different original parameter provenance')
    params=argparse.Namespace(**native['parameters'])
    check((params.K,params.M,params.nr,params.nt,params.h,params.end,params.gap,
           params.penalty,params.finger_stiffness,params.radius,params.gtol)==
          (12,8,16,128,.8,'sync','compliant',128.,1.,10.,2e-5),'Different original mechanical model')
    # The actual 639->651 producer 128bf uses this signed 96/3072 contact.
    params.contact_radial,params.contact_angular=96,3072
    params.cache,params.grid_dir,params.out=a.cache,a.grid_dir,a.out
    before=[Path(name).stem for name in model if Path(name).stem in sys.modules]
    with TemporaryDirectory(prefix='q151-saved657-physical-',dir=a.grid_dir) as tmp:
        root,_=module(FREEZE).freeze(Path(tmp),json.loads(signed(MANIFEST)))
        sys.path.insert(0,str(root))
        try:
            from contact_cycle_4f20805d import Contact,Experiment,FreeShell
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            loaded=module(LOADED).loaded_sources(root,model,(FreeShell,Contact,Experiment,Q151Geometry),before)
            check(loaded['actual_files_match_signed'],'Different executed original mechanics')
            yield SimpleNamespace(Contact=Contact,Experiment=Experiment,FreeShell=FreeShell,
                Geometry=Q151Geometry,D=D,parameters=params,model=model,loaded=loaded)
        finally:
            sys.path.remove(str(root))


def nested_class(fn,name,scope):
    source=inspect.getsource(fn)
    nodes=[v for v in ast.walk(ast.parse(source)) if isinstance(v,ast.ClassDef) and v.name==name]
    check(len(nodes)==1,'Different signed physical class '+name)
    code=dedent(ast.get_source_segment(source,nodes[0]))
    env=dict(fn.__globals__,**scope)
    exec(compile(code,str(HERE)+'::original_'+name,'exec'),env)
    return env[name],sha256(code.encode()).hexdigest()


def build_physical(a,p,core,inner,original,old_doc,r,context,guard):
    import numpy as np
    folder=a.out/INPUTS
    guard()
    cap,arrays,cap_rows=captured_inputs(a,p,core,np)
    geom=context.Geometry.from_cache(a.cache)
    installer=module(INSTALL);code=inspect.getsource(installer.install)
    old="fine.gauge=values['gauge'];fine.observables=values['observables'];fine._reference=p['frame']['H0']"
    new="fine.gauge=values['gauge'];fine.observables=values['observables'];fine._reference=None"
    code=core.once(code,old,new);namespace=dict(installer.install.__globals__)
    exec(compile(code,str(HERE)+'::original_captured_install_without_a_natural_reference','exec'),namespace)
    bulk=namespace['install'](a.cache,a.grid_dir/'captured_original_639',
                               dict(native=cap,arrays=arrays),geom)
    check(bulk.size==639 and len(bulk.basis.extra)==27 and bulk._reference is None,
          'Different real captured physical shell')
    evidence=[]
    for chart,mask in (('shoulder',bulk.grid.dq<0),('cap',bulk.grid.dq>=0)):
        for side in (1,-1):
            rows=np.flatnonzero(mask&(bulk.grid.side==side))[[1,-2]]
            angles=np.array([3,39,64,94,123])
            sample=bulk.sample(chart,bulk.grid.q[rows],bulk.grid.u[angles],side)
            differences=[]
            for j,v in enumerate(sample.basis.extra):
                registered=bulk.basis.extra[j][:,rows][:,:,angles]
                differences.append(dict(column=j,relative_L2=float(np.linalg.norm(v-registered)/
                    max(1e-30,np.linalg.norm(registered))),max_abs=float(np.max(abs(v-registered)))))
            check(len(differences)==27 and all(np.isfinite(v).all() for v in sample.basis.extra),
                  'Incomplete original off-grid physical columns')
            evidence.append(dict(chart=chart,side=side,q=bulk.grid.q[rows].tolist(),u_indices=angles.tolist(),
                columns=differences,scope='Original signed c32f sample formula with all actual native factors and phase coefficients'))
    recipe=json.loads(signed(SOURCE_RECIPE));curvature_request=json.loads(signed(CURVATURE_PLAN))
    check(recipe['sites']==curvature_request['sites'] and recipe['fixture']==[.8,'compliant','sync',18],
          'Different original material sites or fixture')
    x,d,row,base,g,owner,cm,ee,gg,cc,oldproj=original.retained_current(inner,a.out,old_doc,r)
    check(owner['sites']==recipe['sites'],'Different current material rectangles')
    parameters=json.loads(signed(INNER_PLAN))
    curvature=json.loads(signed(parameters['parent_report']))['measured_curvature']
    membrane=old_doc['registered_geometry_and_frame']['geometry']
    windows=module(WINDOWS);footprint=module(FOOTPRINT)
    Curved,csha=nested_class(inner.native.one_curvature,'Curvature',
        dict(PeakWindows=windows.PeakWindows,Footprints=footprint.Footprints,
             coeff=np.asarray(curvature['quadratic_coefficients'])))
    Linear,lsha=nested_class(inner.linear_membrane,'Membrane',
        dict(PeakWindows=windows.PeakWindows,Footprints=footprint.Footprints,
             axis=np.asarray(membrane['linear_coefficients'])))
    Complete,jsha=nested_class(inner.new_space,'CompleteWindows',dict(JoinedWindows=windows.JoinedWindows))
    pressure=windows.PeakWindows(recipe['sites']);curve=Curved([curvature['site']]);linear=Linear([membrane['site']])
    check((pressure.size,curve.size,linear.size)==(12,3,3),'Different original window coordinates')
    for foot,registered in ((curve,curvature),(linear,membrane)):
        hit=registered['site']['source_peak']
        jet=foot.scalar_jets('shoulder',np.array([hit['q']]),np.array([hit['u']]),hit['side']).reshape(6)
        check(np.allclose(jet,registered['material_jets_at_site'],atol=2e-11,rtol=2e-8),
              'Different original registered local direction')
    oldfoot=windows.JoinedWindows(pressure,curve);oldfoot.patches=pressure.patches
    joined=Complete(oldfoot,linear);joined.patches=pressure.patches
    check(joined.size==18,'Different complete physical window family')
    rings=module(RINGS)
    ring_evidence={}
    def preserve(unused,old,added,sh,columns,rebuilt,xx,terminal):
        rg=np.asarray(old.rings);sample=rings.ring_columns(old.grid,rg,added)
        unit=np.stack((np.cos(old.grid.u),np.sin(old.grid.u),np.zeros_like(old.grid.u)),axis=-1)
        direct=[]
        for trig in (np.cos,np.sin):
            weights=unit*(2*trig(2*old.grid.u)/(len(old.grid.u)*len(rg)))[:,None]
            direct.append(np.einsum('uc,rucj->j',weights,sample,optimize=False))
        direct=np.asarray(direct);all_rows=np.column_stack((old.observables,direct))
        check(old.size==639 and added.size==18 and
              np.allclose(sample,columns[0,rg],rtol=2e-12,atol=2e-13) and
              np.allclose(rebuilt,all_rows,rtol=2e-10,atol=2e-11),
              'Different original Cartesian ring observation formula')
        ring_evidence.update(original_rows=core.raw(old.observables),new_rows=core.raw(direct),
            joined_rows=core.raw(all_rows),native_vs_direct_max=float(np.max(abs(sample-columns[0,rg]))),
            rebuilt_vs_retained_max=float(np.max(abs(rebuilt-all_rows))))
        return all_rows
    build=FunctionType(rings.joined_shell.__code__,dict(rings.joined_shell.__globals__,restore_rows=preserve))
    shell=build(a,bulk,joined,x[:639],{})
    check(shell.size==657 and len(shell.basis.extra)==45 and shell._reference is None,
          'Different complete original physical coordinate space')
    current_cs=shell.natural_observables+shell.observables@x
    oldactual=row['orders']['8']['actual']
    check(np.allclose(current_cs,[oldactual['projected_C_mm'],oldactual['projected_S_mm']],
                      rtol=2e-7,atol=2e-8),'Different current field or physical observable columns')
    W627,W639,wproof=module(W_LOADER).materialize(W_REQUEST,a.grid_dir/'saved_W_download',folder/'original_W')
    originalW=json.loads((folder/'original_W'/'H080_original_sync639_and_627_W_extracted_from_saved657.json').read_bytes())
    with np.load(folder/'original_W'/originalW['preserved_complete_W'][0],allow_pickle=False) as f:W=f['W'].copy()
    check(W.shape==(657,650) and core.raw(W)==old_doc['registered_geometry_and_frame']['frame']['W'],
          'Different actual original W657')
    fresh=np.vstack((shell.frame(((shell.grid.d<=.1*context.D)&(shell.grid.side==1))[:,None]),
                     shell.frame(((shell.grid.d<=.1*context.D)&(shell.grid.side==-1))[:,None])[-1]))
    aname=folder/'actual_pose_rows.json'
    if aname.exists():
        prior=json.loads(aname.read_bytes());meta,vals=core.named(a.out,prior['source']);A=vals['A']
        check(meta['owner']==dict(source=actual(),capture=CAPTURE,W=core.raw(W),formula='original six upper means and lower yaw') and
              np.max(np.linalg.norm(fresh-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different physical averaged pose rows on continuation')
    else:
        A=fresh
        aref=core.content_arrays(a.out,Path(INPUTS)/'pose_rows',
            dict(source=actual(),capture=CAPTURE,W=core.raw(W),formula='original six upper means and lower yaw'),dict(A=A))
        core.save(aname,dict(source=aref,original_historical_A_recreated=False),True)
    rows=A/np.linalg.norm(A,axis=1)[:,None]
    aw=float(np.max(abs(rows@W)));constraint=float(np.max(abs(rows@x)))
    check(A.shape==(7,657) and aw<1e-7 and constraint<1e-7,'Original seven-control tolerance was not met')
    base_contact=context.Contact(bulk,96,3072,10.)
    embedding=module(EMBED)
    code=core.once(inspect.getsource(embedding.augmented_contact),'np.any(scalar[0]!=0,axis=-1)',
                   'np.any(scalar[:3]!=0,axis=(0,-1))')
    env=dict(embedding.augmented_contact.__globals__)
    exec(compile(code,str(HERE)+'::original_complete_contact_columns','exec'),env)
    cp=env['augmented_contact'](base_contact,shell,joined)
    def whiten(given):
        if given.shape==(6,657):
            check(np.allclose(given,A[:6],rtol=2e-10,atol=2e-12),'Different upper physical controls')
            return None
        check(given.shape==A.shape and np.max(np.linalg.norm(given-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different synchronous physical controls')
        return W
    shell.whitener=whiten
    try:ex=context.Experiment(shell,None,context.parameters)
    finally:del shell.whitener
    ex.W=W;ex.Wrel=None;ex.constraint_rows=A;ex.contact=cp
    frame=dict(A=core.raw(A),W=core.raw(W),H0=None)
    model=dict(schema=SCHEMA+'/physical-model',entry=actual(),capture=CAPTURE,
        original_W_source=W_REQUEST,frame=frame,physical_coordinates=657,allowed_coordinates=650,
        fixture=[.8,'compliant','sync',18],contact=[96,3072,128.,1.,10.],
        original_frozen_sources=context.model,original_geometry=cap['owner']['source_geometry'],
        original84_raw={k:v['raw_sha256'] for k,v in cap['arrays'].items()},
        pressure_sites=recipe['sites'],curvature=curvature,membrane=membrane,
        original_class_sources=dict(curvature=csha,membrane=lsha,support=jsha),
        natural_reference=None,original_natural_reference_recovered=False)
    controls=module(CONTROL)
    ctrl=controls.LoadedControl(shell,ex,cp,W,context.parameters,np.deg2rad(90.),
                               sha256(core.encoded(model)).hexdigest())
    ctrl.refine_contact_switch=True;ctrl.physical_model=model
    pose=ex.pose_branch(x,True)
    check(pose['proper_pose'],'Different proper physical pose at the signed current point')
    proof=dict(schema=SCHEMA+'/physical-inputs',physical_model=model,native_capture=CAPTURE,
        complete_original84_verified=True,native_members=cap_rows,off_grid_samples=evidence,
        actual_pose_rows=core.ref(aname,a.out),normalized_AW_inf=aw,current_constraint_residual=constraint,
        current_point=[core.raw(x),core.raw(d)],pose=pose,current_CS_mm=current_cs.tolist(),
        ring_observations=ring_evidence,installed_function_sha256=sha256(inspect.getsource(installer.install).encode()).hexdigest(),
        installed_function_with_unavailable_reference_sha256=sha256(
            core.once(inspect.getsource(installer.install),old,new).encode()).hexdigest(),
        loaded_original_sources=context.loaded,original_W_delivery=W_REQUEST,
        A_raw_matches_historical=core.raw(A)==old_doc['registered_geometry_and_frame']['frame']['A'],
        natural_reference=None,new_equilibria=0,new_material_integrations=0)
    fixed=folder/'physical_definition.json'
    if fixed.exists():
        former=json.loads(fixed.read_bytes())
        check(former['physical_model']==model,'Different committed physical model')
    else:core.save(fixed,proof,True)
    replay=folder/('physical_input_replay_'+str(execution()['run_id'])+'_'+str(execution()['attempt'])+'.json')
    core.save(replay,proof)
    ctrl.reference_inputs=core.ref(fixed,a.out)
    stream=module(STREAM);phase_stream=module(PHASE_STREAM)
    sp=SimpleNamespace(geometry=geom)
    class Source(phase_stream.PhasePressureStream):
        def __init__(self,order,nt,cap_order):
            stream.StreamedShell.__init__(self,bulk,sp,None,'source',nt,None,cap_order,order,
                a.grid_dir/'saved_basis_source',0.,a.tile_rings,guard)
            self.foot=joined;self.size=657;self.calibrated=set()
            self.record=lambda row:None
    def make(order):
        check(order in (3,5),'Different registered material rule')
        result=controls.ShellRule(Source(order,512,32 if order==5 else 16),'g%dt512'%order)
        check(result.stream.foot.patches==owner['sites'] and result.stream.size==657,
              'Different original material source family')
        if order==5:
            check(json.loads(json.dumps(result.stream.rule))==json.loads(json.dumps(owner['rule'])) and len(result.stream.schedule)==2218,
                  'Different complete original uniform nodes')
        return result
    (a.grid_dir/'saved_basis_source').mkdir(parents=True,exist_ok=True)
    return SimpleNamespace(ctrl=ctrl,make=make,sites=recipe['sites'],recipe=recipe,
                           origin=json.loads(signed(parameters['parent_report']))['origin'])


def run(a):
    request_ref,p=request(a)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    deadline=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=deadline:raise TimeoutError('Saved actual positive32 field and paired work')
    with frozen_context(a,p) as context:
        core=module(CORE)
        check(p['paired_helper']==core.PAIR and p['direction']==core.DIRECTION and
              p['radius_helper']==core.QUALITY and p['radius_policy']==core.POLICY and
              p['initial_radius_policy']==core.INITIAL_RADIUS_POLICY,
              'Different registered optimizer or paired work')
        for ref in (core.PAIR,core.DIRECTION,core.AFTER,core.SEARCH,core.TANGENT,core.QUALITY,core.POLICY):signed(ref)
        original=module(ORIGINAL);inner=module(INNER)
        doc=json.loads(signed(p['received']));r=json.loads(signed(p['restore']))
        check(doc['read_complete'] and doc['current_point']==p['current_point'] and
              len(doc['accepted_updates'])==48 and doc['archive']==r['archive'],
              'Different original actual field')
        resumed=resumed_files(a,p,request_ref,core)
        mark=dict(schema=SCHEMA,entry=actual(),request=request_ref,execution=execution(),core=CORE,
            paired_helper=core.PAIR,primary_order=32,initial_radius=p['initial_radius'],
            initial_radius_role='Historical baseline before the first measured-model search scale',
            initial_radius_policy=core.INITIAL_RADIUS_POLICY,
            received=p['received'],restore=p['restore'],continued=resumed,natural_reference=None,
            original_W_retained=True,original_accepted_prefix=48,old_pending_retired=True)
        core.save(a.out/ORIGIN,mark)
        records=original_workspace(a,p,core,original,inner,doc,r,resumed)
        try:
            completed=completed_sources(a,p,core,original)
            physical=build_physical(a,p,core,inner,original,doc,r,context,guard)
            epoch=core.Epoch(a,p,inner,original,doc,r,completed,physical.ctrl,
                             physical.make,physical.sites,guard,request_ref)
            xx,dd,data,v,result=epoch.run()
            ip=json.loads(signed(INNER_PLAN));parent_doc=json.loads(signed(ip['parent_report']))
            final=core.final_sources(epoch,physical.recipe,physical.origin,parent_doc,
                parent_doc['current'],inner.physical.panels.integrate,inner.physical.radial)
            core.save(a.out/'H080_657_saved_basis_positive32_current.json',
                dict(schema=SCHEMA+'/current',entry=actual(),request=request_ref,current=result['current'],
                     current_point=result['current_point'],accepted_count=len(result['accepted_updates']),
                     new_accepted_count=result['new_accepted_count'],primary_order=32,
                     final_sources=core.ref(epoch.root/'final_sources.json',a.out),
                     natural_reference=None,old_members_unchanged=True))
            return result
        finally:
            for ref in records:original.member(a.out,ref)
            core.save(a.out/'H080_657_original_740_members_preserved.json',
                dict(members=740,inventory_sha256=p['retained_inventory_sha256'],all_original_bytes_unchanged=True))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        module(CORE).save(args.out/STOP,dict(schema=SCHEMA+'/stop',entry=actual(),execution=execution(),
            type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-8000:],
            original_accepted_prefix=48,natural_reference=None,actual_new_progress_requires_readback=True))
        raise
