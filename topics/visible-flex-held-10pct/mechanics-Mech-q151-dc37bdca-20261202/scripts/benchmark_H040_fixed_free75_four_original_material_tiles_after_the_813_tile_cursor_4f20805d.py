"""Compare four original H4/75 material tiles in isolation at the saved unaccepted trial."""
import argparse
import ast
from copy import copy
from hashlib import sha256
import importlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import resource
import signal
import sys
import tempfile
import time
from textwrap import dedent
from types import MethodType, SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
OUTPUT = 'H040_free75_four_original_material_tiles_after_813.json'
FIELDS = ('full_Nmm', 'bending_Nmm', 'gradient_N', 'minimum_area_ratio', 'signed_surface_extrema')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def read_document(reference):
    path = BASE / reference[0]
    require(digest(path) == reference[1], 'Different registered input ' + reference[0])
    return json.loads(path.read_bytes())


def save_json(path, data):
    path.write_text(json.dumps(data, separators=(',', ':'), allow_nan=False) + '\n')


def tile_function(stream_class):
    source = dedent(inspect.getsource(stream_class.evaluate))
    loop = 'for i in range(len(self.schedule)):'
    tail = '        area=min(area,float(np.min(j/ref_area)))'
    require(source.count(loop) == source.count(tail) == source.count('def evaluate(self,x):') == 1,
            'Original scalar material traversal changed')
    source = source.replace('def evaluate(self,x):', 'def tile(self,x,index):')
    source = source.replace(loop, 'for i in (index,):')
    source = source.replace(tail, tail + '\n        return full, bend, g, area, peaks')
    scope = dict(stream_class.evaluate.__globals__)
    exec(compile(source, '<original one-tile traversal>', 'exec'), scope)
    return scope['tile']


def nested(owner, name, extra):
    tree = ast.parse(dedent(inspect.getsource(owner)))
    found = [item for item in tree.body[0].body if getattr(item, 'name', None) == name]
    require(len(found) == 1, 'Original nested material sampler changed')
    scope = dict(owner.__globals__, **extra)
    exec(compile(ast.Module(body=found, type_ignores=[]), inspect.getfile(owner), 'exec'), scope)
    return scope[name]


def symbol(obj):
    return [obj.__module__, obj.__name__]


def resolve(spec):
    return getattr(importlib.import_module(spec[0]), spec[1])


def export_sampler(tmp, stream, x, indices, cache, profile, plan):
    import numpy as np
    from contact_footprint_source_tangent_4f20805d import FootprintStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    phase = stream.old
    context = inspect.getclosurevars(phase.sample.__func__).nonlocals
    old, geom = context['old'], context['geom']
    require(old._geom is geom and stream.en is None and stream.dir is None and
            stream.block.__func__ is FootprintStream.block and
            stream._data.__func__ is StreamedShell._data and
            phase.sample.__func__.__qualname__.endswith('install_material_columns.<locals>.sample') and
            type(stream.foot).__qualname__.endswith('curvature_window.<locals>.PrincipalWindow') and
            type(old) is type(phase) and (old.K, old.M, old.size, phase.size, stream.size) == (24,12,1815,1827,1830),
            'Unsupported runtime sampler for the H4/75 measurement')
    dirs = {BASE / 'scripts', Path(inspect.getfile(type(geom.source))).resolve().parent,
            Path(inspect.getfile(type(old))).resolve().parent, Path(inspect.getfile(type(phase.s))).resolve().parent}
    # Record actual module ownership across the signed frozen model and the checkout.
    files = {}
    for name, mod in list(sys.modules.items()):
        filename = getattr(mod, '__file__', None)
        if isinstance(filename, str):
            path = Path(filename).resolve()
            if path.parent in dirs and path.suffix == '.py' and path != HERE:
                files[name] = str(path)
    schedule = {}
    arrays = dict(x=x, u=stream.u, centroid=old.centroid)
    for label in phase.enrichment:
        arrays['coefficient_' + label] = phase.enrichment_coeff[label]
    for i in indices:
        chart, side, q, w = stream.schedule[i]
        schedule[str(i)] = [chart, int(side)]
        arrays['q' + str(i)] = q
        arrays['w' + str(i)] = w
    np.savez(tmp/'input.npz', **arrays)
    desc = dict(profile=profile, cache=str(Path(cache).resolve()), sys_path=list(map(str,sys.path)),
                files=files, shell=symbol(type(old)), material=symbol(type(phase.s)),
                geometry=symbol(type(geom)), geometry_source=symbol(type(geom.source)),
                displacement=symbol(context['physical_delta']), phase_sampler=plan['phase_sampler'],
                window_owner=plan['window_owner'], schedule=schedule, labels=phase.enrichment,
                patch=stream.foot.patches, scale=float(old.scale), h=float(phase.h), Cm=float(phase.Cm),
                Cb=float(phase.Cb), shape=list(map(int,phase.basis.shape)), nt=int(old.grid.nt), ss=int(old.grid.ss))
    save_json(tmp/'context.json', desc)


def import_context(desc):
    require(all(os.environ.get(k) == v for k,v in desc['profile'].items()), 'Different native profile')
    sys.path[:] = desc['sys_path']
    class RegisteredModules:
        def find_spec(self, fullname, path, target=None):
            file = desc['files'].get(fullname)
            if file:
                return importlib.util.spec_from_file_location(fullname, file)
    sys.meta_path.insert(0, RegisteredModules())
    import numpy as np
    return np


def restore_sampler(tmp, desc, np):
    from contact_footprint_source_tangent_4f20805d import FootprintStream
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    from contact_parent_stream_rule_4f20805d import StreamedShell
    def owner(reference, name):
        mod = importlib.import_module(Path(reference[0]).stem)
        require(digest(mod.__file__) == reference[1], 'Different material sampler source')
        return getattr(mod, name)
    with np.load(tmp/'input.npz', allow_pickle=False) as data:
        labels = desc['labels']
        cls = resolve(desc['shell'])
        old = cls.__new__(cls)
        geom = resolve(desc['geometry'])(resolve(desc['geometry_source']).from_cache(Path(desc['cache'])))
        old._geom, old.K, old.M, old.size, old.scale = geom, 24, 12, 1815, desc['scale']
        old.centroid = data['centroid']
        old.grid = SimpleNamespace(nt=desc['nt'], ss=desc['ss'])
        old.enrichment = labels[:15]
        old.enrichment_coeff = {k:data['coefficient_'+k] for k in labels}
        phase = copy(old)
        phase.size, phase.enrichment, phase.h, phase.Cm, phase.Cb = 1827, labels, desc['h'], desc['Cm'], desc['Cb']
        phase.basis = SimpleNamespace(shape=tuple(desc['shape']), size=1800)
        material = resolve(desc['material'])
        phase.s = material.__new__(material)
        scope = dict(old=old, geom=geom, labels=labels, physical_delta=resolve(desc['displacement']))
        phase.sample = MethodType(nested(owner(desc['phase_sampler'],'install_material_columns'), 'sample', scope), phase)
        window = nested(owner(desc['window_owner'],'curvature_window'), 'PrincipalWindow',
                        dict(PeakWindows=PeakWindows, Footprints=Footprints))
        stream = FootprintStream.__new__(FootprintStream)
        stream.old, stream.en, stream.foot = phase, None, window(desc['patch'])
        stream.size, stream.dir, stream.limit, stream.bytes = 1830, None, 0, 0
        stream.u = data['u']
        stream.schedule = {int(k):(chart,side,data['q'+k],data['w'+k])
                           for k,(chart,side) in desc['schedule'].items()}
        stream.guard = lambda: None
        return stream, data['x'], tile_function(StreamedShell)

def clone_sums(prefix):
    um, ub, g, area, peaks = prefix
    return [um, ub, g.copy(), area, peaks.copy()]


def add_tile(totals, part):
    full, bend, g, area, peaks = part
    totals[0] += float(full)-float(bend)
    totals[1] += float(bend)
    totals[2] += g
    totals[3] = min(totals[3], float(area))
    for face in range(3):
        totals[4][face,0] = min(totals[4][face,0], float(peaks[face,0]))
        totals[4][face,1] = max(totals[4][face,1], float(peaks[face,1]))


def fingerprints(values, np):
    return [sha256(np.asarray(v).tobytes(order='C')).hexdigest() for v in values]


def rss_kib(pid):
    try:
        for line in Path('/proc',str(pid),'status').read_text().splitlines():
            if line.startswith('VmRSS:'):
                return int(line.split()[1])
    except (FileNotFoundError, ProcessLookupError):
        pass
    return 0


def memory_headroom():
    available = next(int(l.split()[1])*1024 for l in Path('/proc/meminfo').read_text().splitlines()
                     if l.startswith('MemAvailable:'))
    limit = Path('/sys/fs/cgroup/memory.max')
    if limit.exists() and limit.read_text().strip() != 'max':
        available = min(available, int(limit.read_text())-int(limit.with_name('memory.current').read_text()))
    return available


def child_process(tmp, slot, max_as):
    lo, hi = resource.getrlimit(resource.RLIMIT_AS)
    limits = [v for v in (max_as,lo,hi) if v != resource.RLIM_INFINITY]
    resource.setrlimit(resource.RLIMIT_AS,(min(limits),hi))
    desc = json.loads((tmp/'context.json').read_bytes())
    np = import_context(desc)
    stream, x, evaluate = restore_sampler(tmp,desc,np)
    indices = list(stream.schedule)[slot::2]
    (tmp/('ready-'+str(slot))).touch()
    end = time.monotonic()+180
    while not (tmp/'measure').exists():
        require(time.monotonic()<end, 'Timed out waiting for the other benchmark worker')
        time.sleep(.01)
    start = time.monotonic()
    timings = []
    for i in indices:
        before = time.monotonic()
        values = evaluate(stream,x,i)
        timings.append(time.monotonic()-before)
        np.savez(tmp/('tile-'+str(i)+'.npz'),**dict(zip(FIELDS,values)))
    save_json(tmp/('child-'+str(slot)+'.json'),dict(indices=indices, tile_compute_seconds=timings,
        started=start, completed=time.monotonic(), peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))


def parallel(tmp):
    # No loaded native runtime executes Python across fork. Only the parent reduces tile outputs.
    available = memory_headroom()
    child_limit = min(3*2**30, (available-2**30)//2)
    require(child_limit>0, 'Insufficient memory for two isolated material workers')
    live = set()
    sampled_rss = rss_kib(os.getpid())
    start = time.monotonic()
    ready = None
    try:
        for slot in range(2):
            argv = [sys.executable,str(HERE),'--worker',str(tmp),str(slot),str(child_limit)]
            live.add(os.posix_spawn(sys.executable,argv,dict(os.environ)))
        while live:
            sampled_rss = max(sampled_rss,rss_kib(os.getpid())+sum(rss_kib(p) for p in live))
            for pid in tuple(live):
                result, status = os.waitpid(pid, os.WNOHANG)
                if result:
                    live.remove(pid)
                    require(os.waitstatus_to_exitcode(status)==0,'Material benchmark subprocess failed')
            if ready is None and all((tmp/('ready-'+str(i))).exists() for i in range(2)):
                ready=time.monotonic()
                (tmp/'measure').touch()
            require(time.monotonic()-start<600,'Material benchmark subprocess timeout')
            if live:
                time.sleep(.02)
    finally:
        for pid in live:
            try:
                os.kill(pid,signal.SIGTERM)
            except ProcessLookupError:
                pass
        for pid in live:
            os.waitpid(pid,0)
    return dict(release=ready, launched=start, joined=time.monotonic(), per_child_address_limit_B=child_limit,
                sampled_parent_plus_workers_RSS_KiB=sampled_rss,
                child=[json.loads((tmp/('child-'+str(i)+'.json')).read_bytes()) for i in range(2)])


class Finished(BaseException):
    pass


def run(a):
    require(digest(a.request)==a.request_sha, 'Different benchmark registration')
    plan=json.loads(a.request.read_bytes())
    producer_path,producer_sha = plan['physical_worker']
    require(digest(BASE/producer_path)==producer_sha,'Different original field recovery worker')
    prior=importlib.import_module(Path(producer_path).stem)
    source_plan, proof = read_document(plan['physical_request']), read_document(plan['measured_receipt'])
    original = prior.signed(source_plan['received'])
    dispatch = prior.module(prior.signed(original['input_parameters']['request'])['original_dispatch'])
    if any(os.environ.get(k)!=v for k,v in dispatch.PROFILE.items()):
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],dict(os.environ,**dispatch.PROFILE))
    require(proof['archive_read_complete'] and proof['archive']==source_plan['restart_archive'] and
            proof['case']==source_plan['case']=='H040_free75','Different measured physical archive')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    def intercept(positive, search):
        def measure(child,case,ctrl,make,x0,d0,row,g,origin,contract,guard,stored):
            import numpy as np
            from contact_parent_stream_rule_4f20805d import StreamedShell
            sys.setprofile(previous_profile)
            record=proof['search']['latest_direction']
            trial,=proof['search']['trials']['rows']
            alpha, target, travel, pointer=trial
            require(record['iteration']==20 and alpha==1 and target==plan['trial_x'] and
                    record['delta']==plan['direction'] and not ctrl.soft and ctrl.W.shape==(1830,1824) and len(proof['accepted_field']['history'])==20 and
                    (record['x'],record['d'])==tuple(proof['current_x_d']),'Different current field or trial')
            def member(folder, ref):
                file=folder/ref[0]
                require(file.stat().st_size==ref[1] and digest(file)==ref[2], 'Changed '+ref[0])
                return file
            owner, direction=search.journal.read_arrays(member(child.out,record['source']),dict(
                origin=search.marker,x=record['x'],d=travel,i=20,operator=ctrl.operator_identity,
                W=search.raw(ctrl.W),A=search.raw(ctrl.A),H0=search.raw(ctrl.shell._reference)))
            require(search.raw(direction['delta'])==owner['delta']==record['delta'] and
                    search.raw(direction['gradient'])==owner['projected']==record['projected'],'Different direction')
            _, bank=search.journal.read_arrays(member(child.out,pointer),dict(
                i=20,parent=record['x'],travel=travel,delta=owner['delta'],operator=ctrl.operator_identity,
                marker=search.marker,alpha=alpha))
            x,d=bank['x'],bank['d']
            require((search.raw(x),search.raw(d))==(target,travel) and d.shape==(2,) and not d.any(),
                    'Different fixed-spacing trial')
            current,=[r for r in proof['search']['current_or_pending_material']
                      if (r['x'],r['d'],r['rule'])==(target,travel,'g5t512')]
            folder=child.out/'material_fields'/(target+'_'+travel)/'g5t512'
            uniform=current['uniform']
            file=member(folder,uniform['source'])
            rule=make(5,512,32,0.)
            stream=rule.stream
            require(stream.evaluate.__func__ is StreamedShell.evaluate and digest(inspect.getfile(StreamedShell))==
                    plan['kernel'][1], 'Different scalar integral')
            positive.__globals__['radial'](folder,ctrl,x,d,rule,origin)
            begin=stream.evaluate.__func__.__globals__['begin']
            first,*prefix=begin(x)
            indices=plan['tile_indices_zero_based']
            require(first==uniform['done']==813 and len(stream.schedule)==uniform['total']==2218 and
                    indices==list(range(first,first+4)), 'Different existing material cursor')
            with tempfile.TemporaryDirectory(dir=child.grid_dir,prefix='four-tiles-') as scratch:
                tmp=Path(scratch)
                evaluate=tile_function(StreamedShell)
                exact=clone_sums(prefix)
                oracle={}
                times=[]
                rss_before=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                t0=time.monotonic()
                for i in indices:
                    t=time.monotonic()
                    part=evaluate(stream,x,i)
                    times.append(time.monotonic()-t)
                    add_tile(exact,part)
                    oracle[i]=tuple(np.asarray(v).copy() for v in part)
                serial_end=time.monotonic()
                serial_peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                export_sampler(tmp,stream,x,indices,a.cache,dispatch.PROFILE,plan)
                exported=time.monotonic()
                timing=parallel(tmp)
                measured=clone_sums(prefix)
                rows=[]
                for i in indices:
                    with np.load(tmp/('tile-'+str(i)+'.npz'),allow_pickle=False) as z:
                        observed=tuple(z[k] for k in FIELDS)
                    flags=[v.dtype==w.dtype and v.shape==w.shape and v.tobytes()==w.tobytes()
                           for v,w in zip(oracle[i],observed)]
                    chart,side,q,w=stream.schedule[i]
                    rows.append(dict(index=i,chart=chart,side=int(side),q_sha256=search.raw(q),w_sha256=search.raw(w),
                                     local_support_active=bool(stream.foot.support_rows(chart,q,side)),
                                     field_bytes_identical=flags,serial_sha256=fingerprints(oracle[i],np),
                                     two_process_sha256=fingerprints(observed,np)))
                    add_tile(measured,observed)
                end=time.monotonic()
                require(digest(file)==uniform['source'][2],'Original source cursor was modified')
                sh,ph=fingerprints(exact,np),fingerprints(measured,np)
                report=dict(measured_receipt=plan['measured_receipt'],archive=proof['archive'],
                    parent=[record['x'],record['d']],direction=record['source'],delta=owner['delta'],
                    trial=pointer,x=target,d=travel,operator=ctrl.operator_identity,W=search.raw(ctrl.W),
                    A=search.raw(ctrl.A),material_cursor=uniform,shape=[1830,1824],rule=stream.rule,
                    profile=dispatch.PROFILE,tile_output_order=FIELDS,tiles=rows,
                    ordered_sum_fields=['membrane_Nmm','bending_Nmm','gradient_N','minimum_area_ratio',
                                        'signed_surface_extrema'],
                    ordered_sum_sha256={'serial':sh,'two_process':ph},
                    byte_identical=sh==ph and all(all(r['field_bytes_identical']) for r in rows),
                    peak_RSS_before_serial_KiB=rss_before,peak_RSS_through_serial_KiB=serial_peak,
                    serial_seconds=serial_end-t0,serial_tile_seconds=times,descriptor_seconds=exported-serial_end,
                    parallel_seconds_including_export_start_and_ordered_read=end-serial_end,
                    parallel_seconds_after_initialization_including_ordered_read=end-timing['release'],
                    child_setup_seconds=timing['release']-timing['launched'],child=timing['child'],
                    parent_process_peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    sampled_parent_plus_workers_RSS_KiB=timing['sampled_parent_plus_workers_RSS_KiB'],
                    per_child_address_limit_B=timing['per_child_address_limit_B'],
                    scope='Four tiles of the recorded unaccepted line-search candidate. The warm and cold two-process times include output verification. The parent restores the signed field once. The original per-tile physical checkpoint I/O is excluded on both sides. Cold timing includes descriptor export, interpreter startup and original geometry loading; warm timing includes child result transport and ordered reduction. Sampled RSS sums count shared pages for each process. All cumulative sums are private copies.')
                save_json(a.out/OUTPUT,report)
            raise Finished
        return measure
    previous_profile=sys.getprofile()
    def read_only_restore(frame,event,arg):
        if event=='call':
            fn=frame.f_code
            if fn.co_name=='saved' and fn.co_filename.endswith('contact_H040_M16_pressure_footprint_correct_4f20805d.py'):
                require((frame.f_locals['folder']/'identity.json').is_file(),
                        'Original registered material work or natural frame is unavailable')
            if fn.co_name=='evaluate' and fn.co_filename.endswith('contact_parent_stream_rule_4f20805d.py'):
                raise ValueError('Original recovery requested a new complete scalar integral')
    with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='restore-source-') as work:
        child=copy(a)
        child.out=Path(work)/'restored'
        child.grid_dir=Path(work)/'work'
        child.plan=BASE/plan['physical_request'][0]
        child.plan_sha256=plan['physical_request'][1]
        child.tile_rings,child.kernel_cache_mib=4,0.
        try:
            with patch.object(prior,'corrected_function',intercept):
                sys.setprofile(read_only_restore)
                prior.run(child)
        except Finished:
            return
        finally:
            sys.setprofile(previous_profile)
        raise ValueError('Original measured material callback was not reached')


if __name__=='__main__':
    if sys.argv[1:2]==['--worker']:
        child_process(Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
    else:
        parser=argparse.ArgumentParser(description=__doc__)
        for field in ('request','grid-dir','cache','out'):
            parser.add_argument('--'+field,type=Path,required=True)
        parser.add_argument('--request-sha',required=True)
        parser.add_argument('--minutes',type=float,default=270.)
        a=parser.parse_args()
        try:
            run(a)
        except Exception as exc:
            a.out.mkdir(parents=True,exist_ok=True)
            save_json(a.out/'H040_free75_material_tile_benchmark_stop.json',
                      dict(type=type(exc).__name__,error=str(exc)))
            raise
