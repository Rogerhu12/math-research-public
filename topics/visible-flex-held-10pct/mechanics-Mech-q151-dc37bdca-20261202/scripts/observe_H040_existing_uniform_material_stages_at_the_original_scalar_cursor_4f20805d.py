"""Observe the existing H040 2457-coordinate scalar traversal without changing its sums."""
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import sys
from time import perf_counter_ns
from types import FunctionType, MethodType

RADIAL_SHA = '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed'
STREAM_SHA = '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
SCALAR_SHA = '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'
BATCH = 128


def memory():
    result={'peak_rss_KiB':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    try:
        with open('/proc/self/status') as stream:
            for line in stream:
                if line.startswith('VmRSS:'):
                    result['rss_KiB']=int(line.split()[1])
                    break
    except (OSError,ValueError):
        pass
    return result


def cells(fn):
    return {name:cell.cell_contents for name,cell in
            zip(fn.__code__.co_freevars,fn.__closure__ or ())}


def add(stats,key,ns):
    row=stats.setdefault(key,{'count':0,'total_ns':0,'min_ns':None,'max_ns':0})
    row['count']+=1
    row['total_ns']+=ns
    row['min_ns']=ns if row['min_ns'] is None else min(row['min_ns'],ns)
    row['max_ns']=max(row['max_ns'],ns)


class Timing:
    def __init__(self,out,source):
        self.out=Path(out)/'material_timing'
        self.source=source
        self.start=perf_counter_ns()
        self.number=0
        self.first=None
        self.error=None
        self.snapshots_ns=0
        self.setup_calls=0

    def save(self,name,data):
        if self.error is not None:
            return
        started=perf_counter_ns()
        try:
            self.out.mkdir(parents=True,exist_ok=True)
            path=self.out/name
            tmp=path.with_suffix('.writing')
            full=dict(data,observer=self.source,run_id=os.environ.get('GITHUB_RUN_ID'),
                      attempt=os.environ.get('GITHUB_RUN_ATTEMPT'),source_commit=os.environ.get('GITHUB_SHA'),
                      observer_elapsed_ns=perf_counter_ns()-self.start,
                      prior_observer_write_ns=self.snapshots_ns,**memory())
            tmp.write_text(json.dumps(full,separators=(',', ':'),allow_nan=False)+'\n')
            tmp.replace(path)
        except (OSError,ValueError,TypeError) as exc:
            self.error=str(exc)
            print('H040 material timing sidecar unavailable: '+self.error,file=sys.stderr,flush=True)
        finally:
            self.snapshots_ns+=perf_counter_ns()-started

    def attach(self,stream,folder,common,directory,setup_ns):
        bound=stream.evaluate
        method=getattr(bound,'__func__',None)
        if method is None or method.__code__.co_filename!=str(common.HERE)+':independent_scalar':
            return
        namespace=method.__globals__
        begin,write=namespace.get('begin'),namespace.get('write')
        if not callable(begin) or not callable(write):
            return
        try:
            identity=cells(begin)['identity']
            if (identity['kernel']!=STREAM_SHA or Path(cells(write)['path'])!=folder/'original_uniform_tiles/current_source_partial.npz'
                    or identity['size']!=2457 or len(stream.u)!=4096 or identity['source'].get('kind')!='source'
                    or len(directory.parts)!=3 or directory.parts[0]!='fields' or directory.parts[-1]!='g5t4096'):
                return
        except (AttributeError,KeyError,TypeError,ValueError):
            return
        fields={k:identity[k] for k in ('x','travel','source','operator','schedule','tiles')}
        original_block=stream.block
        had_block='block' in vars(stream)
        prior_block=vars(stream).get('block')
        observer=self

        def evaluate(instance,x):
            observer.number+=1
            seq=observer.number
            started=perf_counter_ns()
            if observer.first is None:
                observer.first=started
            stats={}
            status={'start_cursor':None,'last_committed':None,'last_block':None,'in_flight':None}
            returned_at=None
            def snapshot(phase,error=None):
                name=('traversal_%05d_committed_%04d.json'%(seq,status['last_committed']) if phase=='committed'
                      else 'traversal_%05d.json'%seq)
                observer.save(name,dict(
                    phase=phase,exception=error,directory=directory.as_posix(),field=fields,
                    radial_setup_ns=setup_ns,start_from_observer_ns=started-observer.start,
                    duration_ns=perf_counter_ns()-started,first_traversal_from_observer_ns=observer.first-observer.start,
                    scalar_source=SCALAR_SHA,measured=stats,**status))
            def measured_begin(value):
                t=perf_counter_ns()
                result=begin(value)
                add(stats,'restore_partial',perf_counter_ns()-t)
                status.update(start_cursor=result[0],last_committed=result[0])
                return result
            def measured_block(i):
                nonlocal returned_at
                t=perf_counter_ns()
                status.update(last_block=i,in_flight='build_original_block')
                original=original_block(i)
                returned_at=perf_counter_ns()
                add(stats,'build_original_block',returned_at-t)
                status['in_flight']='kernel_and_reductions'
                return original
            def measured_write(n,*args):
                t=perf_counter_ns()
                if returned_at is not None:
                    add(stats,'kernel_and_reductions',t-returned_at)
                status['in_flight']='original_atomic_write'
                result=write(n,*args)
                add(stats,'original_atomic_write',perf_counter_ns()-t)
                status.update(last_committed=n,in_flight=None)
                if n%BATCH==0:
                    snapshot('committed')
                return result
            body=FunctionType(method.__code__,dict(namespace,begin=measured_begin,write=measured_write),
                              method.__name__,method.__defaults__,method.__closure__)
            body.__kwdefaults__=method.__kwdefaults__
            instance.block=measured_block
            snapshot('entered')
            try:
                result=body(instance,x)
            except BaseException as exc:
                snapshot('interrupted',type(exc).__name__)
                raise
            else:
                snapshot('returned')
                return result
            finally:
                if had_block:
                    instance.block=prior_block
                else:
                    del instance.block
        stream.evaluate=MethodType(evaluate,stream)


@contextmanager
def observe_uniform_material(common,out,outer_start_ns=None):
    """Enter after the actual common module loads, around the existing numerical call.

    Pass the perf_counter_ns() taken at outer entry to include initialization.
    It otherwise reports elapsed time from entering this context.
    """
    source=[Path(__file__).name,sha256(Path(__file__).read_bytes()).hexdigest()]
    timing=Timing(out,source)
    if outer_start_ns is not None:
        timing.start=outer_start_ns
    original=common.radial
    source_path=Path(common.__file__).resolve()
    if sha256(source_path.read_bytes()).hexdigest()!=RADIAL_SHA:
        timing.save('scope.json',dict(active=False,reason='Different radial source'))
        yield
        return
    def marked(folder,ctrl,x,d,rule,origin):
        t=perf_counter_ns()
        result=original(folder,ctrl,x,d,rule,origin)
        setup=perf_counter_ns()-t
        timing.setup_calls+=1
        try:
            directory=Path(folder).resolve().relative_to(Path(out).resolve())
            timing.attach(rule.stream,Path(folder),common,directory,setup)
        except (AttributeError,KeyError,TypeError,ValueError,OSError) as exc:
            timing.save('scope.json',dict(active=False,reason=str(exc)))
        return result
    common.radial=marked
    try:
        yield
    finally:
        common.radial=original
        timing.save('scope.json',dict(active=timing.first is not None,traversals=timing.number,radial_setups=timing.setup_calls,
            radial_source=[source_path.name,RADIAL_SHA],
            scope='Original block construction, shell kernels plus reductions, and atomic checkpoint writes'))
