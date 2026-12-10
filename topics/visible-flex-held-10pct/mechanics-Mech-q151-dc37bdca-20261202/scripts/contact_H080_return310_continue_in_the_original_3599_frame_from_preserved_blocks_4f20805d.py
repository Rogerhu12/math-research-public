"""Continue the measured 310-degree field in the signed 3606-by-3599 physical frame."""
import argparse
from contextlib import ExitStack
from copy import copy
from hashlib import sha256
import importlib
import inspect
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-return310-original-3599-direct-v1'
ORIGIN='return310_direct_3599_execution.json'
FRAME='return310_direct_3599_verified_frame.json'
INHERITED='return310_direct_3599_inherited_search.json'
STOP='return310_direct_3599_stop.json'
PROVIDER='scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py'
MATERIALIZER=["scripts/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.py","1c4b8ac8b6af9eebadd0e8a3315765961158b0bbfbdfe75ba8a2743b0a0a7973"]
MATERIAL_REQUEST=["parameters/materialize_H080_return310_original_rows_and_peak_blocks_from_606_4f20805d.json","0b3a02585ad7e97892840d393ed4888a0fb0fa216fbc3501a757f81964371794"]
LEGACY=['scripts/contact_H080_fixed_sync_return310_registered_three_column_gram_after_the_measured_4096_search_4f20805d.py',
        '11c966f9b37e7aab13749e50cca52866da9d2963a8beccd2466b410c208e190b']
BASE_INPUT=['parameters/H080_return310_continue_13_steps_and_1172_short_trial_tiles_inner_4f20805d.json',
            'dccc49a4acbd16727c319943f1c569e6e728b78351e1db0da615030a9def45ba']
FIRST=['results/runs/48451114590/extension-1-read-H080-return310-after-588-preserved-M20-frame-phase-and-geometry/output/current_H080_fixed_sync_return310_measured_field_and_three_column_proposals.json',
       'ec03a596200d6426b4cd8d39a404ba353a6088f91f387bbff63735573557724c']
WIDE=['parameters/contact_H080_fixed_sync_return310_half_radius_from_signed_four_peak_windows_4f20805d.json','47dfa46ea4aefb6d6fc0a4894b7b5e452afe8675cd120b5b8d733ce41ff5ca37']
PRIOR12=['results/contact_H080_fixed_sync_return310_four_actual_peak_windows_and_face_response_4f20805d.json',
         '09be632c870d5054076a06624ec7b103cbb54f69523ed8a765476b6cba46076f']
CASE='H080-return310-direct-original-3599-frame-and-retained-search'
IDS=(15953569350,15987570927,16001217240)


def check(ok,msg):
    if not ok:raise ValueError(msg)


def digest(data):
    return sha256(data).hexdigest()


def raw(a):
    import numpy as np
    return digest(np.ascontiguousarray(a).tobytes())


def entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE.read_bytes())]


def fixed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path.read_bytes())==ref[1], 'Changed signed source '+ref[0])
    return path


def signed(ref):
    return json.loads(fixed(ref).read_bytes())


def module(ref):
    path=fixed(ref)
    mod=importlib.import_module(path.stem)
    check(Path(mod.__file__).resolve()==path,'Different loaded module '+ref[0])
    return mod


def save(path,doc):
    body=(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n').encode()
    check(len(body)<100000,'Oversize return-310 receipt')
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.writing')
    tmp.write_bytes(body)
    tmp.replace(path)


def marker(q):
    return dict(worker=LEGACY[1],baseline=q['current_receipt'],original_execution=q['expected_execution'],
                archive=q['archive'],physical_plan=q['physical_plan'],original_frame=q['frame_receipt'],gram_source=q['frame_report'])


def settings(ref):
    p=signed(ref);q=signed(p['inner_request']);baseline=signed(BASE_INPUT)
    check(p['schema']==SCHEMA and p['entry']==entry() and p['legacy']==LEGACY and
          p['materializer']==MATERIALIZER and p['material_request']==MATERIAL_REQUEST and
          p['reference_provider'][0]==PROVIDER and isinstance(p['reference_binding'],dict),
          'Different or unbound 3599 reference provider')
    fixed(p['reference_provider'])
    check({k:v for k,v in baseline.items() if k!='continued_archive'}==
          {k:v for k,v in q.items() if k!='continued_archive'},'Different original correction contract')
    prior=signed(p['received'])
    check(prior['case']=='H080_sync310' and prior['restored'] and prior['archive_read_complete'] and
          prior['archive']==q['continued_archive'] and prior['origin']==marker(q) and
          prior['starting_381_receipt']==q['current_receipt'],'Different material-search predecessor')
    if p['received']==FIRST:
        rows=prior['search']['current_or_pending_material']
        check(len(prior['accepted_field']['history'])==13 and any(v['role']=='trial' and
              v['x']=='384a162a25c17e6bfaf7da166b6b973b6c0b2d16d641f471906e7d18a8b6454d' and
              v['uniform']['done']==1172 and v['uniform']['total']==2218 for v in rows),
              'Different saved 13-step short trial')
    else:
        proof=prior['direct_3599']
        check(proof['verified'] and proof['entry']==entry() and proof['reference_binding']==p['reference_binding'] and
              prior['accepted_field']['history'][:13]==signed(FIRST)['accepted_field']['history'],
              'Different direct return-310 predecessor')
    return p,q,prior


def actual_job(ref):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    body=(BASE/path).read_bytes()
    task=json.loads(body)
    check(task==dict(name=CASE,script=HERE.name,args=['--request','{task}/'+ref[0],'--request-sha256',ref[1],
          '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--tile-rings','4','--minutes','270',
          '--kernel-cache-mib','0']), 'Different real return-310 job')
    return [path.as_posix(),digest(body)],task


def origin(ref,p,q,run,commit,attempt,case):
    job,_=actual_job(ref)
    check(case==CASE and attempt>=1,'Different actual case')
    return dict(schema=SCHEMA,entry=entry(),request=ref,job=job,received=p['received'],inner_request=p['inner_request'],
        inner_marker=marker(q),parent=q['continued_archive'],reference_provider=p['reference_provider'],
        reference_binding=p['reference_binding'],material_request=MATERIAL_REQUEST,
        execution=dict(run_id=run,source_commit=commit,attempt=attempt,case=case))


def originals(a):
    restore=module(MATERIALIZER)
    binding=signed(MATERIAL_REQUEST)
    paths={}
    for row in binding['bindings']:
        spec=row['original'];i=spec['archive_id']
        path=a.grid_dir/'original_peak_inputs'/(str(i)+'.zip')
        restore.materialize(MATERIAL_REQUEST,spec,path,a.grid_dir/'original_peak_storage')
        check(path.stat().st_size==spec['archive_bytes'] and digest(path.read_bytes())==spec['archive_sha256'],
              'Different recovered complete peak archive')
        paths[i]=path
    check(set(paths)==set(IDS),'Different original peak inputs')
    return paths


def from_zip(z,name,expected=None):
    path=PurePosixPath(name)
    check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name,'Invalid member path')
    body=z.read(name)
    if expected is not None:
        check(digest(body)==expected,'Different signed member '+name)
    return body


def values(z,name,item,key='values'):
    import numpy as np
    body=from_zip(z,name,item['npz_sha256'])
    with np.load(BytesIO(body),allow_pickle=False) as data:
        check(set(data.files)=={key},'Different numerical container '+name)
        v=data[key].copy()
    check(list(v.shape)==item['shape'] and raw(v)==item['raw_sha256'],'Different numerical array '+name)
    return v,body


def saved_blocks(z,folder,owner,keys,required=None,destination=None):
    name=folder+'/identity.json'
    get_sha=lambda key: required[key]['sha256'] if required is not None else None
    body=from_zip(z,name,get_sha(name));ident=json.loads(body)
    check(ident['owner']==owner and set(ident['arrays'])==set(keys),'Different original block source '+folder)
    arrays={}
    for key,item in ident['arrays'].items():
        check(item['path']=='reference_arrays/'+key+'.npz','Different original relative array path')
        name=folder+'/'+item['path']
        if required is not None:
            check(get_sha(name)==item['npz_sha256'],'Different registered block '+name)
        v,data=values(z,name,item);arrays[key]=v
        if destination is not None:
            path=destination/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
    if destination is not None:
        (destination/folder/'identity.json').write_bytes(body)
    return arrays,ident


def join(old,mats,n):
    import numpy as np
    A,W,H=old
    size,free=W.shape
    check(mats['top'].shape==(size,n) and mats['local'].shape==(n,n) and
          mats['cross'].shape==(size,n) and mats['small'].shape==(n,n),'Different saved border shapes')
    return (np.column_stack((A,np.zeros((7,n)))),
            np.block([[W,mats['top']],[np.zeros((n,free)),mats['local']]]),
            np.block([[H,mats['cross']],[mats['cross'].T,mats['small']]]))


def matrix_ids(vectors):
    return {key:raw(a) for key,a in zip(('A','W','H0'),vectors,strict=True)}



def physical_frame(a,base,zips,q,prior,guard):
    import numpy as np
    from contact_cycle_4f20805d import Contact,Experiment
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows,JoinedWindows
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
    from contact_H080_return310_2048_measured_seven_control_realization_4f20805d import model_id
    wide_request=signed(WIDE);wide_plan=signed(wide_request['parent_plan'])
    wide=signed(PRIOR12);report=signed(q['frame_report']);field=signed(q['frame_receipt'])
    left,middle,right=(zips[i] for i in IDS)
    check(all(len(z.namelist())==len(set(z.namelist())) for z in (left,middle,right)),
          'Duplicate member in an original fixture or peak archive')
    name='field/control_rows/actual_seven_rows.npz'
    body=from_zip(left,name,wide_plan['members'][name])
    with np.load(BytesIO(body),allow_pickle=False) as data:
        A=data['rows'].copy()
    old=(A,base['W3584'],base['H3591'])
    bulk=base['bulk'];geometry=base['geometry'];p=base['parameters']
    check(bulk.size==3555 and len(bulk.basis.extra)==27 and (p.h,p.gap,p.end,p.gtol,
          p.contact_radial,p.contact_angular,p.penalty,p.radius)==(.8,'fixed','sync',2e-5,96,3072,256.,10.),
          'Different restored bulk or physical controls')
    check(A.shape==(7,3591) and old[1].shape==(3591,3584) and old[2].shape==(3591,3591),
          'Different original pressure-frame dimensions')
    wide_metric=wide['natural_frame']
    starting_ids=matrix_ids(old)
    check(wide_metric['common_native_metric'] is True and
          all(starting_ids[k]==wide_metric['original_'+k] for k in starting_ids),'Different original 36-column frame')

    def member(z,name,refs):
        item=refs[name]
        b=from_zip(z,name,item['sha256'])
        check(len(b)==item['bytes'],'Different measured member length')
        return b
    wideptr=json.loads(member(middle,'peak_field/progress.json',wide_request['members']))
    twelve_owner=wideptr['model_contract']['parent']
    blocks,index=saved_blocks(middle,'new_natural_frame',twelve_owner,('cross','small','top','local'),
                              required=wide_request['members'])
    check(index['info']==wide_metric,'Different measured 12-column natural metric')
    mid=join(old,blocks,12)
    mid_ids=matrix_ids(mid)
    check(all(mid_ids[k]==wideptr['model_contract'][k]==report['source']['previous_'+k]
              for k in mid_ids),'Different original 12-column frame')
    ptr=json.loads(member(right,'peak_field/progress.json',field['signed_members']))
    term=json.loads(member(right,'peak_field/terminal.json',field['signed_members']))
    model=ptr['model_contract']
    check(model['parent']==report['source']==field['source'] and model['source']=='g5t2048' and
          term['origin']==ptr['origin'] and term['operator']==report['operator']==field['actual_field']['operator'] and
          term['endpoint_sha256']==report['endpoint']==field['actual_field']['sha256'] and
          term['final']==report['current']==ptr['observed'],'Different measured narrow-peak frame')
    target=a.grid_dir/'replay_3599'
    last,ident=saved_blocks(right,'new_natural_frame',report['source'],('cross','small','top','local'),destination=target)
    work,work_index=saved_blocks(right,'new_material_work',report['source'],('g','gram','source_map'),destination=target)
    check(ident['info']==report['native_frame'] and not ident['info']['common_native_metric'] and
          ident['info']['native_schur_eigenvalues']==[0.,0.,0.] and not last['top'].any() and
          np.array_equal(work['source_map'],last['local']),'Different measured three-column source map')
    A,W,H=join(mid,last,3);ids=matrix_ids((A,W,H))
    check(all(ids[k]==model[k]==prior['fine_direction_model'][k] for k in ids) and
          [ids['A'],ids['W']]==prior['frame_A_W'] and W.shape==(3606,3599) and A.shape==(7,3606),
          'Different final signed matrix identity')
    for key,bank,k in (('g5t2048_gram',work,'gram'),('source_map',work,'source_map'),
                       ('local',last,'local'),('top',last,'top')):
        check(raw(bank[k])==prior['fine_direction_model'][key]['raw'],'Different saved fine-Gram block '+key)
    original_windows=twelve_owner['original_windows']
    wide_windows=twelve_owner['added_windows']
    narrow_windows=report['source']['added_windows']
    check(len(original_windows)==2 and len(wide_windows)==4 and len(narrow_windows)==1 and
          original_windows+wide_windows==report['source']['original_windows'],
          'Different original order of the 36, 12 and 3 displacement coordinates')
    foot=JoinedWindows(JoinedWindows(Footprints(original_windows),PeakWindows(wide_windows)),PeakWindows(narrow_windows))
    sh=augmented_shell(bulk,foot);cp=augmented_contact(Contact(bulk,96,3072,10.),sh,foot)
    check(foot.size==51 and sh.size==3606,'Different physical extension')
    sh._reference=H
    leakage=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(leakage<1e-7,'Different normalized seven control rows')
    def whiten(rows):
        exact=A if len(rows)==7 else A[:6]
        check(rows.shape==exact.shape and max(np.linalg.norm(rows-exact,axis=1)/np.linalg.norm(exact,axis=1))<2e-10,
              'Different pose or lower synchronous yaw')
        return W if len(rows)==7 else None
    sh.whitener=whiten
    try:ex=Experiment(sh,None,p)
    finally:del sh.whitener
    ex.W=W;ex.Wrel=None;ex.constraint_rows=A
    ctrl=LoadedControl(sh,ex,cp,W,p,np.deg2rad(310.),model_id(model))
    ctrl.refine_contact_switch=True
    check(ctrl.operator_identity==term['operator']==prior['material_frame']['operator'],
          'Different signed 3599 loaded-control operator')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            folder=a.grid_dir/'new_source'
            folder.mkdir(parents=True,exist_ok=True)
            StreamedShell.__init__(self,bulk,SimpleNamespace(geometry=geometry),None,'source',nt,None,cap,order,
                                   folder,0.,a.tile_rings,guard)
            self.foot=foot;self.size=3606;self.calibrated=set()
            def record(row):
                with (a.out/'refined_peak_tangent.jsonl').open('a',encoding='utf8') as f:
                    f.write(json.dumps(row)+'\n')
            self.record=record
    def make(order,nt,cap,share):
        return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    evidence=dict(original_archives=list(IDS),pressure_frame=starting_ids,twelve_frame=mid_ids,final_frame=ids,
        loaded_operator=ctrl.operator_identity,source_map=raw(work['source_map']),fine_gram=raw(work['gram']),
        window_counts=[36,12,3],normalized_AW=leakage,reference_receipt_sha256=digest(json.dumps(base['frame_receipt'],sort_keys=True,separators=(',',':'),allow_nan=False).encode()))
    return ctrl,make,term,model,report,evidence


def current_recovery(a,q,prior):
    import numpy as np
    import contact_continue_measured_295_and_return310_material_searches_in_their_held_spaces_4f20805d as old
    fixed_request=signed(q['physical_plan'])
    baseline=signed(fixed_request['measurement'])
    case=next(v for v in signed(fixed_request['reader_plan'])['cases'] if v['key']==fixed_request['case'])
    check(baseline['archive_read_complete'] and baseline['archive']==case['archive'] and
          baseline['input_parameters']==case['parameters'] and baseline['worker']==case['worker'],
          'Different archived correction ancestry')
    expected=dict(case=fixed_request['case'],entry=q['entry'][1],measurement=fixed_request['measurement'],
                  original_archive=baseline['archive']['archive_sha256'],original_parameters=case['parameters'])
    arc=prior['archive'];path=a.grid_dir/'immediate_material_parent.zip'
    old.reader.archive_download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path.read_bytes())==arc['archive_sha256'],
          'Different measured parent archive')
    def receive(child,p):
        check(p==fixed_request,'Different delegated original physical request')
        def restore():
            with ZipFile(path) as z:
                def take(name,expected=None):
                    body=from_zip(z,name,expected);dest=a.out/name;dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(body);return body
                mark='extension_material_restart.json'
                record=json.loads(take(mark,prior['restart_receipt'][2]))
                check(record['marker']==expected,'Different original continuation marker')
                old.archive_files(z,a.out,p['case'],True)
                for name in z.namelist():
                    if name.startswith('original_4096/') and Path(name).suffix in ('.json','.npz'):
                        take(name)
                latest='actual_return310_4096_correction_and_final_sources.json'
                state_doc=json.loads(take(latest))
                state=prior['accepted_field'];state_ref=state['state']['source']
                check(state_ref[0]=='accepted_material_field.npz' and
                      digest((a.out/state_ref[0]).read_bytes())==state_ref[2],
                      'Different accepted state file')
                current=prior['current_x_d'];observed=prior['current_measured_sources']['g5t4096']['g5t4096']
                where=a.out/'fields'/('_'.join(current))/'g5t4096'
                actual=json.loads((where/'observed.json').read_bytes())['actual']
                check({k:actual[k] for k in observed['actual']}==observed['actual'],
                      'Different measured 4096 source at the retained field')
                for filename,count,signature,payload in observed['force_members']:
                    path=where/'reference_arrays'/filename
                    check(path.stat().st_size==count and digest(path.read_bytes())==signature,'Different retained source '+filename)
                    with np.load(path,allow_pickle=False) as bank:
                        check(raw(bank['values'])==payload,'Different retained force '+filename)
                pages=[]
                for row in prior['search']['current_or_pending_material']:
                    if row['role']!='trial' or row['uniform']['remaining']==0:continue
                    rel,count,signature=row['uniform']['source'];part=a.out/'fields'/(row['x']+'_'+row['d'])/row['rule']/rel
                    check(part.stat().st_size==count and digest(part.read_bytes())==signature,
                          'Different retained trial material')
                    pages.append(dict(x=row['x'],d=row['d'],source=row['uniform']['source'],done=row['uniform']['done'],
                                      total=row['uniform']['total']))
                save(a.out/INHERITED,dict(archive=arc,current=current,state=state_ref,pending=pages,
                    accepted_steps=len(state['history']),operator=state_doc['operator'],legacy_marker=expected))
        return baseline,case['parameters'],restore
    return receive,case



def solve_current(a,physical,case,prior,ctrl,make,term,model,report,guard):
    """Use the original correction body after loading its already-measured reference source."""
    import numpy as np
    import contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d as old
    p=signed(case['parameters']['plan'])
    check([a.plan.relative_to(BASE).as_posix(),a.plan_sha256]==case['parameters']['plan'] and
          term['endpoint_sha256']==p['endpoint'],'Different original corrector entry point')
    initial=signed(case['original_4096_document'])
    root=a.out/'original_4096';rec=initial['sources']['g5t4096'];where=root/'independent/g5t4096'
    gg=old.common.array(where,rec['complete_gradient_arrays']['shell_gradient'],3606)
    pp=old.common.array(where,rec['complete_gradient_arrays']['projected_total'],3599)
    with np.load(root/old.SAVED,allow_pickle=False) as bank:
        meta=json.loads(bank['metadata'].item())
        check(meta['next_tile']==2218 and np.array_equal(bank['gradient'],gg),
              'Different signed completed starting source')
    check(initial['endpoint']==p['endpoint'] and initial['operator']==ctrl.operator_identity and
          raw(pp)==rec['projected_sha256'] and rec['actual']['source_rule']=='g5t4096',
          'Different original measured 4096 source')
    with np.load(a.out/'accepted_material_field.npz',allow_pickle=False) as bank:
        x,d=bank['x'].copy(),bank['d'].copy()
    check([raw(x),raw(d)]==prior['current_x_d'] and x.shape==(3606,) and np.array_equal(d,np.zeros(2)),
          'Different actual current physical coefficients')
    original=inspect.getsource(old.correct)
    begin='    doc,root,gg,pp=prior\n'
    end="    output=a.out/'actual_return310_4096_correction_and_final_sources.json'\n"
    check(original.count(begin)==original.count(end)==1,'Changed original source initialization boundary')
    # Load the first measured energy and its two authentic force records from the
    # immediate archive. The original loop restores the current accepted x/d/secants.
    before,rest=original.split(begin);removed,after=rest.split(end)
    prefix=("    doc,root,gg,pp,meta=prior\n"
            "    old=doc['sources']['g5t4096'];oldrow=old['actual']\n"
            "    en=1000*oldrow['total_potential_J'];path=root/SAVED\n")
    comparison='        same=np.array_equal(x,xx) and np.array_equal(d,dd)'
    replacement="        same=(raw(xx),raw(dd))==(doc['x'],doc['d'])"
    check(after.count(comparison)==1,'Changed original stored-source coordinate test')
    code=before+prefix+end+after.replace(comparison,replacement)
    check(code.replace(prefix,begin+removed,1).replace(replacement,comparison,1)==original,
          'Changed original trial integration or search')
    env=dict(old.correct.__globals__)
    exec(compile(code,str(old.HERE)+'::already_signed_initial_sources','exec'),env)
    return env['correct'](a,p,(initial,root,gg,pp,meta),ctrl,make,term,None,x,d,physical,
                          report,term['origin'],model,guard)


def run(a):
    ref=[a.request.resolve().relative_to(BASE).as_posix(),a.request_sha256]
    p,q,prior=settings(ref)
    check((a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),'Different original computation budget')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    actual=origin(ref,p,q,int(os.environ['GITHUB_RUN_ID']),os.environ['GITHUB_SHA'],
                  int(os.environ['GITHUB_RUN_ATTEMPT']),os.environ['CASE'])
    save(a.out/ORIGIN,actual)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Saved current return-310 material search')
    paths=originals(a)
    provider=module(p['reference_provider'])
    with ExitStack() as stack:
        base=stack.enter_context(provider.open_reference(a,p['reference_binding'],guard))
        zips={i:stack.enter_context(ZipFile(path)) for i,path in paths.items()}
        legacy=module(LEGACY)
        previous=legacy.previous
        check(Path(previous.__file__).resolve()==fixed(q['entry']) and
              Path(legacy.__file__).resolve()==fixed(LEGACY),'Different original search implementation')
        ctrl,make,term,model,report,evidence=physical_frame(a,base,zips,q,prior,guard)
        evidence.update(request=ref,provider=p['reference_provider'],binding=p['reference_binding'],
                        source_archives=MATERIAL_REQUEST,material_search=LEGACY)
        save(a.out/FRAME,evidence)
        # Only the original zero-step seed has this pre-existing 2048 source.
        # The 4096 correction can read these signed arrays without opening its old parent job.
        signed_field=signed(q['frame_receipt'])
        arrays={}
        import numpy as np
        for key in ('shell_gradient','projected_total'):
            item=term['gradient_arrays'][key]
            name='peak_field/'+item['path'];reg=signed_field['signed_members'][name]
            body=from_zip(zips[IDS[-1]],name,reg['sha256'])
            with np.load(BytesIO(body),allow_pickle=False) as f:v=f['values'].copy()
            check(len(body)==reg['bytes'] and list(v.shape)==item['shape'] and raw(v)==item['raw_sha256'],
                  'Different measured 2048 reference force '+key)
            arrays[key]=v
        old=module(q['correction_entry'])
        receive,case=current_recovery(a,q,prior)
        def direct(child):
            return solve_current(child,arrays,case,prior,ctrl,make,term,model,report,guard)
        child=copy(a);child.request=fixed(p['inner_request']);child.request_sha256=p['inner_request'][1]
        with patch.object(previous,'receive',receive),patch.object(old,'run',direct):
            return legacy.run(child)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('request','cache','grid-dir','out'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--request-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4);cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
