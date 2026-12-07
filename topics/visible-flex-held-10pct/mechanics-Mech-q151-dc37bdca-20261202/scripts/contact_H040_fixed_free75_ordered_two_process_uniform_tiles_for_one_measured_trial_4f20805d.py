"""Use two isolated samplers for unfinished fixed-gap H4/75 G5/512 high-rule trials."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
from multiprocessing.connection import Connection
import os
from pathlib import Path
import resource
import signal
import socket
import struct
import sys
import tempfile
import time
from types import MethodType
from unittest.mock import patch

import benchmark_H040_fixed_free75_four_original_material_tiles_after_the_813_tile_cursor_4f20805d as bench
import contact_continue_three_held_fields_from_their_measured_positive_material_trials_4f20805d as prior

BASE=prior.BASE
HERE=Path(__file__).resolve()
ORIGIN='ordered_H040_uniform_source_origin.json'
METRICS='ordered_H040_uniform_source_performance.json'
HEADER=struct.Struct('!qQQ')
INDEX=struct.Struct('!q')


def process_memory(pid):
    """Instantaneous RSS and kernel-reported RSS high-water mark of the live process, in KiB."""
    data={'VmRSS':None,'VmHWM':None}
    try:
        for line in Path('/proc',str(pid),'status').read_text().splitlines():
            key,_,value=line.partition(':')
            if key in data:
                data[key]=int(value.split()[0])
    except (FileNotFoundError,ProcessLookupError):
        pass
    return data


def limit_address_space(cap):
    soft,hard=resource.getrlimit(resource.RLIMIT_AS)
    bound=min(v for v in (cap,soft,hard) if v!=resource.RLIM_INFINITY)
    resource.setrlimit(resource.RLIMIT_AS,(bound,hard))


def packet(index,part,x,np):
    full,bend,g,area,peaks=part
    prior.check(g.shape==x.shape and peaks.shape==(3,2) and g.dtype==peaks.dtype==x.dtype==np.float64,
                'Different one-tile packet layout')
    status=process_memory(os.getpid())
    return (HEADER.pack(index,status['VmRSS'] or 0,status['VmHWM'] or 0)+
            np.asarray([full,bend,area],dtype=x.dtype).tobytes()+g.tobytes()+peaks.tobytes())


def worker(tmp, fd, cap):
    limit_address_space(cap)
    desc=json.loads((tmp/'context.json').read_bytes())
    np=bench.import_context(desc)
    stream,x,one=bench.restore_sampler(tmp,desc,np)
    task=json.loads((tmp/'owner.json').read_bytes())
    qhash=sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
    prior.check(qhash==task['identity']['x'] and stream.size==task['identity']['size']==1830 and
                sha256(stream.u.tobytes()).hexdigest()==task['identity']['u'],'Different trial assigned to process')
    schedule=[[i,ch,int(side),prior_hash(q),prior_hash(w)] for i,(ch,side,q,w) in stream.schedule.items()]
    prior.check(prior_hash_json(schedule)==task['remaining_schedule'],'Different assigned tile geometry')
    with Connection(fd) as link:
        link.send_bytes(prior_hash_json(task).encode('ascii'))
        while True:
            try:
                i,=INDEX.unpack(link.recv_bytes(INDEX.size))
            except EOFError:
                return
            if i<0:
                return
            link.send_bytes(packet(i,one(stream,x,i),x,np))


def prior_hash(a):
    return sha256(a.tobytes(order='C')).hexdigest()


def prior_hash_json(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def read_packet(link,guard,maxbytes):
    deadline=time.monotonic()+120
    while not link.poll(.2):
        guard()
        if time.monotonic()>=deadline:
            raise TimeoutError('Material sampler did not respond')
    return link.recv_bytes(maxbytes)


class Workers:
    def __init__(self):
        self.processes=[]
        self.memory={}

    def start(self,tmp,task,guard):
        cap=min(3*2**30,(bench.memory_headroom()-2**30)//2)
        prior.check(cap>0,'Insufficient memory for isolated samplers')
        for slot in range(2):
            rx,tx=socket.socketpair()
            try:
                tx.set_inheritable(True)
                argv=[sys.executable,str(HERE),'--material-worker',str(tmp),str(tx.fileno()),str(cap)]
                pid=os.posix_spawn(sys.executable,argv,dict(os.environ),setsigdef=(signal.SIGTERM,))
                self.processes.append((pid,Connection(rx.detach())))
            finally:
                tx.close()
                rx.close()
            self.memory[slot]={'sampled_peak_VmRSS_KiB':0,'observed_VmHWM_KiB':0}
        for pid,link in self.processes:
            prior.check(read_packet(link,guard,64)==prior_hash_json(task).encode('ascii'),
                        'Different initialized sampler')
        return cap

    def send(self,slot,i):
        self.processes[slot][1].send_bytes(INDEX.pack(i))

    def receive(self,slot,i,x,guard,np):
        n=len(x)
        size=HEADER.size+(3+n+6)*x.itemsize
        data=read_packet(self.processes[slot][1],guard,size)
        prior.check(len(data)==size,'Incomplete material tile')
        actual,rss,hwm=HEADER.unpack_from(data)
        prior.check(actual==i,'Out-of-order material tile response')
        mem=self.memory[slot]
        mem['sampled_peak_VmRSS_KiB']=max(mem['sampled_peak_VmRSS_KiB'],rss)
        mem['observed_VmHWM_KiB']=max(mem['observed_VmHWM_KiB'],hwm)
        a=np.frombuffer(data,dtype=x.dtype,offset=HEADER.size)
        prior.check(np.isfinite(a).all() and a[2]>0,'Invalid process result for this tile; retry native')
        return float(a[0]),float(a[1]),a[3:3+n],float(a[2]),a[3+n:].reshape(3,2)

    def close(self):
        for _,link in self.processes:
            link.close()
        # This private process pair has no output cursor. Only parent-side atomic writes persist.
        for pid,_ in self.processes:
            try:
                os.kill(pid,signal.SIGTERM)
            except ProcessLookupError:
                pass
        for pid,_ in self.processes:
            os.waitpid(pid,0)


def category(stream,i):
    ch,side,q,_=stream.schedule[i]
    return ch,int(side),bool(stream.foot.support_rows(ch,q,side)),len(q)


def identical(a,b,np):
    def raw(v):
        v=np.asarray(v)
        return v.dtype.str,v.shape,v.tobytes(order='C')
    return [raw(u)==raw(v) for u,v in zip(a,b,strict=True)]


def native_comparison(stream,i,x,one,np):
    original=stream.block
    nonzero=None
    def inspect_local(j):
        nonlocal nonzero
        block,area=original(j)
        nonzero=any(bool(np.any(col)) for col in block.basis.extra[-stream.foot.size:])
        return block,area
    with patch.object(stream,'block',inspect_local):
        part=one(stream,x,i)
    return part,nonzero


def write_metrics(out,measurement):
    target=out/METRICS
    temp=target.with_suffix('.tmp')
    try:
        bench.save_json(temp,measurement)
        temp.replace(target)
    except OSError:
        pass


def ordered_evaluate(a,plan,profile,stream,x,ordinary,reg,summary):
    import numpy as np
    from contact_parent_stream_rule_4f20805d import StreamedShell
    env=ordinary.__func__.__globals__
    begin,write=env['begin'],env['write']
    start=time.monotonic()
    i,*totals=begin(x)
    total=len(stream.schedule)
    if total-i<16:
        return ordinary(x)
    identity=json.loads(inspect.getclosurevars(begin).nonlocals['meta_id'])
    prior.check((identity['x'],identity['travel'],identity['operator'])==
                (reg['x'],reg['d'],reg['operator']) and identity['size']==1830 and
                identity['tiles']==total==2218 and identity['source']['order']==5 and len(stream.u)==512,
                'Different registered radial accumulator')
    first=i
    metrics=dict(candidate=reg,source_owner_sha256=prior_hash_json(identity),begin=first,total=total,
        original_cursor_last_written=first,branch_comparisons={},parallel_tiles=0,
        parent_before=process_memory(os.getpid()),timing_scope='begin through parent atomic material write; seconds')
    summary['new_trial_fields_started']+=1
    summary['latest']=metrics
    write_metrics(a.out,summary)
    pool=Workers()
    checked=set()
    fallback=None
    last_write=None
    def commit(j,part):
        nonlocal last_write
        bench.add_tile(totals,part)
        write(j+1,*totals)
        last_write=time.monotonic()
        metrics['original_cursor_last_written']=j+1
        metrics['begin_to_last_write_seconds']=last_write-start
    try:
        one=bench.tile_function(StreamedShell)
        with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='one-positive-material-field-') as scratch:
            tmp=Path(scratch)
            bench.export_sampler(tmp,stream,x,range(i,total),a.cache,profile,plan)
            schedule=[[j,ch,int(side),prior_hash(q),prior_hash(w)] for j,(ch,side,q,w) in enumerate(stream.schedule)
                      if j>=first]
            task=dict(identity=identity,candidate=reg,remaining_schedule=prior_hash_json(schedule))
            bench.save_json(tmp/'owner.json',task)
            metrics['per_child_address_limit_B']=pool.start(tmp,task,stream.guard)
            metrics['workers_ready_seconds_after_begin']=time.monotonic()-start
            while i<total:
                stream.guard()
                key=category(stream,i)
                if key not in checked:
                    pool.send(0,i)
                    sample,nonzero=native_comparison(stream,i,x,one,np)
                    alternate=pool.receive(0,i,x,stream.guard,np)
                    flags=identical(sample,alternate,np)
                    comparison=dict(index=i,chart=key[0],side=key[1],local_support_active=key[2],
                                    local_columns_nonzero=nonzero,radial_nodes=key[3],fields=list(bench.FIELDS),
                                    byte_identical=flags,serial_sha256=bench.fingerprints(sample,np),
                                    two_process_sha256=bench.fingerprints(alternate,np))
                    # Retain one result per branch and actual local support; an already-zero support probe
                    # never certifies any nonzero added columns.
                    probe_key='/'.join(map(str,(*key,nonzero)))
                    metrics['branch_comparisons'][probe_key]=comparison
                    if probe_key not in summary['first_class_comparisons']:
                        summary['first_class_comparisons'][probe_key]=dict(x=reg['x'],d=reg['d'],**comparison)
                    summary['new_tiles_checked_against_serial']+=1
                    # This original serial result is known even if the independent implementation differs.
                    commit(i,sample)
                    i+=1
                    if not all(flags):
                        raise ValueError('One-tile byte comparison differed; continue original scalar traversal')
                    if not key[2] or nonzero:
                        checked.add(key)
                    write_metrics(a.out,summary)
                    continue
                count=2 if i+1<total and category(stream,i+1) in checked else 1
                for slot in range(count):
                    pool.send(slot,i+slot)
                for slot in range(count):
                    stream.guard()
                    part=pool.receive(slot,i,x,stream.guard,np)
                    commit(i,part)
                    metrics['parallel_tiles']+=1
                    summary['new_tiles_parallel']+=1
                    i+=1
                if i%64<count:
                    write_metrics(a.out,summary)
    except Exception as exc:
        fallback=dict(type=type(exc).__name__,message=str(exc),last_acknowledged=metrics['original_cursor_last_written'])
    finally:
        pool.close()
        metrics.update(workers=pool.memory,parent_after=process_memory(os.getpid()),fallback=fallback,
                       adapter_seconds=time.monotonic()-start)
        write_metrics(a.out,summary)
    # The original function rereads its signed cursor, handles any remaining work, and returns its original record.
    if not fallback:
        return ordinary(x)
    def native_write(n,*values):
        write(n,*values)
        metrics['original_cursor_last_written']=n
        metrics['begin_to_last_write_seconds']=time.monotonic()-start
    env['write']=native_write
    try:
        return ordinary(x)
    finally:
        env['write']=write
        metrics['parent_after_native_fallback']=process_memory(os.getpid())
        write_metrics(a.out,summary)

def verify_member(folder,ref):
    path=folder/ref[0]
    prior.check(path.stat().st_size==ref[1] and prior.digest(path)==ref[2],'Different restored physical member '+ref[0])


def verify_restored(out,receipt):
    verify_member(out,receipt['accepted_field']['state']['source'])
    search=receipt['search']
    if search['latest_direction'] and search['latest_parent_is_current']:
        verify_member(out,search['latest_direction']['source'])
        rows=search['trials']
        if isinstance(rows,dict):
            rows=[dict(zip(rows['columns'],r,strict=True)) for r in rows['rows']]
        for row in rows:
            verify_member(out,row['source'])
    for item in search['current_or_pending_material']:
        for kind in ('uniform','rectangles'):
            partial=item.get(kind)
            if partial and partial['remaining']:
                where=out/'material_fields'/(item['x']+'_'+item['d'])/item['rule']
                verify_member(where,partial['source'])


def run(a):
    plan=prior.signed([str(a.plan),a.plan_sha256])
    p=prior.signed(plan['original_request'])
    job=prior.signed(plan['original_job'])
    base=prior.signed(plan['earlier'])
    proof=prior.signed(plan['measured'])
    arc=plan['archive']
    case='H040_free75'
    prior.check(plan['case']==proof['case']==p['case']==case and proof['archive_read_complete'] and
                arc==proof['archive'] and [arc[k] for k in ('run_id','job_id','source_commit')]==plan['expected_execution'] and
                job['script']==Path(prior.__file__).name and job['args'][:4]==
                ['--plan','{task}/'+plan['original_request'][0],'--plan-sha256',plan['original_request'][1]] and
                arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
                p['restart_archive']==base['archive'] and
                proof['accepted_field']['history'][:len(base['accepted_field']['history'])]==base['accepted_field']['history'] and
                proof['current_x_d']==[proof['accepted_field'][k] for k in ('x','d')],
                'Different measured H4/75 continuation')
    prior.check(prior.module(plan['original_worker']) is prior and prior.module(plan['benchmark_entry']) is bench,
                'Different registered source or benchmark implementation')
    bench_settings=prior.signed(plan['benchmark_request'])
    bench_result=prior.signed(plan['benchmark_result'])
    prior.check(bench_settings['physical_request']==plan['original_request'] and
                bench_settings['measured_receipt']==plan['earlier'] and bench_result['archive']==base['archive'] and
                bench_result['x']==bench_settings['trial_x'] and bench_result['byte_identical'],
                'Different original four-tile comparison')
    original=prior.signed(p['received'])
    dispatch=prior.module(prior.signed(original['input_parameters']['request'])['original_dispatch'])
    if any(os.environ.get(k)!=v for k,v in dispatch.PROFILE.items()):
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],dict(os.environ,**dispatch.PROFILE))
    later=plan.get('continued_archive')
    receipt=prior.signed(plan['continued_receipt']) if later else proof
    if later:
        old=proof['accepted_field']['history']
        prior.check(receipt['archive_read_complete'] and receipt['case']==case and receipt['archive']==later and
                    receipt['accepted_field']['history'][:len(old)]==old and
                    receipt['current_x_d']==[receipt['accepted_field'][k] for k in ('x','d')],
                    'Different subsequent measurement of the same material continuation')
    origin=dict(entry=prior.digest(HERE),case=case,original_worker=plan['original_worker'],request=plan['original_request'],
                measured=plan['measured'],physical_archive=arc,benchmark=plan['benchmark_result'])
    recover_original=prior.recover
    build_original=prior.corrected_function
    def restore(child,physical,reader,settings,source,marker):
        open_original=prior.open_archive
        def checked_archive(transport,spec,path):
            z=open_original(transport,spec,path)
            if later and spec==later:
                try:
                    prior.check(json.loads(z.read(ORIGIN))==origin,'Different ordered uniform source ancestry')
                except BaseException:
                    z.close()
                    raise
            return z
        with patch.object(prior,'open_archive',checked_archive):
            recover_original(child,physical,reader,dict(settings,restart_archive=later or arc),source,marker)
        verify_restored(child.out,receipt)
        physical.save(child.out/ORIGIN,origin)
    summary=dict(origin=origin,new_trial_fields_started=0,new_tiles_parallel=0,new_tiles_checked_against_serial=0,
                 first_class_comparisons={},latest=None)
    def build(original_after,search):
        fn=build_original(original_after,search)
        radial=fn.__globals__['radial']
        original_trial=search.trial
        active={}
        def measured_candidate(ctrl,x,d,alpha,delta,i):
            nx,nd=original_trial(ctrl,x,d,alpha,delta,i)
            active.clear()
            active.update(i=i,alpha=float(alpha),parent=search.raw(x),d=search.raw(nd),x=search.raw(nx),
                          operator=ctrl.operator_identity,delta=search.record['delta'])
            return nx,nd
        def ordered_radial(folder,ctrl,x,d,rule,source_origin):
            radial(folder,ctrl,x,d,rule,source_origin)
            raw=search.raw
            if (rule.name!='g5t512' or ctrl.soft or ctrl.W.shape!=(1830,1824) or
                    active.get('operator')!=ctrl.operator_identity or
                    (active.get('x'),active.get('d'))!=(raw(x),raw(d)) or active['parent']==active['x']):
                return
            reg=dict(active)
            ordinary=rule.stream.evaluate
            def fast(stream,actual_x):
                prior.check(raw(actual_x)==reg['x'],'Different trial passed to its scalar rule')
                return ordered_evaluate(a,bench_settings,dispatch.PROFILE,stream,actual_x,ordinary,reg,summary)
            rule.stream.evaluate=MethodType(fast,rule.stream)
        search.trial=measured_candidate
        fn.__globals__['radial']=ordered_radial
        return fn
    child=copy(a)
    child.plan=BASE/plan['original_request'][0]
    child.plan_sha256=plan['original_request'][1]
    with patch.object(prior,'recover',restore),patch.object(prior,'corrected_function',build):
        return prior.run(child)


if __name__=='__main__':
    if sys.argv[1:2]==['--material-worker']:
        worker(Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
    else:
        parser=argparse.ArgumentParser(description=__doc__)
        for name in ('plan','cache','out','grid-dir'):
            parser.add_argument('--'+name,type=Path,required=True)
        parser.add_argument('--plan-sha256',required=True)
        parser.add_argument('--tile-rings',type=int,default=4)
        parser.add_argument('--kernel-cache-mib',type=float,default=0.)
        parser.add_argument('--minutes',type=float,default=270.)
        args=parser.parse_args()
        try:
            raise SystemExit(run(args))
        except Exception as exc:
            args.out.mkdir(exist_ok=True,parents=True)
            bench.save_json(args.out/'ordered_H040_uniform_source_stop.json',
                            dict(type=type(exc).__name__,error=str(exc)))
            raise
