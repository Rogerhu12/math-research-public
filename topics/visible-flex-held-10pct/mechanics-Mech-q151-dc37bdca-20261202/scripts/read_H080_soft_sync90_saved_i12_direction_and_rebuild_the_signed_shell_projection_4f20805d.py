"""Verify the saved i12 direction and diagnose the two frozen H080 shell projections."""
import argparse
from contextlib import ExitStack
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
FINE = 'contact_held_surface_curvature_trial_directions_with_the_registered_fine_natural_gram_4f20805d'
NATIVE = 'contact_H080_soft_sync90_shared_surface_curvature_at_the_accepted_positive_material_field_4f20805d'
REPLAY = 'contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d'
SOURCES = {FINE: '184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75',
           NATIVE: 'bee0a6fa856b6272e9814ba774e2d5bf23f79cb04574217b5833a6eaeb302ef0',
           REPLAY: '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed'}
KEYS = ('original_projected_H0', 'retained_shell_block', 'fine_new_block', 'shell_direction_model')
THREADS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS')
OUT = 'H080_signed_i12_direction_and_projected_shell_model_preflight.json'


class Captured(BaseException):
    pass


class Blocked(BaseException):
    pass


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 95000, 'Diagnostic JSON exceeds limit')
    path.write_bytes(data)


def signed(ref):
    path = BASE / ref[0]
    check(digest(path) == ref[1], 'Different signed input ' + str(path))
    return json.loads(path.read_bytes())


def attach(path):
    return dict(file=path.name, bytes=path.stat().st_size, sha256=digest(path))


def layout(a):
    return dict(shape=list(a.shape), dtype=a.dtype.str, strides=list(a.strides),
                C=bool(a.flags.c_contiguous), F=bool(a.flags.f_contiguous),
                aligned=bool(a.flags.aligned), address_mod64=a.ctypes.data % 64)


def runtime():
    import numpy as np
    try:
        from threadpoolctl import threadpool_info
        pools = [{k:r.get(k) for k in ('internal_api','prefix','version','architecture','num_threads')}
                 for r in threadpool_info()]
    except ImportError:
        maps = Path('/proc/self/maps')
        paths = sorted({line.split()[-1] for line in maps.read_text().splitlines()
                        if '/' in line and 'openblas' in line.lower()}) if maps.is_file() else []
        pools = [dict(internal_api='openblas',library=path,discovery='loaded process mapping') for path in paths]
    cpu = Path('/proc/cpuinfo')
    model = next((x.split(':',1)[1].strip() for x in cpu.read_text().splitlines()
                  if x.startswith('model name')), None) if cpu.is_file() else None
    return dict(python=platform.python_version(), numpy=np.__version__, cpu=model, machine=platform.machine(),
                pools=pools, env={k:os.environ.get(k) for k in (*THREADS,'OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')})


def direction(a, c, target, native):
    from io import BytesIO
    import numpy as np
    arc = c.later
    check(arc and c.i == 12 and c.active['i'] == 12, 'Missing current i12')
    pack = a.grid_dir / 'signed_432_i12.zip'
    native.physical.download(arc, pack)
    check(digest(pack) == arc['archive_sha256'] and pack.stat().st_size == arc['archive_bytes'], 'Different i12 archive')
    def member(z, ref):
        name, size, sha = ref[:3]
        check(c.reg['members'][name] == dict(bytes=size,sha256=sha) and z.getinfo(name).file_size == size,
              'Different registered member ' + name)
        data = z.read(name)
        check(sha256(data).hexdigest() == sha, 'Different member bytes ' + name)
        return data
    with ZipFile(pack) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate archive member')
        check(json.loads(z.read('held_curvature_fine_gram_source_origin.json')) == c.marker,'Different 432 origin')
        file = 'fine_natural_gram_direction_model.json'
        model = json.loads(z.read(file))
        check([model[k] for k in KEYS] == target and model['physical_frame'] == c.p['frame'] and
              model['operator'] == c.p['operator'], 'Different original model')
        ref = c.active['source']
        check(ref[0] == 'surface_search/12/direction.npz', 'Different i12 direction member')
        with np.load(BytesIO(member(z,ref)), allow_pickle=False) as f:
            hashes = {k:native.raw(f[k]) for k in ('x','d','g','delta')}
            meta = json.loads(f['metadata'].item())
        proposal = meta['proposal_model']
        check(meta['shift'] == c.active['shift'] and proposal['preconditioner'] ==
              'retained shell plus registered fine natural Gram','Different direction shift or method')
        check(list(hashes.values()) == [*c.point,c.force_sha,c.active['delta']] and proposal['i'] == 12 and
              proposal['shell_initial'] == target[-1] and proposal['frame'] == c.p['frame'] and
              isinstance(proposal['loaded_model'],str) and len(proposal['loaded_model']) == 64,
              'Different i12 arrays or proposal')
        trials = [t for t in c.active['trials'] if t['alpha'] == .3586090584958998]
        check(len(trials) == 1, 'Different original short step')
        t = trials[0]
        member(z,t['source'])
        rows = [r for r in c.receipt['current_material_cursors'] if r['rule'] == c.tag and
                list(r['point']) == list(t['point']) and 'uniform' in r]
        check(len(rows) == 1, 'Different registered tile cursor')
        u = rows[0]['uniform']
        check([u[k] for k in ('done','total','remaining')] == [1979,2218,239], 'Different saved progress')
        uniform = u['source']
        with np.load(BytesIO(member(z,uniform)), allow_pickle=False) as f:
            m = json.loads(f['metadata'].item())
            check([native.raw(f[k]) for k in ('sums','gradient','peaks')] == u['payload'], 'Different saved tile arrays')
            check(m['next_tile'] == 1979 and json.loads(m['identity'])['tiles'] == 2218,'Different actual tile cursor')
        return dict(archive=arc,member=ref,array_sha256=hashes,metadata=meta,trial=t['point'],alpha=t['alpha'],
                    uniform=uniform,done=1979,total=2218,model_sha256=sha256(z.read(file)).hexdigest())


def guarded_call(frame, event, arg):
    if event != 'call':
        return
    code = frame.f_code
    file = Path(code.co_filename).name
    name = code.co_name
    if not (file.startswith(('contact_', 'amplitude_', 'q151_')) or '::' in file):
        return
    parent = frame.f_back
    fallback = parent is not None and parent.f_code.co_name == 'saved' and any(
        getattr(v,'__code__',None) is code for v in parent.f_locals.values())
    obj = frame.f_locals.get('self')
    tile = name in ('block','evaluate') and (hasattr(obj,'schedule') or
           'stream' in file.lower() or 'shellrule' in type(obj).__name__.lower())
    if (fallback or tile or name in ('radial','integrate','independent_scalar','scalar_accumulator',
            'only_new_rectangle_columns','shell_terms','read_level','stationary_field','measure','solve',
            'tensor_work','correct_field','assembly_block') or name.startswith('integrate_')):
        raise Blocked(file + '::' + name)


def capture(a, role, ref, native, fine, out, target):
    import numpy as np
    import contact_H080_sync_return310_M24_pressure36_4f20805d as stored
    args = copy(a)
    args.request, args.request_sha256 = BASE/ref[0], ref[1]
    args.grid_dir = a.grid_dir / role
    args.out = args.grid_dir / 'restored'
    args.out.mkdir(parents=True,exist_ok=False)
    c = fine.Continuation(args,signed(ref))
    original = inspect.getsource(native.next_space)
    cut = '        fresh.refine_contact_switch=True\n'
    check(original.count(cut) == 1 and original.count('    finally:high.stream.close()') == 1,
          'Different frozen model cutoff')
    prefix = original[:original.index(cut)]
    check(prefix.rstrip().endswith("'Different registered enlarged material frame')") and
          "e=measure(" not in prefix and 'def measure(' not in prefix,'Unexpected material measurement before capture')

    def measured(fresh, mats, work, registered):
        check(registered and c.reg.get('initial_source_report') and fresh.operator_identity == c.p['operator'],
              'Missing signed embedded source or fresh operator')
        W,H0 = fresh.W,fresh.shell._reference
        P = W.T @ H0 @ W
        H = c.model_matrix(fresh,P)
        arrays = dict(W=W,H0=H0,local=mats['local'],gram=work['gram'])
        raw = native.raw
        check(raw(arrays['local']) == c.model['local']['raw'] and raw(arrays['gram']) == c.model['gram']['raw'],
              'Different archived Gram or local coordinates')
        got = [c.model[k] for k in KEYS]
        data = a.out / (role+'_frozen_shell_projection_inputs.npz')
        np.savez_compressed(data,**arrays)
        out.update(status='captured',frame=c.model['physical_frame'],operator=c.model['operator'],
                   actual=got,matches_432=(got==target),runtime=runtime(),input=attach(data),
                   input_raw={k:raw(v) for k,v in arrays.items()},layout={k:layout(v) for k,v in arrays.items()},
                   projected_layout=layout(P))
        if got == target:
            hit = a.out / (role+'_exact_432_projection.npz')
            model=(H+H.T)/2
            check(raw(P)==target[0] and raw(model)==target[-1], 'Different matrices before exact-model save')
            np.savez_compressed(hit,P=P,H=model,native_H_before_symmetry=H)
            out['hit'] = attach(hit)
        raise Captured()

    code = prefix + '        diagnostic(fresh,mats,work,registered)\n    finally:high.stream.close()\n'
    scope = dict(native.next_space.__globals__,diagnostic=measured)
    exec(compile(code,str(native.HERE)+'::frame_preflight','exec'),scope)
    def restored_frame(*args):
        if getattr(args[0],'embedded_source',None) is None:
            raise Blocked('Missing signed embedded source before frame reconstruction')
        return scope['next_space'](*args)
    saved = stored.saved
    def no_fallback(*unused,**kw):
        raise Blocked('Missing retained source/frame array')
    def only_saved(folder, owner, compute):
        return saved(folder, owner, no_fallback)
    old = sys.getprofile()
    try:
        with ExitStack() as stack:
            stack.enter_context(patch.object(native,'next_space',restored_frame))
            stack.enter_context(patch.object(stored,'saved',only_saved))
            stack.enter_context(patch.object(native.physical,'radial',no_fallback))
            stack.enter_context(patch.object(native.physical.panels,'integrate',no_fallback))
            sys.setprofile(guarded_call)
            fine.run(args)
        raise ValueError('Original frame callback was not reached')
    except Captured:
        check(out.get('status') == 'captured','Missing captured arrays')
    finally:
        sys.setprofile(old)


def products(arrays, raw):
    import numpy as np
    W,H0,g,l = (arrays[k] for k in ('W','H0','gram','local'))
    P = W.T @ H0 @ W
    n = l.shape[0]
    H = np.zeros_like(P)
    H[:-n,:-n] = P[:-n,:-n]
    H[-n:,-n:] = l.T @ g @ l
    return [raw(P),raw(H[:-n,:-n]),raw(H[-n:,-n:]),raw((H+H.T)/2)],P,H


def variants(args):
    import numpy as np
    raw = lambda v: sha256(np.ascontiguousarray(v).tobytes()).hexdigest()
    cfg = json.loads(args.variants.read_bytes())
    parent = args.variants.parent
    path = Path(cfg['input'])
    check(digest(path) == cfg['sha256'],'Different numerical input to BLAS subprocess')
    with np.load(path,allow_pickle=False) as f:
        arrays = {k:f[k] for k in ('W','H0','gram','local')}
    check({k:raw(v) for k,v in arrays.items()} == cfg['raw'],'Different child array payload')
    report = dict(runtime=runtime(),trials=[])
    for wo,ho in [('C','C'),('F','F'),('C','F'),('F','C')]:
        v = dict(arrays,W=np.array(arrays['W'],copy=True,order=wo),H0=np.array(arrays['H0'],copy=True,order=ho))
        got,P,H = products(v,raw)
        row = dict(W=wo,H0=ho,actual=got,matches_432=got==cfg['target'])
        report['trials'].append(row)
        if row['matches_432']:
            hit = parent / 'exact_projection.npz'
            model=(H+H.T)/2
            check(raw(P)==cfg['target'][0] and raw(model)==cfg['target'][-1], 'Different child matrices before exact-model save')
            np.savez_compressed(hit,P=P,H=model,native_H_before_symmetry=H)
            row['hit'] = attach(hit)
            break
    save(parent/'result.json',report)


def try_profiles(a, row, target, results):
    import shutil
    path = a.out / row['input']['file']
    info = row['runtime']['pools'] or []
    openblas = any(v['internal_api']=='openblas' for v in info)
    flags = Path('/proc/cpuinfo')
    can_zen = openblas and platform.machine() in ('x86_64','AMD64') and flags.is_file() and all(
        x in flags.read_text() for x in ('avx2',' fma '))
    for core in ([None,'Zen'] if can_zen else [None]):
        for n in (1,2):
            name = (core or 'default') + '_' + str(n)
            work = a.grid_dir / ('blas_'+name)
            work.mkdir(exist_ok=False)
            config = work/'config.json'
            save(config,dict(input=str(path.resolve()),sha256=row['input']['sha256'],raw=row['input_raw'],target=target))
            env = dict(os.environ)
            env.update({k:str(n) for k in THREADS})
            if core is None:
                env.pop('OPENBLAS_CORETYPE',None)
            else:
                env['OPENBLAS_CORETYPE'] = core
            command = [sys.executable,str(Path(__file__).resolve()),'--variants',str(config)]
            try:
                proc = subprocess.run(command,env=env,capture_output=True,text=True,timeout=100)
            except subprocess.TimeoutExpired:
                results.append(dict(profile=name,status='timeout'))
                continue
            if proc.returncode:
                results.append(dict(profile=name,status='subprocess failed',code=proc.returncode,tail=proc.stderr[-800:]))
                continue
            data = json.loads((work/'result.json').read_bytes())
            results.append(dict(profile=name,**data))
            for trial in data['trials']:
                if trial['matches_432']:
                    old = work/trial['hit']['file']
                    check(digest(old) == trial['hit']['sha256'],'Different matching child matrices')
                    dest = a.out / ('exact_432_projection_'+name+'.npz')
                    shutil.copyfile(old,dest)
                    trial['hit'] = attach(dest)
                    return


def run(a):
    import importlib
    check(a.plan and a.plan_sha256 and a.cache and a.out and a.grid_dir,'Missing signed diagnostic plan or paths')
    check(digest(a.plan) == a.plan_sha256,'Different diagnostic plan')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    q = json.loads(a.plan.read_bytes())
    for mod,h in SOURCES.items():
        check(digest(BASE/'scripts'/(mod+'.py')) == h,'Changed source '+mod)
    fine = importlib.import_module(FINE)
    native = importlib.import_module(NATIVE)
    check(native.physical is importlib.import_module(REPLAY),'Different replay module')
    first,later = (signed(q[k]) for k in ('request_432','request_446'))
    old = fine.origin(first)
    check(fine.origin(later) == old and not first.get('continued_archive') and later.get('continued_archive') and
          fine.signed(later['continued_receipt'])['fine_gram_producer']['physical_request'] == q['request_432'],
          'Different original and restored 425 requests')
    c = fine.Continuation(a,later)
    target = q['old_hashes_in_key_order']
    failed = signed(q['failed_model'])
    check(len(target)==4 and failed['physical_frame']==later['frame'] and failed['operator']==later['operator']
          and failed[KEYS[2]]==target[2] and failed[KEYS[-1]]!=target[-1], 'Different failed model comparison')
    doc = dict(hash_keys=list(KEYS),expected_432=target,observed_446=[failed[k] for k in KEYS],
               requests=[q['request_432'],q['request_446']],archive_direction=None,frame_runs={},profiles=[],
               equilibrium_solves=0,material_source_evaluation='guarded; cache misses stop the diagnostic')
    outfile = a.out/OUT
    doc['archive_direction'] = direction(a,c,target,native)
    save(outfile,doc)
    a.tile_rings=4
    a.kernel_cache_mib=0.
    a.minutes=270.
    for role in ('432','446'):
        row = {}
        doc['frame_runs'][role] = row
        try:
            capture(a,role,q['request_'+role],native,fine,row,target)
        except (Blocked,Exception) as exc:
            row.update(status='blocked',error=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-3000:])
        save(outfile,doc)
    rows = [r for r in doc['frame_runs'].values() if r['status']=='captured']
    if len(rows)==2:
        check(rows[0]['input_raw']==rows[1]['input_raw'],'Different signed inputs between frame replays')
    if rows and not any(r['matches_432'] for r in rows):
        try_profiles(a,rows[0],target,doc['profiles'])
    doc['exact_old_projection_recovered'] = any(r.get('matches_432') for r in rows) or any(
        t['matches_432'] for v in doc['profiles'] for t in v.get('trials',[]))
    save(outfile,doc)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--variants',type=Path)
    for key in ('plan','out','cache','grid-dir'):
        parser.add_argument('--'+key,type=Path)
    parser.add_argument('--plan-sha256')
    args=parser.parse_args()
    if args.variants:
        variants(args)
    else:
        run(args)
