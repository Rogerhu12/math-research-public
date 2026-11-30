"""Continue actual regular-disk designs from matched prefix and full disk fields."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.interpolate import PPoly

import reach10_m3_native_dn as dn
from reach10_m3_disk_joint import HERE,SCRIPTS,CONFIG,METRIC_SHA,execute,provider
from resume_f9f458c8_newton import make_model


def sources(joint,disk):
    acceptance=dn.read(joint/'return.json')
    previous=dn.read(joint/'run.json')
    full=dn.read(disk/'return.json')
    field=disk/'state.npz'
    packet=joint/previous['tail_seam']['tail_record']
    if (acceptance['finite_prefix_and_disk_BC_pass'] is not True
            or any(dn.hashfile(joint/k)!=sha for k,sha in acceptance['sha256'].items())
            or previous['modes']!=24 or previous['gauge_q']!=.012
            or acceptance['frozen_profile']!=previous['frozen_profile']
            or acceptance['height']!=full['height'] or full['metric_sha256']!=METRIC_SHA
            or dn.hashfile(field)!=full['state_sha256'] or dn.hashfile(packet)!=full['packet_sha256']
            or dn.hashfile(disk/'packet.json.gz')!=full['packet_sha256']):
        raise ValueError('Incomplete predecessor or mismatched physical cut')
    return acceptance,previous,full


def run_stage(a):
    joint=a.archive;disk=a.cap;work=a.work
    work.mkdir();events=work/'events';events.mkdir()
    accepted,prior,receipt=sources(joint,disk)
    old_G=accepted['G'];old=dn.read(joint/'core.json')
    if old!=prior['core_settings'] or old['gauge_design']!=old_G or not old_G<a.target<=.12:
        raise ValueError('Gauge continuation is outside the physical design interval')
    core=work/'core.json';settings=dict(old,gauge_design=a.target);dn.dump(core,settings)
    field=work/'prefix';linear=joint/'regular-port.json'
    files={'source-topic':a.physics/'multistage-source',
           'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
           'profile':joint/'reach10-m3-profile.json','chart':joint/'resonant-reference-chart.json','port':linear,
           'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':core,
           'tail-config':CONFIG,'outdir':field}
    raw=joint/prior['raw_return']['file']
    if dn.hashfile(raw)!=prior['raw_return']['sha256']:raise ValueError('Different accepted predecessor field')
    with np.load(raw,allow_pickle=False) as f:
        x,y,p,scales=[f[k].copy() for k in ('x','y','p','pscale')]
    cmd=prior['command']
    options=[z for k,v in files.items() for z in ('--'+k,str(v))]
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):
        options+=['--'+k,cmd[cmd.index('--'+k)+1]]
    model=make_model(options)
    if a.newton_warm:
        checkpoint=dn.unique(a.newton_warm,'return.json');report=dn.read(checkpoint)
        packed=report['complete_original_step'];current=report['scientific_source']
        if (current['G']!=a.target or current['prior_G']!=old_G
                or current['prior_prefix_raw_sha256']!=dn.hashfile(raw)
                or current['new_cap_metric_sha256']!=METRIC_SHA):
            raise ValueError('Different actual design Newton predecessor')
        stage_file=checkpoint.parent/packed['file']
        if dn.hashfile(stage_file)!=packed['sha256']:raise ValueError('Changed full Newton field')
        with np.load(stage_file) as f:
            x,y,p,wscale=[f[k].copy() for k in ('x','y','p','pscale')]
        if not np.array_equal(wscale,scales):raise ValueError('Different Newton scales')
        # A repeated normalized coordinate is not an independent geometric point.
        # Keep actual coordinate values; preserve the chart itself and all controls.
        chart=np.asarray(model.chart_breaks)
        groups=np.split(np.arange(len(x)),np.flatnonzero(np.diff(x)>=1e-12)+1)
        keep=[];collapse=[]
        for g in groups:
            if len(g)==1:keep.append(g[0]);continue
            nearest=abs(x[g,None]-chart).min(axis=1);k=g[np.argmin(nearest)]
            if x[g[-1]]-x[g[0]]>1e-11 or np.max(abs(y[:,g]-y[:,k,None]))>1e-8:
                raise ValueError('Repeated or nearby Newton knots carry different states')
            keep.append(k);collapse.append([int(len(g)),float(x[k])])
        x,y=x[keep],y[:,keep]
        if np.any(np.diff(x)<=0):raise ValueError('Invalid real Newton mesh')
    elif a.older:
        prior2=dn.read(a.older/'run.json');accepted2=dn.read(a.older/'return.json')
        file2=a.older/prior2['raw_return']['file']
        if not accepted2['finite_prefix_and_disk_BC_pass'] or dn.hashfile(file2)!=prior2['raw_return']['sha256']:
            raise ValueError('Incomplete secant predecessor')
        coefficient=(a.target-old_G)/(old_G-accepted2['G'])
        with np.load(file2,allow_pickle=False) as b:
            if not np.array_equal(scales,b['pscale']):raise ValueError('Different physical parameter scales')
            # The two design fields share the normalized computational coordinate.
            curve=PPoly.construct_fast(b['cubic_c'].copy(),b['cubic_x'].copy(),axis=1,extrapolate=False)
            y+=coefficient*(y-curve(x));p+=coefficient*(p-b['p'])
    # Impose the actual new support at the first point. The source height at the
    # far end is preserved for the first stage and extrapolated on later stages.
    start=model.initial(p).copy();s=model.chart(x,p[0])[0];end=model.flow(p[0]).prefix_end
    u=np.clip(s/(.5*end),0.,1.)
    if not a.newton_warm:y+=(start-y[:,0])[:,None]*(1-u**3*(10-15*u+6*u*u))[None,:]
    if (not np.array_equal(scales,model.pscale) or not np.isfinite(y).all() or
            y.shape!=(73,len(x)) or not np.isfinite(p).all() or x[0]!=0 or x[-1]!=1):
        raise ValueError('Incomplete physical continuation initializer')
    height=(model.bridge.sigma*model.q*y[model.iz:,-1]).tolist()
    folder=events/'initializer';folder.mkdir();warm=folder/'initial.npz'
    np.savez_compressed(warm,x=x,y=y,p=p,pscale=scales)
    source=dict(G=a.target,prior_G=old_G,height=height,prior_physical_height=accepted['height'],
        prior_delta=accepted['frozen_profile']['delta'],prior_prefix_raw_sha256=dn.hashfile(raw),
        prior_disk_sha256=receipt['state_sha256'],prior_DN_sha256=receipt['packet_sha256'],
        new_cap_metric_sha256=METRIC_SHA,design_delta_is_free=True,
        warm_sha256=dn.hashfile(warm),secant_previous_G=accepted2['G'] if a.older and not a.newton_warm else None)
    if a.dense_warm:source.update(fine_disk_anchor_artifact=15377718845,fine_disk_anchor_sha256='120dab72f7b8c505a371d64ebf410cabe053eb966eaee590f744e56a1f34ab46')
    if a.newton_warm:
        source.update(genuine_newton_sha256=packed['sha256'],newton_stage=packed['file'],coalesced_knots=collapse)
    (folder/'core.json').hardlink_to(core)
    dn.dump(folder/'return.json',dict(source=source,initializer_accepted=False))
    dn.publish(folder)
    files['raw-restart']=warm
    parent=disk
    if a.dense_warm:
        parent=dn.unique(a.dense_warm,'state.npz').parent;receipt=dn.read(parent/'return.json')
        if (receipt['state_sha256']!='120dab72f7b8c505a371d64ebf410cabe053eb966eaee590f744e56a1f34ab46'
                or receipt['height']!=accepted['height'] or dn.hashfile(parent/'packet.json.gz')!=receipt['packet_sha256']):
            raise ValueError('Different same-Dirichlet high-mode physical response')
    M,n=(64,44) if a.fine_cap else (36,30)
    Disk=provider(parent/'state.npz',source,events,parent_sha=receipt['state_sha256'],disk_modes=M,radial=n,
                  parent_shape=(receipt['disk_modes']+1,receipt['disk_radial']))
    try:execute(dict(prior,core_settings=settings),files,field,Disk,events,source,parent/'state.npz',linear)
    except Exception as error:
        info=field/'run.json'
        if info.exists():
            failure=events/'original-return-failure';failure.mkdir();ret=dn.read(info)
            (failure/'run.json').hardlink_to(info)
            for path in (field/'events.jsonl',*field.glob('inner-*.npz'),*field.glob('inner-*.json')):
                if path.is_file():(failure/path.name).hardlink_to(path)
            dn.dump(failure/'return.json',dict(G=a.target,error=repr(error),solver_error=ret.get('error'),
                raw=ret.get('raw_return'),solver_success=ret.get('solver_success'),source=source))
            dn.publish(failure)
        raise


def continue_design(a):
    work=a.work.resolve();work.mkdir()
    joint=dn.unique(a.archive,'return.json').parent;disk=dn.unique(a.cap,'state.npz').parent
    accepted,prior,full=sources(joint,disk)
    if a.fine_cap:
        if (prior['raw_return']['sha256']!='53730cc2d868a265190290432393d16e03710c591744a880d5eea4549e66dfb5'
                or full['state_sha256']!='6854bfbafdb857afbf3497abbf195cb44d14b5f5678938901a6fe8d59e9dc052'
                or not a.newton_warm or not a.dense_warm):
            raise ValueError('Expected the actual G006 acceptance, its dense disk and the next real Newton field')
        warm=dn.read(dn.unique(a.newton_warm,'return.json'))['scientific_source']
        first=warm['G']
    else:
        if (prior['raw_return']['sha256']!='f10812355f0a6a1c2d522c62545ceb53ce910e25cc6a3dc25e8885eb13ca9b93'
                or full['state_sha256']!='dda92f5fe2e040a8b315e19b67edb8f1c06408f13eb6e89a1e15c0b2665df22e'):
            raise ValueError('Expected the fully coupled regular disk anchor')
        first=.0032
    G=accepted['G'];older=None;step=first-G
    for index in range(100):
        target=min(.12,G+step);stage=work/f'stage-{index:03d}'
        cmd=[sys.executable,'-u',__file__,'--single','--archive',str(joint),'--cap',str(disk),
             '--physics',str(a.physics),'--work',str(stage),'--target',repr(target)]
        if a.fine_cap:cmd+=['--fine-cap']
        if a.dense_warm and older is None:cmd+=['--dense-warm',str(a.dense_warm)]
        if a.newton_warm and index==0:cmd+=['--newton-warm',str(a.newton_warm)]
        if older:cmd+=['--older',str(older)]
        result=subprocess.run(cmd)
        out=stage/'events/joint-design'
        if result.returncode:
            # Retry only when the owner returned an actual scientific attempt.
            # G is changed and the last two accepted physical solutions are kept.
            if not (stage/'prefix/run.json').exists():raise RuntimeError('Stage stopped before the original solve returned')
            step*=.5
            print(json.dumps(dict(event='design_step_reduced',G=G,failed_target=target,next_step=step)),flush=True)
            if step<1e-5:raise RuntimeError('No larger admissible design found in the step budget')
            continue
        receipt=dn.read(out/'return.json');record=dn.read(out/'run.json')
        packet=dn.hashfile(out/record['tail_seam']['tail_record'])
        matched=[q.parent for q in (stage/'events').glob('disk-*/return.json') if dn.read(q)['packet_sha256']==packet]
        summary=record['raw_return']['core_summary']
        if (len(matched)!=1 or receipt['G']!=target or summary['gauge_current']!=target
                or abs(summary['physical_odd_coefficient_sum']-target)>4*np.spacing(target)):
            raise ValueError('Missing exact final physical disk or wrong material support gauge')
        sources(out,matched[0])
        print(json.dumps(dict(event='new_joint_design_accepted',G=target,delta=receipt['frozen_profile']['delta'],
            RMS=record['raw_return']['rms'],metric=record['prefix_audit']['metric_l1'],
            cut_BC=record['prefix_audit']['physical_bc_max'],disk=receipt['cap_audit'],
            nodes=record['raw_return'].get('nodes'),raw=record['raw_return']['sha256'],
            disk_state=dn.read(matched[0]/'return.json')['state_sha256'])),flush=True)
        older,joint,disk,G=joint,out,matched[0],target
        if G==.12:return
        step=min(.008,1.35*step)
    raise RuntimeError('Stage budget exhausted')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('archive','cap','physics','work'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--single',action='store_true')
    parser.add_argument('--target',type=float)
    parser.add_argument('--older',type=Path)
    parser.add_argument('--fine-cap',action='store_true')
    parser.add_argument('--dense-warm',type=Path)
    parser.add_argument('--newton-warm',type=Path)
    args=parser.parse_args()
    run_stage(args) if args.single else continue_design(args)
