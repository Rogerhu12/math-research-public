"""Assemble missing natural-reference inputs without solving any accepted field.

The M20 and twelve-phase matrices are read literally from preserved inputs.
Only the unavailable M24 and 36-window natural operators are assembled using
their original numerical operations and literal measured control rows. A cache is labelled usable
only if its actual matrix payload hashes equal the old signed frame hashes.
This is an input-identity check, not a convergence or stationarity conclusion.
"""
import argparse
from contextlib import contextmanager
from hashlib import sha256
from io import BytesIO
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import SimpleNamespace
import urllib.request
from unittest.mock import patch
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-original-natural-reference-input-cache-v1'
OUTPUT='H080_M24_and_36_actual_natural_reference_cache.json'
INDEX='H080_M24_natural_checkpoint_files.json'
M20_ACCESS=["scripts/access_H080_fixed_sync310_M20_frame_from_preserved_signed_members_4f20805d.py","f7f0b7623c4b78a094145adae2010c78982d799e1d2628647bb7f2efe07c1a1e"]
M20_REQUEST=["parameters/access_H080_fixed_sync310_M20_frame_from_preserved_signed_members_4f20805d.json","8509d5da8bc96b73ad99aef21c26eda7a67ca74483e830af351294274cc8d8e4"]
NATIVE=["scripts/access_H080_fixed_sync310_original_native_cycle_from_fixed_git_4f20805d.py","a8cc1407bdbd3da6498968b34d0c015e0a5d70c2cf0fd609b6b90b4cff0b9b1a"]
PHASE=["scripts/contact_H080_measured_M20_phase_parent_4f20805d.py","bf2f00e6b5e0ff3202fa7d6f4b39246e03ae551cc0765873a6bc1a1a22fac41a"]
PHASE_ACCESS=["scripts/materialize_preserved_H080_sync_twelve_phase_border_15850530439_4f20805d.py","29b63d5221987f31adb2e9483aa76a39eee7cceda738f751727b8264484de3a5"]
PHASE_REQUEST=["parameters/materialize_preserved_H080_sync_twelve_phase_border_15850530439_4f20805d.json","d21e6b4abb5656fb5506aff5f1661509bd70c22fe22c834868b0a34bcf71a555"]
GEOMETRY_ACCESS=["scripts/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.py","b8fb3cfb5d9b4f3e6bbb41583948756082c5c979061aba598ee4825533b5a337"]
GEOMETRY_REQUEST=["parameters/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.json","d1c3da873d711a2838d56f8f791932fa296268aa4cf0ec459a3bc76df84a6e51"]
M24=["scripts/contact_H080_phase_fixed_M20_to_M24_frame_4f20805d.py","0987f30570b7f516b69f9a789013108ad555ce1cd8c346e9ed6154c3551e3fac"]
BASIS=["scripts/contact_H080_sync_M24_pressure_parent_4f20805d.py","a083453d74dc704f56793a6be574daa8327b836169685db59444785f53478abb"]
PRESSURE=["scripts/contact_H080_sync_return310_M24_pressure36_4f20805d.py","20103470ed38ca9e830c835e7a7352ac561071744903beba8d424ad0e89e9159"]
PRESSURE_PLAN=["parameters/contact_H080_sync_return310_M24_pressure36_4f20805d.json","34b9f283e8c22923d654857f7966878e31477553e153fafd0453a748c746c988"]
TRANSPORT=["scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py","593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491"]
RATE=["scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py","3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819"]

CONTROL_ACCESS=["scripts/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.py","1c4b8ac8b6af9eebadd0e8a3315765961158b0bbfbdfe75ba8a2743b0a0a7973"]
CONTROL_REQUEST=["parameters/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.json","0b3a02585ad7e97892840d393ed4888a0fb0fa216fbc3501a757f81964371794"]

def check(ok,message):
    if not ok:raise ValueError(message)

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()

def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()

def save(path,value):
    data=encoded(value)
    check(len(data)<100000,'Oversized complete reference-cache receipt')
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.writing')
    temporary.write_bytes(data)
    temporary.replace(path)

def fixed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path)==ref[1],'Different input '+ref[0])
    return path

def signed(ref):
    return json.loads(fixed(ref).read_bytes())

def module(ref):
    path=fixed(ref)
    value=importlib.import_module(path.stem)
    check(Path(value.__file__).resolve()==path,'Different loaded input '+ref[0])
    return value

def entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]

def file_ref(path,folder):
    return dict(member=path.relative_to(folder).as_posix(),bytes=path.stat().st_size,sha256=digest(path))

def read_member(bank,ref,limit=5000000):
    name=ref['member'];path=Path(name)
    check(not path.is_absolute() and '..' not in path.parts and 0<ref['bytes']<limit,
          'Out-of-scope cached input')
    info=bank.getinfo(name)
    check(info.file_size==ref['bytes'] and not info.is_dir(),'Different cached member size')
    data=bank.read(name)
    check(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'],
          'Different actual cached member bytes')
    return data

def settings(ref):
    p=signed(ref)
    expected={name:globals()[name] for name in (
        'M20_ACCESS','M20_REQUEST','NATIVE','PHASE','PHASE_ACCESS','PHASE_REQUEST',
        'GEOMETRY_ACCESS','GEOMETRY_REQUEST','M24','BASIS','PRESSURE','PRESSURE_PLAN','TRANSPORT','RATE',
        'CONTROL_ACCESS','CONTROL_REQUEST')}
    check(p['schema']==SCHEMA and p['entry']==entry() and p['implementations']==expected and
          p['row_block']==64 and p['resource_minutes']==40 and
          set(p['source_tables'])=={'M24_frame','M24_manifest','M24_comparison','pressure_summary','pressure_reference'},
          'Different natural reference input registration')
    for item in expected.values():fixed(item)
    original=signed(PRESSURE_PLAN)
    for name,h in original['implementations'].items():fixed(['scripts/'+name,h])
    return p

def documents(p):
    native=module(NATIVE);docs={};records=[]
    for key,spec in p['source_tables'].items():
        data,location=native.exact_git_member(spec)
        docs[key]=json.loads(data)
        records.append(dict(name=key,source=spec,read_from=location))
    mf,mm,mc=docs['M24_frame'],docs['M24_manifest'],docs['M24_comparison']
    sp,rp=docs['pressure_summary'],docs['pressure_reference']
    check(mm['outputs']['natural_frame/frame.json']==dict(
            bytes=p['source_tables']['M24_frame']['bytes'],sha256=p['source_tables']['M24_frame']['sha256']) and
          mm['outputs']['comparison.json']==dict(
            bytes=p['source_tables']['M24_comparison']['bytes'],sha256=p['source_tables']['M24_comparison']['sha256']) and
          mm['run_id']=='47416840103' and mm['solver_step']=='success' and
          mc['actual_parent']['endpoint_sha256']==mf['owner']['parent'] and
          sp['producer']==PRESSURE[1] and sp['plan']==PRESSURE_PLAN[1] and
          sp['frame']['patches']==rp['owner']['patches'] and rp['info']['common_native_metric'] is True and
          rp['info']['original_H0']==mf['H0'] and rp['info']['original_W']==mf['W'],
          'Different original M24 or pressure reference provenance')
    return docs,records

def phase_parent(a,docs):
    access=module(M20_ACCESS);native=module(NATIVE);p=access.settings(M20_REQUEST)
    record=dict(actual_entry=entry(),original_helper=M20_ACCESS,original_request=M20_REQUEST,
                source_documents=[],frame_members=[],new_equilibria=0,
                old_endpoint_bytes_reread=False,old_force_arrays_reread=False)
    source=access.source_documents(p,native,record)
    summary,reg,root,prior,endpoint=access.historical_registration(p,source)
    folder=a.grid_dir/'original_M20_and_phase';folder.mkdir(parents=True,exist_ok=True)
    frame=access.frames_from_donor(p,source,M20_REQUEST,folder,a.out,record)
    record['endpoint_registration']=endpoint
    original=signed(PHASE_REQUEST)['bindings'][0]['original']
    proof=module(PHASE_ACCESS).materialize(PHASE_REQUEST,original,
        folder/(str(original['archive_id'])+'.zip'),folder/'phase_backup')
    save(a.out/'H080_cache_original_phase_delivery.json',proof)
    with native.original_cycle_access(a.out):
        from contact_source_path_inputs_4f20805d import archive,member
        nr,pack=archive(p['native_registration'],folder)
        with pack as z:cycle=json.loads(member(z,nr,'cycle.json'))
        check(len(cycle['states'])==145 and
              cycle['states'][reg['index']]['theta_deg']==reg['theta_deg'],
              'Different literal native history')
        def frame_access(actual,unused):
            check(actual==source['registration'],'Different original phase request object')
            return summary,reg,root,prior,cycle['parameters'],frame,endpoint
        original_reader=module(PHASE).read_parent
        before=inspect.getsource(original_reader);after=before
        for old,new in access.REPLACEMENTS:
            check(after.count(old)==1,'Missing original phase reader source anchor')
            after=after.replace(old,new)
        reverse=after
        for old,new in reversed(access.REPLACEMENTS):
            check(reverse.count(new)==1,'Ambiguous phase reader source adaptation')
            reverse=reverse.replace(new,old)
        check(reverse==before,'Different phase reader numerical body')
        scope=dict(original_reader.__globals__,frame_access=frame_access)
        exec(compile(after,str(HERE)+'::preserved_phase_parent','exec'),scope)
        value=scope['read_parent'](docs['M24_comparison']['actual_parent'],folder)
    check(raw(value['H'])==docs['M24_frame']['owner']['parent_H0'] and
          raw(value['W'])==docs['M24_frame']['owner']['parent_W'] and
          value['root']['geometry']==docs['M24_manifest']['source_fields_sha256'],
          'Different literal retained phase matrices')
    record.update(complete=True,phase_parent_read_without_new_integration=True,
                  phase_reader_adaptation=access.REPLACEMENTS,
                  H2979=raw(value['H']),W2972=raw(value['W']))
    save(a.out/'H080_cache_M20_actual_delivery.json',record)
    return value

@contextmanager
def frozen_bulk(a,docs,root,guard):
    from contact_F15_30deg_fine_4f20805d import DEFAULT
    from contact_resume_4f20805d import freeze
    request=json.loads(DEFAULT.read_bytes());mfpath=BASE/request['frozen_model_manifest']
    check(digest(mfpath)==request['frozen_model_manifest_sha256'],'Different frozen model manifest')
    mf=json.loads(mfpath.read_bytes())
    check(mf['source_fields_sha256']==root['geometry']==docs['M24_manifest']['source_fields_sha256'],
          'Different original geometry')
    for name,h in root['geometry'].items():
        check(digest(a.cache/name)==h,'Different material geometry input')
    gp=signed(GEOMETRY_REQUEST);original=gp['bindings'][0]['original']
    capture=a.grid_dir/'geometry';capture.mkdir(parents=True,exist_ok=True)
    proof=module(GEOMETRY_ACCESS).materialize(GEOMETRY_REQUEST,original,
        capture/(str(original['archive_id'])+'.zip'),a.grid_dir/'geometry_backup')
    save(a.out/'H080_cache_original_geometry_delivery.json',proof)
    with TemporaryDirectory(prefix='q151-H080-natural-reference-') as td:
        model=root['model'];prior=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),mf);frozen_path=str(frozen)
        original_path=list(sys.path)
        sys.path.insert(0,frozen_path)
        try:
            from contact_cycle_4f20805d import Contact,Experiment,FreeShell
            from q151_geometry import Q151Geometry
            from contact_F15_native_frame_replay_4f20805d import loaded_sources
            proof=loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),prior)
            check(proof['actual_files_match_signed'],'Different loaded physical model')
            save(a.out/'H080_cache_actual_frozen_model.json',proof)
            geometry=Q151Geometry.from_cache(a.cache)
            original_basis=module(BASIS).restored_basis
            before=inspect.getsource(original_basis)
            anchor='    return shell,kept,added\n'
            check(before.count(anchor)==1,'Different original geometry return boundary')
            after=before.replace(anchor,'    return shell,kept,added,old\n')
            check(after.replace('    return shell,kept,added,old\n',anchor)==before,
                  'Changed original spatial basis')
            scope=dict(original_basis.__globals__)
            exec(compile(after,str(HERE)+'::return_retained_geometry','exec'),scope)
            data=dict(phase_frame=docs['M24_frame'],geometry=root['geometry'])
            bulk,kept,added,old=scope['restored_basis'](a.cache,a.grid_dir/'captured-native',
                geometry,data,signed(PRESSURE_PLAN)['material_capture'],capture,guard)
            yield bulk,kept,added,old,geometry
        finally:
            sys.path[:]=original_path

def literal_M24_controls(a,docs,kept,added):
    request=signed(CONTROL_REQUEST)
    matches=[row for row in request['bindings'] if row['original']['archive_id']==15953569350]
    check(len(matches)==1,'Missing original measured control archive')
    original=matches[0]['original'];access=module(CONTROL_ACCESS)
    check(original==access.ORIGINALS[15953569350],'Different original measured control source')
    folder=a.grid_dir/'literal_M24_controls';folder.mkdir(parents=True,exist_ok=True)
    archive=folder/(str(original['archive_id'])+'.zip')
    delivery=access.materialize(CONTROL_REQUEST,original,archive,folder/'backup')
    check(archive.stat().st_size==original['archive_bytes'] and
          digest(archive)==original['archive_sha256'],'Different measured control ZIP')
    member=dict(member='field/control_rows/actual_seven_rows.npz',bytes=230316,
        sha256='91ed3d491f6ff49b8d91d92d23b89bb924a46be8f495159240fb66e98393a183')
    receipt_member=dict(member='field/control_rows/rows.json',bytes=2512,
        sha256='6ae26cc3894fb5b207b4f209a4eda7b41aaa309a43b4f9e80f75c37c6df1f4cc')
    with ZipFile(archive) as bank:
        check(len(bank.namelist())==len(set(bank.namelist())),'Duplicate original control member')
        body=read_member(bank,member)
        receipt=json.loads(read_member(bank,receipt_member,100000))
    with np.load(BytesIO(body),allow_pickle=False) as data:
        rows=data['rows'].copy()
        retained=data['retained_indices'].copy()
        new=data['new_indices'].copy()
    check(rows.dtype==np.dtype('float64') and rows.shape==(7,3591) and np.isfinite(rows).all() and
          retained.dtype==new.dtype==np.dtype('int64') and retained.shape==(2979,) and new.shape==(576,),
          'Different literal measured controls or indices')
    owner=docs['M24_frame']['owner']
    check(raw(rows)==receipt['current_full_A_sha256']=='5d896897dcf4889a44ba5188218737de0b398f2c240136ab2700a340b3c244dd'
          and receipt['archive_bytes']==member['bytes'] and receipt['archive_sha256']==member['sha256'],
          'Different original seven control rows')
    check(raw(retained)==owner['kept_sha256']=='d7074dd9ae969776a7d885371555dd7bf977bb3e3cbafd5a72ed418b11e910a3' and
          raw(new)==owner['new_indices']=='a98c9ea996020f087e34b43c450e8107d8a4ce3774fb5b6780669b037653cfea' and
          np.array_equal(kept,retained) and np.array_equal(added,new) and
          np.array_equal(np.sort(np.r_[retained,new]),np.arange(3555)) and not np.any(rows[:,3555:]),
          'Different original physical column inclusion')
    A0=np.ascontiguousarray(rows[:,retained])
    A3555=np.ascontiguousarray(rows[:,:3555])
    check(raw(A0)==owner['parent_A']==receipt['retained_input_payload_sha256'] and
          raw(A3555)==docs['M24_frame']['A']==receipt['current']['parent_A_raw']==receipt['current']['current_A_raw'] and
          np.array_equal(A3555[:,kept],A0) and
          receipt['current']['retained_H0']==docs['M24_frame']['H0'] and
          receipt['current']['retained_W']==docs['M24_frame']['W'],
          'Different registered parent or M24 control submatrix')
    destination=a.out/'H080_cache_literal_M24_controls.json'
    save(destination,dict(schema=SCHEMA,source=original,delivery=delivery,
        original_matrix_member=member,original_rows_receipt=receipt_member,
        rows_raw=raw(rows),retained_raw=raw(retained),added_raw=raw(new),
        A0_raw=raw(A0),A3555_raw=raw(A3555),pressure_nonzero_count=int(np.count_nonzero(rows[:,3555:])),
        new_material_integrations=0,new_equilibrium_solves=0))
    return A0,A3555,file_ref(destination,a.out)

def original_frame_with_literal_controls(A3555,out):
    original=module(M24).natural_frame
    source=inspect.getsource(original)
    observed='    measured=np.vstack((top,bottom[-1]));norm=np.linalg.norm(A0,axis=1)\n'
    assigned='    A=measured.copy();A[:,kept]=A0\n'
    check(source.count(observed)==1 and source.count(assigned)==1,
          'Different original M24 control read boundary')
    observed_new=observed+'    record_control_replay(measured,registered_A3555,kept,added,owner)\n'
    assigned_new='    A=registered_A3555.copy()\n'
    changed=source.replace(observed,observed_new).replace(assigned,assigned_new)
    check(changed.replace(observed_new,observed).replace(assigned_new,assigned)==source,
          'Changed original M24 natural numerical operations')
    def record_control_replay(fresh,literal,kept,added,owner):
        check(fresh.shape==literal.shape==(7,3555) and np.isfinite(fresh).all(),
              'Different measured control dimensions')
        norm=np.linalg.norm(literal,axis=1)
        parent=np.ascontiguousarray(literal[:,kept])
        original_relative=np.linalg.norm(fresh[:,kept]-parent,axis=1)/np.linalg.norm(parent,axis=1)
        groups={}
        for name,indices in (('all',np.arange(3555)),('retained',kept),('added',added)):
            left,right=fresh[:,indices],literal[:,indices]
            difference=left-right
            groups[name]=dict(fresh_raw=raw(left),literal_raw=raw(right),
                maximum_absolute_by_row=np.max(np.abs(difference),axis=1).tolist(),
                difference_norm_by_row=np.linalg.norm(difference,axis=1).tolist(),
                relative_to_full_literal_row_norm=(np.linalg.norm(difference,axis=1)/norm).tolist())
        save(out/'H080_cache_fresh_and_literal_M24_controls.json',dict(schema=SCHEMA,
            source=M24,owner=owner,fresh_raw=raw(fresh),literal_raw=raw(literal),groups=groups,
            original_retained_relative_check=2e-10,original_retained_relative_by_row=original_relative.tolist(),
            new_tolerance_added=False,new_material_integrations=0,new_equilibrium_solves=0))
    scope=dict(original.__globals__,registered_A3555=A3555,record_control_replay=record_control_replay)
    exec(compile(changed,str(HERE)+'::literal_original_M24_controls','exec'),scope)
    return scope['natural_frame']

def archive_to(binding,folder):
    folder.mkdir(parents=True,exist_ok=True)
    spec=binding['archive'];path=folder/(str(spec['archive_id'])+'.zip')
    if not path.is_file() or path.stat().st_size!=spec['archive_bytes'] or digest(path)!=spec['archive_sha256']:
        module(TRANSPORT).archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],
          'Different actual natural-cache archive')
    return path

def cache_record(bank,binding):
    r=json.loads(read_member(bank,dict(member=binding['report_member'],
        bytes=binding['report_bytes'],sha256=binding['report_sha256']),100000))
    check(r['schema']==SCHEMA and r['entry']==entry() and
          r['request']==binding['constructor_request'] and
          r['source_commit']==binding['archive']['source_commit'] and
          r['run_id']==str(binding['archive']['run_id']),
          'Different cache producer identity')
    return r

def restore_partial(p,a):
    if p['continued'] is None:return None
    binding=p['continued']
    old=settings(binding['constructor_request'])
    check({k:v for k,v in old.items() if k!='continued'}==
          {k:v for k,v in p.items() if k!='continued'},'Different reference input continuation')
    path=archive_to(binding,a.grid_dir/'previous_cache')
    with ZipFile(path) as bank:
        check(len(bank.namelist())==len(set(bank.namelist())),'Duplicate cache archive member')
        rec=cache_record(bank,binding)
        index=json.loads(read_member(bank,rec['natural_checkpoint_index'],100000))
        for ref in index['files']:
            name=ref['member']
            check(name.startswith('natural_frame/') and
                  (name.endswith('.npz') or name=='natural_frame/frame.json'),
                  'Unrelated partial reference cache member')
            data=read_member(bank,ref)
            dest=a.out/name;dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists():check(dest.read_bytes()==data,'Different existing reference checkpoint')
            else:dest.write_bytes(data)
    return dict(archive=binding['archive'],report_sha256=binding['report_sha256'],
                complete=rec['cache_ready'],restored_files=len(index['files']))

def checkpoint_index(out):
    records=[]
    for path in sorted((out/'natural_frame').rglob('*')):
        if path.is_file() and (path.suffix=='.npz' or path.name=='frame.json'):
            check(path.stat().st_size<5000000,'Oversized natural checkpoint file')
            records.append(file_ref(path,out))
    save(out/INDEX,dict(schema=SCHEMA,files=records))
    return file_ref(out/INDEX,out)

def matrix_write(out,name,value):
    rows=[]
    for start in range(0,len(value),64):
        v=np.ascontiguousarray(value[start:start+64],dtype=np.float64)
        path=out/'reference_cache'/(name+'_'+str(start)+'.npz')
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix('.writing')
        with tmp.open('wb') as stream:np.savez_compressed(stream,values=v)
        check(tmp.stat().st_size<5000000,'Oversized reference matrix block')
        tmp.replace(path)
        rows.append(dict(start=start,stop=start+len(v),raw_sha256=raw(v),
                         shape=list(v.shape),**file_ref(path,out)))
    return dict(shape=list(value.shape),raw_sha256=raw(value),parts=rows)

def matrix_read(bank,rec):
    value=np.empty(rec['shape'],dtype=np.float64);next_row=0
    for ref in rec['parts']:
        check(ref['start']==next_row and ref['stop']<=len(value),'Nonconsecutive matrix rows')
        data=read_member(bank,ref)
        with np.load(BytesIO(data),allow_pickle=False) as z:
            check(z.files==['values'],'Different cached matrix payload')
            block=z['values'].copy()
        check(block.dtype==np.dtype('float64') and list(block.shape)==ref['shape'] and
              block.shape==(ref['stop']-next_row,value.shape[1]) and
              np.isfinite(block).all() and raw(block)==ref['raw_sha256'],
              'Different complete matrix block')
        value[next_row:ref['stop']]=block;next_row=ref['stop']
    check(next_row==len(value) and raw(value)==rec['raw_sha256'],'Incomplete natural matrix')
    return value

def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256];p=settings(ref)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    docs,sources=documents(p)
    r=dict(schema=SCHEMA,entry=entry(),request=ref,run_id=os.environ.get('GITHUB_RUN_ID',''),
           source_commit=os.environ.get('GITHUB_SHA',''),case=os.environ.get('CASE',''),
           source_tables=sources,cache_ready=False,stage='restore original reference inputs',
           accepted_equilibrium_solves=0,accepted_deformed_field_integrations=0,
           new_natural_reference_actions=True,continued=None,matrices={})
    save(a.out/OUTPUT,r)
    try:
        r['continued']=restore_partial(p,a)
        ancestor=phase_parent(a,docs)
        r['root']=ancestor['root'];r['physical']=ancestor['physical']
        save(a.out/OUTPUT,r)
        deadline=time.monotonic()+p['resource_minutes']*60
        def guard():
            if time.monotonic()>=deadline:
                raise TimeoutError('Completed original natural-reference chunks remain saved')
        with frozen_bulk(a,docs,ancestor['root'],guard) as (bulk,kept,added,old,geometry):
            A0,A3555,controls=literal_M24_controls(a,docs,kept,added)
            r['literal_control_rows']=controls
            r['retained_A_actual']=raw(A0);r['retained_A_expected']=docs['M24_frame']['owner']['parent_A']
            r['stage']='assemble missing original M24 natural columns';save(a.out/OUTPUT,r)
            check(A0.shape==(7,2979) and r['retained_A_actual']==r['retained_A_expected'],
                  'Natural parent rows differ from the signed retained A')
            frame=original_frame_with_literal_controls(A3555,a.out)
            A,W,m24=frame(old,bulk,ancestor['H'],A0,ancestor['W'],
                kept,added,docs['M24_frame']['owner'],a.out/'natural_frame',guard)
            H=bulk._reference
            r['M24_actual']={key:raw(v) for key,v in (('A',A),('W',W),('H0',H))}
            r['M24_expected']={key:docs['M24_frame'][key] for key in ('A','W','H0')}
            r['M24_operator_payloads_identical']=all(r['M24_actual'][k]==r['M24_expected'][k] for k in ('W','H0'))
            r['M24_A_raw_identical']=r['M24_actual']['A']==r['M24_expected']['A']
            save(a.out/OUTPUT,r)
            check(r['M24_operator_payloads_identical'],'Computed M24 natural cache is not the original matrix payload')
            from contact_material_footprint_ritz_4f20805d import Footprints
            from contact_footprint_shell_embedding_4f20805d import augmented_shell
            foot=Footprints(docs['pressure_summary']['frame']['patches'])
            shell=augmented_shell(bulk,foot)
            check(foot.size==36 and shell.size==3591,'Different original pressure space')
            r['stage']='assemble missing original 36-window natural blocks';save(a.out/OUTPUT,r)
            mats,info=module(PRESSURE).frame(shell,bulk,foot,A,W,H,None,guard)
            r['pressure_info_actual']=info
            r['pressure_block_raws']={key:raw(value) if value is not None else None for key,value in mats.items()}
            r['pressure_block_payloads_identical']=all(
                value is not None and r['pressure_block_raws'][key]==docs['pressure_reference']['arrays'][key]['raw_sha256']
                for key,value in mats.items())
            save(a.out/OUTPUT,r)
            check(info['common_native_metric'] is True and r['pressure_block_payloads_identical'],
                  'Computed pressure reference cache differs from the original natural metric')
            fullW=np.block([[W,mats['top']],[np.zeros((36,W.shape[1])),mats['local']]])
            fullH=np.block([[H,mats['cross']],[mats['cross'].T,mats['small']]])
            check(fullW.shape==(3591,3584) and fullH.shape==(3591,3591),'Different pressure reference dimensions')
            r['matrices']={'W3584':matrix_write(a.out,'W3584',fullW),'H3591':matrix_write(a.out,'H3591',fullH)}
            r['original_W3584']=docs['pressure_summary']['frame']['W']
            r['original_H3591']=docs['pressure_summary']['frame']['H0']
            check(raw(fullW)==r['original_W3584'] and raw(fullH)==r['original_H3591'],
                  'Complete newly assembled pressure matrices differ from the signed originals')
            r.update(cache_ready=True,stage='complete original natural-reference payloads')
    except Exception as error:
        r.update(error_type=type(error).__name__,error=str(error),
                 trace=traceback.format_exc()[-8000:])
        raise
    finally:
        r['natural_checkpoint_index']=checkpoint_index(a.out)
        r['auxiliary_receipts']=[file_ref(a.out/name,a.out) for name in (
            'H080_cache_original_phase_delivery.json','H080_cache_M20_actual_delivery.json',
            'H080_cache_original_geometry_delivery.json','H080_cache_actual_frozen_model.json',
            'H080_cache_literal_M24_controls.json','H080_cache_fresh_and_literal_M24_controls.json')
            if (a.out/name).is_file()]
        save(a.out/OUTPUT,r)

@contextmanager
def open_reference(args,binding,guard):
    """Use an actually received complete cache; never infer a future archive."""
    p=settings(binding['constructor_request'])
    docs,_=documents(p)
    path=archive_to(binding,Path(args.grid_dir)/'received_natural_reference')
    with ZipFile(path) as bank:
        check(len(bank.namelist())==len(set(bank.namelist())),'Duplicate actual reference-cache member')
        rec=cache_record(bank,binding)
        check(rec['cache_ready'] is True and rec['accepted_equilibrium_solves']==0 and
              rec['accepted_deformed_field_integrations']==0,'Incomplete or wrong reference input job')
        W=matrix_read(bank,rec['matrices']['W3584'])
        H=matrix_read(bank,rec['matrices']['H3591'])
        check(raw(W)==rec['original_W3584']==docs['pressure_summary']['frame']['W'] and
              raw(H)==rec['original_H3591']==docs['pressure_summary']['frame']['H0'] and
              W.shape==(3591,3584) and H.shape==(3591,3591),
              'Different original natural reference inputs')
    parameters=SimpleNamespace(**rec['physical'])
    check((parameters.h,parameters.end,parameters.gap,parameters.contact_radial,
           parameters.contact_angular,parameters.penalty,parameters.radius,parameters.gtol)==
          (.8,'sync','fixed',48,1536,128.,10.,2e-5),'Different original physical fixture')
    parameters.contact_radial,parameters.contact_angular,parameters.penalty=96,3072,256.
    with frozen_bulk(args,docs,rec['root'],guard) as (bulk,kept,added,old,geometry):
        receipt=dict(actual_provider=entry(),binding=binding,cache_request=rec['request'],
                     cache_source_commit=rec['source_commit'],cache_run_id=rec['run_id'],
                     W3584=raw(W),H3591=raw(H),new_natural_reference_actions=0,
                     new_equilibria=0,new_deformed_field_integrations=0,
                     original_source_tables=p['source_tables'])
        yield dict(bulk=bulk,geometry=geometry,parameters=parameters,
                   W3584=W,H3591=H,frame_receipt=receipt)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir','cache'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    a=ap.parse_args()
    transport=module(TRANSPORT);limits=module(RATE)
    check(digest(Path(transport.recover.__file__))==limits.ORIGINAL_SHA256,
          'Different original credential and metadata helper')
    original_open=urllib.request.OpenerDirector.open
    waiter=limits.RateWait(original_open,time.time()+limits.WAIT_BUDGET_SECONDS)
    def limited_open(opener,fullurl,*args,**kwargs):
        return waiter.open(opener,fullurl,*args,**kwargs)
    with patch.object(urllib.request.OpenerDirector,'open',limited_open):run(a)

if __name__=='__main__':main()
