"""Recover the 0.2-mm K12 natural inputs from signed, already measured reference arrays."""
import argparse
from hashlib import file_digest, sha256
import importlib
from io import BytesIO
import json
import os
from pathlib import Path
import platform
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

THREADS=('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS')
for key in THREADS:
    os.environ[key]='1'

import numpy as np
import scipy

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
CASE='read-H020-K12-original-natural-metric-from-the-preserved-F15-geometry'
SCHEMA='q151-H020-K12-natural-inputs-from-signed-F15-geometry-v1'
OUTPUT='actual_H020_K12_reference_from_preserved_material_inputs.json'
GRID=('q','u','d','dq','dqq','side','w','polar','polq','polqq','y0','yr','samples','spec','k')
WITNESS_GRID=GRID[:11]
SHAPES={'A':(6,627),'H0':(627,627),'W':(627,621)}
OLD_A='reference_arrays/old_A_sync.npz'


def require(value, reason):
    if not value:
        raise ValueError(reason)


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream,'sha256').hexdigest()


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def signed(ref):
    path=(BASE/ref[0]).resolve()
    require(path.is_relative_to(BASE) and digest(path)==ref[1], 'Different input '+ref[0])
    return path


def doc(ref):
    return json.loads(signed(ref).read_bytes())


def module(ref):
    path=signed(ref)
    obj=importlib.import_module(path.stem)
    require(Path(obj.__file__).resolve()==path,'Different imported module '+path.name)
    return obj


def write_report(path,value):
    data=(json.dumps(value,indent=2,allow_nan=False)+'\n').encode()
    require(len(data)<100000,'Reference report exceeds its storage budget')
    tmp=path.with_suffix('.part')
    tmp.write_bytes(data)
    tmp.replace(path)


def export(path, value):
    tmp=path.with_suffix('.part')
    with tmp.open('wb') as stream:
        np.savez_compressed(stream,values=value)
    tmp.replace(path)
    with np.load(path,allow_pickle=False) as bank:
        require(set(bank.files)=={'values'} and raw(bank['values'])==raw(value),'Changed exported matrix')
    return dict(member=path.name,bytes=path.stat().st_size,sha256=digest(path),raw=raw(value),
                shape=list(value.shape),dtype=value.dtype.str)


def checked_array(z, name, item):
    info=z.getinfo(name)
    require(0<info.file_size<10000000,'Invalid original matrix member size')
    data=z.read(info)
    require(sha256(data).hexdigest()==item['npz_sha256'],'Different original array '+name)
    with np.load(BytesIO(data),allow_pickle=False) as bank:
        require('values' in bank.files,'Missing saved array '+name)
        value=np.ascontiguousarray(bank['values'])
    require(raw(value)==item['raw_sha256'] and list(value.shape)==item['shape'] and
            value.dtype.str==item['dtype'] and np.isfinite(value).all(),'Different original payload '+name)
    return value


def captured(a,p,manifest,report):
    h4=module(p['H040_access'])
    cfg=h4.signed(h4.REQUEST)
    spec=h4.originals(cfg)[0]
    backup=h4.signed(p['H040_preserved_input'])['preserved_input']
    require(spec['archive_id']==15897957702 and backup['archive']['archive_id']==16331937437,
            'Different retained reference input')
    folder=a.grid_dir/'retained_F15'
    folder.mkdir(parents=True,exist_ok=True)
    archive=folder/'15897957702.zip'
    h4.place_preserved(cfg,backup,spec,archive,folder/'backup')
    require(archive.stat().st_size==spec['archive_bytes'] and digest(archive)==spec['archive_sha256'],
            'Different original geometry archive')
    witness=p['witness_647']['hashes']
    with ZipFile(archive) as z:
        require(len(set(z.namelist()))==len(z.namelist()),'Repeated capture member')
        name,n,h=p['captured_index']
        data=z.read(name)
        require(len(data)==n and sha256(data).hexdigest()==h,'Different geometry capture index')
        index=json.loads(data)
        require(index['owner']['source_geometry']==manifest['source_fields_sha256'] and
                len(index['arrays'])==84 and index['enrichment_order'][:15]==index['owner']['phase']['retained'],
                'Different original geometry or material directions')
        names=['grid_'+k for k in GRID]+['basis_'+k+'_'+str(i) for k in ('B','H') for i in range(3)]+[
            'extra_'+str(i) for i in range(15)]+['weights']
        values={}
        for key in names:
            item=index['arrays'][key]
            values[key]=checked_array(z,item['path'],item)
        old=checked_array(z,OLD_A,p['old_sync_control'])
    expected={'grid_'+k for k in WITNESS_GRID}|{'basis_'+k+'_'+str(i) for k in ('B','H') for i in range(3)}|{
        'extra_'+str(i) for i in range(15)}|{'weights'}
    actual={k:raw(values[k]) for k in expected}
    require(set(witness)==expected and len(actual)==33 and actual==witness,
            'Different K12 inputs from the actual control-row observation')
    report['captured']=dict(original=spec,backup=backup['archive'],index=p['captured_index'],
        archive_arrays={k:index['arrays'][k] for k in names},original_order=index['enrichment_order'][:15],
        actual_647_matches=actual,source_fields=manifest['source_fields_sha256'])
    return values,old


def extra_control(a,p,target,report):
    binding=p.get('verified_control_archive')
    if binding is None:
        return None
    e=binding['original_execution']
    require(e['run_id']==48564203999 and e['job_id']==149214486129 and e['attempt']==1 and
            e['source_commit']=='7f78f943087e06d30ed766dd5fb8406c12d95f18' and
            e['case']=='read-H020-H060-original-upper-control-columns-from-two-measured-frames' and
            all(binding['archive'][k]==e[k] for k in ('run_id','job_id','source_commit')) and
            binding['archive']['archive_name']=='q151-extension-%d-1-%s'%(e['run_id'],e['case']) and
            binding['original_step_conclusions']['7']=='success','Different completed control extraction')
    arc=a.grid_dir/'original_upper_controls.zip'
    used=module(p['transport']).original_download(binding,arc)
    require(used['name']==e['case'] and digest(arc)==binding['archive']['archive_sha256'],
            'Different exact control run')
    with ZipFile(arc) as z:
        require(len(set(z.namelist()))==len(z.namelist()),'Duplicate original control member')
        name,size,h=binding['report_member']
        require(name=='actual_upper_control_columns_from_preserved_matrices.json' and z.getinfo(name).file_size==size<100000,
                'Different control report size')
        data=z.read(name)
        require(sha256(data).hexdigest()==h,'Different control report')
        case=json.loads(data)['cases']['H020_K12']
        require(case['registered']==target,'Different K12 control target')
        item=case['recovered']
        report['checked_control_archive']=dict(execution=e,archive=binding['archive'],report=binding['report_member'],
                                               recovered=item)
        if item is None:
            return None
        require(item['member']=='original_upper_H020_K12.npz' and item['shape']==[6,627] and
                item['raw']==target and z.getinfo(item['member']).file_size==item['bytes'],
                'Different original K12 control row registration')
        return checked_array(z,item['member'],dict(shape=[6,627],dtype='<f8',raw_sha256=target,npz_sha256=item['sha256']))


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=doc(ref)
    require(p['schema']==SCHEMA and p['case']==os.environ['CASE']==CASE and signed(p['entry'])==HERE and
            (Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE,'Different entry or case')
    j=dict(name=CASE,script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
                                           '--grid-dir','{grid}','--out','{out}'])
    request=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    require(json.loads(a.plan.with_name(a.plan.stem+'_job.json').read_bytes())==j and Path(request).name==request and
            [v for v in json.loads((BASE/'parameters'/request).read_bytes())['jobs'] if v['name']==CASE]==[j],
            'Different numerical-input command')
    anchor=doc(p['K12_request'])['anchor']
    expected={k:anchor['physical_frame'][k+'_sha256'] for k in SHAPES}
    require(anchor['h_mm']==.2 and (anchor['physical_frame']['shell_allowed'],anchor['physical_frame']['free_fingers'])==(621,2)
            and expected==p['registered_K12'],'Different historical frame')
    manifest=doc(p['frozen'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(a.out.resolve()!=a.grid_dir.resolve() and not a.grid_dir.resolve().is_relative_to(a.out.resolve()),
            'Keep numerical inputs outside the publication folder')
    cpu=Path('/proc/cpuinfo')
    model=features=None
    if cpu.is_file():
        cpuinfo=cpu.read_text().splitlines()
        model=next((line.split(':',1)[1].strip() for line in cpuinfo if line.startswith('model name')),None)
        features=next((line.split(':',1)[1].strip().split() for line in cpuinfo if line.startswith('flags')),None)
    report=dict(schema=SCHEMA,entry=p['entry'],request=ref,case=CASE,expected=expected,complete=False,
                commits=dict(run=os.environ.get('GITHUB_RUN_ID'),source=os.environ.get('GITHUB_SHA')),
                runtime=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                             machine=platform.machine(),model=model,AVX512F=None if features is None else 'avx512f' in features,
                             environment={key:os.environ.get(key) for key in (*THREADS,'OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES')}),
                matrices={},checked_control_archive=None,accepted_field_evaluations=0,contact_evaluations=0,
                equilibrium_solves=0,natural_stiffness_assemblies=0)
    out=a.out/OUTPUT
    def save():
        write_report(out,report)
    def observe(name,value):
        require(value.shape==SHAPES[name] and value.dtype==np.dtype('<f8') and np.isfinite(value).all(),
                'Nonfinite or different matrix dimensions: '+name)
        signature=raw(value)
        hit=signature==expected[name]
        report['matrices'][name]=dict(shape=list(value.shape),raw=signature,registered=expected[name],equal=hit,
            member=export(a.out/('original_K12_'+name+'.npz'),value) if hit else None)
        save()
        return hit
    save()
    values,old=captured(a,p,manifest,report)
    save()
    candidate=extra_control(a,p,expected['A'],report)
    freezer=module(p['freezer'])
    with TemporaryDirectory(prefix='captured-K12-',dir=a.grid_dir) as td:
        tmp=Path(td)
        frozen,_=freezer.freeze(tmp,manifest)
        inputs={name:manifest['source_files_sha256']['scripts/'+name+'.py'] for name in ('q151_ritz','ritz_tangent','free_shell_4f20805d')}
        previous_path=list(sys.path)
        held={name:sys.modules.pop(name) for name in inputs if name in sys.modules}
        try:
            sys.path.insert(0,str(frozen))
            r,t,f=(importlib.import_module(name) for name in inputs)
            for name,mod in zip(inputs,(r,t,f),strict=True):
                path=(frozen/(name+'.py')).resolve()
                require(Path(mod.__file__).resolve()==path and digest(path)==inputs[name], 'Different original numerical source '+name)
            require(f.reference_tangent is t.reference_tangent and f.Grid is r.Grid and f.Ritz is r.Ritz,
                    'Different frozen tangent implementation')
            grid=tmp/'grid'
            grid.mkdir()
            # Use the original Grid cache entry to keep the actual stored grid
            # and Fourier representation while retaining the exact constructor.
            file=grid/'ritzgrid6_16_128_0.05000_2.npz'
            np.savez(file,**{key:values['grid_'+key] for key in GRID})
            shell=f.FreeShell(tmp,16,128,12,8,.2,grid_dir=grid)
            require(shell.size==627 and shell.s.size==629 and shell.s.basis is shell.basis and
                    shell.basis.shape==(17,12,3) and (shell.K,shell.M,shell.h)==(12,8,.2),'Different native dimensions')
            require(all(raw(getattr(shell.grid,k))==raw(values['grid_'+k]) for k in GRID),
                    'Original Grid modified a captured array')
            require(list(shell.enrichment)==report['captured']['original_order'],'Different original enrichment order')
            report['initial_native_on_captured_grid']=dict(B=[raw(v) for v in shell.basis.B],
                H=[raw(v) for v in shell.basis.H],extra=[raw(v) for v in shell.basis.extra],weights=raw(shell.weights))
            shell.basis.B=[values['basis_B_'+str(i)] for i in range(3)]
            shell.basis.H=[values['basis_H_'+str(i)] for i in range(3)]
            shell.basis.extra=[values['extra_'+str(i)] for i in range(15)]
            shell.weights=shell.s.weights=values['weights']
            require(shell._reference is None and shell.s.Cm==f.E*.2/(2*(1-f.NU**2)) and
                    shell.s.Cb==f.E*.2**3/(24*(1-f.NU**2)),'Prior reference or different .2-mm material')
            A=shell.frame(((shell.grid.d<=.1*r.D)&(shell.grid.side>0))[:,None])
            source='original frame function on the literal grid'
            report['control_candidates']=dict(live=raw(A),retained_upper=raw(old[:6]),
                                        measured_676=None if candidate is None else raw(candidate))
            if raw(A)!=expected['A']:
                if raw(old[:6])==expected['A']:
                    A=np.ascontiguousarray(old[:6])
                    source='first six measured synchronous rows'
                elif candidate is not None:
                    A=candidate
                    source='exact measured control from the verified archive'
            report['control_source']=source
            a_ok=observe('A',A)
            report['actual_tangent_inputs']=dict(Cm=shell.s.Cm,Cb=shell.s.Cb,
                inverse_metric=[raw(v) for v in shell.s.ai],inverse_determinant=raw(shell.s.detai),
                zero_phase=[raw(v) for v in shell.s.phase_fields(0.)],selected_indices=raw(np.arange(2,629)),
                meridian_rows=168,meridians_per_batch=2,material_order=['membrane','bending'],
                tangent_source=inputs['ritz_tangent'])
            save()
            H=shell.reference_stiffness()
            report['natural_stiffness_assemblies']=1
            h_ok=observe('H0',H)
            if h_ok and a_ok:
                W=shell.whitener(A)
                report['projected_eigen_ratio_min']=shell.last_whitened_min
                observe('W',W)
            report['complete']=True
            report['all_original_inputs_recovered']=all(report['matrices'].get(k,{}).get('equal',False) for k in expected)
            save()
        finally:
            sys.path[:]=previous_path
            for name in inputs:
                sys.modules.pop(name,None)
            sys.modules.update(held)
    return 0


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    raise SystemExit(run(parser.parse_args()))
