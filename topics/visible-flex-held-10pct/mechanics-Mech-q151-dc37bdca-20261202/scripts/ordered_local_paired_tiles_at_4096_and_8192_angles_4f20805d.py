"""Evaluate disjoint original 4436-block schedules in forked workers; fold only in the parent.

Only the parent owns the material cursor and the compensated sums. No worker
writes a checkpoint. Children receive one ordinal at a time. The leading
material tile in each process is compared against a direct parent evaluation.
"""
from copy import copy
import gc
import multiprocessing as mp
import os
from pathlib import Path
import time
from types import SimpleNamespace
import numpy as np
import preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d as tiles
import verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d as jets
import verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d as jets4096


def evaluate(stream,i,states,valid,paired,guard):
    guard()
    b,j=stream.block(i)
    one=SimpleNamespace(size=stream.size,schedule=[stream.schedule[i]],guard=guard,calls=0,total_seconds=0.,
                        block=lambda k:(copy(b),j))
    return tiles.one_tile(one,paired,states,valid)


def fingerprints(item):
    status,arrays=item
    return [status,{key:tiles.stamp(x) for key,x in arrays.items()}]


def child(pipe,stream,states,valid,paired,guard):
    try:
        table=jets if len(stream.u)==8192 else jets4096
        with table.verified_geometry(stream) as info:
            while True:
                index=pipe.recv()
                if index is None:
                    return
                result=evaluate(stream,index,states,valid,paired,guard)
                pipe.send((index,result,len(info['checks']),info['original_calls'],info['fast_calls']))
                del result
    except (EOFError,BrokenPipeError):
        pass
    except BaseException as exc:
        pipe.send((-1,type(exc).__name__,str(exc)[:400]))
    finally:
        pipe.close()

def parallel_width():
    # Leave 2.3 GiB per fork for transient arrays even though base inputs are shared.
    threads=len(tuple(Path('/proc/self/task').iterdir()))
    if threads!=1 or 'fork' not in mp.get_all_start_methods():
        return 0
    if any(os.getenv(x,'1')!='1' for x in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS')):
        return 0
    n=min(4,len(os.sched_getaffinity(0)))
    p=Path('/sys/fs/cgroup')
    avail=next(int(x.split()[1])*1024 for x in Path('/proc/meminfo').read_text().splitlines()
               if x.startswith('MemAvailable:'))
    if (p/'memory.max').exists() and (p/'memory.max').read_text().strip().isdigit():
        avail=min(avail,int((p/'memory.max').read_text())-int((p/'memory.current').read_text()))
    return min(n,max(0,(avail-750*2**20)//(2356*2**20)))


class Ordered(tiles.TileReader):
    def __init__(self):
        self.lanes=[]
        self.compared=[]
        self.taken=0
        self.started=None
        self.dispatched=0

    def rewrite(self,source):
        base=super().rewrite(source)
        return tiles.replace_once(base,'tile_service.begin(checkpoint,key,s,done,stream)',
                                  'tile_service.begin(checkpoint,key,s,done,stream,states,paired_tile,guard)')

    def begin(self,checkpoint,key,state,done,stream,states,paired,guard):
        tiles.check(self.started is None and key['schedule_length']==len(stream.schedule)==4436
                    and len(states)==len(state['valid'])==2 and stream.u.shape in ((4096,),(8192,)),
                    'Different original paired schedule')
        self.first=done
        self.stop=len(stream.schedule)
        self.started=time.monotonic()
        self.data=(stream,states,state['valid'].copy(),paired,guard)
        self.key=key
        count=min(self.stop-done,parallel_width())
        if count<2:
            return
        gc.collect()
        ctx=mp.get_context('fork')
        for lane in range(count):
            a,b=ctx.Pipe()
            proc=ctx.Process(target=child,args=(b,*self.data),daemon=True)
            proc.start()
            b.close()
            self.lanes.append((proc,a))
        for j,(_,conn) in enumerate(self.lanes):
            conn.send(done+j)
            self.dispatched+=1

    def take(self,key,stream,i,state):
        tiles.check(key is self.key and self.first+self.taken==i<self.stop and stream is self.data[0],
                    'Nonconsecutive paired material work')
        _,states,valid,paired,guard=self.data
        tiles.check(not np.any(state['valid'] & ~valid),'A previously invalid material point was restored')
        if not self.lanes:
            self.taken+=1
            return evaluate(stream,i,states,state['valid'],paired,guard)
        k=self.taken%len(self.lanes)
        proc,conn=self.lanes[k]
        while not conn.poll(.25):
            guard()
            if not proc.is_alive():
                raise RuntimeError('A material worker exited before delivering its tile')
        row=conn.recv()
        if row[0]==-1:
            raise RuntimeError('Material evaluation failed: %s: %s'%tuple(row[1:]))
        tiles.check(row[0]==i,'Unexpected material ordinal')
        record=row[1]
        if self.taken<len(self.lanes):
            control=evaluate(stream,i,states,valid,paired,guard)
            tiles.check(fingerprints(control)==fingerprints(record),'Parallel and direct tile bytes differ')
            self.compared.append(i)
            record=control
        self.taken+=1
        if i+len(self.lanes)<self.stop:
            conn.send(i+len(self.lanes))
            self.dispatched+=1
        return record

    def close(self):
        for proc,conn in self.lanes:
            try:
                conn.send(None)
            except (BrokenPipeError,OSError):
                pass
            conn.close()
        for proc,_ in self.lanes:
            proc.join(timeout=2.)
            if proc.is_alive():
                proc.terminate()
                proc.join(timeout=2.)
            if proc.is_alive():
                proc.kill()
                proc.join(timeout=2.)
            proc.close()
        if self.started is not None:
            print('Parallel ordered material lanes=%d dispatched=%d delivered=%d direct=%s elapsed=%.3fs'%(
                len(self.lanes),self.dispatched,self.taken,self.compared,time.monotonic()-self.started),flush=True)

def attach(staged_group):
    def ordered(high,*args,**kwargs):
        job=Ordered()
        try:
            fn=tiles.group_with_contributions(staged_group,job)
            return fn(high,*args,**kwargs)
        finally:
            job.close()
    return ordered
