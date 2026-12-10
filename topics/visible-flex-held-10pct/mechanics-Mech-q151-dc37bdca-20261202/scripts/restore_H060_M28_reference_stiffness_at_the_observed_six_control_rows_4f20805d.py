"""Recover the missing M28 natural matrix only at the expected physical row signature."""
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
SCHEMA = "q151-H060-original-M28-reference-at-matched-control-rows-v1"
CASE = "H060-M28-reference-at-the-registered-natural-six-control-rows"
PRECEDING_CASE = "measure-H060-original-M20-M24-M28-six-rows-under-two-CPU-profiles"
PRECEDING = ["scripts/measure_H060_original_upper_six_rows_at_M20_M24_M28_in_two_calibrated_numeric_profiles_4f20805d.py","b680d66ac2da0343a0fb97d1e4cc975fda5748c5057f993d31f4b268516128ad"]
RESULT = "H060_original_M28_reference_at_matched_control_rows.json"
EXPECTED_H = "2f45233884373a56529cc5150bdaffd98efe507b2cadf0c52b003c8c00d1a808"
TANGENT = 'd80ad3365395132d09642b981209a03c9f2a77c749b632358c6f3b2d8ab2422f'
FREE = 'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd'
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


def save_natural(out,H):
    import numpy as np
    files=[]
    for first in range(0,len(H),128):
        part=np.ascontiguousarray(H[first:first+128])
        path=out/'M28_reference'/('%04d.npz'%first)
        buf=BytesIO()
        np.savez(buf,values=part)
        io.require(len(buf.getvalue())<5000000,'Overlarge natural array block')
        io.write(path,buf.getvalue())
        with np.load(path,allow_pickle=False) as z:
            io.require(z.files==['values'] and raw(z['values'])==raw(part),'Different persisted natural rows')
        files.append(dict(first=first,count=len(part),raw=raw(part),
            member=[path.relative_to(out).as_posix(),path.stat().st_size,io.digest(path)]))
    return dict(shape=list(H.shape),raw=raw(H),parts=files)


def calibrated_natural(shell,order,A,observed,cfg,report,save):
    import inspect
    import numpy as np
    # This comparison is a numerical fingerprint of the F27 sample,
    # not evidence that the M28 frame used the same physical chart.
    samples=dict(grid_y0=shell.grid.y0,weights=shell.weights,extra_0=shell.basis.extra[0],
                 extra_14=shell.basis.extra[14])
    report['F27_geometry']={k:dict(same=raw(v)==cfg['F27'][k]['original_raw'],
        earlier=raw(v)==cfg['F27'][k]['fresh_raw']) for k,v in samples.items()}
    report['ordinary_row_match']=observed==EXPECTED[ORDERS.index(order)]
    report['accepted_input']=False
    save()
    if not report['ordinary_row_match']:
        report['status']='different six rows on this machine'
        return
    fs=shell.reference_stiffness.__func__
    tangent=fs.__globals__['reference_tangent']
    for fn,expected in ((fs,FREE),(tangent,TANGENT)):
        file=Path(inspect.getsourcefile(fn)).resolve()
        io.require(file.parent==Path(cfg['frozen']).resolve() and io.digest(file)==expected,
                   'Different original zero-field tangent assembly')
    io.require(shell._reference is None and shell.size==4119 and shell.s.size==4121 and
               order==28 and shell.h==.6 and report['H0_assemblies']==0,'Different historical shell')
    report['status']='assembling original M28 reference'
    save()
    start=time.monotonic()
    H=shell.reference_stiffness()
    io.require(H.shape==(4119,4119) and H.dtype.str=='<f8' and
               np.isfinite(H).all() and np.array_equal(H,H.T),'Invalid assembled matrix')
    report['H0_assemblies']=1
    rows=cfg['registered_H0']['blocks']
    flags=[raw(H[i:i+128])==rows[i//128]['original'] for i in range(0,len(H),128)]
    report.update(seconds_for_H0=time.monotonic()-start,natural=raw(H),
        matching_blocks=sum(flags),same_as_previous=raw(H)==cfg['registered_H0']['raw'])
    if report['natural']!=EXPECTED_H:
        report['status']='different natural tangent'
        return
    io.require(len(flags)==33 and all(flags),'Inconsistent row and whole-input measures')
    folder=Path(cfg['out'])
    report.update(A_matrix=store_matching_array(folder,order,A,observed),
        H_matrix=save_natural(folder,H),accepted_input=True,status='registered natural matrix available')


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
        order=28
        shell=high
        vals=dict(fine=shell,D=q151_ritz.D)
        exec(row_code,vals)
        A=vals['A']
        io.require(A.shape==(6,4119) and A.dtype.str=='<f8' and np.isfinite(A).all() and
                   shell._reference is None,'Invalid original six control rows')
        result['measures'].append(dict(M=28,raw=raw(A),raw_equal=(raw(A)==EXPECTED[2])))
        calibrated_natural(shell,28,A,raw(A),cfg,result,save)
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
               p['threads']==THREADS and p['per_profile_seconds']==7200 and p['original_section']==SECTION,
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
    observations=io.doc(p['controls'])
    previous=io.doc(p['previous_stage'])['original_H0_comparison']
    factors=io.doc(p['different_chart'])['documented_F27_factor_comparisons']
    io.require(observations['complete'] and observations['owner']['run']==48547156476 and
               observations['owner']['case']==PRECEDING_CASE and
               observations['owner']['entry']==PRECEDING and
               previous['expected']==EXPECTED_H and not previous['matched'] and
               len(previous['blocks'])==33 and reg['registered'][2]['H0_sha256']==EXPECTED_H,
               'No matching original natural target')
    selected=p['selected']
    io.require(observations['actual_host']['avx512f'] is False and
               [t['profile'] for t in observations['profiles']]==[q['name'] for q in PROFILES] and
               all(t['complete'] and {z['M']:z['match'] for z in t['orders']}=={20:True,24:False,28:False}
                   for t in observations['profiles']) and selected=='native_defaults',
               'Expected the two distinct requests on the same non-AVX512 host')
    report.update(requested_profile=selected,reference_ready=False,
                  earlier_features=observations['actual_host'])
    if report['actual_host']['avx512f'] is not True:
        report.update(status='No different CPU capability; no further rows computed',eligible_host=False)
        save()
        return
    report['eligible_host']=True
    with TemporaryDirectory(dir=a.grid_dir) as temporary:
        frozen,upstream=freezer.freeze(Path(temporary),manifest)
        report['frozen_sources']=manifest['source_files_sha256']
        report['actual_upstream_sources']=upstream
        save()
        for profile in (next(x for x in PROFILES if x['name']==selected),):
            name=profile['name']
            output=a.out/(name+'.json')
            env=os.environ.copy()
            for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES','NPY_ENABLE_CPU_FEATURES'):
                env.pop(key,None)
            env.update(THREADS)
            env.update({k:v for k,v in profile.items() if k!='name' and v is not None})
            cfg=dict(registered_H0=previous,F27=factors,owner=owner,profile=profile,manifest={k:manifest[k] for k in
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
                rec['match']=observed.get('ordinary_row_match')
                rec['ready']=observed.get('accepted_input',False)
                rec['status']=observed.get('status')
                rec['natural']=observed.get('natural')
                rec['matching_blocks']=observed.get('matching_blocks')
                report['H0_assemblies']=observed['H0_assemblies']
                if rec['ready']:
                    io.require(observed['natural']==EXPECTED_H and observed['matching_blocks']==33,
                               'Different saved original 0.6 mm matrix')
                    report['input']=dict(A=observed['A_matrix'],H0=observed['H_matrix'],rows=EXPECTED[2])
            report['profiles'].append(rec)
            save()
    report['complete']=bool(len(report['profiles'])==1 and rec['returncode']==0 and rec.get('complete'))
    report['reference_ready']=bool(report['complete'] and rec.get('ready'))
    save()
    io.require(report['complete'],'Requested isolated assembly did not finish')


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
            io.save(a.out/'H060_M28_reference_stop.json',
                    dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc(),
                         H0_assemblies=None,W_constructions=0,material_integrations=0,equilibria=0))
            raise
