"""Read the unchanged M20 frame from actual preserved members and signed old records.

Only A/W/H0 are delivered as numerical inputs. The old endpoint and four old
forces are not reconstructed. Their original signed manifest is used only for
the historical source registration. The phase reader still verifies its actual
current field, derivatives, natural border, physical controls and source data.
"""
import builtins
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import importlib
import inspect
import json
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-return310-signed-M20-frame-access-v1'
DELIVERY='H080_return310_actual_M20_frame_delivery.json'
PROOF='H080_return310_preserved_M20_donor_ZIP_proof.json'
TARGET='contact_H080_measured_M20_phase_parent_4f20805d'
CONSUMER=['scripts/contact_H080_measured_M20_phase_parent_4f20805d.py',
          'bf2f00e6b5e0ff3202fa7d6f4b39246e03ae551cc0765873a6bc1a1a22fac41a']
FIELD_READER=['scripts/contact_measured_finer_pad_field_4f20805d.py',
              'a6abc1f00d4c2716b803d5faa2406ad0a34490c7e3b5054d57d6efaf2a949817']
CALLER=['scripts/contact_H080_sync_return310_M24_pressure36_4f20805d.py',
        '20103470ed38ca9e830c835e7a7352ac561071744903beba8d424ad0e89e9159']
NATIVE=['scripts/access_H080_fixed_sync310_original_native_cycle_from_fixed_git_4f20805d.py',
        'a8cc1407bdbd3da6498968b34d0c015e0a5d70c2cf0fd609b6b90b4cff0b9b1a']
MATERIALIZER=['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
              'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
ORIGINAL=dict(run_id=47303600032,
    source_commit='ca4a6f3813828663e9d7f92f3e84183d75e25095',
    archive_id=15826895782,
    archive_name='q151-extension-47303600032-1-contact-H080-fixed-sync-return310-kp256-M16-to-M20',
    archive_bytes=107978860,
    archive_sha256='4c66f99aada874ccf75bb6bd895ed00cc28ded7141e9d67469945a1d414eafaa')
PRESERVATION_REQUEST=['parameters/preserve_H080_sync_M20_original_15826895782_with_identical_H0_bytes_4f20805d.json',
                      '00240e6c4baadd8f3d8846c5d8abc8ba4c1c934aa962467c3ae0c6267c1f2d62']
CLONED=('original_identity','settings','check_backup','materialize')
GLOBAL_REPLACEMENTS=('HERE','SCHEMA','ORIGINALS','REQUESTS')
REPLACEMENTS=(
    ("    base,origin,root,prior,phys,base_x,base_d,frm,_,_=load_field(phase_plan,folder)\n",
     "    base,origin,root,prior,phys,frm,endpoint_registration=frame_access(phase_plan,folder)\n"),
    ("              and sf['original']==base['final'] and sf['augmented']==t['initial'] and raw(base_x)==origin['x_sha256']\n",
     "              and sf['original']==base['final'] and sf['augmented']==t['initial'] and endpoint_registration['x_sha256']==origin['x_sha256']\n"),
    ("              raw(d)==q['d_sha256']==end['d_sha256']==raw(base_d) and np.array_equal(d,np.zeros(2)),'Different true M20 source equilibrium')\n",
     "              raw(d)==q['d_sha256']==end['d_sha256']==endpoint_registration['d_sha256'] and np.array_equal(d,np.zeros(2)),'Different true M20 source equilibrium')\n"))


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def raw(value):
    import numpy as np
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path,value):
    body=encoded(value)
    check(len(body)<100000,'Large M20 input delivery record')
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.writing')
    temporary.write_bytes(body)
    temporary.replace(path)


def fixed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path)==ref[1],
          'Different signed M20 input-access source '+ref[0])
    return path


def module(ref):
    path=fixed(ref)
    result=importlib.import_module(path.stem)
    check(Path(result.__file__).resolve()==path,'Different loaded input-access module')
    return result


def entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def settings(ref):
    p=json.loads(fixed(ref).read_bytes())
    check(p['schema']==SCHEMA and p['entry']==entry() and p['consumer']==CONSUMER and
          p['original_field_reader']==FIELD_READER and p['actual_caller']==CALLER and
          p['native_access']==NATIVE and p['materializer']==MATERIALIZER and
          p['coordinates']==[2967,2960,0] and p['row_block']==128,
          'Different actual M20 frame-access registration')
    for item in (CONSUMER,FIELD_READER,CALLER,NATIVE,MATERIALIZER):
        fixed(item)
    check(len(p['bindings'])==1 and p['bindings'][0]['original']==ORIGINAL and
          p['bindings'][0]['preservation_request']==PRESERVATION_REQUEST and
          p['original_registration']['artifact_id']==15831115267 and
          p['original_registration']['run']=='47309669649' and
          p['native_registration']['artifact_id']==15761737653,
          'Different original or donor archive identity')
    expected=['A']+[key+'_rows_'+str(i) for key in ('W','H0') for i in range(0,2967,128)]
    check([r['key'] for r in p['frame_members']]==expected and len(expected)==49 and
          p['consumer_replacements']==[dict(before=a,after=b) for a,b in REPLACEMENTS],
          'Different exact frame members or consumer adaptation')
    wanted=[p['original_registration']['endpoint']]+[
        'reference_arrays/'+name+'.npz' for name in
        ('shell_gradient','contact_gradient','contact_travel_gradient','projected_total')]
    check([r['member'] for r in p['not_reacquired']]==wanted,
          'Different explicitly unavailable historical numerical inputs')
    return p


def clone_materializer(original):
    # Exactly the same four signed functions, with only the registration globals changed.
    namespace=dict(original.__dict__,HERE=HERE,SCHEMA=SCHEMA,
                   ORIGINALS={ORIGINAL['archive_id']:dict(ORIGINAL)},
                   REQUESTS={ORIGINAL['archive_id']:list(PRESERVATION_REQUEST)})
    for name in CLONED:
        fn=getattr(original,name)
        copied=FunctionType(fn.__code__,namespace,fn.__name__,fn.__defaults__,fn.__closure__)
        copied.__kwdefaults__=fn.__kwdefaults__
        namespace[name]=copied
    return namespace


def source_documents(p,native,record):
    result={}
    for name,spec in p['source_tables'].items():
        data,location=native.exact_git_member(spec)
        result[name]=json.loads(data)
        record['source_documents'].append(dict(name=name,source=spec,read_from=location,
                                               bytes_verified=True,sha256_verified=True,git_blob_verified=True))
    return result


def historical_registration(p,docs):
    registration=docs['registration']
    reg=p['original_registration']
    rr=docs['original_manifest']
    s=docs['original_summary']
    detail=docs['original_detail']
    ptr=docs['original_progress']
    spectrum=docs['original_spectrum']['spectrum']
    check(registration['anchor']==reg and registration['native_archive']==p['native_registration'] and
          registration['coordinates']==p['coordinates'] and registration['row_block']==p['row_block'],
          'Different original phase input registration')
    check(rr['run_id']==reg['run'] and rr['case']==reg['case'] and rr['source_sha']==reg['source_sha'] and
          rr['solver_step']=='success' and rr['script_sha256']==s['producer_sha256']==reg['producer_sha256'] and
          s['stage']=='complete' and s['plan_sha256']==reg['producer_plan_sha256'] and
          digest(fixed([reg['producer_plan'],reg['producer_plan_sha256']]))==s['plan_sha256'] and
          rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==s['plan_sha256'],
          'Different original completed M20 provenance')
    for key,name in (('original_summary','ritz_summary.json'),('original_detail',reg['detail_name']),
                     ('original_progress','progress.json'),('original_spectrum',reg['spectrum_name'])):
        spec=p['source_tables'][key]
        check(rr['outputs'][name]==dict(bytes=spec['bytes'],sha256=spec['sha256']),
              'Fixed Git JSON differs from the original signed manifest')
    check(s['detailed_sha256']==reg['detailed_sha256']==p['source_tables']['original_detail']['sha256'] and
          s['spectrum_sha256']==reg['spectrum_sha256']==p['source_tables']['original_spectrum']['sha256'] and
          reg['summary_sha256']==p['source_tables']['original_summary']['sha256'] and
          reg['progress_sha256']==p['source_tables']['original_progress']['sha256'],
          'Different registered old JSON signatures')
    current=s['final']
    prior=ptr['model_contract']
    endpoint=rr['outputs'][reg['endpoint']]
    payload=endpoint['npy_raw_payload_sha256']
    check(s['endpoint']==reg['endpoint'] and s['last_field']['state_sha256']==ptr['state_sha256']==
          endpoint['sha256']==reg['endpoint_sha256'] and s['parent']==ptr['origin'] and
          ptr['rule']==current['source_rule']=='g5t512' and ptr['observed']==current==detail['final'] and
          payload['x.npy']==reg['x_sha256']==current['x_sha256']==s['terminal_arrays']['x_sha256'] and
          payload['d.npy']==reg['d_sha256']==current['d_sha256']==s['terminal_arrays']['d_sha256'] and
          current['finger_travel_mm']==[0,0] and current['proper_pose'] and current['projected_inf']<=2.e-5,
          'Different signed historical endpoint registration')
    check(s['spectrum_head']==reg['spectrum_head'] and
          all(spectrum[k]==v for k,v in s['spectrum_head'].items()) and
          len(spectrum['sorted_eigenvalues'])==spectrum['dimension']==2960 and
          spectrum['sorted_eigenvalues']==sorted(spectrum['sorted_eigenvalues']) and
          spectrum['sorted_eigenvalues'][0]==spectrum['active_side_lowest'],
          'Different signed historical spectrum')
    check('same_field_finer_pad' not in s and s['target_frame_identity']==p['frame_identity'] and
          prior['A_sha256']==p['frame_identity']['A_sha256'] and
          prior['W_sha256']==p['frame_identity']['W_sha256'],
          'Different original M20 frame contract')
    for missing in p['not_reacquired']:
        check(rr['outputs'][missing['member']]=={k:v for k,v in missing.items() if k!='member'},
              'Different unavailable historical member registration')
    root=prior
    while 'parent_contract' in root:
        root=root['parent_contract']
    check(root['geometry']==rr['source_fields_sha256'] and isinstance(root['model'],dict) and root['model'] and
          s['parent']['index']==reg['index'] and s['parent']['direction']==reg['direction'] and
          abs(s['parent']['theta_deg']-reg['theta_deg'])<1.e-10 and root['source']==p['native_registration'],
          'Different actual historical model or native history')
    endpoint_registration=dict(kind='signed_original_manifest_payload_registration',
        member=reg['endpoint'],bytes=endpoint['bytes'],sha256=endpoint['sha256'],
        x_sha256=payload['x.npy'],d_sha256=payload['d.npy'],metadata_sha256=payload['metadata.npy'],
        endpoint_bytes_reread=False,old_force_arrays_reread=False)
    return s,reg,root,prior,endpoint_registration


def frames_from_donor(p,docs,ref,folder,out,record):
    import numpy as np
    donor=docs['donor_manifest']
    donor_summary=docs['donor_summary']
    original=docs['original_manifest']
    s=docs['original_summary']
    check(donor['run_id']==str(ORIGINAL['run_id']) and donor['source_sha']==ORIGINAL['source_commit'] and
          donor['solver_step']=='failure' and donor['script_sha256']==donor_summary['producer_sha256'] and
          donor['outputs']['ritz_summary.json']==dict(bytes=p['source_tables']['donor_summary']['bytes'],
              sha256=p['source_tables']['donor_summary']['sha256']) and
          donor_summary['target_frame_identity']==p['frame_identity'] and
          donor_summary['target_frame']['A_sha256']==p['frame_identity']['A_sha256'] and
          donor_summary['target_frame']['W_sha256']==p['frame_identity']['W_sha256'] and
          donor_summary['target_frame']['H0_sha256']==p['frame_identity']['H0_sha256'],
          'Different actual preserved M20 frame donor')
    materializer=module(MATERIALIZER)
    before={key:deepcopy(getattr(materializer,key)) for key in GLOBAL_REPLACEMENTS}
    namespace=clone_materializer(materializer)
    values={}
    with TemporaryDirectory(prefix='return310_M20_frame_',dir=folder) as td:
        target=Path(td)/'15826895782.zip'
        proof=namespace['materialize'](ref,ORIGINAL,target,folder/'preserved_M20_backup')
        check(all(getattr(materializer,key)==value for key,value in before.items()) and
              proof['original']==ORIGINAL and proof['original_zip_bytes_verified'] is True and
              proof['actual_container_verified'] is True,
              'The actual donor materialization or original module changed')
        proof.update(materializer_implementation=MATERIALIZER,
                     registration_sensitive_functions=list(CLONED),
                     registration_globals_replaced=list(GLOBAL_REPLACEMENTS),
                     original_module_globals_unchanged=True,
                     frame_access_entry=entry(),frame_access_request=ref)
        save(out/PROOF,proof)
        record['donor_materialization']=dict(member=PROOF,bytes=(out/PROOF).stat().st_size,
                                             sha256=digest(out/PROOF))
        with ZipFile(target) as bank:
            check(len(bank.namelist())==len(set(bank.namelist())),'Duplicate original donor member')
            for row in p['frame_members']:
                key,name=row['key'],row['member']
                old=s['terminal_arrays']['files'][key]
                check(old==donor_summary['target_frame']['files'][key] and old['path']==name and
                      old['npz_sha256']==row['sha256'] and old['raw_sha256']==row['raw_sha256'] and
                      old['shape']==row['shape'] and
                      original['outputs'][name]==donor['outputs'][name]==
                      dict(bytes=row['bytes'],sha256=row['sha256'],
                           npy_raw_payload_sha256={'values.npy':row['raw_sha256']}),
                      'Different original and donor numerical member identities')
                data=materializer.read_member(bank,name,row['bytes'],row['sha256'],5000000)
                with ZipFile(BytesIO(data)) as packed:
                    check(packed.namelist()==['values.npy'],'Unexpected M20 frame payload')
                    dtype,shape,payload=materializer.npy(packed.read('values.npy'))
                check(dtype=='<f8' and list(shape)==row['shape'] and
                      len(payload)==8*row['shape'][0]*row['shape'][1] and
                      sha256(payload).hexdigest()==row['raw_sha256'],'Different actual M20 frame array')
                value=np.frombuffer(payload,dtype='<f8').reshape(row['shape']).copy()
                check(np.isfinite(value).all(),'Nonfinite original frame input')
                values[key]=value
                record['frame_members'].append(dict(row,bytes_verified=True,raw_verified=True))
    frame={'A':values['A']}
    for key,ncol in (('W',2960),('H0',2967)):
        frame[key]=np.vstack([values[key+'_rows_'+str(i)] for i in range(0,2967,128)])
        check(frame[key].shape==(2967,ncol),'Wrong assembled frame shape')
    check(frame['A'].shape==(7,2967) and
          all(raw(frame[key])==p['frame_identity'][key+'_sha256'] for key in ('A','W','H0')) and
          raw(frame['W'])==s['terminal_arrays']['W_sha256'] and
          raw(frame['H0'])==s['terminal_arrays']['H0_sha256'],
          'Different actual complete A/W/H0 arrays')
    record['frame_identity']=dict(p['frame_identity'])
    record['frame_arrays_verified']=True
    return frame


def initial_record(p,ref,owner,adaptation):
    return dict(schema=SCHEMA,entry=entry(),request=ref,owner=owner,
        consumer=CONSUMER,original_field_reader=FIELD_READER,actual_caller=CALLER,
        source_tables=p['source_tables'],original_registration=p['original_registration'],
        donor_registration=ORIGINAL,consumer_adaptation=adaptation,access_count=0,
        source_documents=[],frame_members=[],frame_identity=None,frame_arrays_verified=False,
        endpoint_registration=None,not_reacquired=p['not_reacquired'],
        original_158311_zip_recovered=False,original_158311_zip_hash_verified=False,
        original_load_field_executed=False,old_endpoint_bytes_reread=False,
        old_force_arrays_reread=False,current_phase_reader_numerical_body_unchanged=True,
        new_integrations=0,new_equilibria=0,complete=False,error=None)


@contextmanager
def original_frame_access(out,ref,owner):
    p=settings(ref)
    native=module(NATIVE)
    out=Path(out)
    installed=[]
    active=True
    record=None
    expected_registration=p['source_tables']['registration']

    def install(consumer):
        if installed:
            check(consumer is installed[0][0],'Different repeated original phase consumer')
            return
        check(Path(consumer.__file__).resolve()==fixed(CONSUMER),'Different phase consumer module')
        original=consumer.read_parent
        check(Path(original.__code__.co_filename).resolve()==fixed(CONSUMER) and
              original.__globals__ is consumer.__dict__ and original.__name__=='read_parent',
              'Different original phase field reader')
        before=inspect.getsource(original)
        after=before
        for old,new in REPLACEMENTS:
            check(after.count(old)==1,'Different unique phase reader source anchor')
            after=after.replace(old,new)
        reverse=after
        for old,new in reversed(REPLACEMENTS):
            check(reverse.count(new)==1,'Ambiguous phase reader adaptation')
            reverse=reverse.replace(new,old)
        check(reverse==before,'Unexpected phase reader change')
        adaptation=dict(original_source_sha256=sha256(before.encode()).hexdigest(),
            adapted_source_sha256=sha256(after.encode()).hexdigest(),
            replacements=[dict(before=a,after=b) for a,b in REPLACEMENTS])

        def frame_access(phase_plan,folder):
            nonlocal record
            check(active,'M20 frame access outside its original execution scope')
            folder=Path(folder)
            folder.mkdir(parents=True,exist_ok=True)
            if record is None:
                record=initial_record(p,ref,owner,adaptation)
            record['access_count']+=1
            record.update(complete=False,error=None,source_documents=[],frame_members=[],
                          frame_identity=None,frame_arrays_verified=False,endpoint_registration=None)
            save(out/DELIVERY,record)
            try:
                docs=source_documents(p,native,record)
                check(phase_plan==docs['registration'],'Different actual requested phase-plan object')
                s,reg,root,prior,endpoint_registration=historical_registration(p,docs)
                record['endpoint_registration']=endpoint_registration
                frame=frames_from_donor(p,docs,ref,folder,out,record)
                # This remains the exact original native-cycle boundary. Its existing
                # signed access context supplies only the genuine native cycle.
                loader=module(['scripts/contact_source_path_inputs_4f20805d.py',
                               '04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7'])
                nr,pack=loader.archive(p['native_registration'],folder)
                with pack as z:
                    cycle=json.loads(loader.member(z,nr,'cycle.json'))
                check(len(cycle['states'])==145 and
                      abs(cycle['states'][reg['index']]['theta_deg']-reg['theta_deg'])<1.e-8,
                      'Different original native history')
                record.update(complete=True,native_source=p['native_registration'],
                              native_parameters_from_original_cycle=True)
                save(out/DELIVERY,record)
                return s,reg,root,prior,cycle['parameters'],frame,endpoint_registration
            except Exception as exc:
                record['error']=dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:])
                save(out/DELIVERY,record)
                raise

        namespace=dict(original.__globals__,frame_access=frame_access)
        exec(compile(after,str(HERE)+'::actual_phase_parent','exec'),namespace)
        adapted=namespace['read_parent']

        def selected(q,folder):
            if not active or not isinstance(q,dict) or q.get('producer_plan')!=expected_registration['path']:
                return original(q,folder)
            check(q['producer_plan_sha256']==expected_registration['sha256'],
                  'Different registered M20 phase-plan signature')
            return adapted(q,folder)

        consumer.read_parent=selected
        installed.append((consumer,original,selected))

    old_import=builtins.__import__

    def delayed_import(name,globals=None,locals=None,fromlist=(),level=0):
        value=old_import(name,globals,locals,fromlist,level)
        if level==0 and name==TARGET:
            consumer=sys.modules.get(TARGET)
            if consumer is not None and hasattr(consumer,'read_parent'):
                install(consumer)
        return value

    try:
        with patch.object(builtins,'__import__',delayed_import):
            if TARGET in sys.modules:
                install(sys.modules[TARGET])
            yield
    finally:
        active=False
        if installed:
            consumer,original,selected=installed[0]
            check(consumer.read_parent is selected,'Original phase consumer changed during execution')
            consumer.read_parent=original


def validate_delivery(record,ref,owner):
    p=settings(ref)
    check(record['schema']==SCHEMA and record['entry']==entry() and record['request']==ref and
          record['owner']==owner and record['consumer']==CONSUMER and
          record['original_field_reader']==FIELD_READER and record['actual_caller']==CALLER and
          record['source_tables']==p['source_tables'] and
          record['original_registration']==p['original_registration'] and
          record['donor_registration']==ORIGINAL and record['not_reacquired']==p['not_reacquired'] and
          record['new_integrations']==record['new_equilibria']==0 and
          all(record[k] is False for k in ('original_158311_zip_recovered',
              'original_158311_zip_hash_verified','original_load_field_executed',
              'old_endpoint_bytes_reread','old_force_arrays_reread')) and
          record['current_phase_reader_numerical_body_unchanged'] is True and
          type(record['complete']) is bool and type(record['access_count']) is int and record['access_count']>0,
          'Different actual M20 frame delivery provenance')
    expected=[dict(row,bytes_verified=True,raw_verified=True) for row in p['frame_members']]
    check(record['frame_members']==expected[:len(record['frame_members'])] and
          len(record['frame_members'])<=49,'Changed actual frame member verification')
    check(record['consumer_adaptation']['replacements']==p['consumer_replacements'],
          'Different historical registration adaptation')
    if record['complete']:
        ep=p['not_reacquired'][0]
        payload=ep['npy_raw_payload_sha256']
        expected_endpoint=dict(kind='signed_original_manifest_payload_registration',
            member=ep['member'],bytes=ep['bytes'],sha256=ep['sha256'],
            x_sha256=payload['x.npy'],d_sha256=payload['d.npy'],metadata_sha256=payload['metadata.npy'],
            endpoint_bytes_reread=False,old_force_arrays_reread=False)
        check(record['error'] is None and record['frame_members']==expected and
              record['frame_identity']==p['frame_identity'] and record['frame_arrays_verified'] is True and
              record['endpoint_registration']==expected_endpoint and
              record['native_source']==p['native_registration'] and
              record['native_parameters_from_original_cycle'] is True and
              [row['name'] for row in record['source_documents']]==list(p['source_tables']) and all(
                  row['source']==p['source_tables'][row['name']] and row['bytes_verified'] is True and
                  row['sha256_verified'] is True and row['git_blob_verified'] is True and
                  row['read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit')
                  for row in record['source_documents']),
              'Incomplete or contradictory M20 frame delivery')
    return p
