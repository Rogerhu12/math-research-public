"""Read the original 639-coordinate fixed frame and its 84 material arrays from identical members."""
import builtins
from contextlib import contextmanager
from hashlib import sha256
import importlib
import json
from pathlib import Path
import sys
from types import FunctionType
from unittest.mock import patch

import access_H040_fixed_sync105_original_native_cycle_from_fixed_git_4f20805d as native

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
REQUEST = ["parameters/access_H040_original_fixed_return105_frame_from_the_verified_synchronous_capture_4f20805d.json","a43dba06eabb27447a6e976be687a4a30ad29e82a304506796890ff943b3eaa5"]
MATERIALIZER = ['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
                'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
TARGET = 'contact_H040_fixed_sync_return105_actual632_finer_pads_4f20805d'
DELIVERY = 'H040_fixed_return105_verified_frame_and_coarse_source.json'
check = native.check


def signed(ref):
    return json.loads(native.fixed(ref).read_bytes())


def records():
    cfg = signed(REQUEST)
    manifest = json.loads(native.exact_git_member(cfg['old_manifest'])[0])
    docs = {key: json.loads(native.exact_git_member(ref)[0]) for key,ref in cfg['history'].items()}
    q = signed(cfg['source_registration'])
    anchor = q['anchor']
    check(anchor['artifact_id']==15876157979 and anchor['receipt_sha256']==cfg['old_manifest']['sha256'] and
          manifest['run_id']==str(anchor['run']) and manifest['source_sha']==anchor['source_sha'] and
          manifest['case']==anchor['case'] and manifest['solver_step']=='failure' and
          manifest['script_sha256']==anchor['producer_sha256'], 'Different fixed return-105 frame source')
    root=anchor['receipt_path'].rsplit('/',1)[0]+'/output/'
    for ref in cfg['history'].values():
        check(ref['path'].startswith(root),'Different fixed source document path')
        n=ref['path'][len(root):]
        check(anchor['members'][n]==manifest['outputs'][n]['sha256']==ref['sha256'] and
              manifest['outputs'][n]['bytes']==ref['bytes'],'Different original frame or field document')
    s,ptr=docs['status'],docs['pointer']
    c,obs=ptr['model_contract'],ptr['observed']
    check(s['continuation_plan']==anchor['producer_plan_sha256'] and
          manifest['job']['args'][manifest['job']['args'].index('--plan-sha256')+1]==s['continuation_plan'] and
          docs['failure']['error']=='TimeoutError' and s['stage']=='G5 accepted descent' and s['target']==q['target'] and
          s['active_pointer']==anchor['pointer'] and s['last']==obs and s['frame_raw_equal'] and
          docs['audit']['raw_owner_equal'] and docs['capture']['owner']==docs['audit']['current_owner'] and
          s['original_frame_sha256']==cfg['history']['frame']['sha256'] and
          docs['capture']['owner']['source_geometry']==manifest['source_fields_sha256'] and
          (c['fixture'],c['index'],ptr['origin']['direction'],c['gap'],c['end'])==
          ('h040-fixed-sync',123,'decreasing','fixed','sync') and abs(c['theta_deg']-105.)<1.e-12 and
          c['contact']==[48,1536,128.,1.] and obs['proper_pose'] and obs['constraint_residual']<1.e-7 and
          obs['projected_inf']>2.e-5 and ptr['rule']==obs['source_rule']=='g5t512' and
          ptr['x_sha256']==obs['x_sha256'] and ptr['d_sha256']==obs['d_sha256'] and
          s['gradient_sha256']==anchor['shell_gradient_sha256'] and
          anchor['members'][str(Path(anchor['pointer']).parent/ptr['file'])]==ptr['state_sha256'],
          'Different historical fixed-control budget, field identity or registered force')
    return cfg,manifest,docs,q


def originals(cfg):
    bank=signed(cfg['preservation_request'])
    check([v['archive_id'] for v in bank['archives']]==[15897957702,15907997506],
          'Different synchronous donor or fixed accepted source')
    return bank['archives']


def place_preserved(cfg,backup,spec,path,work):
    if backup is None:return
    tool=importlib.import_module(Path(MATERIALIZER[0]).stem)
    check(Path(tool.__file__).resolve()==native.fixed(MATERIALIZER),'Different preserved ZIP materializer')
    original={k:spec[k] for k in tool.KEYS}
    binding=dict(original=original,preservation_request=cfg['preservation_request'],
                 backup=backup['archive'],receipt=backup['receipt'])
    def identity(v):
        check(v==original,'Changed complete original ZIP registration')
        return v
    def settings(ref,v):
        check(ref==REQUEST and v==original,'Changed frame source or selected archive')
        return binding
    fn=FunctionType(tool.materialize.__code__,dict(tool.materialize.__globals__,
                    original_identity=identity,settings=settings),tool.materialize.__name__,
                    tool.materialize.__defaults__,tool.materialize.__closure__)
    delivery=fn(REQUEST,original,path,work)
    check(delivery['original_zip_bytes_verified'],'Incomplete original ZIP delivery')


def material_frame(mod,folder,q,backup):
    cfg,manifest,docs,expected=records()
    check(q==expected,'Different historical fixed-control frame registration')
    donor=signed(cfg['donor_registration'])['anchor']
    coarse=signed(cfg['coarse_registration'])['parent']
    specs=originals(cfg)
    for spec,item,dest in ((specs[0],donor,folder/'synchronous_source'),
                           (specs[1],coarse,folder)):
        check((spec['archive_id'],str(spec['run_id']),spec['source_commit'],spec['archive_bytes'],spec['archive_sha256'])==
              (item['artifact_id'],str(item['run']),item['source_sha'],item['zip_bytes'],item['zip_sha256']),
              'Different physical archive registration')
        place_preserved(cfg,backup,spec,dest/(str(item['artifact_id'])+'.zip'),folder/'preserved_sync_sources')
    receipt,archive=mod.branch_archive(donor,folder/'synchronous_source')
    arrays={};frame={}
    with archive as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate synchronous donor member')
        for key,n in [('frame','frames.json'),('capture','captured_native/capture.json')]:
            data=mod.member(z,receipt,n)
            check(sha256(data).hexdigest()==cfg['history'][key]['sha256'] and json.loads(data)==docs[key],
                  'Different native-array inventory')
        cap=docs['capture']
        required={key:docs['frame']['files'][key] for key in ('A_sync','W_sync','H0')}
        check(len(cap['arrays'])==84 and not set(cap['arrays'])&set(required),'Incomplete original material inventory')
        for group,values in [(cap['arrays'],arrays),(required,frame)]:
            for key,ref in group.items():
                name=ref['path']
                check(manifest['outputs'][name]==receipt['outputs'][name] and
                      receipt['outputs'][name]['sha256']==ref['npz_sha256'],'Different original binary container')
                arr=mod.raw_arrays(z,receipt,name)['values']
                check(mod.raw(arr)==ref['raw_sha256'] and list(arr.shape)==ref['shape'] and
                      ('dtype' not in ref or arr.dtype.str==ref['dtype']),'Different original numerical array')
                values[key]=arr
    ptr=docs['pointer'];co=ptr['model_contract']
    check(frame['A_sync'].shape==(7,639) and frame['W_sync'].shape==(639,632) and
          frame['H0'].shape==(639,639) and mod.raw(frame['A_sync'])==co['A'] and mod.raw(frame['W_sync'])==co['W'],
          'Different original synchronous coordinate basis')
    return dict(arrays=arrays,native=docs['capture'],frame=frame,origin=ptr['origin'],contract=co,
                h=.4,gap='fixed',geometry=manifest['source_fields_sha256'])


def report(cfg,manifest,docs,coarse,backup,call):
    return dict(schema='q151-H040-return105-identical-synchronous-frame-delivery-v1',entry=REQUEST,
                historical_manifest=cfg['old_manifest'],fixed_pointer=cfg['history']['pointer'],
                old_field_document=docs['pointer']['state_sha256'],old_field_and_gradient_arrays_reopened=False,
                original_frame_inventory=cfg['history']['frame'],original_material_inventory=cfg['history']['capture'],
                material_arrays_verified=84,frame={k:docs['frame']['files'][k]['raw_sha256'] for k in ('A_sync','W_sync','H0')},
                donor=originals(cfg)[0],accepted_coarse_source=originals(cfg)[1],preserved_backup=backup,
                accepted_coarse_endpoint=coarse['term']['endpoint_sha256'],
                accepted_coarse_gradients={k:v['raw_sha256'] for k,v in coarse['term']['gradient_arrays'].items()},
                original_fixed_shape=list(coarse['x'].shape),original_coarse_d_shape=list(coarse['d'].shape),
                calls=call,old_budget_zip_recovered=False,new_material_integrations_in_delivery=0)


@contextmanager
def installed(out,backup):
    config=signed(REQUEST)
    original_import=builtins.__import__;installed=[];calls=[]
    def attach(mod):
        if installed:return
        check(Path(mod.__file__).resolve()==native.fixed(config['actual_consumer']) and
              Path(mod.original_frame.__code__.co_filename).resolve()==native.fixed(config['original_reader']) and
              mod.original_frame.__name__=='read','Different fixed-control frame reader')
        parent=mod.parent
        check(parent.__globals__ is mod.__dict__ and parent.__name__=='parent','Different coarse parent assembly')
        def supplied(q,folder,materialize_native=True):
            check(materialize_native is True,'Unexpected historical-state-only request')
            return material_frame(mod,folder,q,backup)
        def measured(plan,folder):
            check(plan==signed(config['coarse_registration']),'Unexpected fine-fingertip source')
            fn=FunctionType(parent.__code__,dict(parent.__globals__,original_frame=supplied),
                            parent.__name__,parent.__defaults__,parent.__closure__)
            current=fn(plan,folder)
            cfg,manifest,docs,_=records()
            calls.append(True)
            native.save(Path(out)/DELIVERY,report(cfg,manifest,docs,current,backup,len(calls)))
            return current
        mod.parent=measured
        installed.append((mod,parent,measured))
    def on_import(name,globals=None,locals=None,fromlist=(),level=0):
        result=original_import(name,globals,locals,fromlist,level)
        if level==0 and name==TARGET and hasattr(sys.modules[TARGET],'parent'):attach(sys.modules[TARGET])
        return result
    try:
        with patch.object(builtins,'__import__',on_import):
            if TARGET in sys.modules:attach(sys.modules[TARGET])
            yield
    finally:
        if installed:
            mod,old,new=installed[0]
            check(mod.parent is new,'Different active fixed-control input adapter')
            mod.parent=old
