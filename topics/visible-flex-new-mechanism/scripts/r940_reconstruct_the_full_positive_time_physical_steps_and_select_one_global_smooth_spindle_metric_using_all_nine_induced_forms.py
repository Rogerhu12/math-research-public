"""Reconstruct the retained full physical trial and compare both motions to their smooth common metrics."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_move_the_actual_second_and_penultimate_spindle_frames_against_all_nine_common_metric_constraints_and_their_repaired_dual_loads as prior
import r940_define_one_smooth_material_metric_from_the_complete_positive_gram_tensors_at_fixed_spindle_times as smooth

fit,rep=prior.fit,prior.rep


def pull(d,old,labels,co):
    Q,J,H=rep.label_jets(d['x'],d['u'],labels,co)
    ids=np.flatnonzero(np.any(Q!=np.column_stack((d['x'],d['u'])),axis=1))
    if not np.array_equal(ids,old['ids']) or not np.array_equal(Q[ids],old['source']):
        raise ArithmeticError('Saved physical source does not match this exact material map')
    W=d['W'].copy();N=d['N'].copy();W[:,ids]=old['W'];N[ids]=old['N']
    T=fit.tangent(W);A=np.stack((W[3:5],W[4:6]),axis=1).transpose(2,1,0,3)
    V=J@T
    A=np.einsum('nia,njb,nabd->nijd',J,J,A)+np.einsum('nija,nad->nijd',H,T)
    W=np.stack((W[0],V[:,0],V[:,1],A[:,0,0],A[:,0,1],A[:,1,1]))
    F,_,_=rep.endpoint.core.area.forms(W,N)
    return dict(d,W=W,N=F['N'],G=F['G'],II=F['II'],K=F['K'],mapped=Q,J=J,H=H),len(ids)


def main(cfg,src,out):
    start=time.perf_counter();records=[]
    def emit(event,**kw):
        row=dict(event=event,seconds=time.perf_counter()-start,**kw);records.append(row)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_FULL_STEP_NINE_ANCHOR_METRIC',json.dumps(row,allow_nan=False),flush=True)
    mu=cfg['barrier_mu'];fields,co,bound=prior.live.coefficients(src,[None,'full-nine-time-spatial-7.npz'],False)[8]
    labels=prior.live.coefficients(src,['full-nine-time-material-2.npz','full-nine-time-material-7.npz'],True)
    local=prior.read(src/'accepted-true-positive-time-world-7-2.npz')
    S=prior.read(src/'accepted-positive-pair-physical-shell-7.npz');H=prior.read(src/'actual-positive-pair-hard-clearance-7.npz')
    roller=prior.tm.combined.measured.rolling.RollingPairs()
    def move(d):return fit.moved(d,fields,co)
    def roll(main,near,sh):
        P,N=rep.world_cloud(main,near,sh,H)
        return np.array([[s['maximum_inverse_radius'],s['maximum_penetration']] for s in roller.read(P,N,fit.RAD)['signs']])
    old=[];new=[];areas=[];count=0
    for k in (0,1):
        z=prior.read(src/f'accepted-nine-time-center-and-active-metric-stresses-{k}.npz')
        x,u=z['x'],z['u'];smaller=z['all_material_tensors'];larger=smaller.copy()
        ref=prior.read(src/f'accepted-joint-reference-{k+2}.npz')
        for j in (2,7):
            d=prior.read(src/(f'paired-nine-time-world-2-{k}.npz' if j==2 else f'accepted-true-positive-time-world-7-{k}.npz'))
            if not np.array_equal(x,d['x']) or not np.array_equal(u,d['u']):raise ArithmeticError('Distinct material charts')
            cache=prior.read(src/f'visited-new-source-0-{j}-{k}.npz');ls,a,_=labels[7 if j==2 else 8]
            cur,n=pull(d,cache,ls,a);count+=n
            if j==7:
                dw=dict(d,weights=ref['weights']);old.append(dw);new.append(move(dw))
                areas.extend((fit.area(new[-1],ref)-fit.area(dw,ref)).tolist());cur=move(cur)
            larger[:,j]=cur['G'];np.savez_compressed(out/f'full-nine-time-actual-surface-{j}-{k}.npz',**cur)
        report={}
        for name,forms in [('smaller',smaller),('full',larger)]:
            result=smooth.common_metric(forms,mu);G=result['metric']
            E=result['actual_error'];lo=result['dual_lower_t'];t=result['t']
            if np.max(t-lo)>4*forms.shape[1]*mu+3.e-5:raise ArithmeticError(('Numerical central gap',np.max(t-lo),name))
            ix=int(np.argmax(E));worst=np.max(np.abs(result['all_eigenvalues']-1),axis=2)
            report[name]=dict(points=len(E),max_actual_error=float(E[ix]),max_central_upper=float(result['central_upper'].max()),
                max_dual_lower=float(((lo-1)/(lo+1)).max()),max_t_gap=float((t-lo).max()),per_frame=worst.max(axis=0).tolist(),
                worst=dict(index=ix,x=float(x[ix]),u=float(u[ix]),anchor=int(np.argmax(worst[ix]))),
                dual_defect=float(result['dual_balance_error'].max()),normalization_defect=float(result['dual_normalization_error'].max()))
            # Check the same actual tensors in a different, non-orthogonal material frame.
            ids=np.linspace(0,len(E)-1,15,dtype=int);B=np.array([[1.37,.23],[-.11,.84]])
            pullback=smooth.common_metric(B.T@forms[ids]@B,mu)['metric']
            report[name]['congruence_error']=float(np.max(np.abs(pullback-B.T@G[ids]@B)/(1+np.abs(pullback))))
            if report[name]['congruence_error']>3.e-7:raise ArithmeticError(('Coordinate dependence',report[name]))
            np.savez_compressed(out/f'common-metric-{name}-{k}.npz',x=x,u=u,all_material_tensors=forms,**result)
        if report['full']['max_central_upper']>=report['smaller']['max_dual_lower']:raise ArithmeticError('The complete material comparison did not improve on this grid')
        emit('comparison',layout=k,results=report)
    ss=move(S);b0=roll(old,local,S);b1=roll(new,move(local),ss)
    k0=float(np.max(abs(S['K'])));k1=float(np.max(abs(ss['K'])))
    if k1>k0+.0005 or max(abs(np.asarray(areas)))>.000006 or np.any(b1>b0+[.0008,1.5e-6]):raise ArithmeticError('Physical return failed')
    np.savez_compressed(out/'full-nine-time-penultimate-physical-shell.npz',**ss)
    emit('accepted',mu=mu,reused_changed_sources=count,new_surface_queries=0,physical_bound=float(bound),
        material_bound=[float(v[2]) for v in labels.values()],curvature_before=k0,curvature_after=k1,area_change=areas,
        ordered_before=b0.tolist(),ordered_after=b1.tolist(),cap_and_waist_preserved=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
