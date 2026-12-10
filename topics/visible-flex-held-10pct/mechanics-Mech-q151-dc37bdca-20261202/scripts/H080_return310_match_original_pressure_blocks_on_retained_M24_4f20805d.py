"""Match only the 36 missing pressure columns against the measured 310-degree reference.

The 3555-dimensional arrays are rebuilt solely from previously stored blocks.
No deformed equilibrium, contact iteration or M24 integration is performed.
"""
import argparse
import json
import os
from pathlib import Path
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
import urllib.request
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PROBE=["scripts/inspect_H080_return310_saved_TOTAL_and_pressure36_natural_scale_inputs_4f20805d.py","0fb9eb9b42ff56fb6f29fea925f9a8009e1855e3fdf5ad879d4ed06fd3c5e847"]
REQUEST=["parameters/inspect_H080_return310_saved_TOTAL_and_pressure36_natural_scale_inputs_4f20805d.json","6e0265601ca06537d47523781d8119c516beb7209ff654489354b56f0e1af313"]
BORDER=["scripts/contact_pressure_retained_phase_frame_4f20805d.py","95288be801c8f2ebab807b1b6a1d5a2f9cfc6f94f245ff90bbf16822690e909f"]
OUTPUT='actual_H080_return310_original_pressure_border.json'
probe=io.module(PROBE)
provider=io.module(probe.PROVIDER)
check=io.require
raw=probe.raw


def test(a,report):
    p=io.doc(REQUEST)
    base=provider.settings(probe.PROVIDER_REQUEST)
    docs,_=provider.documents(base)
    check(p['cache']['constructor_request']==probe.PROVIDER_REQUEST and
          p['original_reference']==base['source_tables']['pressure_reference'],
          'Different old pressure inputs')
    root=a.grid_dir
    root.mkdir(parents=True,exist_ok=True)
    origin=provider.archive_to(p['cache'],root/'M24_download'/'previous_cache')
    with ZipFile(origin) as bank:
        cache=provider.cache_record(bank,p['cache'])
        check(cache['M24_actual']==cache['M24_expected'] and cache['M24_operator_payloads_identical']
              and cache['M24_A_raw_identical'],'Different signed M24 inputs')
    stage=SimpleNamespace(grid_dir=root/'M24_download',out=root/'retained_M24')
    stage.out.mkdir(parents=True,exist_ok=True)
    recovered=provider.restore_partial(dict(base,continued=p['cache']),stage)
    check(recovered['restored_files']==75 and provider.checkpoint_index(stage.out)==cache['natural_checkpoint_index'],
          'Different retained M24 natural columns')
    runtime=SimpleNamespace(cache=a.cache,grid_dir=root/'inputs',out=root/'natural_inputs')
    for item in [runtime.grid_dir,runtime.out]:
        item.mkdir(parents=True,exist_ok=True)
    ancestor=provider.phase_parent(runtime,docs)
    start=time.monotonic()
    def guard():
        if time.monotonic()-start>2400:
            raise TimeoutError('Pressure frame only')
    with provider.frozen_bulk(runtime,docs,ancestor['root'],guard) as (bulk,kept,added,old,geometry):
        _,A,_=provider.literal_M24_controls(runtime,docs,kept,added)
        W,H,m24=probe.retained_m24(SimpleNamespace(out=root),provider,docs,ancestor,kept,added,A,cache)
        bulk._reference=H
        report['original_M24']=m24['actual']
        check(W.shape==(3555,3548) and H.shape==(3555,3555) and bulk.size==3555,'Different M24 dimensions')
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell
        frame=io.module(provider.PRESSURE)
        border=io.module(BORDER)
        ref=docs['pressure_reference']
        patches=ref['owner']['patches']
        check(patches==docs['pressure_summary']['frame']['patches'],'Different pressure support')
        foot=Footprints(patches)
        shell=augmented_shell(bulk,foot)
        check(shell.size==3591 and foot.size==36,'Different pressure directions')
        from q151_ritz import D
        live=np.vstack([shell.frame(((shell.grid.d<=.1*D)&(shell.grid.side==1))[:,None]),
                        shell.frame(((shell.grid.d<=.1*D)&(shell.grid.side==-1))[:,None])[-1]])
        check(live.shape==(7,3591) and not np.any(live[:,3555:]),'Changed support of pole rows')
        report['fresh_row_raw']=raw(live[:,:3555])
        report['fresh_control_difference']=float(np.max(abs(live[:,:3555]-A)))
        expected={key:item['raw_sha256'] for key,item in ref['arrays'].items()}
        report['expected']=expected
        cross,small=border.material_border(bulk,foot)
        arrays=dict(cross=cross,small=small)
        match=all(raw(value)==expected[key] for key,value in arrays.items())
        report['material_border_equal']=match
        if match:
            def measured(x,y):
                check(x is bulk and y is foot,'Different natural border')
                return cross,small
            with patch.object(border,'material_border',measured):
                arrays,info=frame.frame(shell,bulk,foot,A,W,H,None,guard)
            report['derived']=info
            check(info['common_native_metric'] and set(arrays)==set(expected),'Unresolved original metric')
        report['actual']={k:raw(x) for k,x in arrays.items()}
        report['equal']={k:report['actual'].get(k)==h for k,h in expected.items()}
        report['cache_ready']=all(report['equal'].values())
        report['retained']={}
        for k,v in arrays.items():
            if report['equal'][k]:
                item=probe.array_file(a.out/'measured_pressure36'/(k+'.npz'),a.out,dict(values=v))
                report['retained'][k]=item


def run(a):
    plan=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(plan)
    check(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
          p['case']==os.environ['CASE'] and p['original_probe']==REQUEST and
          p['target_run']==47455070554,'Changed authority for matching reference')
    a.out.mkdir(parents=True,exist_ok=True)
    ft=np._core._multiarray_umath.__cpu_features__
    report=dict(plan=plan,run=os.environ['GITHUB_RUN_ID'],native={k:bool(ft.get(k)) for k in
                ('AVX512F','AVX2','FMA3')},blas=os.getenv('OPENBLAS_CORETYPE'),
                numpy=os.getenv('NPY_DISABLE_CPU_FEATURES'),equilibrium_solves=0,
                new_M24_integration=0,cache_ready=False)
    transport=io.module(provider.TRANSPORT)
    limits=io.module(provider.RATE)
    check(io.digest(Path(transport.recover.__file__))==limits.ORIGINAL_SHA256,
          'Different original transport')
    waiter=limits.RateWait(urllib.request.OpenerDirector.open,time.time()+limits.WAIT_BUDGET_SECONDS)
    def limited(opener,fullurl,*args,**kw):
        return waiter.open(opener,fullurl,*args,**kw)
    try:
        with patch.object(urllib.request.OpenerDirector,'open',limited):
            test(a,report)
    except Exception as exc:
        report.update(reason=str(exc),trace=traceback.format_exc()[-3100:])
        raise
    finally:
        probe.save(a.out/OUTPUT,report)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
