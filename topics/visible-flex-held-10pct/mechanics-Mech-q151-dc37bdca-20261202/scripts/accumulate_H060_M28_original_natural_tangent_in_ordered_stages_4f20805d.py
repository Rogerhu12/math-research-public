"""Continue the original M28 natural tangent in complete two-meridian batches."""
import argparse
from hashlib import sha256
import inspect
from io import BytesIO
import json
import os
from pathlib import Path
import resource
import shutil
import sys
import tempfile
import time
import traceback
from types import FunctionType
from zipfile import ZipFile

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
SCHEMA = 'q151-H060-M28-natural-tangent-ordered-checkpoint-v1'
ORIGIN = 'H060_original_natural_tangent_stage_origin.json'
INDEX = 'natural_M28/ordered_checkpoint.json'
ACTUAL = 'actual_H060_original_ordered_natural_tangent_checkpoint.json'
READ_SCHEMA = 'q151-H060-M28-natural-tangent-checkpoint-readback-v1'
MOBILE = ['scripts/contact_H060_F51_mobile_field_in_the_measured_six_pose_rows_4f20805d.py',
          'afa8bfb617a427c22063792e0adc435882f4398bd14a33018be1af08dae41bfa']
MOBILE_PLAN = ['parameters/contact_H060_F51_move_the_545_field_in_all_4221_allowed_coordinates_4f20805d.json',
               'd445e1337d77caf760ef24c80b57a27b8328d23fc6730a6683353364707f666b']
TANGENT = 'd80ad3365395132d09642b981209a03c9f2a77c749b632358c6f3b2d8ab2422f'
FREE = 'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd'
SHAPE = (4119, 4119)
ROWS = 128


def note(start, phase, **values):
    usage = resource.getrusage(resource.RUSAGE_SELF)
    rss = None
    for line in Path('/proc/self/status').read_text().splitlines():
        if line.startswith('VmRSS:'):
            rss = int(line.split()[1])
            break
    print(json.dumps(dict(phase=phase, elapsed_s=time.monotonic()-start,
                          rss_KiB=rss, peak_rss_KiB=usage.ru_maxrss, **values),
                     separators=(',', ':'), allow_nan=False), flush=True)


def raw(v):
    import numpy as np
    return sha256(memoryview(np.ascontiguousarray(v)).cast('B')).hexdigest()


def request(ref):
    q = io.doc(ref)
    io.require(q['schema'] == SCHEMA and q['entry'] == [str(HERE.relative_to(io.BASE)), io.digest(HERE)] and
               q['mobile_entry'] == MOBILE and q['mobile_plan'] == MOBILE_PLAN and
               q['soft_minutes'] == 20 and q['tangent_sha256'] == TANGENT and q['free_shell_sha256'] == FREE,
               'Different registered natural-tangent stage')
    return q


def producer(ref, run, source, attempt):
    q = request(ref)
    path = Path(ref[0])
    name = path.with_name(path.stem+'_job.json')
    job = json.loads((io.BASE/name).read_bytes())
    args = ['--plan', '{task}/'+ref[0], '--plan-sha256', ref[1], '--cache', '{cache}',
            '--grid-dir', '{grid}', '--out', '{out}', '--minutes', '20']
    io.require(job['script'] == HERE.name and job['args'] == args, 'Different staged calculation job')
    return dict(schema=SCHEMA, entry=q['entry'], request=ref, job=[str(name),io.digest(io.BASE/name)],
                case=job['name'], run_id=int(run), source_commit=source, run_attempt=int(attempt),
                soft_minutes=20, mobile_entry=MOBILE, mobile_plan=MOBILE_PLAN)


def identity(v):
    return dict(shape=list(v.shape), dtype=v.dtype.str, raw=raw(v))


def matrix_rows(out, kind, done, value):
    import numpy as np
    io.require(value.shape == SHAPE and value.dtype.str == '<f8', 'Different natural matrix dimensions')
    folder = out/'natural_M28'/('%s_%03d'%(kind,done))
    folder.mkdir(parents=True,exist_ok=True)
    rows = []
    for i in range(0,SHAPE[0],ROWS):
        part = np.ascontiguousarray(value[i:i+ROWS])
        io.require(np.isfinite(part).all(), 'Nonfinite natural matrix rows')
        path = folder/('%03d.npz'%(i//ROWS))
        buf = BytesIO()
        np.savez(buf,values=part)
        data = buf.getvalue()
        io.require(len(data)<5000000,'Oversized natural tangent checkpoint member')
        io.write(path,data)
        rows.append(dict(member=[path.relative_to(out).as_posix(),len(data),sha256(data).hexdigest()],
                         first=i,count=len(part),raw=raw(part)))
    return dict(kind=kind,done=done,shape=list(SHAPE),dtype='<f8',raw=raw(value),parts=rows)


def checked_matrix(pack, row, kind, done):
    import numpy as np
    io.require(row['kind']==kind and row['done']==done and row['shape']==list(SHAPE) and
               row['dtype']=='<f8' and len(row['parts'])==(SHAPE[0]+ROWS-1)//ROWS,
               'Different checkpoint shape or row schedule')
    value = np.empty(SHAPE,dtype='<f8')
    for j,r in enumerate(row['parts']):
        i=j*ROWS
        n=min(ROWS,SHAPE[0]-i)
        name='natural_M28/%s_%03d/%03d.npz'%(kind,done,j)
        ref=r['member']
        io.require(ref[0]==name and r['first']==i and r['count']==n and 0<ref[1]<5000000,
                   'Different matrix row member or offset')
        data=io.signed_member(pack,ref)
        with np.load(BytesIO(data),allow_pickle=False) as bank:
            io.require(bank.files==['values'],'Unexpected natural row payload')
            part=bank['values']
            io.require(part.shape==(n,SHAPE[1]) and part.dtype.str=='<f8' and
                       np.isfinite(part).all() and raw(part)==r['raw'],'Different natural row payload')
            value[i:i+n]=part
    io.require(raw(value)==row['raw'],'Different complete natural tangent matrix')
    return value


def archive_checkpoint(pack, arc, ref, job_ref):
    io.require(len(pack.namelist())==len(set(pack.namelist())),'Duplicate original archive member')
    mark=json.loads(pack.read(ORIGIN))
    expect=producer(ref,arc['run_id'],arc['source_commit'],mark['run_attempt'])
    io.require(mark==expect and job_ref==expect['job'] and
               arc['archive_name']=='q151-extension-%d-%d-%s'%(mark['run_id'],mark['run_attempt'],mark['case']),
               'Different actual checkpoint producer')
    data=pack.read(INDEX)
    io.require(0<len(data)<100000,'Missing small original matrix index')
    idx=json.loads(data)
    io.require(idx['schema']==SCHEMA and idx['producer']==mark and idx['current_field_material_integrations']==0 and
               idx['new_equilibria']==0 and type(idx['done']) is int and
               0<idx['done']<=idx['total'] and idx['complete']==(idx['done']==idx['total']) and
               (idx['final_matrix'] is not None)==idx['complete'],'Invalid committed natural-tangent progress')
    return idx,[INDEX,len(data),sha256(data).hexdigest()]


def restored(p,a,transport):
    old=p['continued']
    if old is None:
        return None,None
    previous=request(old['plan'])
    io.require({k:v for k,v in previous.items() if k!='continued'}==
               {k:v for k,v in p.items() if k!='continued'},'Different natural stage on resume')
    received=io.doc(old['readback'])
    arc=old['archive']
    io.require(received['verified_archive_read'] is True and received['physical_plan']==old['plan'] and
               received['physical_job']==old['job'] and received['archive']==arc and
               received['complete'] is False,'Different verified partial natural checkpoint')
    path,_,_=transport.backup_file(io.spec(arc),a.grid_dir/'downloads')
    with ZipFile(path) as z:
        idx,iref=archive_checkpoint(z,arc,old['plan'],old['job'])
        io.require(iref==received['index'] and idx['done']==received['done'] and
                   idx['accumulator']['raw']==received['accumulator_raw'],'Different resumed matrix index')
        return idx,checked_matrix(z,idx['accumulator'],'sum',idx['done'])


def frozen_sweep(method, holder, seed):
    source=inspect.getsource(method)
    edits=[('    H=np.zeros((len(ind),len(ind)))','    H=take_sum(len(ind))'),
           ('    for first in range(0,len(s.g.q),count):',
            '    start=bind_inputs(s,y,n,gamma,extra,ids,ind,basis,count)\n'
            '    for first in range(count*start,len(s.g.q),count):'),
           ('            H+=A.T@A\n    return (H+H.T)/2',
            '            H+=A.T@A\n'
            '        if finished_batch(H,first//count+1):\n'
            '            return H\n'
            '    return H')]
    for before,after in edits:
        io.require(source.count(before)==1,'Different original meridian accumulator')
        source=source.replace(before,after)
    def take_sum(n):
        import numpy as np
        io.require(n==SHAPE[0],'Different base tangent dimension')
        return np.zeros((n,n)) if seed is None else seed
    env=dict(method.__globals__,take_sum=take_sum,bind_inputs=holder.bind_inputs,
             finished_batch=holder.finished_batch)
    exec(compile(source,str(HERE)+'::ordered_original_tangent','exec'),env)
    return env[method.__name__]


class Stage:
    def __init__(self,a,p,mark,old,start,source,pose_module,summary):
        self.out=a.out
        self.mark=mark
        self.previous=old
        self.owner=source
        self.pose=pose_module
        self.summary=summary
        self.start=start
        self.deadline=start+60*p['soft_minutes']
        self.initial=old['done'] if old is not None else 0
        self.done=self.initial
        self.saved=None

    def bind_inputs(self,s,y,normal,gamma,extra,ids,ind,basis,count):
        # These are the actual inputs used after the original loop boundary.
        arrays={'natural_y':identity(y),'normal':identity(normal),'weights':identity(s.weights),
                'inverse_metric':[identity(v) for v in s.ai],'inverse_det':identity(s.detai),
                'Christoffel':[[identity(v) for v in row] for row in gamma],
                'extra_jets':[identity(v) for v in extra],'extra_indices':list(ids),
                'selected_indices':identity(ind),'B':[identity(v) for v in basis.B],
                'angular':[identity(v) for v in basis.H]}
        self.total=(len(s.g.q)+count-1)//count
        io.require(count==2 and len(s.g.q)==168 and self.total==84,'Different M28 natural meridian schedule')
        self.owner=dict(self.owner,numeric_inputs=arrays,meridians=len(s.g.q),nt=s.g.nt,
                        meridians_per_batch=count,total=self.total,size=s.size,
                        Cm=float(s.Cm),Cb=float(s.Cb))
        if self.previous is not None:
            io.require(self.previous['owner']==self.owner and self.previous['total']==self.total and
                       self.done<self.total,'Different actual natural inputs on checkpoint resume')
        note(self.start,'original batches enter',already_complete=self.done,total=self.total)
        return self.done

    def commit(self,H):
        note(self.start,'checkpoint begin',done=self.done,total=self.total)
        accum=matrix_rows(self.out,'sum',self.done,H)
        final=None
        compare=None
        complete=self.done==self.total
        if complete:
            value=(H+H.T)/2
            final=matrix_rows(self.out,'final',self.done,value)
            compare=self.pose.H0_comparison(value,self.summary)
        data=dict(schema=SCHEMA,producer=self.mark,owner=self.owner,done=self.done,total=self.total,
                  resumed_batches=self.initial,complete=complete,accumulator=accum,final_matrix=final,
                  original_H0_comparison=compare,untouched_545_completed_material_tiles=4436,
                  current_field_material_integrations=0,new_equilibria=0)
        io.save(self.out/INDEX,data)
        prior=self.saved
        self.saved=self.done
        if prior is not None and prior!=self.done:
            shutil.rmtree(self.out/'natural_M28'/('sum_%03d'%prior))
        note(self.start,'checkpoint committed',done=self.done,total=self.total,complete=complete)

    def finished_batch(self,H,done):
        io.require(done==self.done+1,'Changed original accumulation order')
        self.done=done
        now=time.monotonic()
        note(self.start,'original batch complete',done=done,total=self.total)
        stop=done==self.total or now>=self.deadline
        if stop or done%8==0:
            self.commit(H)
        return stop or (self.saved==done and time.monotonic()>=self.deadline)


def run(a):
    start=time.monotonic()
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=request(ref)
    io.require(a.minutes==20,'Different registered stage budget')
    phys=io.doc(MOBILE_PLAN)
    io.FIXED={row['path']:row for row in phys['fixed_sources']}
    io.CACHE=a.grid_dir/'registered_git'
    io.signed(MOBILE)
    old=io.module(phys['original_worker'])
    origin=old.request(phys['original_request'])
    core=old.module(old.CORE)
    FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
    for path in phys['implementations']:
        io.signed(path)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    mark=producer(ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    io.require(mark['case']==os.environ['CASE'],'Different actual stage case')
    io.save(a.out/ORIGIN,mark)
    note(start,'545 input and retained checkpoint enter')
    transport=io.module(phys['transport'])
    previous,acc=restored(p,a,transport)
    arc=phys['archives']['field']
    path,_,_=transport.backup_file(io.spec(arc),a.grid_dir/'downloads')
    freezer=old.module(origin['freezer'])
    manifest=old.signed(origin['frozen_model'])
    driver=old.module(old.DRIVER)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        frozen,upstream=freezer.freeze(Path(temp),manifest)
        sys.path.insert(0,str(frozen))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            stage=old.module(old.STAGE)
            src=io.module(phys['frame_worker'])
            for cls in (FreeShell,Contact,Experiment,Q151Geometry):
                f=Path(sys.modules[cls.__module__].__file__).resolve()
                io.require(f.parent==frozen and io.digest(f)==manifest['source_files_sha256']['scripts/'+f.name],
                           'Different frozen numerical chart '+f.name)
            note(start,'original 545 chart enter')
            results=src.originals(phys,{'field':path},a,old,stage,driver)
            primary,base=results[1],results[4]
            io.require(primary['material']['done']==4436 and base.h==.6 and base.size==4119 and
                       base.s.size==4121 and base.K==24 and base.M==28,'Different completed source or M28 shell')
            note(start,'original 545 chart returned',retained_tiles=4436)
            owner=dict(physical_registration=MOBILE_PLAN,embedded_receipt=phys['current'],
                       field_archive=arc,field_x=primary['retained_x'],field_total=primary['raw_total'],
                       frozen_model=origin['frozen_model'],tangent_sha256=TANGENT,free_shell_sha256=FREE,
                       thickness_mm=base.h,K=base.K,M=base.M)
            del results
            method=FreeShell.reference_stiffness
            tf=method.__globals__['reference_tangent']
            fs=Path(inspect.getsourcefile(method)).resolve()
            ft=Path(inspect.getsourcefile(tf)).resolve()
            io.require(fs.parent==ft.parent==frozen and io.digest(fs)==FREE and io.digest(ft)==TANGENT and
                       base._reference is None,'Different original natural tangent construction')
            holder=Stage(a,p,mark,previous,start,owner,src.pose,io.doc(phys['M28_summary']))
            sweep=frozen_sweep(tf,holder,acc)
            import numpy as np
            sweep(base.s,np.zeros(base.s.size),np.arange(2,base.s.size))
            io.require(holder.saved==holder.done and holder.done>holder.initial,'No new complete meridian batch')
            note(start,'stage normal exit',done=holder.done,total=holder.total)
        finally:
            sys.path.remove(str(frozen))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--minutes',type=float,required=True)
    args=ap.parse_args()
    try:
        run(args)
    except Exception as exc:
        io.save(args.out/'H060_natural_tangent_stage_stop.json',
                dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4500:],
                     current_field_material_integrations=0,new_equilibria=0))
        raise
