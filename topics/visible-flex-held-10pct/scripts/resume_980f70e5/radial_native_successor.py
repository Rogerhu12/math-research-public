"""Solve a fresh high native BVP at every actual inner coefficient of one genuinely converged fixed-height refined annulus."""
import argparse,hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
HERE=Path(__file__).resolve().parent
T=HERE.parent/'resume_a1252693/tail'
G=HERE.parent/'resume_a1252693/geometry'
sys.path[:0]=[str(T),str(G)]
from radial_paid_return import replay,word,put,sha,read,peak
from annulus_lobatto import R,W,Q,fl
from cut_transport import fixed_cut_interval
from q151_native_dn import CONFIG,GRAPH,data,emit_registered_factory
from q151_angular_native import check_graph_chain
from q151_bound_native import bound_batch
from q151_affine_deep_warm import first_binding
from q151_step_refine import authentic_jacobian,public_row
from q151_deep_qr import solve_graph
from native_fixed_angular_return import execute,original_analytic

def roots(a):
    record=read(a.ring/'final.json');field=a.ring/record['field'];geom=a.ring/record['geometry']
    return record,field,geom

def source(a):
    reg,field,geom=roots(a);v=replay(a.ring,a.prior,a.field_sha)
    assert v['field']==a.field_sha==reg['field_sha256'] and v['order']==a.modes and v['level']==a.level
    native=a.original/'native';b=read(native/'binding.json');old=read(a.prior/'complete.json');prev=read(a.prior/'chart/return.json')
    assert sha(native/'binding.json')==prev['native_binding'] and b['annulus_geometry']==v['metric']
    assert sha(a.original/'fixed-input.json')==sha(a.prior/'fixed-input.json')==old['native_input']
    assert prev['root']==old['new_root']==v['prior_native_quad'] and prev['all_node_tangents']==old['all_node_tangent']
    assert prev['modes']==a.modes==b['angular_modes'] and prev['stages']==1152 and prev['mantissa_precision_bits']==113
    assert read(native/'runtime.json')['steps']==16 and old['new_original_FJ']==prev['final_original_output']
    assert sha(a.prior/'chart/verified-state.npz')==prev['root'] and sha(a.prior/'chart/node-tangents.npz')==prev['all_node_tangents']
    hist=read(a.prior/'chart/history.json')[-1];assert hist['fresh_jacobian'] and hist['norm']==max(hist['blocks'].values())<1e-9
    assert prev['original_blocks']==hist['blocks'] and min(hist['A'],hist['D'])>0
    packet=a.original/'wire/final/004.output.parallel.json';pr=read(packet)
    assert pr['success'] and pr['with_jacobian'] and pr['all_original_stage_payloads_verified'] and (pr['stages'],pr['modes'])==(1152,a.modes)
    assert sha(packet.with_name('004.input'))==pr['original_input']['sha256']==prev['final_original_input']
    assert sha(packet.with_name('004.output'))==pr['complete_output']['sha256']==prev['final_original_output']
    assert sha(native/'graph.json')==prev['native_graph']==read(a.prior/'fixed-input.json')['graph']
    with np.load(field) as z:U=z['y'][:a.modes,0];h=np.exp(-float(z['x'][-1]));scale=float(z['scale']);H=z['Hphysical']
    with np.load(a.prior/'independent-cut/boundary.npz') as z:
        assert word(z['U'])==word(b['normalized_U']) and z['geometry'].item()==reg['metric']
        assert peak(z['U']-U)==v['new_U_distance'] and np.any(U[32:]!=0)
    c=read(geom)['log_bernstein'];l,r,first=c[0];width=Q(r)-Q(l);first=list(map(Q,first))
    assert Q(l)==0 and first[0]==fl.AA==Q(1.1)*Q(W)/Q(R)
    assert 5*(first[1]-first[0])/width==-fl.AA and 20*(first[2]-2*first[1]+first[0])/width**2==fl.AA
    lo,hi=fixed_cut_interval(Q(c[-1][1]));assert max(abs(Q(R*h)-lo),abs(Q(R*h)-hi))/lo<Q(2,10**14)
    assert h==b['h'] and R*h==b['physical_ri'] and 1.1*h*W==b['physical_w']
    target=U*R*b['physical_w'];assert word(U)==v['new_normalized_U'] and word(H)==v['actual_outer_H']
    cs=dict(annulus_sha256=sha(field),annulus_geometry=v['metric'],annulus_scale=scale,normalized_U=U.tolist(),h=h,
            physical_ri=R*h,physical_w=b['physical_w'],computational_H=target.tolist(),height_physical=(h*target).tolist(),
            template=CONFIG,graph=GRAPH,angular_modes=a.modes,actual_graph=b['actual_graph'],accepted_geometry=sha(geom))
    return cs,v,prev,b

def prep(a):
    cs,v,prev,b=source(a);N=a.out/'native';assert not N.exists()
    graph=a.port.with_name('graph.json.gz');port=read(a.port);packed=data(a.template,'graph.json.gz',GRAPH);cfg=read(data(a.template,'design.json',CONFIG))
    assert cfg['depth']==8 and port['modes']==a.modes and port['stages']==1152 and port['steps']==2048 and port['graph_sha256']==sha(graph)==b['actual_graph']
    pre=[a.prefix_port]
    if a.modes==48:pre.extend(a.port.parent.parent/f'm{n}/linear-port.json' for n in (40,42))
    chain=check_graph_chain(packed,read(packed.with_name('linear-port.json')),a.port,pre,a.modes)
    put(a.out/'annulus-replay.json',v)
    cs['radial_unit_validation']=dict(all_original_rows=v['all_original_rows'],annulus_replay=sha(a.out/'annulus-replay.json'),
            charge_new_cut=True,prior_only_as_numerical_predictor=prev['root'],prior_high_FJ=prev['final_original_output'],graph_chain=chain)
    opts=SimpleNamespace(work=N,chord=a.chord,factory=a.factory,export_first_batch=False,export_input_only=True,nonlinear_steps=16,workers=a.workers)
    emit_registered_factory(opts,cfg,graph,cs,port,True)
    exp=read(N/'initial-export.json');assert exp['field']==a.field_sha and exp['metric']==v['metric'] and exp['stages']==1152
    assert sha(N/'graph.json')==prev['native_graph']
    put(a.out/'fresh-native-input.json',dict(field=a.field_sha,metric=v['metric'],order=a.modes,level=a.level,all_original_annular_rows=v['all_original_rows'],
        normalized_U=v['new_normalized_U'],computational_H=word(cs['computational_H']),physical_H=word(cs['height_physical']),
        input=sha(N/'binding.json'),prior=prev['root'],prior_T=prev['all_node_tangents'],prior_FJ=prev['final_original_output'],first=exp,graph_chain=chain))

def solve(a):
    cs,v,prev,_=source(a);N=a.out/'native';root=a.out/'original-root';wire=a.out/'wire';root.mkdir();wire.mkdir()
    trials=wire/'trials';trials.mkdir();b=bound_batch(N,root,trials);reg=read(a.out/'fresh-native-input.json')
    assert reg['input']==sha(N/'binding.json') and reg['normalized_U']==word(cs['normalized_U']) and (b.n,b.m)==(1152,a.modes)
    for k in ('normalized_U','computational_H','height_physical'):assert word(cs[k])==word(read(N/'binding.json')[k])
    ident=first_binding(N,b);assert ident==reg['first']['authenticated_original_first_input']
    with np.load(a.prior/'chart/verified-state.npz') as z:old=z['states']
    with np.load(a.prior/'chart/node-tangents.npz') as z:
        T=z['state_tangent'];assert T.shape==(1153,2*a.modes,a.modes) and z['input_fingerprint'].item()==prev['original_fingerprint']
        dq=b.q-old[0,:a.modes];Y=old+np.einsum('nki,i->nk',T,dq)
    assert np.isfinite(Y).all() and peak(dq)>0
    Y[0,:b.m]=b.q
    put(root/'warm-source.json',dict(field=a.field_sha,prior_root=prev['root'],prior_T=prev['all_node_tangents'],new_target=word(b.q),dq=peak(dq),
                                      first=ident,warm_state=word(Y),real_new_U=word(cs['normalized_U'])))
    ev=b.run(Y,False);hist=[]
    while True:
        it=len(hist);row=public_row(ev);assert min(row['A'],row['D'])>0 and row['blocks']['cut']==0
        row.update(iteration=it,fresh_jacobian=False);hist.append(row);put(root/'history.json',hist)
        np.savez_compressed(root/'latest.npz',states=Y,binding=reg['input'],iteration=it)
        final=ev['norm']<1e-9;dest=wire/('final' if final else f'correction-{it:03}')
        cur=authentic_jacobian(b,Y,dest,a.workers,12)
        assert cur['blocks']==ev['blocks'] and cur['input_fingerprint']!=prev['original_fingerprint'] and min(cur['A'],cur['D'])>0
        print('fresh full native F/J',a.modes,a.level,it,cur['blocks'],flush=True)
        if final:
            row=public_row(cur);row.update(iteration=it,fresh_jacobian=True);hist[-1]=row;put(root/'history.json',hist)
            graph,bw=solve_graph(b,cur['J'],cur,tangent=True,save_full_tangent=True);assert bw<1e-11
            assert word(Y[0,:b.m])==word(b.q)
            np.savez_compressed(root/'verified-state.npz',states=Y,graph=graph,physical_computational_H=b.q*b.zero**4,linear_backward_error=bw)
            put(root/'return.json',dict(verified=True,field=a.field_sha,metric=v['metric'],modes=b.m,stages=b.n,original_rows=2*b.m*(b.n+1),
                root=sha(root/'verified-state.npz'),fresh_binding=reg['input'],original_blocks=row['blocks'],original_first_factory_input=ident,
                final_original_input=sha(dest/'004.input'),final_original_output=sha(dest/'004.output'),final_original_FJ_receipt=sha(dest/'004.output.parallel.json'),
                warm_only_prior_native=prev['root'],all_QR_tangents=sha(root/'node-tangents.npz')));return
        delta,bw=solve_graph(b,cur['J'],cur);assert bw<1e-11
        for j in range(15):
            test=Y+2.**-j*delta;test[0,:b.m]=b.q
            candidate=b.run(test,False)
            if min(candidate['A'],candidate['D'])>0 and candidate['norm']<ev['norm']:
                row.update(damping=2.**-j,linear_backward=bw);put(root/'history.json',hist);ev=candidate;Y=test;break
        else:raise ArithmeticError('Original new-U native Newton did not find full positive-domain descent')

def finish(a):
    N=a.out/'native';rr=a.out/'original-root';wire=a.out/'wire/final/004.output';chart=a.out/'chart';jets=a.out/'jets';cut=a.out/'independent-cut'
    record,field,geom=roots(a);reg=read(a.out/'fresh-native-input.json');root=read(rr/'return.json');m=a.modes
    assert root['verified'] and root['field']==a.field_sha==sha(field)==reg['field'] and root['fresh_binding']==sha(N/'binding.json')==reg['input']
    assert root['final_original_output']==sha(wire) and root['final_original_input']==sha(wire.with_suffix('.input')) and root['root']==sha(rr/'verified-state.npz')
    if a.phase=='chart':
        execute(HERE/'native_grassmann.py','--native',N,'--root',rr,'--wire',wire,'--out',chart,'--precision',128)
        return
    c=read(chart/'return.json');assert c['source_root']==root['root'] and c['root']==sha(chart/'verified-state.npz') and c['modes']==m and c['mantissa_precision_bits']==113
    assert c['all_node_tangents']==sha(chart/'node-tangents.npz') and c['final_original_output']==root['final_original_output']
    execute(T/'q151_binary_jets.py','--work',N,'--root',chart,'--out',jets,'--audit-block',32)
    execute(T/'q151_bound_cut.py','--work',N,'--root',chart,'--jets',jets,'--out',cut)
    rc=read(cut/'return.json');assert rc['verified_nonlinear_deep'] and rc['saved_root']==c['root'] and rc['field']==a.field_sha and rc['J_shape']==[3*m+2,m]
    full,checks,deps=original_analytic(N,jets,chart,a.out/'original-material.json');np.savez_compressed(a.out/'physical.npz',assembled=full)
    with np.load(cut/'boundary.npz') as z,np.load(field) as f:
        U=z['U'];P=z['P'];y=f['y'][:,0];assert word(U)==word(y[:m])==reg['normalized_U'] and z['geometry'].item()==reg['metric']
        new_gap=y[m:]-P;new_slope=R*np.vstack((full[2*m],full[:m]))
    with np.load(a.prior/'independent-cut/boundary.npz') as z,np.load(a.prior/'physical.npz') as f:
        old=f['assembled'];oldJ=np.asarray(np.longdouble(R)*np.vstack((old[2*m],old[:m])),float)
        affine=z['P']+oldJ@(U-z['U'])
        aff_gap=y[m:]-affine
    req=dict(verified=True,actual_native_at_annular_U=True,field=a.field_sha,metric=reg['metric'],order=m,level=a.level,original_native_rows=root['original_rows'],
        fresh_U=word(U),imposed_H=read(a.out/'annulus-replay.json')['actual_outer_H'],fresh_native_input=sha(a.out/'fresh-native-input.json'),actual_cut=sha(cut/'boundary.npz'),
        full_analytic_matrix=sha(a.out/'physical.npz'),physical_shape=list(full.shape),original_root=root['root'],new_root=c['root'],new_original_FJ=root['final_original_output'],
        all_node_tangents=c['all_node_tangents'],physical_material=sha(a.out/'original-material.json'),analytic_checks=checks,source_evaluator=deps,
        annulus_original_affine_p_gap=peak(aff_gap),actual_new_nonlinear_p_gap=peak(new_gap),affine_correction=peak(P-affine),
        new_p_gap_components=new_gap.tolist(),fresh_normalized_slope_change=float(np.max(np.abs(new_slope-oldJ))))
    put(a.out/'complete.json',req)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--phase',choices=['prepare','solve','chart','physical'],required=True)
    for k in ('ring','prior','original','out'):p.add_argument('--'+k,type=Path,required=True)
    for k in ('template','chord','factory','port','prefix-port'):p.add_argument('--'+k,type=Path)
    p.add_argument('--modes',type=int,choices=[40,48],required=True);p.add_argument('--level',choices=['level1','level2'],required=True)
    p.add_argument('--field-sha',required=True);p.add_argument('--workers',type=int,choices=[1,2,3,4],default=4)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    (prep if a.phase=='prepare' else solve if a.phase=='solve' else finish)(a)
