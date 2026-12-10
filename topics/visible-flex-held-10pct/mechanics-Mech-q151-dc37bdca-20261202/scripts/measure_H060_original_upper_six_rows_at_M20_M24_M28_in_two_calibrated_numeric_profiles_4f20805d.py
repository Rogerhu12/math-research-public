"""Measure three original H060 six-row control arrays under two isolated numeric profiles."""
from argparse import ArgumentParser, Namespace
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory
from textwrap import dedent
import time
import traceback

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
SCHEMA = 'q151-H060-M20-M24-M28-original-six-controls-two-profiles-v1'
CASE = 'measure-H060-original-M20-M24-M28-six-rows-under-two-CPU-profiles'
RESULT = 'H060_three_original_six_row_controls_under_two_numeric_profiles.json'
SECTION = '161dbe62032b65239d773d649a88b4bebd0616fb932bb67143e1a47c70321ffa'
ORIGINAL_ROW = 'A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])'
ORDERS = (20, 24, 28)
EXPECTED = (
    '2e60a1c55a77b62acff1e46257c33f89f437964fea3900d8733e10c302195d6d',
    '77bbc6336ed8bdd6f93c7c523bfaa0492a8cacafc4550bfa32d53ddf0f341b9a',
    'd071877045664d7197ae115be3936cb402fb1a18504281f9609f854223568376',
)
PROFILES = (
    dict(name='native_defaults', OPENBLAS_CORETYPE=None, NPY_DISABLE_CPU_FEATURES=None),
    dict(name='haswell_numpy_without_AVX512F', OPENBLAS_CORETYPE='Haswell',
         NPY_DISABLE_CPU_FEATURES='AVX512F'),
)
THREADS = {'OPENBLAS_NUM_THREADS':'1', 'OMP_NUM_THREADS':'1', 'MKL_NUM_THREADS':'1',
           'BLIS_NUM_THREADS':'1'}


def raw(array):
    import numpy as np
    return sha256(memoryview(np.ascontiguousarray(array)).cast('B')).hexdigest()


def cpu_info():
    info = Path('/proc/cpuinfo').read_text().split('\n\n', 1)[0]
    fields = dict(line.split(':', 1) for line in info.splitlines() if ':' in line)
    fields = {k.strip():v.strip() for k,v in fields.items()}
    flags = set(fields.get('flags', '').lower().split())
    return dict(machine=platform.machine(), model=fields.get('model name'), flags_known=bool(flags),
                avx2='avx2' in flags, fma='fma' in flags, avx512f='avx512f' in flags)


def blas_runtime():
    """Read dispatch names from libraries already mapped in this child process."""
    import ctypes
    maps=Path('/proc/self/maps')
    if not maps.is_file():
        return []
    paths=set()
    for line in maps.read_text().splitlines():
        fields=line.split(None,5)
        if len(fields)==6 and fields[5].startswith('/'):
            f=Path(fields[5])
            if 'openblas' in f.name.lower() and '.so' in f.name and f.is_file():
                paths.add(f)
    records=[]
    for file in sorted(paths):
        row=dict(library=file.name,architecture=None,configuration=None,num_threads=None)
        try:
            lib=ctypes.CDLL(str(file))
            for label,attr,ctype in (('architecture','get_corename',ctypes.c_char_p),
                ('configuration','get_config',ctypes.c_char_p),('num_threads','get_num_threads',ctypes.c_int)):
                for prefix in ('scipy_openblas_','openblas_'):
                    for suffix in ('','64_','_64_'):
                        fn=getattr(lib,prefix+attr+suffix,None)
                        if fn is None:
                            continue
                        fn.argtypes=[]
                        fn.restype=ctype
                        value=fn()
                        row[label]=value.decode('ascii','replace') if isinstance(value,bytes) else value
                        break
                    if row[label] is not None:
                        break
        except (OSError, ValueError) as exc:
            row['error_type']=type(exc).__name__
        records.append(row)
    return records


def runtime_info():
    import numpy as np
    import scipy
    from numpy._core import _multiarray_umath
    try:
        from threadpoolctl import threadpool_info
    except ImportError:
        pools = None
    else:
        fields = ('user_api','internal_api','prefix','version','num_threads','architecture')
        pools = [{k:p.get(k) for k in fields} for p in threadpool_info()]
    keys = ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES','NPY_ENABLE_CPU_FEATURES',*THREADS)
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                cpu=cpu_info(), environment={k:os.environ.get(k) for k in keys},
                numpy_active_features={k:bool(v) for k,v in _multiarray_umath.__cpu_features__.items()},
                loaded_numeric_libraries=pools, mapped_openblas=blas_runtime())


def exact_sections(path):
    source = path.read_text()
    first = '        geom=Q151Geometry.from_cache(a.cache)'
    last = '        coarse,fine=shell(mo),shell(mt)'
    io.require(source.count(first) == source.count(last) == 1 and
               source.index(first) < source.index(last), 'Different historical shell construction')
    body = dedent(source[source.index(first):source.index(last)+len(last)])
    io.require(sha256(body.encode()).hexdigest() == SECTION and
               source.count('        '+ORIGINAL_ROW+'\n') == 1, 'Different historical row calculation')
    return compile(body, str(path)+'::ordinary_shell_pair', 'exec'), compile(
        ORIGINAL_ROW, str(path)+'::original_six_rows', 'exec')


def store_matching_array(out, order, array, digest):
    import numpy as np
    path = out/'matched_original_controls'/('M%d.npz'%order)
    if not path.is_file():
        buffer = BytesIO()
        np.savez_compressed(buffer, values=array)
        io.write(path, buffer.getvalue())
    with np.load(path, allow_pickle=False) as z:
        io.require(z.files == ['values'] and z['values'].dtype.str == '<f8' and
                   z['values'].shape == array.shape and raw(z['values']) == digest,
                   'Different preserved original control values')
    io.require(path.stat().st_size < 5000000, 'Oversized control-array member')
    return [path.relative_to(out).as_posix(), path.stat().st_size, io.digest(path)]


def measure(cfg):
    import numpy as np
    frozen = Path(cfg['frozen']).resolve()
    sys.path.insert(0, str(frozen))
    try:
        from contact_cycle_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        import q151_ritz
        manifest = cfg['manifest']
        classes = (FreeShell, Q151Geometry)
        for module in [sys.modules[c.__module__] for c in classes]+[q151_ritz]:
            file = Path(module.__file__).resolve()
            io.require(file.parent == frozen and io.digest(file) ==
                       manifest['source_files_sha256']['scripts/'+file.name], 'Different frozen source '+file.name)
        cache = Path(cfg['cache'])
        observed_fields = {k:io.digest(cache/io.safe(k)) for k in manifest['source_fields_sha256']}
        io.require(observed_fields == manifest['source_fields_sha256'], 'Different frozen geometry fields')
        path = Path(cfg['constructor'])
        io.require(io.digest(path) == cfg['constructor_sha256'], 'Different historical constructor source')
        body, row_code = exact_sections(path)
        grid = Path(cfg['grid'])
        grid.mkdir()
        scope = dict(Q151Geometry=Q151Geometry, FreeShell=FreeShell, p=Namespace(**cfg['parameters']),
                     a=Namespace(cache=cache,grid_dir=grid), ko=24, mo=24, mt=28)
        start = time.monotonic()
        exec(body, scope)
        medium, high = scope['coarse'], scope['fine']
        runtime = runtime_info()
        env = runtime['environment']
        profile = cfg['profile']
        io.require(all(env[k] == profile[k] for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')) and
                   env['NPY_ENABLE_CPU_FEATURES'] is None and all(env[k] == v for k,v in THREADS.items()),
                   'Numeric child did not start in its registered profile')
        out = Path(cfg['out'])
        result = dict(profile=profile, owner=cfg['owner'], runtime=runtime, sources=cfg['sources'],
                      frozen_commit=manifest['source_commit'], source_fields=observed_fields,
                      ordinary_M24_M28_section_sha256=SECTION, original_row=ORIGINAL_ROW, measures=[],
                      H0_assemblies=0, W_constructions=0, material_integrations=0, equilibria=0)
        def save():
            result['elapsed_seconds']=time.monotonic()-start
            io.save(Path(cfg['note']), result)
        save()
        # M28 and M24 are the actual pair from the unmodified original construction.
        # M20 uses the same factory after the pair. The row expression stays identical.
        for order, shell in ((28,high),(24,medium),(20,None)):
            if shell is None:
                shell = scope['shell'](20)
            n = (2*order+1)*24*3 + 15
            io.require((shell.K,shell.M,shell.size,shell.h) == (24,order,n,.6) and
                       len(shell.basis.extra) == 15 and shell._reference is None,
                       'Different ordinary material coordinates')
            vals = dict(fine=shell, D=q151_ritz.D)
            before = time.monotonic()
            exec(row_code, vals)
            frame_elapsed = time.monotonic()-before
            A = vals['A']
            io.require(A.shape == (6,n) and A.dtype.str == '<f8' and np.isfinite(A).all() and
                       shell._reference is None, 'Invalid six control rows')
            actual = raw(A)
            expected = EXPECTED[ORDERS.index(order)]
            member = store_matching_array(out,order,A,actual) if actual == expected else None
            result['measures'].append(dict(K=24,M=order,shape=list(A.shape),dtype=A.dtype.str,raw=actual,
                expected_raw=expected,raw_equal=(actual==expected),stored_original=member,
                row_raw=[raw(v) for v in A],row_l2=[float(np.linalg.norm(v)) for v in A],
                source_upper_mask_raw=raw(((shell.grid.d<=.1*q151_ritz.D)&(shell.grid.side>0))[:,None]),
                frame_seconds=frame_elapsed))
            save()
        result['complete']=True
        save()
    finally:
        sys.path.remove(str(frozen))


def run(a):
    ref = [a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p = io.doc(ref)
    entry = [HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)]
    io.require(p['schema']==SCHEMA and p['entry']==entry and p['case']==os.environ['CASE']==CASE and
               p['profiles']==list(PROFILES) and p['expected_A']==list(EXPECTED) and
               p['threads']==THREADS and p['per_profile_seconds']==300 and p['original_section']==SECTION,
               'Different six-row diagnostic request')
    jobpath=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    job=json.loads((io.BASE/jobpath).read_bytes())
    args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
          '--cache','{cache}','--grid-dir','{grid}','--out','{out}']
    io.require(job['name']==CASE and job['script']==HERE.name and job['args']==args,
               'Different registered diagnostic job')
    io.CACHE=a.grid_dir/'registered_git'
    io.FIXED={row['path']:row for row in p['locations']}
    io.require(io.signed(p['io']).resolve()==Path(io.__file__).resolve(),'Different signed transport')
    original=io.signed(p['constructor'])
    manifest=io.doc(p['model'])
    freezer=io.module(p['freezer'])
    base=io.doc(p['parameters'])['original_parameters']
    reg=io.doc(p['registration'])
    io.require([v['A_sha256'] for v in reg['registered'][:3]]==list(EXPECTED) and
               (base['h'],base['nr'],base['nt'],base['K'],base['M'],base['gap'],base['end'])==
               (.6,16,128,12,8,'fixed','free') and base['gtol']==2e-5 and
               manifest['source_commit']=='8107bf2058b0a19ba98825ade2fe11a7da122696',
               'Different original force or frame registrations')
    params=dict(base,contact_radial=96,contact_angular=3072,penalty=256)
    exact_sections(original)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    owner=dict(plan=ref,entry=entry,job=[jobpath.as_posix(),io.digest(io.BASE/jobpath)],case=CASE,
               run=int(os.environ['GITHUB_RUN_ID']),source=os.environ['GITHUB_SHA'],
               attempt=int(os.environ['GITHUB_RUN_ATTEMPT']))
    report=dict(schema=SCHEMA,owner=owner,actual_host=cpu_info(),profiles=[],complete=False,
                H0_assemblies=0,W_constructions=0,material_integrations=0,equilibria=0)
    def save():
        io.save(a.out/RESULT,report)
    save()
    with TemporaryDirectory(dir=a.grid_dir) as temporary:
        frozen,upstream=freezer.freeze(Path(temporary),manifest)
        report['frozen_sources']=manifest['source_files_sha256']
        report['actual_upstream_sources']=upstream
        save()
        for profile in PROFILES:
            name=profile['name']
            output=a.out/(name+'.json')
            env=os.environ.copy()
            for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES','NPY_ENABLE_CPU_FEATURES'):
                env.pop(key,None)
            env.update(THREADS)
            env.update({k:v for k,v in profile.items() if k!='name' and v is not None})
            cfg=dict(owner=owner,profile=profile,manifest={k:manifest[k] for k in
                     ('source_commit','source_files_sha256','source_fields_sha256')},
                     parameters=params,constructor=str(original),constructor_sha256=p['constructor'][1],
                     sources={k:p[k] for k in ('constructor','model','freezer','parameters','registration')},
                     frozen=str(frozen.resolve()),cache=str(a.cache.resolve()),grid=str(Path(temporary).resolve()/name),
                     out=str(a.out.resolve()),note=str(output.resolve()))
            call=Path(temporary)/(name+'.json')
            io.save(call,cfg)
            rec=dict(profile=name,returncode=None,timeout=False,observed=None)
            try:
                proc=subprocess.run([sys.executable,str(HERE),'--child',str(call.resolve())],
                                    env=env,timeout=p['per_profile_seconds'],cwd=io.BASE)
                rec['returncode']=proc.returncode
            except subprocess.TimeoutExpired:
                rec['timeout']=True
            if output.is_file():
                observed=json.loads(output.read_bytes())
                io.require(observed['owner']==owner and observed['profile']==profile,
                           'Different numeric measurement owner')
                rec['observed']=[output.name,output.stat().st_size,io.digest(output)]
                rec['complete']=observed.get('complete') is True
                rec['orders']=[dict(M=x['M'],raw=x['raw'],match=x['raw_equal'],
                                    original_member=x['stored_original']) for x in observed['measures']]
            report['profiles'].append(rec)
            save()
    report['complete']=all(r['returncode']==0 and r.get('complete') and len(r['orders'])==3
                           for r in report['profiles']) and len(report['profiles'])==2
    save()
    io.require(report['complete'],'One or more isolated control calculations did not complete')


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--child':
        call=json.loads(Path(sys.argv[2]).read_bytes())
        try:
            measure(call)
        except Exception as exc:
            out=Path(call['note'])
            note=json.loads(out.read_bytes()) if out.is_file() else dict(owner=call['owner'],
                profile=call['profile'],measures=[],complete=False)
            note['error']=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
            io.save(out,note)
            raise
    else:
        parser=ArgumentParser(description=__doc__)
        for name in ('plan','cache','grid-dir','out'):
            parser.add_argument('--'+name,type=Path,required=True)
        parser.add_argument('--plan-sha256',required=True)
        a=parser.parse_args()
        try:
            run(a)
        except Exception as exc:
            io.save(a.out/'H060_six_original_control_rows_probe_stop.json',
                    dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc(),
                         H0_assemblies=0,W_constructions=0,material_integrations=0,equilibria=0))
            raise
