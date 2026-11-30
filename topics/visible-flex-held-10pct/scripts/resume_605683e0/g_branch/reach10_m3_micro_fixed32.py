"""Refine the same held physical microcap and outer shoulder from 24 to 32 free angular modes."""
import argparse
import gzip
import json
from pathlib import Path
import sys
import threading
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_disk_fixed import (DESIGN,SCRIPTS,restore_chart,embed,lift_weight,restored_portable,
    metric,resource,adapter,literal_column,accepted_steps,watch)
from reach10_m3_micro_phase import SOURCE,frozen_model
from reach10_m3_micro_outer_provider import setup


def main(a):
    work=a.work.resolve();work.mkdir();events=work/'events';events.mkdir()
    joint=dn.unique(a.joint,'run.json').parent;jr=dn.read(joint/'return.json');rec=dn.read(joint/'run.json')
    ini=dn.read(dn.unique(a.initial,'return.json'));oldM=24;M=32
    if (jr['finite_fixed_prefix_with_annulus_and_full_microtail'] is not True or jr['source']!=SOURCE
            or any(dn.hashfile(joint/k)!=v for k,v in jr['sha256'].items())
            or jr['true_G']!=.0023908762500000004 or ini['reference_mean_nodes']!=1168
            or not rec['fixed_metric_refinement'] or rec['frozen_profile']!=ini['frozen_profile']):
        raise ValueError('Different original matched 24-mode full physical solution')
    # frozen_model expects the original physical profile/port in design; retain the
    # new microtail connector path for the nonlinear 32-mode backend separately.
    from types import SimpleNamespace
    field_args=SimpleNamespace(design=a.original_design,physics=a.physics)
    old,oldsol=frozen_model(field_args,joint,rec,ini)
    cmd=rec['command'];opt=lambda key:cmd[cmd.index('--'+key)+1];q=rec['gauge_q'];frozen=rec['frozen_profile']
    raw0=joint/rec['raw_return']['file']
    with np.load(raw0,allow_pickle=False) as v:
        ox,oy,op,oldscale=[v[k].copy() for k in ('x','y','p','pscale')]
    if oy.shape!=(73,len(ox)) or op.shape!=(24,) or not np.array_equal(old.pscale,oldscale):
        raise ValueError('Wrong coarse initial chart or full nodal field')
    H=(-q*oy[49:,-1]).tolist()+[0.]*8
    if H[:24]!=rec['raw_return']['candidate_H']:raise ValueError('Wrong coarse raw cut')
    oldport=dn.read(dn.unique(a.original_design,'regular-port.json'))
    cfgfile,linear,port,FullTail=setup(a,work,events,oldport,H,zero32=a.zero32,refined_graph=a.graph)
    if port['parameters']!=rec['physical_tail_parameters']:raise ValueError('The original complete physical metric changed')
    wrapped=dict(port);wrapped['cut']=dict(port['cut'],_prefix_bridge=frozen['prefix_bridge']);wrapped['_sha256']=dn.hashfile(linear)
    if wrapped['cut']!=rec['physical_tail_cut']:raise ValueError('The regular part of the microtail seam changed')
    nt=max(32*M,2*rec['angular'])
    new=type(old)(frozen,wrapped,q,M,nt,True,rec['warp_reference']);chart=ini['frozen_chart'];restore_chart(new,chart)
    new.bcweights=np.full(M,float(opt('physical-bc-tol'))/float(opt('bc-tol')))
    p=np.zeros(M);p[:24]=op
    oldin=old.initial(op).copy();newin=new.initial(p).copy()
    if (not np.array_equal(new.pscale[:23],oldscale) or
            not np.array_equal(new._core.coefficients,np.r_[old._core.coefficients,np.zeros(8)]) or
            old.flow(op[0]).end!=new.flow(p[0]).end or any(not np.array_equal(l,r) for l,r in zip(old.chart(ox,op[0]),new.chart(ox,p[0])))):
        raise ValueError('Frozen physical support, metric, linear scales, or actual material chart differs')
    base=np.unique(np.r_[ox,(ox[1:]+ox[:-1])/2]);missing=[v for v in chart['chart_breaks'] if np.min(abs(base-v))>1e-12]
    x=np.sort(np.r_[base,missing]);shared=np.searchsorted(x,ox)
    if not np.array_equal(x[shared],ox):raise ValueError('Inherited material nodes were displaced')
    sx=new.chart(x,p[0])[0];val=oldsol.sol(sx);val[:,shared]=oy;y=embed(val,oldM,M)
    diff=newin-embed(oldin,oldM,M)
    if np.any(diff):y+=lift_weight(new.flow(p[0]),sx)[None,:]*diff[:,None]
    if not np.isfinite(y).all() or (-q*y[2*M+1:,-1]).tolist()!=H:
        raise ValueError('Refined full warm state moved the physical height')
    raw=work/'physical-initial.npz';np.savez_compressed(raw,x=x,y=y,p=p,pscale=new.pscale)
    frozenfile=work/'frozen-profile.json';dn.dump(frozenfile,frozen)
    field=work/'prefix';staged=restored_portable(work,chart)
    lineage=dict(predecessor_joint=dn.hashfile(joint/'return.json'),raw=dn.hashfile(raw0),old_source=SOURCE,
        previous_actual_H=jr['final_H'],refined_initial_H=H,frozen_profile=frozen,frozen_chart=chart,
        true_original_modes=oldM,free_modes=M,original_nodes=len(ox),refined_nodes=len(x),material_mean_nodes=1168,
        true_native_graph=dn.hashfile(dn.unique(a.graph,'linear-graph.json')),actual_zero_port=dn.hashfile(dn.unique(a.zero32,'micro-32-zero-port.json')))
    tag=events/'initializer';tag.mkdir()
    for f in (frozenfile,cfgfile,linear,raw):(tag/f.name).hardlink_to(f)
    dn.dump(tag/'return.json',lineage);dn.publish(tag)
    files={'source-topic':a.physics/'multistage-source',
        'short-bridge':a.physics/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile':frozenfile,'port':linear,'chart':joint/'resonant-reference-chart.json',
        'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py','core-config':joint/'core.json',
        'raw-restart':raw,'tail-config':cfgfile,'outdir':field}
    original=resource.previous.load_module
    def load(name,path):
        if Path(path).name!='portable_prefix_continue.py':return original(name,path)
        obj=original(name,staged);obtain=obj.module
        def physical(label,path0):
            mod=obtain(label,path0)
            if Path(path0).name=='db6f-prefix-coupled.py':mod.client.WeightedTailPort=FullTail
            return mod
        obj.module=physical;solve0=obj.solve_bvp
        def solve(*args,**kwargs):
            import f6curve_domain_newton as domain
            _,undo=accepted_steps.install(domain,field,new.pscale,{str(raw):dn.hashfile(raw),str(cfgfile):dn.hashfile(cfgfile)})
            try:return solve0(*args,**kwargs)
            finally:undo()
        obj.solve_bvp=solve
        return obj
    resource.previous.load_module=load;adapter.install=literal_column
    options=dict(amplitude=q,modes=M,angular=nt,nodes=len(x),tol=float(opt('tol'))/2)
    for k in ('warp-reference','audit-angular','bc-tol','physical-bc-tol'):options[k]=opt(k)
    options['max-nodes']=max(10000,int(opt('max-nodes')))
    sys.argv=[str(DESIGN/'prefix_resource_driver_v5.py'),'--rhs-block','8']
    for k,v in dict(files,**options).items():sys.argv+=['--'+k,str(v)]
    stop=threading.Event();errors=[];obs=threading.Thread(target=watch,args=(field,events,lineage,stop,errors));obs.start()
    try:resource.main()
    finally:
        stop.set();obs.join();resource.previous.load_module=original
    if errors:raise errors[0]
    got=dn.read(field/'run.json')
    if (not got.get('solver_success') or not got.get('tail_seam') or got['frozen_profile']!=frozen
            or not got['fixed_metric_refinement'] or got['physical_tail_parameters']!=rec['physical_tail_parameters']
            or got['physical_tail_cut']!=rec['physical_tail_cut'] or got['angular_chart']!=rec['angular_chart']):
        raise RuntimeError('Incomplete original fixed physical 97-state/129-BC/3136-DN solve: '+str(got.get('error')))
    pfile=field/'physical.npz';sol=metric.load_physical(pfile)
    A=metric.audit_loaded_model(new,sol,angular=[2048,4096],mean_nodes=1168,batch=6,target=1e-6)
    z=got['raw_return'];seam=got['tail_seam'];gates=got['gates'];fp=field/seam['tail_record']
    pkt=json.loads(gzip.decompress(fp.read_bytes()));resp=pkt['response']
    Hfinal=(-q*sol.sol(sol.x[-1])[2*M+1:]).tolist()
    if (pkt['request']!=dict(height=Hfinal,jacobian=True,audit=True) or len(resp['heightJetJacobian'])!=3136 or
            resp['jets']['height']!=Hfinal or not np.isfinite(np.asarray(resp['heightJetJacobian'],dtype=float)).all()):
        raise ValueError('Different final physical 32-height cut or incomplete original derivative')
    ok=(z['success'] and z['status']==0 and 0<=z['rms']<=gates['tol']
        and 0<=got['actual_outer_checks'][-1]['actual_bc']<=gates['bc_tol']
        and 0<=got['prefix_audit']['metric_l1']<=1e-6 and 0<=got['prefix_audit']['physical_bc_max']<=gates['physical_bc_tol']
        and 0<=seam['nonmean_first_mismatch']<=gates['physical_bc_tol']
        and all(0<=r['sample_operator_max']<=1e-6 for r in A['rows']))
    packet=events/'fixed-joint';packet.mkdir();dn.dump(packet/'relative-metric.json',A)
    for f in (field/'run.json',field/z['file'],pfile,fp,cfgfile,linear,frozenfile,files['chart'],files['core-config']):
        (packet/f.name).hardlink_to(f)
    report=dict(finite_fixed_micro_joint_pass=bool(ok),same_physical_metric=got['physical_tail_parameters'],
        frozen_profile=frozen,source=lineage,final_H=Hfinal,true_G=z['core_summary']['gauge_current'],
        raw=z['sha256'],original_RMS=z['rms'],original_BC=got['actual_outer_checks'][-1],seam=seam,
        baseline=jr['sampled_relative_metric'],refined=[r['sample_operator_max'] for r in A['rows']],
        source_final=resp['source'],actual_inner_interface=resp['interface'],full_jacobian=[98,32],
        same_metric_all_amplitudes_proved=False,sha256={f.name:dn.hashfile(f) for f in packet.iterdir()})
    dn.dump(packet/'return.json',report);dn.publish(packet)
    print(json.dumps({k:report[k] for k in ('finite_fixed_micro_joint_pass','true_G','original_RMS','baseline','refined','source_final')}),flush=True)
    if not ok:raise RuntimeError('Original scientific finite refinement gates failed')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','initial','original-design','zero32','graph','disk','design','annulus','native','original','prepared','physics','work'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--matched',type=Path,help='A previously accepted complete 32-mode DN with identical requested height')
    main(p.parse_args())
