"""Test the fixed nine-anchor reference at eight new complete intermediate times of the actual motion."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_restore_the_nine_time_spindle_with_all_compact_seventh_frame_fields_fitted_to_the_common_tensors_and_signed_curvatures as family
import r940_define_one_smooth_material_metric_from_the_complete_positive_gram_tensors_at_fixed_spindle_times as common


def pairwise(A):
    L=np.linalg.inv(np.linalg.cholesky(A));results=[]
    for i in range(A.shape[1]):
        for j in range(i+1,A.shape[1]):
            v=np.linalg.eigvalsh(L[:,i]@A[:,j]@L[:,i].transpose(0,2,1))
            ratio=np.maximum(v[:,1],1/v[:,0]);k=int(np.argmax(ratio));t=float(ratio[k]);results.append(((t-1)/(t+1),i,j,k))
    return sorted(results,reverse=True)


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(event,**kwargs):
        row=dict(event=event,seconds=time.perf_counter()-tic,**kwargs);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_FIXED_NINE_TIME_METRIC_ON_NEW_TIMES',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=family.registered(pc,src)
    ts=np.array(M.ts);checktimes=np.empty(17);checktimes[::2]=ts;checktimes[1::2]=.5*(ts[:-1]+ts[1:])
    if any(M.active(float(ts[k])) for k in (0,1,2,3,4,5,6,8)):raise ArithmeticError('The new fields alter a different anchor')
    gates=M.active(float(ts[7]))
    if len(gates)!=len(M.groups) or any(np.min(g)!=1 for _,_,g in gates):raise ArithmeticError('An accepted field lost its true hard clearance')
    for k in (0,1):
        with np.load(src/f'latest-seventh-time-complete-spatial-surface-{2+k}.npz') as d:
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,21,dtype=int),np.argsort(abs(d['K']).max(axis=1))[-11:]])
            x,u,W=d['x'][ids],d['u'][ids],d['W'][:,ids]
        F=family.core.pack(M.eval(float(ts[7]),x,u,True));err=float(np.max(abs(F-W)/(1+abs(W))))
        if err>2.e-7:raise ArithmeticError(('Source recovery failed',k,err))
        emit('anchor_replay',layout=k,points=len(x),max_relative_six_jet_error=err,bounds=[float(c[2]) for c in M.groups])
    for k in (0,1):
        with np.load(src/f'latest-seventh-time-common-metric-{k}.npz') as d:
            x,u=d['x'],d['u'];G=d['metric'];anchor=d['all_material_tensors']
        n=len(x);A=np.empty((n,17,2,2));A[:,::2]=anchor;li=np.linalg.inv(np.linalg.cholesky(G))
        ids8=[v for v in range(9) if v!=7];rest=common.common_metric(anchor[:,ids8],cfg['mu'])
        pairs9=pairwise(anchor)
        emit('fixed_anchors',layout=k,points=n,all_pairs=pairs9[:6],fixed_other_eight_lower=float(np.max((rest['dual_lower_t']-1)/(rest['dual_lower_t']+1))),
            largest_eight_anchor_pair=next(z for z in pairs9 if z[1]!=7 and z[2]!=7))
        for j in range(1,16,2):
            t=float(checktimes[j]);W=[];NN=[]
            for start in range(0,n,768):
                q=M.eval(t,x[start:start+768],u[start:start+768],True);W.append(family.core.pack(q));NN.append(q['N'])
            W=np.concatenate(W,axis=1);N=np.concatenate(NN);form,_,_=family.core.area.forms(W,N);A[:,j]=form['G']
            eig=np.linalg.eigvalsh(li@A[:,j]@li.transpose(0,2,1));error=np.max(abs(eig-1),axis=1);ix=int(np.argmax(error))
            np.savez_compressed(out/f'complete-new-time-spindle-material-and-fixed-metric-{j}-{k}.npz',
                x=x,u=u,W=W,N=N,G=A[:,j],II=form['II'],K=form['K'],fixed_reference=G,t=t)
            emit('intermediate',layout=k,time_index=j,time=t,actual_max=float(error[ix]),x=float(x[ix]),u=float(u[ix]),curvature_peak=float(abs(form['K']).max()))
        new=common.common_metric(A,cfg['mu']);observed=np.max(abs(np.linalg.eigvalsh(li[:,None]@A@li.transpose(0,2,1)[:,None])-1),axis=2)
        r=np.unravel_index(np.argmax(observed),observed.shape);lo=new['dual_lower_t'];pairs=pairwise(A)
        np.savez_compressed(out/f'seventeen-time-positive-spindle-tensors-and-comparisons-{k}.npz',x=x,u=u,times=checktimes,all_material_tensors=A,
                            original_nine_time_reference=G,original_ref_errors=observed,**new)
        emit('seventeen_time_comparison',layout=k,fixed_nine_reference_peak=float(observed[r]),fixed_worst=[int(z) for z in r],
            best_repaired_lower=float(np.max((lo-1)/(lo+1))),new_seventeen_reference_peak=float(np.max(new['actual_error'])),
            pairs=pairs[:7],actual_points=len(x)*8)
    emit('complete',intermediate_times=checktimes[1::2].tolist(),frozen_reference_mu=cfg['mu'])


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
