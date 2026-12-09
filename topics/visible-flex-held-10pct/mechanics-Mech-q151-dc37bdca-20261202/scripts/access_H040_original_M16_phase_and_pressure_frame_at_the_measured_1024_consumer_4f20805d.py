"""Restore the original 2403-coordinate phase frame at the measured 512-to-1024 handoff."""
import builtins
from contextlib import contextmanager, ExitStack
from hashlib import sha256
import inspect
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch
from zipfile import ZipFile

import recover_H040_soft_free270_original_twelve_phase_columns_from_the_preserved_M16_parent_4f20805d as phase
import observe_H040_existing_uniform_material_stages_at_the_original_scalar_cursor_4f20805d as timer

BASE=Path(__file__).resolve().parents[1]
PARENT='contact_H040_M16_pressure_footprint_correct_4f20805d'
CONSUMER='contact_H040_pressure_2435_source1024_4f20805d'
RADIAL='contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d'
PHASE_DIR='H040_original_M16_phase'
COLUMNS=PHASE_DIR+'/M16_twelve_natural_columns'
RECEIPT='H040_original_M16_phase_and_pressure_frame_delivery.json'
PRESSURE_SHA='1e6ede2c1bca5444bf7cfeb6721dfc4bdcd65bc0234768690ec1e96f133df324'
CONSUMER_SHA='89d146609de969aa99dc5ee8e1b6dbf55f77b66af23b52c4088d6cf9863767b5'
PRESSURE_REQUEST='743fda60a145b0da104f68ecaff6651a1cc978a5eb2238fdbec179f83605e92b'
PHASE_RECEIPT='results/runs/47335814193/extension-1-contact-H040-soft-free-out270-M16-actual-G3-to-enriched-G5/'
PRESSURE_RECORD='results/runs/47373033905/extension-1-contact-H040-soft-free270-M16-real-phases-two-local-pressure-patches/output/same_state.json'
SOURCE={
    'manifest':(phase.FIXED,PHASE_RECEIPT+'run.json',5942,'81017d265c366bc2af7b2dbf0f014093890e4eb725faffa41d7af53bf598a0e0'),
    'terminal':(phase.FIXED,PHASE_RECEIPT+'output/field/terminal.json',29270,'f2efcef43dca6148e63436c8317166559f458e0c972a0a70131105a15a95f026'),
    'request':(phase.FIXED,'parameters/contact_H040_soft_free_out270_K24_M16_actual_G3_material_G5_4f20805d.json',6729,
               '1c8c82cb4b017f7318a6489c202af6c5a4fcd250b003849dec64423d894ee9d9'),
    'embedding':('90b5e135a9c21034225f5b98242eecb8d32b7ff3',PRESSURE_RECORD,11678,
                 '0cc4261ff6304849b9010fdacddc86fd4c6d4d225e7ec5d07fb11a50c18582a4')}
for key,(filename,size,h) in phase.DOCUMENTS.items():
    SOURCE[key]=(phase.FIXED,phase.ORIGINAL+filename,size,h)


def check(ok,message):
    if not ok:raise ValueError(message)


def digest(body):
    return sha256(body).hexdigest()


def fixed(row):
    commit,name,size,h=row
    path=BASE/name
    if path.is_file() and path.stat().st_size==size:
        data=path.read_bytes()
        if digest(data)==h:return data
    if subprocess.run(['git','cat-file','-e',commit+'^{commit}'],cwd=BASE,
                      stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
        subprocess.run(['git','fetch','--no-write-fetch-head','--no-tags','--depth=1','--filter=blob:none',
                        'origin',commit],cwd=BASE,check=True)
    root=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],cwd=BASE,text=True).strip())
    data=subprocess.check_output(['git','show',commit+':'+path.relative_to(root).as_posix()],cwd=BASE)
    check(len(data)==size and digest(data)==h,'Different fixed historical source '+name)
    return data


def atomic(path,body):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.writing')
    tmp.write_bytes(body)
    tmp.replace(path)


class Delivery:
    def __init__(self,a,registration,previous):
        self.a,self.registration,self.previous=a,registration,previous

    def source_rows(self,q,plan_sha):
        check(plan_sha==PRESSURE_REQUEST and q['artifact_id']==15858871922,'Different original pressure registration')
        self.rows={k:fixed(row) for k,row in SOURCE.items()}
        self.docs={k:json.loads(body) for k,body in self.rows.items()}
        run,req,t,same,ph,embedding=(self.docs[k] for k in ('manifest','request','terminal','same_field','phase_frame','embedding'))
        check((run['run_id'],run['case'],run['source_sha'],run['script_sha256'],run['solver_step'])==
              (q['run'],q['case'],q['source_sha'],q['producer_sha256'],'success') and
              SOURCE['manifest'][3]==q['receipt_sha256'] and SOURCE['request'][3]==q['producer_plan_sha256'] and
              run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==q['producer_plan_sha256'] and
              all(run['outputs'][name]==dict(bytes=SOURCE[k][2],sha256=SOURCE[k][3]) for name,k in
                  [('field/terminal.json','terminal'),('same_field.json','same_field'),('phase_frame.json','phase_frame')]),
              'Different registered phase producer, manifest or retained documents')
        check(t['stage']=='complete' and t['origin']==same['origin']==req['partial'] and
              run['outputs']['field/'+t['endpoint']]['sha256']==q['endpoint_sha256']==t['endpoint_sha256'] and
              [t['final'][k] for k in ('x_sha256','d_sha256')]==[q['x_sha256'],q['d_sha256']] and
              t['face']['grid']==[48,512] and t['full_allowed']==2399 and
              embedding['origin']==q and embedding['original']==t['final'] and
              embedding['potential_reused_exact_shell_gradient'] is True and
              all(embedding['natural_metric']['original_'+k]==ph[k] for k in ('A','W','H0')),
              'Different measured original phase endpoint or its pressure embedding')
        return dict(terminal=t,source_model=same['model'],partial=req['partial'])

    def phase_frame(self,old,bulk,frame,guard):
        arrays=self.docs['phase_frame']['arrays']
        names=[COLUMNS+'/phase_frame.json']+[COLUMNS+'/'+arrays[k]['path'] for k in sorted(arrays)]
        prior=self.previous['outer_source'].get('M16_pressure_frame')
        if prior is not None:
            check(prior['frame_verified'] and [v[0] for v in prior['preserved_phase_members']]==names,
                  'Different retained M16 column inventory')
            with ZipFile(self.a.grid_dir/'continued_space.zip') as z:
                for name,size,h in prior['preserved_phase_members']:
                    data=z.read(name)
                    check(len(data)==size<5000000 and digest(data)==h,'Different retained original phase member')
                    atomic(self.a.out/name,data)
        A,W,H,self.proof=phase.recover_phase(self.rows,old,bulk,frame,self.a.out/PHASE_DIR,guard)
        self.parts=[]
        for name in names:
            data=(self.a.out/name).read_bytes()
            self.parts.append([name,len(data),digest(data)])
        return A,W,H

    def dispatch(self,fn,ctrl,high,q,contract,guard,make,face,physical,owner,folder,metric):
        path=Path(fn.__code__.co_filename).resolve()
        check(fn.__qualname__=='run.<locals>.dispatch' and path==(BASE/'scripts'/(CONSUMER+'.py')).resolve()
              and digest(path.read_bytes())==CONSUMER_SHA and high.name=='g5t512',
              'Different live successor of the original pressure-frame constructor')
        source=inspect.getclosurevars(fn).nonlocals
        t,x,d,g=(source[k] for k in ('t','x','d','fields'))
        check(source['p']['model_contract']==contract and ctrl.operator_identity==t['operator'] and
              [physical.raw(v) for v in (ctrl.A,ctrl.W,ctrl.shell._reference)]==[contract[k] for k in ('A','W','H0')] and
              [physical.raw(x),physical.raw(d)]==[t['final']['x_sha256'],t['final']['d_sha256']] and
              len(g)==5 and all(physical.raw(v)==t['gradient_arrays'][key]['raw_sha256'] for key,v in g.items()) and
              self.docs['embedding']['initial']['operator_identity']==ctrl.operator_identity and
              all(metric['original_'+k]==self.docs['phase_frame'][k] for k in ('A','W','H0')),
              'Different measured 512-point field or physical frame')
        proof=dict(request=self.registration['request'],frame_verified=True,phase=self.proof,
            historical_documents=SOURCE,historical_phase_endpoint=q['endpoint_sha256'],historical_phase_x_d=[q['x_sha256'],q['d_sha256']],
            historical_phase_endpoint_arrays_opened=False,historical_phase_force_arrays_opened=False,
            preserved_phase_members=self.parts,pressure_bank_owner=owner,pressure_frame=contract,
            pressure_operator=ctrl.operator_identity,pressure_512_state=[physical.raw(x),physical.raw(d)],
            pressure_512_forces={k:physical.raw(v) for k,v in g.items()},new_equilibria_during_delivery=0,
            old_current_field_material_integrations=0)
        body=json.dumps(proof,sort_keys=True,separators=(',',':'),allow_nan=False).encode()+b'\n'
        atomic(self.a.out/RECEIPT,body)
        # This exact receiver binds its own archived 512-point x, d, potential and forces.
        # Its obsolete embedded and seed arguments have no consumers.
        return fn(folder/'field',ctrl,high,None,None,q,contract,guard,make,face,[(3,512,16),(5,256,32)])

def prepare_run(mod,delivery):
    path=Path(mod.__file__).resolve()
    check(path==(BASE/'scripts'/(PARENT+'.py')).resolve() and digest(path.read_bytes())==PRESSURE_SHA,
          'Different original pressure-frame implementation')
    source=inspect.getsource(mod.run)
    def splice(start,end,replacement):
        nonlocal source
        check(source.count(start)==source.count(end)==1,'Different signed M16 source boundary')
        a=source.index(start);b=source.index(end,a)
        source=source[:a]+replacement+source[b:]
    splice("    data=measured(q,a.grid_dir/'phase')","    ancestor=read_partial",
           "    check(not a.read_parent_only,'Expected the registered pressure-frame consumer')\n"
           "    data=delivery.source_rows(q,a.plan_sha256)\n")
    splice("    x,d,f,t,gs=","    reg=json.loads","    t=data['terminal']\n")
    splice("        A0,W0,H0=original_frame(","        centers=[",
           "        A0,W0,H0=delivery.phase_frame(old,bulk,ancestor['frame'],guard)\n"
           "        fcp=Contact(bulk,96,3072,10.);theta=float(np.deg2rad(270.))\n"
           "        fingers=t['hand']['fingers']\n")
    splice("        shell=augmented_shell(bulk,foot);","W=np.block([[W0,mats['top']]",
           "        shell=augmented_shell(bulk,foot);cp=augmented_contact(fcp,shell,foot)\n"
           "        owner=dict(origin=q['endpoint_sha256'],x=q['x_sha256'],d=q['d_sha256'],plan=a.plan_sha256,"
           "patches=foot.patches,source='g5t512')\n"
           "        def missing():raise ValueError('Missing actual 512-point reference or material bank')\n"
           "        saved(a.out/'screen',owner,missing)\n"
           "        mats,metric=saved(a.out/'reference',owner,missing)\n        n=bulk.size;")
    splice("            total=np.r_[gs['shell_gradient']","        finally:high.stream.close()",
           "            delivery.dispatch(stationary_field,ctrl,high,q,contract,guard,rule,t['face'],"
           "physical,owner,a.out,metric)\n            return 0\n")
    env=dict(mod.run.__globals__,delivery=delivery,physical=mod)
    exec(compile(source,str(path)+'::measured_pressure_frame_handoff','exec'),env)
    return env['run']


@contextmanager
def at_pressure_consumer(a,registration,previous,started):
    for module,key in [(phase,'phase_helper'),(timer,'timing_observer')]:
        path=Path(module.__file__).resolve()
        check(registration[key]==[path.relative_to(BASE).as_posix(),digest(path.read_bytes())],
              'Different measured M16 source or timing observer')
    delivery=Delivery(a,registration,previous)
    previous_import=builtins.__import__
    seen=set()
    with ExitStack() as stack:
        def install(name,module):
            if name in seen:return
            if name==PARENT and hasattr(module,'run'):
                seen.add(name)
                stack.enter_context(patch.object(module,'run',prepare_run(module,delivery)))
            elif name==RADIAL and hasattr(module,'radial'):
                seen.add(name)
                stack.enter_context(timer.observe_uniform_material(module,a.out,started))
        def hooked(name,globals=None,locals=None,fromlist=(),level=0):
            result=previous_import(name,globals,locals,fromlist,level)
            if level==0 and name in (PARENT,RADIAL):install(name,sys.modules[name])
            return result
        stack.enter_context(patch.object(builtins,'__import__',hooked))
        for name in (PARENT,RADIAL):
            if name in sys.modules:install(name,sys.modules[name])
        yield
