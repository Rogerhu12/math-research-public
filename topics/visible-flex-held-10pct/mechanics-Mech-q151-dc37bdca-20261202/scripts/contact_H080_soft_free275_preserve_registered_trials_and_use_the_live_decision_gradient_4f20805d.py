"""Resume the signed free-275 candidates with their material owner and the live total decision gradient."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-free275-original-material-owner-live-gradient-v1'
ORIGIN = 'H080_free275_original_material_owner_and_live_gradient_origin.json'
STOP = 'failure_neighbor.json'
AUDIT = 'peak_field/material_identity_restart'
READER = 'scripts/read_H080_soft_free275_preserved_trials_and_live_decision_gradient_4f20805d.py'
LEGACY = ['scripts/contact_H080_soft_free_neighbour_control_from_the_source_checked_3023_field_4f20805d.py',
          '2d16026663cf343eb88b81f3fd59ac8bedd7e1a2a5dd4f3a5ee75fe6e7afe74b']
LEGACY_PLAN = ['parameters/contact_H080_soft_free_loading275_from_the_3023_field_after_the_388_material_source_check_4f20805d.json',
               'b5e86d793c4a4b77135a9a8b0ccfe6e658869bac6da817ae9748ac3a934dacbd']
OLD_READER = ['scripts/read_H080_soft_free_neighbour_fields_and_current_material_trials_from_the_source_checked_270_field_4f20805d.py',
              '55e67135a81a932f789f2d9945abf26c97d336ce301909d64051d0b6ff639b01']
SHARED = ['scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py',
          'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e']
KERNEL = ['scripts/contact_parent_stream_rule_4f20805d.py',
          '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
RESTORE = ['scripts/contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d.py',
           '343c58985ea2511c843e3e77e2fe8f77e38931a83f8726e261b44f8573de647d']
SOURCES = [LEGACY, OLD_READER, SHARED, KERNEL, RESTORE,
 ['scripts/contact_H080_soft_free270_two_measured_membrane_windows_4f20805d.py',
  'df097e8a6264d5dba89fbdab14dbe063990cbb4860428dd19d5e0fe39d663bef'],
 ['scripts/contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d.py',
  'aa27491419036ac108b9ab7aa0d1d89502f4e8a5003a3ca54f056ae283657657']]
REFERENCE = ['results/runs/48172032814/extension-1-read-H080-soft-free275-after-the-491-shared-trial-continuation/output/actual_H080_soft_free_275_current_field_sources_and_trial_progress.json',
             'd418c706c412fc405e26ca127bb4d7ae4d01a842a014d432a2e5c22f5f6639ed']
KEYS = ('helper','progress_parent','d','operator','g','energy_Nmm','W','source','search')
NUMERIC = dict(minutes=270.,tile_rings=2,kernel_cache_mib=14000.)
DISPATCH = {'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
 'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path, value):
    data=encoded(value)
    check(len(data)<100000,'Oversized restart diagnostic')
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.tmp')
    temporary.write_bytes(data)
    temporary.replace(path)


def source(ref):
    check(isinstance(ref,list) and len(ref)==2 and isinstance(ref[0],str),'Missing signed source')
    path=Path(ref[0])
    check(not path.is_absolute() and '..' not in path.parts,'Invalid signed source path')
    file=BASE/path
    check(digest(file)==ref[1],'Different signed source '+ref[0])
    return file


def signed(ref):
    return json.loads(source(ref).read_bytes())


def imported(ref):
    file=source(ref)
    module=importlib.import_module(file.stem)
    check(Path(module.__file__).resolve()==file.resolve(),'Different imported implementation')
    return module


def own_entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def arguments(ref):
    return ['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
            '--grid-dir','{grid}','--out','{out}','--minutes','270','--tile-rings','2',
            '--kernel-cache-mib','14000']


def read_plan(ref):
    q=signed(ref)
    check(q['schema']==SCHEMA and q['entry']==own_entry() and q['reader']==READER and
          q['legacy_plan']==LEGACY_PLAN and q['reference_readback']==REFERENCE and
          q['numeric_options']==NUMERIC,'Different free-275 continuation contract')
    for item in SOURCES:
        source(item)
    p=signed(LEGACY_PLAN)
    check(p['target_degree']==275,'Different original neighboring angle')
    for key in ('received','continued','previous_producer_plan','previous_producer_job'):
        check(q.get(key),'Unbound free-275 continuation input: '+key)
    return q


def expected_origin(ref):
    q=read_plan(ref)
    return dict(schema=SCHEMA,entry=q['entry'],request=ref,legacy_worker=LEGACY,legacy_plan=LEGACY_PLAN,
                reference_readback=REFERENCE,received=q['received'],continued=q['continued'],
                previous_producer_plan=q['previous_producer_plan'],previous_producer_job=q['previous_producer_job'],
                sources=SOURCES,numeric_options=NUMERIC,
                method='Original candidates and material identity; live total gradient for original Armijo.')


def execution():
    return dict(run_id=int(os.environ['GITHUB_RUN_ID']),source_commit=os.environ['GITHUB_SHA'],
                attempt=int(os.environ.get('GITHUB_RUN_ATTEMPT','1')),case=os.environ['CASE'])


def verify_origin(mark, ref, job, arc):
    check(mark['registration']==expected_origin(ref) and job['script']==HERE.name and
          job['args']==arguments(ref),'Different actual free-275 producer')
    e=mark['execution']
    check([e['run_id'],e['source_commit'],e['case']]==[arc['run_id'],arc['source_commit'],job['name']] and
          arc['archive_name']=='q151-extension-'+str(e['run_id'])+'-'+str(e['attempt'])+'-'+e['case'],
          'Different actual free-275 execution')


def previous(q):
    pri=signed(q['received'])
    rec=signed(q['continued'])
    job=signed(q['previous_producer_job'])
    plan=signed(q['previous_producer_plan'])
    arc=pri['archive']
    check(pri['degree']==275 and pri['current'] and pri['job']==job and pri['case']==job['name'] and
          pri['source_sha']==arc['source_commit'] and int(pri['run_id'])==arc['run_id'] and
          [rec[k] for k in ('run','source_sha','case','producer_solver_step','artifact_id','zip_bytes','zip_sha256')]==
          [arc['run_id'],arc['source_commit'],job['name'],pri['solver_step'],arc['archive_id'],arc['archive_bytes'],arc['archive_sha256']] and
          rec['receipt_path']==q['received'][0] and rec['receipt_sha256']==q['received'][1],
          'Different actual prior readback or recovery archive')
    check(job['args'][:4]==['--plan','{task}/'+q['previous_producer_plan'][0],
                           '--plan-sha256',q['previous_producer_plan'][1]],
          'Different actual prior physical request')
    if pri['script_sha256']==LEGACY[1]:
        check(job['script']==Path(LEGACY[0]).name and q['previous_producer_plan']==LEGACY_PLAN,
              'Different original free-275 producer')
        old=signed(REFERENCE)
        check(pri['current']==old['current'] and pri['current_joint_trial_group']==old['current_joint_trial_group'],
              'The original stopped run did not retain the registered 768-tile group')
        check(all(pri['outputs'].get(k)==v for k,v in old['outputs'].items()),
              'Missing original received material member')
    else:
        check(pri['script_sha256']==own_entry()[1] and plan['entry']==own_entry(),
              'Unknown actual free-275 producer')
        evidence=pri['material_identity_replay']
        verify_origin(evidence['origin'],q['previous_producer_plan'],job,arc)
        check(evidence['source_provenance_verified'] and evidence['prior_work_preserved'],
              'Prior continuation did not preserve its registered work')
    row=pri['current_joint_trial_group']
    if row is None:
        check(pri['script_sha256']==own_entry()[1],
              'Missing unresolved original candidate group')
        return pri,rec,None
    check(row['parent']==pri['current']['point'] and row['trial_count'] in (3,5) and
          row['trial_parents'] in ([-1,-1,-1],[-1,-1,-1,0,0]) and
          row['primary_rule']=='g5t4096' and row['search_rule']=='g5t512',
          'Different original candidate group')
    if row.get('cursor'):
        check(row['total']==4436 and row['material_rows_per_tile']==2 and type(row['done']) is int and
              0<=row['done']<=4436 and
              len(row['trial_x_sha256'])==len(row['trial_travel_sha256'])==row['trial_count'],
              'Different registered material cursor')
    else:
        check(row['done'] is None and row['total'] is None and row['remaining'] is None,
              'Different absent original material cursor')
    return pri,rec,row


def member(path, ref, root):
    name,size,sig=ref[:3]
    check(path.resolve()==(root/name).resolve() and path.stat().st_size==size and digest(path)==sig,
          'Different retained numerical member '+name)


def ref_for(path, root):
    return [path.relative_to(root).as_posix(),path.stat().st_size,digest(path)]


class Replay:
    def __init__(self,a,ref):
        self.a,self.ref=a,ref
        self.q=read_plan(ref)
        self.prior,self.restore,self.row=previous(self.q)
        self.point=self.prior['current']['point']
        self.audit=a.out/AUDIT/self.q['received'][1]
        self.selected=None
        self.saved=None
        self.live=None
        self.trial_results=None
        self.marker=dict(registration=expected_origin(ref),execution=execution(),
                         audit=self.audit.relative_to(a.out).as_posix())
        save(a.out/ORIGIN,self.marker)

    def restored_producer(self,rr,p,a):
        check(rr==self.prior and p['plan_path']==LEGACY_PLAN[0] and a.plan_sha256==LEGACY_PLAN[1] and
              a.resume.resolve()==(BASE/self.q['continued'][0]).resolve() and a.resume_sha256==self.q['continued'][1],
              'Different actual recovery producer or original physical request')

    def group(self,folder,key,x,d,state,unpack,packed,raw):
        import numpy as np
        group=folder/('joint_trials_'+key['progress_parent'])
        if self.row is None or not self.row.get('cursor') or key['progress_parent']!=self.point[0]:
            return key,group
        bank=group/'candidates.npz'
        member(bank,self.row['candidates'],self.a.out)
        with np.load(bank,allow_pickle=False) as z:
            meta=json.loads(z['metadata'].item())
        saved=meta['identity']
        changed=[k for k in sorted(set(saved)|set(key)) if saved.get(k)!=key.get(k)]
        exact_keys=set(saved)==set(key)==set(KEYS)
        permitted=exact_keys and all(saved[k]==key[k] for k in KEYS if k!='g')
        comparison=dict(registration=self.marker['registration'],bank=self.row['candidates'],
            saved=saved,live=key,changed_keys=changed,exact_original_keys=exact_keys,
            non_gradient_fields_equal=permitted,material_owner='saved candidate identity',
            decision_gradient='live total projected gradient',
            status='identity_checked' if permitted else 'identity_mismatch')
        save(self.audit/'comparison.json',comparison)
        check(permitted,'Different material-candidate checkpoint identity')
        data,meta=unpack(bank,saved)
        check(meta['payload']==self.row['payload'] and set(data)=={'vectors','parents'} and
              data['parents'].tolist()==self.row['trial_parents'] and data['vectors'].shape==(self.row['trial_count'],3023) and
              np.isfinite(data['vectors']).all() and
              [raw(x),raw(d)]==self.point==[saved['progress_parent'],saved['d']] and
              saved['g']==self.row['projected_gradient_sha256'] and
              saved['energy_Nmm']==self.row['energy_Nmm'] and saved['W']==self.prior['frame']['W'] and
              saved['helper']==SHARED[1] and saved['source']=='g5t4096' and saved['search']=='g5t512' and
              raw(state[1])==key['g'] and state[1].shape==(3023,) and np.isfinite(state[1]).all() and
              (state[2]['x_sha256'],state[2]['d_sha256'],state[2]['operator_identity'],state[2]['source_rule'])==
              (*self.point,key['operator'],'g5t4096'),
              'Different retained candidates or live decision field')
        self.selected,self.saved,self.live=group,saved,dict(key)
        packed(self.audit/'live_gradient.npz',dict(registration=self.marker['registration'],live=key),
               dict(gradient=state[1]),field=state[2],energy_Nmm=float(state[0]))
        comparison.update(status='candidate_payload_verified',live_gradient=ref_for(self.audit/'live_gradient.npz',self.a.out))
        save(self.audit/'comparison.json',comparison)
        return saved,group

    def points(self,group,key,points,high,unpack,raw):
        import numpy as np
        if group!=self.selected:
            return
        got=[[raw(x),raw(d)] for x,d in points]
        expected=list(map(list,zip(self.row['trial_x_sha256'],self.row['trial_travel_sha256'])))
        doc=dict(registration=self.marker['registration'],bank=self.row['candidates'],points=got,
                 expected=expected,trial_count=self.row['trial_count'],all_registered_points_equal=got==expected,material_cursor=self.row['cursor'],
                 cursor_verified=False,done=None)
        save(self.audit/'points.json',doc)
        check(got==expected and key==self.saved,'Different actual registered material candidate coordinates')
        path=group/'actual_tiles.npz'
        member(path,self.row['cursor'],self.a.out)
        with np.load(path,allow_pickle=False) as z:
            m=json.loads(z['metadata'].item())
        ident=m['identity']
        check(ident==dict(group=self.saved,source=high.stream.rule,state_sha256=self.row['trial_x_sha256'],
                         scalar=KERNEL[1],schedule_length=len(high.stream.schedule),
                         material_rows_per_tile=len(high.stream.schedule[0][2])) and
              len(high.stream.schedule)==4436 and len(high.stream.schedule[0][2])==2 and
              m['done']==self.row['done'] and m['payload']==self.row['accumulator_sha256'],
              'Different original material owner, source or saved cursor')
        data,m=unpack(path,ident)
        check(set(data)=={'U','G','area','lo','hi','valid'} and data['U'].shape==(self.row['trial_count'],2) and
              data['G'].shape==(self.row['trial_count'],3027) and data['area'].shape==data['valid'].shape==(self.row['trial_count'],) and
              data['lo'].shape==data['hi'].shape==(self.row['trial_count'],3) and data['valid'].dtype==np.bool_,
              'Different original material accumulator arrays')
        doc.update(cursor_verified=True,done=m['done'],total=4436,payload=m['payload'])
        save(self.audit/'points.json',doc)

    def measured(self,group,key,points,values,info,packed,raw):
        import numpy as np
        if group!=self.selected:
            return
        valid=[i for i,v in enumerate(values) if v is not None]
        gradients=np.stack([values[i][1] for i in valid]) if valid else np.empty((0,3023))
        energies=np.array([values[i][0] for i in valid],dtype=float)
        fields={str(i):values[i][2] for i in valid}
        packed(self.audit/'completed_trials.npz',
               dict(registration=self.marker['registration'],material_owner=key,points=[[raw(x),raw(d)] for x,d in points]),
               dict(indices=np.array(valid,dtype=np.int64),gradients=gradients,energies=energies),
               fields=fields,source_progress=info)
        self.trial_results=ref_for(self.audit/'completed_trials.npz',self.a.out)

    def decision(self,group,key,x,d,state,j,parent,v,point,candidate,slope,accepted,raw):
        if group!=self.selected:
            return
        save(self.audit/('decision_'+str(j)+'.json'),
             dict(registration=self.marker['registration'],candidate=j,parent=int(parent),
                  base=[raw(x),raw(d)],point=[raw(point[0]),raw(point[1])],
                  base_gradient=raw(state[1]),trial_gradient=raw(candidate[1]),
                  parent_Nmm=float(state[0]),trial_Nmm=float(candidate[0]),slope_Nmm=float(slope),
                  accepted=bool(accepted),material_owner=key,live_root=self.live,
                  completed_trials=self.trial_results))

    def search_source(self,body):
        edits=[
          ("                group=folder/('joint_trials_'+key['progress_parent'])",
           "                key,group=material_restart.group(folder,key,x,d,state,unpack,packed,raw)"),
          ("                valid,info=shells(high,[a for a,b in points],key,group/'actual_tiles.npz',limit)",
           "                material_restart.points(group,key,points,high,unpack,raw)\n"
           "                valid,info=shells(high,[a for a,b in points],key,group/'actual_tiles.npz',limit)"),
          ("                values=[ctrl.read(high,a,b) if ok else None for (a,b),ok in zip(points,valid)]",
           "                values=[ctrl.read(high,a,b) if ok else None for (a,b),ok in zip(points,valid)]\n"
           "                material_restart.measured(group,key,points,values,info,packed,raw)"),
          ("                    event(dict(kind='joint_true_Armijo'",
           "                    material_restart.decision(group,key,x,d,state,j,parent,v,points[j],candidate,slope,accepted,raw)\n"
           "                    event(dict(kind='joint_true_Armijo'")
        ]
        for before,after in edits:
            check(body.count(before)==1,'Different original candidate search anchor')
            body=body.replace(before,after)
        return body

    def translator(self,legacy):
        original=legacy.TRANSLATE
        def translated(fn,edits,**scope):
            edits=list(edits)
            if fn is legacy.parent.SOLVER:
                edits += [
                  ("return bind(fn,inspect.getsource(fn),[",
                   "return bind(fn,material_restart.search_source(inspect.getsource(fn)),["),
                  ("],correct_measured_space=inner)",
                   "],correct_measured_space=inner,material_restart=material_restart)")
                ]
                scope['material_restart']=self
            elif fn.__name__=='restore' and Path(inspect.getsourcefile(fn)).resolve()==source(RESTORE).resolve():
                before=("        check(rr['script_sha256']==digest(HERE) and rr['job']['args'][:4]==['--plan','{task}/'+p['plan_path'],\n"
                        "              '--plan-sha256',a.plan_sha256],'Different peak correction producer')")
                edits.append((before,"        verified_restore_producer(rr,p,a)"))
                scope['verified_restore_producer']=self.restored_producer
            return original(fn,edits,**scope)
        return translated

    def run(self):
        legacy=imported(LEGACY)
        child=copy(self.a)
        child.plan=BASE/LEGACY_PLAN[0]
        child.plan_sha256=LEGACY_PLAN[1]
        child.resume=BASE/self.q['continued'][0]
        child.resume_sha256=self.q['continued'][1]
        check(all(getattr(child,k)==v for k,v in NUMERIC.items()),'Different forwarded numerical options')
        with patch.object(legacy,'TRANSLATE',self.translator(legacy)):
            return legacy.run(child)


if __name__=='__main__':
    if any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
        env=dict(os.environ,**DISPATCH)
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],env)
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=2)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        ref=[args.plan.resolve().relative_to(BASE).as_posix(),args.plan_sha256]
        raise SystemExit(Replay(args,ref).run())
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
