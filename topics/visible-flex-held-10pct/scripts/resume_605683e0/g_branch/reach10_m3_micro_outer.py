"""Solve the frozen complete 73-state prefix with the matched physical annulus/microtail at every new H."""
import argparse
import gzip
import json
import sys
import threading
from pathlib import Path

import numpy as np
from scipy.interpolate import PPoly

import reach10_m3_native_dn as dn
from reach10_m3_disk_fixed import (HERE,SCRIPTS,DESIGN,resource,adapter,accepted_steps,literal_column,
    watch,make_model,metric,chart_record,restore_chart,restored_portable)
from reach10_m3_micro_outer_provider import setup


def main(a):
    work=a.work.resolve();work.mkdir();events=work/'events';events.mkdir()
    joint=dn.unique(a.joint,'run.json').parent;source=dn.read(joint/'return.json');old=dn.read(joint/'run.json')
    if (not source['finite_prefix_and_disk_BC_pass'] or old['modes']!=24 or old['gauge_q']!=.012
            or old['raw_return']['sha256']!='f10812355f0a6a1c2d522c62545ceb53ce910e25cc6a3dc25e8885eb13ca9b93'
            or any(dn.hashfile(joint/k)!=v for k,v in source['sha256'].items())):
        raise ValueError('Expected the actual complete G5 regular prefix predecessor')
    frozen=old['frozen_profile'];frozenfile=work/'frozen-profile.json';dn.dump(frozenfile,frozen)
    if frozen!=source['frozen_profile'] or frozen['delta']!=.06906940543198851:
        raise ValueError('Expected the accepted physical radial metric')
    oldport=joint/'regular-port.json'
    config,linear,port,FullTail=setup(a,work,events,dn.read(oldport),source['height'])
    lookup=old['command']
    def opt(k):return lookup[lookup.index('--'+k)+1]
    files={'source-topic':a.physics/'multistage-source',
        'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile':joint/'reach10-m3-profile.json','chart':joint/'resonant-reference-chart.json','port':oldport,
        'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json'}
    options=[v for k,value in files.items() for v in ('--'+k,str(value))]
    for k in ('amplitude','warp-reference','modes','angular','bc-tol','physical-bc-tol'):options+=['--'+k,opt(k)]
    orig=make_model(options);chart=chart_record(orig);M=24
    wrapped=dict(port);wrapped['cut']=dict(port['cut'],_prefix_bridge=frozen['prefix_bridge'])
    wrapped['_sha256']=dn.hashfile(linear)
    model=type(orig)(frozen,wrapped,old['gauge_q'],M,old['angular'],True,old['warp_reference'])
    restore_chart(model,chart);model.bcweights=np.full(M,orig.bcweights[0])
    with np.load(joint/old['raw_return']['file'],allow_pickle=False) as v:
        x,y,p,scale=[v[k].copy() for k in ('x','y','p','pscale')]
    from_old=orig.initial(p).copy();origp=p.copy()
    p[0]=np.log(orig.support_amplitude/model.seed_support_amplitude);same=model.initial(p).copy()
    if (not np.array_equal(orig._core.coefficients,model._core.coefficients) or not np.array_equal(scale,model.pscale)
            or not np.array_equal(from_old,same) or not np.array_equal(orig.chart(x,origp[0])[0],model.chart(x,p[0])[0])
            or orig.flow(origp[0]).end!=model.flow(p[0]).end):
        raise ValueError('Changed physical shoulder, canonical coordinate, or central Dirichlet seed')
    state=work/'physical-warm-start.npz';np.savez_compressed(state,x=x,y=y,p=p,pscale=scale)
    field=work/'prefix';prepared=restored_portable(work,chart,source['height'])
    # Only the first affine center uses the archived actual physical cut. Every candidate
    # and the final C2 spline go through the entire two-sided nonlinear operator.
    files.update(profile=frozenfile,port=linear,outdir=field)
    files.update({'tail-config':config,'raw-restart':state})
    lineage=dict(frozen_profile=frozen,frozen_chart=chart,reference_mean_nodes=old['prefix_audit']['samples_psi'],
        predecessor_outer_field=old['raw_return']['sha256'],new_interior=dn.hashfile(config),
        initial_h=source['height'],original_angular=old['angular'],physical_initial_G=source['G'])
    first=events/'initializer';first.mkdir();(first/state.name).hardlink_to(state)
    for f in (frozenfile,linear,config):(first/f.name).hardlink_to(f)
    dn.dump(first/'return.json',lineage);dn.publish(first)
    replay=None
    if a.resume:
        from types import SimpleNamespace
        archived=dn.unique(a.resume,'run.json').parent
        archive_log=dn.read(archived/'run.json');ret=dn.read(archived/'inner-00.json')
        original_raw=archived/'inner-00.npz'
        old_center=dn.unique(a.center,'packet.json.gz')
        if (dn.hashfile(original_raw)!='9af30713e5944c2034d7912458c99afa07a1c8d71bdc237be1459b23d2bb1756'
                or ret['sha256']!=dn.hashfile(original_raw) or not ret['success'] or ret['status']!=0
                or ret['rms']!=1.9894541305184607e-7 or archive_log['physical_profile']!=frozen
                or archive_log['physical_tail_parameters']!=port['parameters']
                or archive_log['physical_tail_cut']!=wrapped['cut'] or archive_log['core_settings']!=old['core_settings']
                or archive_log['angular_chart']!=old['angular_chart'] or archive_log['gates']!=old['gates']):
            raise ValueError('Different original 661-node physical inner solve')
        def restore(args):
            current=field/'tail_0001.json.gz'
            if json.loads(gzip.decompress(current.read_bytes()))!=json.loads(gzip.decompress(old_center.read_bytes())):
                raise ValueError('The complete previous outer H, both physical jets or its derivative changed')
            with np.load(original_raw,allow_pickle=False) as v:
                xx,yy,pp,scale0,c,kn,rr=[v[k].copy() for k in ('x','y','p','pscale','cubic_c','cubic_x','rms')]
            if (not np.array_equal(xx,args[2]) or not np.array_equal(scale0,scale)
                    or (-.012*yy[49:,-1]).tolist()!=ret['candidate_H'] or yy.shape!=(73,661)
                    or pp.shape!=(24,) or not np.isfinite(yy).all()):
                raise ValueError('Wrong true inner or physical cut')
            tag=events/'actual-inner-00-recovered';tag.mkdir()
            (tag/original_raw.name).hardlink_to(original_raw);(tag/'return.json').hardlink_to(archived/'inner-00.json')
            dn.publish(tag)
            return SimpleNamespace(x=xx,y=yy,p=pp,sol=PPoly.construct_fast(c,kn,extrapolate=False,axis=1),
                rms_residuals=rr,success=True,status=0,message=ret['message'])
        replay=restore
    original=resource.previous.load_module
    def load(name,path):
        if Path(path).name!='portable_prefix_continue.py':return original(name,path)
        obj=original(name,prepared);obtain=obj.module
        def physical(label,path):
            result=obtain(label,path)
            if Path(path).name=='db6f-prefix-coupled.py':result.client.WeightedTailPort=FullTail
            return result
        obj.module=physical;first_bvp=obj.solve_bvp
        def solve(*args,**kwargs):
            nonlocal replay
            if replay is not None:
                apply=replay;replay=None
                return apply(args)
            import f6curve_domain_newton as domain
            _,undo=accepted_steps.install(domain,field,scale,{str(state):dn.hashfile(state),str(config):dn.hashfile(config)})
            try:return first_bvp(*args,**kwargs)
            finally:undo()
        obj.solve_bvp=solve
        return obj
    resource.previous.load_module=load;adapter.install=literal_column
    sys.argv=[str(DESIGN/'prefix_resource_driver_v5.py'),'--rhs-block','12']
    for k,v in files.items():sys.argv+=['--'+k,str(v)]
    for k in ('amplitude','warp-reference','modes','angular','audit-angular','nodes','max-nodes','tol','bc-tol','physical-bc-tol'):
        sys.argv+=['--'+k,opt(k)]
    stop=threading.Event();errors=[];observer=threading.Thread(target=watch,args=(field,events,lineage,stop,errors))
    observer.start()
    try:resource.main()
    finally:
        stop.set();observer.join();resource.previous.load_module=original
    if errors:raise errors[0]
    rec=dn.read(field/'run.json')
    if (not rec.get('solver_success') or not rec.get('tail_seam') or rec['frozen_profile']!=frozen
            or rec['angular_chart']!=old['angular_chart'] or not rec['fixed_metric_refinement']
            or rec['physical_tail_parameters']!=port['parameters'] or rec['physical_tail_cut']!=wrapped['cut']):
        raise RuntimeError('Complete physical tail and prefix solver failed: '+str(rec.get('error')))
    z=rec['raw_return'];seam=rec['tail_seam'];gates=rec['gates'];f=field/seam['tail_record']
    packet=json.loads(gzip.decompress(f.read_bytes()));r=packet['response'];pfile=field/'physical.npz'
    with np.load(pfile,allow_pickle=False) as v:
        pp=PPoly.construct_fast(v['c'].copy(),v['x'].copy(),axis=1,extrapolate=False)
        H=(-old['gauge_q']*pp(v['x'][-1])[49:]).tolist()
    if packet['request']!=dict(height=H,jacobian=True,audit=True) or len(r['heightJetJacobian'])!=1776:
        raise ValueError('Missing full nonlinear derivative at the final physical spline')
    actual=metric.audit_loaded_model(model,metric.load_physical(pfile),angular=[2048,4096],
            mean_nodes=lineage['reference_mean_nodes'],batch=6,target=1e-6)
    error=work/'sampled-relative-metric.json';dn.dump(error,actual)
    finite=(z['success'] and z['status']==0 and 0<=z['rms']<=gates['tol']
        and rec['actual_outer_checks'] and 0<=rec['actual_outer_checks'][-1]['actual_bc']<=gates['bc_tol']
        and 0<=rec['prefix_audit']['metric_l1']<=1e-6
        and 0<=rec['prefix_audit']['physical_bc_max']<=gates['physical_bc_tol']
        and 0<=seam['nonmean_first_mismatch']<=gates['physical_bc_tol']
        and all(0<=row['sample_operator_max']<=1e-6 for row in actual['rows']))
    out=events/'joint-return';out.mkdir()
    for path in (field/'run.json',field/z['file'],pfile,f,config,linear,frozenfile,error,
            files['chart'],files['core-config']):(out/path.name).hardlink_to(path)
    result=dict(finite_fixed_prefix_with_annulus_and_full_microtail=bool(finite),true_G=z['core_summary']['gauge_current'],
        original_RMS=z['rms'],frozen=frozen,final_H=H,original_seam=seam,source=r['source'],actual_inner_face=r['interface'],
        actual_outer_checks=rec['actual_outer_checks'],sampled_relative_metric=[v['sample_operator_max'] for v in actual['rows']],
        higher_angular_modes_converged=False,cartesian_seams_certified=False,reach_for_composite_certified=False,
        closed_fixed_open_cap=False,all_t=False,sha256={p.name:dn.hashfile(p) for p in out.iterdir()})
    dn.dump(out/'return.json',result);dn.publish(out)
    print(json.dumps({k:result[k] for k in ('finite_fixed_prefix_with_annulus_and_full_microtail','true_G','original_RMS','sampled_relative_metric','source')}),flush=True)
    if not finite:raise RuntimeError('The original finite scientific gates returned a failure')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','disk','design','annulus','native','matched','original','prepared','physics','work'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--center',type=Path)
    main(parser.parse_args())
