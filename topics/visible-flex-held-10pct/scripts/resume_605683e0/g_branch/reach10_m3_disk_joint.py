"""Use the original 73-state/97-BC outer solve on the first complete physical Dirichlet response."""
import argparse
import gzip
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import time
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_provider import CONFIG,METRIC_SHA,physical_port,provider

HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]
DESIGN=SCRIPTS/'resume_20261128/design'
sys.path[:0]=[str(SCRIPTS),str(DESIGN),str(SCRIPTS/'resume_m3')]
import prefix_resource_driver_v5 as resource
import analytic_delta_jac_adapter as adapter
import accepted_newton_nodal_checkpoint as accepted_steps
from reach10_m3_native_stage import literal_column


def watch(field,events,source,done,errors):
    seen=set()
    def scan():
        for journal,kind in [('nodal-checkpoints.jsonl','pre-j'),('accepted-newton-nodal-checkpoints.jsonl','post-step')]:
            path=field/journal
            if not path.is_file():continue
            for line in path.read_bytes().splitlines(keepends=True):
                if not line.endswith(b'\n'):continue
                row=json.loads(line);name=row['file']
                if name in seen:continue
                f=field/name
                if dn.hashfile(f)!=row['sha256']:raise ValueError('Changed original prefix checkpoint')
                seen.add(name);folder=events/(kind+'-'+f.stem);folder.mkdir()
                (folder/name).hardlink_to(f)
                dn.dump(folder/'return.json',dict(complete_original_step=row,scientific_source=source))
                dn.publish(folder)
    try:
        while not done.wait(.4):scan()
        scan()
    except Exception as error:
        errors.append(error)


def main(args):
    archive=dn.unique(args.archive,'run.json').parent
    accepted=dn.read(archive/'return.json');record=dn.read(archive/'run.json')
    if (accepted['kind']!='finite-accept' or accepted['G']!=.0023908762500000004
            or not accepted['finite_prefix_accepted'] or record['modes']!=24
            or any(dn.hashfile(archive/name)!=value for name,value in accepted['sha256'].items())):
        raise ValueError('Expected genuine previously accepted stage-five physical prefix')
    raw=record['raw_return'];rawfile=archive/raw['file']
    if (dn.hashfile(rawfile)!='8f0bf9e0d17e858c438f83c9f59ab27c4a518479d6973af9fa1a5336518ca70c'
            or dn.hashfile(archive/'physical.npz')!=record['physical_sha256'] or not raw['success']
            or raw['rms']>2e-7 or record['prefix_audit']['metric_l1']>1e-6):
        raise ValueError('Source field changed')
    with np.load(rawfile,allow_pickle=False) as z:
        H=(-.012*z['y'][49:,-1]).tolist()
        if z['y'].shape!=(73,len(z['x'])) or H!=raw['candidate_H']:raise ValueError('Incomplete source height')
    parent=dn.unique(args.cap,'threefold-36-30.npz')
    work=args.work.resolve();work.mkdir();events=work/'events';events.mkdir()
    source=dict(G=accepted['G'],height=H,raw_sha256=dn.hashfile(rawfile),
        predecessor_prefix_archive=15370539386,predecessor_cap_archive=15372358764,
        new_cap_metric_sha256=METRIC_SHA,source_prefix_used_different_interior=True)
    Disk=provider(parent,source,events);field=work/'prefix'
    linear=work/'regular-port.json';dn.dump(linear,physical_port())
    short=args.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py'
    files={'source-topic':args.physics/'multistage-source','short-bridge':short,'profile':HERE/'reach10-m3-profile.json',
           'chart':archive/'resonant-reference-chart.json','port':linear,
           'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py',
           'core-config':archive/'core.json','raw-restart':rawfile,'tail-config':CONFIG,'outdir':field}
    if dn.hashfile(files['profile'])!='7f54c415fd4ef49004d437fb5e9431f32794764f811b3cddd1d6ac1877e94720':
        raise ValueError('Different prefix shoulder')
    execute(record,files,field,Disk,events,source,parent,linear)


def execute(record,files,field,Disk,events,source,parent,linear,*,portable=None,predictor=None):
    """Run and archive the original 97-boundary system on this supplied physical design."""
    src_command=record['command']
    flags=['amplitude','warp-reference','modes','angular','audit-angular','nodes','max-nodes','tol','bc-tol','physical-bc-tol']
    original=resource.previous.load_module
    with np.load(files['raw-restart'],allow_pickle=False) as a:scales=a['pscale'].copy()
    def load(name,path):
        if Path(path).name!='portable_prefix_continue.py':return original(name,path)
        obj=original(name,portable if portable is not None else path)
        obtain=obj.module
        def physical(label,file):
            p=obtain(label,file)
            if Path(file).name=='db6f-prefix-coupled.py':
                p.client.WeightedTailPort=Disk
            return p
        obj.module=physical
        old=obj.solve_bvp
        first_call=True
        def solve(*args,**kwargs):
            nonlocal first_call
            import f6curve_domain_newton as domain
            if first_call and predictor is not None:
                args=predictor(args,kwargs)
            first_call=False
            _,undo=accepted_steps.install(domain,field,scales,{str(parent):dn.hashfile(parent),str(linear):dn.hashfile(linear)})
            try:return old(*args,**kwargs)
            finally:undo()
        obj.solve_bvp=solve
        return obj
    resource.previous.load_module=load
    adapter.install=literal_column
    sys.argv=[str(DESIGN/'prefix_resource_driver_v5.py'),'--rhs-block','16']
    for key,p in files.items():sys.argv.extend(['--'+key,str(p)])
    for key in flags:sys.argv.extend(['--'+key,src_command[src_command.index('--'+key)+1]])
    done=threading.Event();errors=[]
    observer=threading.Thread(target=watch,args=(field,events,source,done,errors));observer.start()
    try:resource.main()
    finally:
        done.set();observer.join()
        resource.previous.load_module=original
    if errors:raise errors[0]
    ans=dn.read(field/'run.json')
    if not ans.get('solver_success') or not ans.get('actual_outer_checks') or not ans.get('tail_seam'):
        raise RuntimeError('Original joint return incomplete: '+str(ans.get('error')))
    for key in ('physical_profile','angular_chart','gauge_q','warp_reference','modes','angular','core_settings','parameter_scales','gates'):
        if ans[key]!=record[key]:raise ValueError('Different original prefix data: '+key)
    port=physical_port();gates=ans['gates'];seam=ans['tail_seam'];raw=ans['raw_return'];audit=ans['prefix_audit']
    if ans['physical_tail_parameters']!=port['parameters'] or ans['physical_tail_cut']!=dict(port['cut'],_prefix_bridge=ans['physical_profile']['prefix_bridge']):
        raise ValueError('Wrong new regular disk')
    final=field/seam['tail_record'];payload=json.loads(gzip.decompress(final.read_bytes()));r=payload['response']
    with np.load(field/'physical.npz',allow_pickle=False) as data:
        from scipy.interpolate import PPoly
        curve=PPoly.construct_fast(data['c'],data['x'],axis=1,extrapolate=False)
        height=(-.012*curve(data['x'][-1])[49:]).tolist()
    if payload['request']!=dict(height=height,jacobian=True,audit=True) or len(r['heightJetJacobian'])!=1776:
        raise ValueError('Final disk and physical spline heights differ')
    cap_audit=r['audit']
    finite=bool(raw['success'] and raw['status']==0 and 0<=raw['rms']<=gates['tol']
        and 0<=audit['metric_l1']<=1e-6 and 0<=audit['physical_bc_max']<=gates['physical_bc_tol']
        and 0<=ans['actual_outer_checks'][-1]['actual_bc']<=gates['bc_tol']
        and 0<=seam['nonmean_first_mismatch']<=gates['physical_bc_tol']
        and 0<=cap_audit['high_slope']<=gates['physical_bc_tol'] and 0<=cap_audit['full_Darboux']<=2e-9)
    folder=events/'joint-design';folder.mkdir()
    for f in (field/'run.json',field/raw['file'],field/'physical.npz',final,linear,CONFIG,files['profile'],files['core-config'],files['chart']):
        (folder/f.name).hardlink_to(f)
    dn.dump(folder/'return.json',dict(finite_prefix_and_disk_BC_pass=finite,G=source['G'],source=source,
        frozen_profile=ans['frozen_profile'],height=height,actual_outer_checks=ans['actual_outer_checks'],
        seam=seam,cap_audit=cap_audit,sha256={f.name:dn.hashfile(f) for f in folder.iterdir()},
        cap_relative_cartesian_metric_certified=False,full_cartesian_seam_certified=False,
        fixed_metric_refinement=False,fixed_open_cap=False,complete_closed_surface=False))
    dn.publish(folder)
    if not finite:raise RuntimeError('The coupled finite return did not pass the declared gates')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('archive','cap','physics','work'):
        parser.add_argument('--'+name,type=Path,required=True)
    main(parser.parse_args())
