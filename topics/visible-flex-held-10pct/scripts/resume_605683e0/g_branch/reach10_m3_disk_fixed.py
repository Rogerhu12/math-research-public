"""Refine the actual M3 coupled design in its frozen physical metric and literal radial/angle charts."""
import argparse
import gzip
import json
from pathlib import Path
import sys
import threading
import numpy as np
from scipy.interpolate import PPoly

import reach10_m3_native_dn as dn
from reach10_m3_disk_provider import CONFIG,METRIC_SHA,physical_port,provider
from reach10_m3_disk_joint import HERE,SCRIPTS,DESIGN,resource,adapter,accepted_steps,literal_column,watch
from resume_f9f458c8_newton import make_model
sys.path[:0]=[str(SCRIPTS/'resume_20261128/analytic'),str(SCRIPTS/'resume_m3')]
from chord_fixed_support_actual_model import chart_record,restore_chart,embed,lift_weight
import audit_full_relative_metric as metric


def restored_portable(work,chart,previous_center=None):
    original=SCRIPTS/'resume_m3/portable_prefix_continue.py'
    source=original.read_text()
    source=dn.once(source,'o = BVP(cfg, port, a.amplitude, a.modes, a.angular, False, a.warp_reference)',
        'o = BVP(cfg, port, a.amplitude, a.modes, a.angular, True, a.warp_reference)\n'
        '    from chord_fixed_support_actual_model import restore_chart\n'
        '    restore_chart(o,'+repr(chart)+')\n    assert o.fixed and o.cfg==cfg')
    source=dn.once(source,'fixed_metric_refinement=False','fixed_metric_refinement=True')
    source=dn.once(source,"frozen_profile={**cfg,'delta':cfg['delta']+float(sol.p[0])}","frozen_profile=dict(cfg)")
    if previous_center is not None:
        source=dn.once(source,'            H = o.bridge.sigma*o.q*y[o.iz:,-1]',
            '            H = np.asarray('+repr(previous_center)+',dtype=float)')
    owner=work/'fixed-portable';owner.mkdir()
    path=owner/original.name;path.write_text(source)
    (owner/'round_raw_lib').symlink_to(original.parent/'round_raw_lib',target_is_directory=True)
    compile(source,str(path),'exec')
    return path


def main(a):
    work=a.work.resolve();work.mkdir();events=work/'events';events.mkdir()
    joint=dn.unique(a.joint,'return.json').parent;disk=dn.unique(a.disk,'state.npz').parent
    accepted=dn.read(joint/'return.json');prior=dn.read(joint/'run.json');receipt=dn.read(disk/'return.json')
    higher=getattr(a,'higher_design',False)
    source_G=.02450911240284224 if higher else .0023908762500000004
    source_raw=('7b7b44673bb766c430d7815f00c67d52d8794cc5a494c12776cf6384210cf91b' if higher
                else 'f10812355f0a6a1c2d522c62545ceb53ce910e25cc6a3dc25e8885eb13ca9b93')
    # At the higher G the full 24-mode field is an explicitly rejected initializer.
    # Bind its whole return, including all three failed gates, before lifting it.
    if higher and (a.fine_input or a.repair or a.memory_restart or
            dn.hashfile(joint/'return.json')!='d6bf9bc44527a9d1af5580e5478a70c7ccd1814a10e783557fbefc2c86309a10' or
            receipt['packet_sha256']!='53d824c5f67ae9dc52649bfd44c0178438b415b6e414972ebb7aba6caa7c9d48' or
            (receipt['disk_modes'],receipt['disk_radial'])!=(64,44)):
        raise ValueError('Different rejected original high-amplitude field or disk')
    if (accepted['finite_prefix_and_disk_BC_pass']!=(not higher) or accepted['G']!=source_G
            or any(dn.hashfile(joint/k)!=v for k,v in accepted['sha256'].items())
            or prior['raw_return']['sha256']!=source_raw
            or receipt['metric_sha256']!=METRIC_SHA or receipt['height']!=accepted['height']
            or dn.hashfile(disk/'state.npz')!=receipt['state_sha256']
            or dn.hashfile(joint/prior['tail_seam']['tail_record'])!=receipt['packet_sha256']):
        raise ValueError('Different true original joint design or final matched smooth disk')
    cmd=prior['command']
    def opt(name):return cmd[cmd.index('--'+name)+1]
    frozen=prior['frozen_profile'];oldM=24;M=40 if a.fine_input else 32
    cap_modes,cap_radial=(64,44) if a.fine_input else (48,36)
    if higher:cap_modes,cap_radial=80,56
    mean_nodes=prior['prefix_audit']['samples_psi']
    if frozen!=accepted['frozen_profile'] or frozen['delta']!=(.06912053285976547 if higher else .06906940543198851) or prior['modes']!=oldM:
        raise ValueError('Different frozen metric or complete Fourier input')
    newcfg=work/'frozen-profile.json';dn.dump(newcfg,frozen)
    target=physical_port(M)
    target['source'].update(full_nonlinear_disk_modes=cap_modes,full_nonlinear_disk_radial=cap_radial)
    linear=work/f'regular{M}-port.json';dn.dump(linear,target)
    source=a.physics/'multistage-source'
    short=a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py'
    paths={'source-topic':source,'short-bridge':short,'profile':joint/'reach10-m3-profile.json',
           'port':joint/'regular-port.json','chart':joint/'resonant-reference-chart.json',
           'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    options=[item for k,v in paths.items() for item in ('--'+k,str(v))]
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):options+=['--'+k,opt(k)]
    old=make_model(options);chart=chart_record(old)
    if a.fine_input:
        if a.fine_disk is None or a.repair:raise ValueError('The next mode level needs the matching previously refined disk')
        prev=dn.unique(a.fine_input,'run.json').parent;state=dn.unique(a.fine_disk,'state.npz').parent
        fine=dn.read(prev/'return.json');rec=dn.read(prev/'run.json');dr=dn.read(state/'return.json')
        if (not fine['finite_fixed_joint_pass'] or fine['frozen_profile']!=frozen or fine['source']['frozen_chart']!=chart
                or rec['raw_return']['sha256']!='016d3d5a68a78c4432d0b07876d645c22bf53520fc02440f911d443e7a6c0b63'
                or rec['gauge_q']!=prior['gauge_q'] or rec['core_settings']!=prior['core_settings']
                or rec['physical_tail_parameters']!=prior['physical_tail_parameters'] or dr['full_height_jet_jacobian_shape']!=[98,32]
                or dn.hashfile(state/'state.npz')!=dr['state_sha256']
                or dn.hashfile(prev/rec['tail_seam']['tail_record'])!=dr['packet_sha256']
                or any(dn.hashfile(prev/k)!=v for k,v in fine['sha256'].items())):
            raise ValueError('Different previously refined full field or physical problem')
        oldM=32;oldport=prev/'regular32-port.json';oldwrap=dn.read(oldport)
        oldwrap['cut']=dict(oldwrap['cut'],_prefix_bridge=frozen['prefix_bridge']);oldwrap['_sha256']=dn.hashfile(oldport)
        old=type(old)(frozen,oldwrap,rec['gauge_q'],oldM,rec['angular'],True,rec['warp_reference'])
        restore_chart(old,chart);old.bcweights=np.full(oldM,float(opt('physical-bc-tol'))/float(opt('bc-tol')))
        joint,disk,prior,receipt,accepted=prev,state,rec,dr,dict(height=dr['height'])
        cmd=rec['command']
        print(json.dumps(dict(event='actual_previous_level',G=fine['true_fixed_G'],RMS=fine['rms'],
            common_mean_nodes=mean_nodes,original_frozen_delta=frozen['delta'],
            baseline=fine['baseline_sampled_operator'],refined=fine['refined_sampled_operator'],
            previous_raw=rec['raw_return']['sha256'],previous_disk=dr['state_sha256'])),flush=True)
    with np.load(joint/prior['raw_return']['file'],allow_pickle=False) as z:
        ox,oy,op,ps=[z[k].copy() for k in ('x','y','p','pscale')]
    oldin=old.initial(op).copy();oldcoef=np.asarray(old._core.coefficients)
    if not np.array_equal(old.pscale,ps) or not np.array_equal(oldcoef,prior['raw_return']['core_summary']['coefficients']):
        raise ValueError('The genuine original 24 control values changed')
    nt=max(32*M,2*prior['angular'])
    wrapped=dict(target);wrapped['cut']=dict(target['cut'],_prefix_bridge=frozen['prefix_bridge']);wrapped['_sha256']=dn.hashfile(linear)
    new=type(old)(frozen,wrapped,prior['gauge_q'],M,nt,True,prior['warp_reference'])
    restore_chart(new,chart);new.bcweights=np.full(M,old.bcweights[0])
    p=np.zeros(M);p[1:oldM]=op[1:];p[0]=op[0] if a.fine_input else np.log(old.support_amplitude/new.seed_support_amplitude)
    center=new.initial(p).copy()
    if not np.array_equal(new.pscale[:oldM-1],ps) or not np.array_equal(new._core.coefficients,np.r_[oldcoef,np.zeros(M-oldM)]):
        raise ValueError('The fixed physical support coefficients or control scales differ')
    if (old.flow(op[0]).end!=new.flow(p[0]).end or any(not np.array_equal(l,r) for l,r in
            zip(old.chart(ox,op[0]),new.chart(ox,p[0])))):
        raise ValueError('The actual domain or the literal radial chart changed')
    # A chart join may have only a different last binary digit from an inherited knot.
    # Keep every inherited coordinate and add a join only if it is genuinely missing.
    # The rejected higher design already has 5236 real adaptive knots with RMS below its original tolerance.
    # Retain every knot during angular enrichment and let the original adaptive residual select new ones.
    base=ox.copy() if higher else np.unique(np.r_[ox,(ox[:-1]+ox[1:])/2])
    missing=[edge for edge in chart['chart_breaks'] if np.min(abs(base-edge))>1e-12]
    x=np.sort(np.r_[base,missing])
    if np.min(np.diff(x))<=0:raise ValueError('Invalid refined coordinate mesh')
    with np.load(joint/'physical.npz',allow_pickle=False) as z:
        pp=PPoly.construct_fast(z['c'].copy(),z['x'].copy(),axis=1,extrapolate=False)
    sx=new.chart(x,p[0])[0];value=pp(sx);where=np.searchsorted(x,ox)
    if not np.array_equal(x[where],ox):raise ValueError('Missing previous radial knot')
    value[:,where]=oy
    y=embed(value,oldM,M)
    gap=center-embed(oldin,oldM,M)
    if np.any(gap!=0):y+=lift_weight(new.flow(p[0]),sx)[None,:]*gap[:,None]
    if not np.isfinite(y).all():raise ValueError('Nonfinite complete refined initial field')
    height=(-prior['gauge_q']*y[2*M+1:,-1]).tolist()
    if height[:oldM]!=prior['raw_return']['candidate_H'] or any(height[oldM:]):
        raise ValueError('The refined nodal initializer changed original raw heights')
    resume_info=None
    if getattr(a,'repair',None):
        import reach10_m3_fixed_mesh as mesh
        x,y,p,resume_info=mesh.repair(a.repair,chart,frozen,new.pscale)
    raw=work/'refined-initial.npz';np.savez_compressed(raw,x=x,y=y,p=p,pscale=new.pscale)
    req=dict(height=height,prior_physical_height=accepted['height'],anchor_joint=15379291058 if a.fine_input else 15373699727,anchor_cap=15378901727 if a.fine_input else 15375295329,
        frozen_profile=frozen,frozen_chart=chart,prior_raw_sha256=prior['raw_return']['sha256'],prior_metric_sha256=METRIC_SHA)
    if higher:
        req.update(anchor_joint=15390315372,anchor_cap=15390450204,original_finite_pass=False,source_G=source_G)
    Disk=provider(disk/'state.npz',req,events,active_modes=M,disk_modes=cap_modes,radial=cap_radial,parent_sha=receipt['state_sha256'],
                  parent_shape=(receipt['disk_modes']+1,receipt['disk_radial']),parent_active_modes=oldM)
    if resume_info:
        if a.affine is None:raise ValueError('A recovered inner system requires its original complete affine DN')
        Disk=mesh.restored_disk(Disk,a.affine,events,req)
        dn.dump(work/'mesh-recovery.json',resume_info)
        print(json.dumps(dict(event='actual_mesh_recovered',**resume_info)),flush=True)
    low_memory=getattr(a,'memory_restart',None)
    mapped_storage=bool(low_memory or higher)
    if mapped_storage:
        import reach10_m3_fixed_storage as keep
    if low_memory:
        if M!=40 or not a.affine or not a.terminal:raise ValueError('Missing full 40-mode affine center or failure trace')
        actual,Disk=keep.state(low_memory,a.affine,a.terminal,req,Disk,events,(x,y,p,new.pscale),advanced=a.advanced_j)
        x,y,p,scale=actual
        np.savez_compressed(raw,x=x,y=y,p=p,pscale=scale)
    staged=restored_portable(work,chart,height if resume_info or low_memory else None);field=work/'prefix'
    newpaths=dict(paths,profile=newcfg,port=linear)
    newpaths.update({'raw-restart':raw,'tail-config':CONFIG,'outdir':field})
    tag=events/'initializer';tag.mkdir();(tag/raw.name).hardlink_to(raw)
    if resume_info:(tag/'mesh-recovery.json').hardlink_to(work/'mesh-recovery.json')
    dn.dump(tag/'return.json',dict(source=req,mesh_recovery=resume_info,initializer_sha256=dn.hashfile(raw),original_knots=len(ox),
        new_knots=len(x),fixed=True,source_modes=oldM,target_modes=M,angular=nt,full_disk_modes=cap_modes,
        nonlinear_disk_radial=cap_radial,physical_parameter_zero='log(q_argument/q_seed)',initializer_accepted=False))
    dn.publish(tag)
    audits=[max(2048,mean_nodes),max(4096,2*mean_nodes)]
    baseline=metric.audit_loaded_model(old,metric.load_physical(joint/'physical.npz'),angular=audits,
        mean_nodes=mean_nodes,batch=6,target=1e-6)
    dn.dump(work/'baseline-relative-metric.json',baseline)
    original=resource.previous.load_module
    def load(name,path):
        if mapped_storage and Path(path).name=='streamed_release_prefix_driver.py':
            obj=original(name,path);obj.split_jac=lambda f,b:keep.mapped(f,b,work)
            return obj
        if Path(path).name!='portable_prefix_continue.py':return original(name,path)
        obj=original(name,staged);obtain=obj.module
        def physical(label,file):
            mod=obtain(label,file)
            if Path(file).name=='db6f-prefix-coupled.py':mod.client.WeightedTailPort=Disk
            return mod
        obj.module=physical;solve0=obj.solve_bvp
        def solve(*args,**kwargs):
            import f6curve_domain_newton as domain
            _,undo=accepted_steps.install(domain,field,new.pscale,{str(raw):dn.hashfile(raw),str(newcfg):dn.hashfile(newcfg)})
            restore=None
            try:
                if mapped_storage:restore=keep.install(*args,kwargs,field,balanced=a.balanced_qr or higher)
                return solve0(*args,**kwargs)
            finally:
                if restore:restore()
                undo()
        obj.solve_bvp=solve
        return obj
    resource.previous.load_module=load;adapter.install=literal_column
    newopts=dict(amplitude=prior['gauge_q'],modes=M,angular=nt,nodes=len(x),tol=float(opt('tol'))/2)
    for k in ('warp-reference','audit-angular','bc-tol','physical-bc-tol'):newopts[k]=opt(k)
    newopts['max-nodes']=max(10000,int(opt('max-nodes')))
    sys.argv=[str(DESIGN/'prefix_resource_driver_v5.py'),'--rhs-block','8']
    for k,v in dict(newpaths,**newopts).items():sys.argv.extend(['--'+k,str(v)])
    stop=threading.Event();errors=[];observer=threading.Thread(target=watch,args=(field,events,req,stop,errors))
    observer.start()
    try:resource.main()
    finally:
        stop.set();observer.join();resource.previous.load_module=original
    if errors:raise errors[0]
    rec=dn.read(field/'run.json')
    if (not rec.get('solver_success') or not rec.get('tail_seam') or rec['frozen_profile']!=frozen
            or not rec['fixed_metric_refinement'] or rec['physical_tail_parameters']!=prior['physical_tail_parameters']
            or rec['physical_tail_cut']!=prior['physical_tail_cut'] or rec['angular_chart']!=prior['angular_chart']):
        raise RuntimeError('Original fixed-metric joint solve incomplete: '+str(rec.get('error')))
    result=metric.audit_loaded_model(new,metric.load_physical(field/'physical.npz'),angular=audits,
        mean_nodes=mean_nodes,batch=6,target=1e-6)
    dn.dump(work/'refined-relative-metric.json',result)
    rawinfo=rec['raw_return'];seam=rec['tail_seam'];diskpath=field/seam['tail_record']
    pkt=json.loads(gzip.decompress(diskpath.read_bytes()));ans=pkt['response'];gates=rec['gates']
    with np.load(field/'physical.npz',allow_pickle=False) as z:
        pp=PPoly.construct_fast(z['c'].copy(),z['x'].copy(),axis=1,extrapolate=False)
        target_H=(-prior['gauge_q']*pp(z['x'][-1])[2*M+1:]).tolist()
    if pkt['request']['height']!=target_H or len(ans['heightJetJacobian'])!=(3*M+2)*M:
        raise ValueError('Final 32 physical heights or complete 98 by 32 derivative differ')
    ok=(rawinfo['success'] and rawinfo['rms']<=newopts['tol'] and rec['actual_outer_checks'][-1]['actual_bc']<=gates['bc_tol']
        and rec['prefix_audit']['metric_l1']<=1e-6 and rec['prefix_audit']['physical_bc_max']<=gates['physical_bc_tol']
        and seam['nonmean_first_mismatch']<=gates['physical_bc_tol'] and ans['audit']['high_slope']<=gates['physical_bc_tol']
        and ans['audit']['full_Darboux']<=2e-9 and all(row['sample_operator_max']<=1e-6 for row in result['rows']))
    ok=bool(ok and rawinfo['status']==0 and rawinfo['core_summary']['gauge_current']==source_G
            and pkt['request']==dict(height=target_H,jacobian=True,audit=True)
            and np.isfinite(np.asarray(ans['heightJetJacobian'],dtype=float)).all())
    packet=events/'fixed-joint';packet.mkdir()
    for f in (field/'run.json',field/rawinfo['file'],field/'physical.npz',diskpath,newcfg,linear,work/'baseline-relative-metric.json',work/'refined-relative-metric.json'):
        (packet/f.name).hardlink_to(f)
    if higher:
        for f in (paths['chart'],paths['core-config']):(packet/f.name).hardlink_to(f)
    dn.dump(packet/'return.json',dict(finite_fixed_joint_pass=bool(ok),frozen_profile=frozen,source=req,
        true_fixed_G=rawinfo['core_summary']['gauge_current'],raw=rawinfo['sha256'],rms=rawinfo['rms'],seam=seam,
        baseline_sampled_operator=[r['sample_operator_max'] for r in baseline['rows']],
        refined_sampled_operator=[r['sample_operator_max'] for r in result['rows']],
        full_disk_modes=cap_modes,full_disk_radial=cap_radial,cap_audit=ans['audit'],all_t=False,closed_surface_certified=False,
        sha256={v.name:dn.hashfile(v) for v in packet.iterdir()}))
    dn.publish(packet)
    if not ok:raise RuntimeError('The full original fixed-metric finite gates were not met')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('joint','disk','physics','work'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--higher-design',action='store_true',help='Lift the actual rejected 5236-knot higher-G input, retaining its literal physical metric')
    parser.add_argument('--fine-input',type=Path)
    parser.add_argument('--fine-disk',type=Path)
    parser.add_argument('--repair',type=Path)
    parser.add_argument('--affine',type=Path)
    parser.add_argument('--memory-restart',type=Path)
    parser.add_argument('--terminal',type=Path)
    parser.add_argument('--balanced-qr',action='store_true')
    parser.add_argument('--advanced-j',action='store_true')
    main(parser.parse_args())
