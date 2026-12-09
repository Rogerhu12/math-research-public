"""Recreate the target M28 pose rows in the historical process and grid context."""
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

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io


def exact_workflow(record):
    """The historical workflow lives at repository root, outside the scientific task."""
    root = Path(subprocess.check_output(
        ['git','-C',str(io.BASE),'rev-parse','--show-toplevel'],text=True).strip())
    commit = record['commit']
    io.require(commit=='7c4c1360fe5800b57f072cd615f4410c2ccdc658' and
               record['path']=='.github/workflows/mechanics-q151-extension-4f20805d.yml',
               'Different historical source workflow')
    git = ['git','-C',str(root)]
    if subprocess.run([*git,'cat-file','-e',commit+'^{commit}'],stderr=subprocess.DEVNULL).returncode:
        subprocess.run([*git,'fetch','--no-write-fetch-head','--no-tags','--depth=1',
                        '--filter=blob:none','origin',commit],check=True)
    data = subprocess.check_output([*git,'show',commit+':'+record['path']])
    io.require(len(data)==record['bytes'] and sha256(data).hexdigest()==record['sha256'] and
               sha256(data).hexdigest()=='b0a307fb407e3f9760231de9beb2c2401f0141e9e058405060b29b744e50135c',
               'Different original M28 workflow bytes')
    return data.decode('utf-8')


def matrices(a, p, owner, folder, frozen):
    """Check an existing verified reference or run the single registered target constructor."""
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    original = p['historical_M28']
    dimensions = original['dimensions']
    summary = io.doc(p['M28_summary'])
    target = summary['target_frame_identity']
    members = summary['terminal_arrays']['files']
    remain = folder/'original_M28_target'
    remain.mkdir(parents=True, exist_ok=True)
    report = remain/'construction.json'
    matrix = remain/'A.npz'
    if not report.exists():
        workflow = exact_workflow(original['workflow'])
        run = io.doc(original['run_receipt'])
        io.require(run['source_sha']==original['workflow']['commit'] and str(run['run_id'])=='47213375578' and
                   run['script_sha256']==original['worker'][1] and run['solver_step']=='success' and
                   members['A']['path']=='reference_arrays/A.npz' and
                   run['outputs'][members['A']['path']]['sha256']==members['A']['npz_sha256'] and
                   run['outputs'][members['A']['path']]['npy_raw_payload_sha256']['values.npy']==target['A_sha256'] and
                   summary['parent']['registered_control']['M']==24 and dimensions==[24,24,28],
                   'Different signed M28 calculation or constraint member')
        old = io.doc(p['original_request'])
        frozen_reg = io.doc(old['frozen_model'])
        producer = io.signed(original['worker'])
        params = io.doc(p['seed_model'])['original_parameters']
        native = summary['parent']['registered_control']
        io.require((native['K'],native['radial'],native['angular'],native['penalty'],native['theta_deg'])==
                   (24,96,3072,256,80) and (summary['fixed_K'],summary['coarse_M'],summary['target_M'])==
                   tuple(dimensions) and "paths = {'{cache}': tmp/'q151-cache', '{out}': tmp/'q151-output', '{grid}': tmp/'q151-grid', '{task}': task}" in workflow,
                   'Different M28 physical parameters or original grid scope')
        env = os.environ.copy()
        parent = {k:env.get(k) for k in original['dispatch_keys']}
        for k in original['dispatch_keys']:
            env.pop(k,None)
        env.update(original['workflow_threads'])
        previous=io.doc(original['failed_pose_rows'])
        io.require(previous['matched'] is False and previous['base_M28']==original['prior_base_sha256'] and
                   previous['F51_4227']['expected']==io.doc(p['current'])['report']['pose']['expanded_rows_raw'],
                   'Different previous measured pose-row mismatch')
        io.require(all(("      "+k+": '1'") in workflow for k in original['workflow_threads']) and
                   all(k not in workflow for k in ('OPENBLAS_CORETYPE','BLIS_NUM_THREADS','NPY_DISABLE_CPU_FEATURES')),
                   'Different historical numerical environment declaration')
        with TemporaryDirectory(prefix='M28_original_grid_',dir=a.grid_dir) as tmp:
            fresh = Path(tmp)
            request = dict(workflow=original['workflow'],run=original['run_receipt'],registered_worker=original['worker'],
                        physical_input=p['current'],model=old['frozen_model'],frozen=str(frozen),
                        required_sources=frozen_reg['source_files_sha256'],source_fields=frozen_reg['source_fields_sha256'],
                        cache=str(a.cache),grid=str(fresh/'q151-grid'),out=str(folder),params=params,native=native,
                        owner=owner,expected=target,previous_rows=previous,original_A_file=run['outputs'][members['A']['path']],
                        producer=str(producer),historical_matrix_worker=str(io.signed(original['row_storage'])),
                        parent_env=parent,env_keys=original['dispatch_keys'],expected_env=original['workflow_threads'])
            path = fresh/'request.json'
            io.save(path,request)
            subprocess.run([sys.executable,str(Path(__file__).resolve()),'--child',str(path)],
                           cwd=io.BASE,env=env,check=True)
    note = json.loads(report.read_bytes())
    io.require(note['expected']==target and note['owner']==owner and note['A']['raw']==target['A_sha256']
               and note['A']['bytes']==matrix.stat().st_size and note['A']['sha256']==io.digest(matrix)
               and note.get('H0',{}).get('raw')==target['H0_sha256'] and note.get('complete') is True,
               'The original target pose rows or natural matrix were not recovered')
    with np.load(matrix,allow_pickle=False) as f:
        A = f['values'].copy()
    io.require(A.shape==(6,4119) and raw(A)==target['A_sha256'],'Different kept original M28 rows')
    frame = io.module(original['row_storage'])
    def missing():
        raise ValueError('Missing the completed original natural matrix index')
    H = frame.rows(folder,'target_M28_H0',owner,missing)
    io.require(H.shape==(4119,4119) and raw(H)==target['H0_sha256'],'Different kept original M28 natural matrix')
    return A,H


def child(request):
    cfg=json.loads(request.read_bytes())
    folder=Path(cfg['out'])
    dst=folder/'original_M28_target'
    result=dict(owner=cfg['owner'],expected=cfg['expected'],complete=False,workflow=cfg['workflow'],
                source_run=cfg['run'],producer=cfg['registered_worker'],model=cfg['model'],
                field=cfg['physical_input'],parent_dispatch=cfg['parent_env'],
                child_dispatch={k:os.environ.get(k) for k in cfg['env_keys']},
                historical_reference_member=cfg['original_A_file'],source_equilibrium_called=False,
                old_coordinate_construction_called=False,previous_coordinate_comparisons=cfg['previous_rows'],
                current_field_material_integrations=0,new_equilibria=0,natural_reference_matrix_reconstruction_called=False)
    report=dst/'construction.json'
    frozen=Path(cfg['frozen']).resolve()
    sys.path.insert(0,str(frozen))
    try:
        from contact_cycle_4f20805d import FreeShell, Contact, Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        import numpy as np
        import scipy
        from contact_F15_30deg_fine_4f20805d import raw
        from importlib import import_module
        row_module=import_module(Path(cfg['historical_matrix_worker']).stem)
        io.require(Path(row_module.__file__).resolve()==Path(cfg['historical_matrix_worker']).resolve(),
                   'Different registered matrix retention procedure')
        modules={}
        for typ in (FreeShell,Contact,Experiment,Q151Geometry):
            m=sys.modules[typ.__module__]
            path=Path(m.__file__).resolve()
            io.require(path.parent==frozen and io.digest(path)==cfg['required_sources']['scripts/'+path.name],
                       'Different frozen M28 constructor '+path.name)
            modules[path.name]=io.digest(path)
        cache=Path(cfg['cache'])
        inputs={k:io.digest(cache/io.safe(k)) for k in cfg['source_fields']}
        io.require(inputs==cfg['source_fields'],'Different original M28 material geometry inputs')
        result.update(frozen_sources=modules,physical_inputs=inputs,
                      numeric_runtime=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                      machine=platform.machine(),numpy_configuration=json.loads(json.dumps(np.show_config(mode='dicts'),default=str)),
                      cpu_features={str(k):bool(v) for k,v in getattr(np._core._multiarray_umath,'__cpu_features__',{}).items()}))
        grid=Path(cfg['grid'])
        io.require(not grid.exists(),'The historical M28 grid must start empty')
        grid.mkdir()
        params=Namespace(**cfg['params'])
        params.contact_radial=cfg['native']['radial']
        params.contact_angular=cfg['native']['angular']
        params.penalty=cfg['native']['penalty']
        source=Path(cfg['producer']).read_text()
        io.require(sha256(source.encode('utf-8')).hexdigest()==cfg['registered_worker'][1],'Different M28 constructor source')
        start='        geom=Q151Geometry.from_cache(a.cache)'
        stop='        coarse,fine=shell(mo),shell(mt)'
        measured='        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])'
        io.require(all(source.count(s)==1 for s in (start,stop,measured)) and source.index(start)<source.index(stop)<source.index(measured),
                   'Different M28 target construction boundaries')
        constructor=dedent(source[source.index(start):source.index(stop)+len(stop)])
        env=dict(Q151Geometry=Q151Geometry,FreeShell=FreeShell,p=params,a=Namespace(cache=cache,grid_dir=grid),
                 ko=24,mo=24,mt=28,D=D)
        exec(compile(constructor+'\n'+dedent(measured),str(cfg['producer'])+'::target_pose_rows','exec'),env)
        A=env['A']
        io.require(A.shape==(6,4119) and np.isfinite(A).all(),'Different M28 target row dimensions')
        out=BytesIO()
        np.savez_compressed(out,values=A)
        data=out.getvalue()
        io.write(dst/'A.npz',data)
        gridfile=grid/'ritzgrid6_16_128_0.05000_2.npz'
        result['fresh_grid']=dict(created_files=sorted(x.name for x in grid.iterdir()))
        if gridfile.is_file():
            with np.load(gridfile,allow_pickle=False) as z:
                result['fresh_grid'].update(file=gridfile.name,bytes=gridfile.stat().st_size,sha256=io.digest(gridfile),
                                          arrays={k:dict(shape=list(z[k].shape),raw=raw(z[k])) for k in z.files})
        result['A']=dict(file='A.npz',raw=raw(A),shape=list(A.shape),bytes=len(data),sha256=sha256(data).hexdigest(),
                         matches_original=raw(A)==cfg['expected']['A_sha256'])
        io.save(report,result)
        io.require(result['A']['matches_original'],'Original M28 workflow target A differs; H0 and search were not run')
        def rebuild_natural_reference():
            result['natural_reference_matrix_reconstruction_called']=True
            io.save(report,result)
            return env['fine'].reference_stiffness()
        H=row_module.rows(folder,'target_M28_H0',cfg['owner'],rebuild_natural_reference)
        result['H0']=dict(raw=raw(H),shape=list(H.shape),matches_original=raw(H)==cfg['expected']['H0_sha256'])
        io.require(result['H0']['matches_original'],'Original M28 target natural H0 differs')
        result['complete']=True
        io.save(report,result)
    except Exception as error:
        result['error']=dict(type=type(error).__name__,message=str(error))
        io.save(report,result)
        raise
    finally:
        sys.path.remove(str(frozen))


if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('--child',type=Path,required=True)
    child(cli.parse_args().child)
