"""One complete spindle with six interior spatial maps and the measured full-time positive material registration."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_apply_the_joint_temporal_material_controls_to_the_actual_seventeen_spindle_surfaces_and_read_new_intermediate_times as changed
import r940_move_the_true_intermediate_spindle_at_the_seventeen_time_metric_obstruction_and_recheck_both_rolling_directions as phys

core=changed.core
fit=phys.spatial.fit
read=changed.read


def registered(cfg,src):
    outer=changed.family.registered(cfg,src)
    family=read(src/cfg['interior_and_material_family'])
    for p,r in zip(family['centers'],family['radii'],strict=True):
        x=Q(float(p[0]));radius=Q(float(r))
        if x-radius<=Q(12,1000) or x+radius>=Q(988,1000):raise ArithmeticError('A material map does not preserve the prescribed open collars')
    return changed.Movie(outer,family)


def blocks(M,t,x,u):
    return phys.sampled_surface(M,t,x,u)


def transform_record(d,groups):
    c=d
    for fs,co,g in groups:c=fit.moved(c,fs,co)
    return c


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(ev,**kw):
        row=dict(event=ev,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_JOINED_SPINDLE_MATERIAL_AND_PHYSICAL',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=registered(pc,src);outer=M.parent
    groups=outer.active(outer.middle)
    if len(groups)!=6 or not all(np.all(g==1) for _,_,g in groups):raise ArithmeticError('One of the six accepted groups fails the actual polar hard guard')
    times=None;shared=[];new=[];old=[];refs=[]
    for k in (0,1):
        d=read(src/f'joint-seventeen-material-trial-0-7-{k}.npz')
        g=read(src/f'accepted-seventeen-spindle-common-tensors-and-material-reference-{k}.npz')
        r=read(src/f'accepted-joint-reference-{k+2}.npz');refs.append(r)
        now=transform_record(d,groups[1:]);new.append(now);old.append(d)
        T=g['all_material_tensors'].copy();T[:,7]=now['G']
        q=dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=T,**phys.spatial.reference.common_metric(T,cfg['mu']))
        shared.append(q);times=g['times']
        np.savez_compressed(out/f'joined-seventeen-time-spindle-common-reference-{k}.npz',**q)
        np.savez_compressed(out/f'joined-material-and-physical-interior-spindle-world-{k}.npz',**now)
        cert=changed.dual.certificate(q)
        (out/f'exact-balanced-stresses-on-the-joined-world-{k}.json').write_text(json.dumps(cert))
        ix=np.unique(np.r_[np.linspace(0,len(q['x'])-1,18,dtype=int),np.argsort(q['actual_error'])[-9:],np.argsort(abs(now['K']).max(axis=1))[-9:]])
        got=changed.evaluated(M,outer.middle,q['x'][ix],q['u'][ix]);defect=float(np.max(abs(got-now['W'][:,ix])/(1+abs(got))))
        if defect>2e-7:raise ArithmeticError('The material and spatial composition disagrees with the actual movie')
        emit('combined_layout',layout=k,time=float(times[7]),common_error=float(q['actual_error'].max()),finite_bounds=[cert['best_finite_lower_display'],cert['upper_display']],
             fixed_labels=len(ix),six_jet_max_error=defect,curvatures=[float(now['K'].min()),float(now['K'].max())])
    if outer.middle!=times[7] or any(outer.active(float(t)) for j,t in enumerate(times) if j!=7):raise ArithmeticError('Another registered spatial time changed')
    previous=[read(src/f'complete-interior-contact-world-{k}.npz') for k in range(3)]
    hard=read(src/'intermediate-moving-hard-cap-and-waist.npz')
    wing=new[0]['x']<=new[0]['x'].min()+1.e-10
    val=np.sum(new[0]['W'][0,wing,:2]*new[0]['N'][wing,:2],axis=1)
    if val.min()*val.max()<=0:raise ArithmeticError('Inconsistent hemisphere orientation')
    orientation=np.sign(val[0]);B,a,bend=phys.measures([*new,*previous],refs,hard,orientation)
    emit('complete_combined_cloud',spatial_time=float(times[7]),union_points=sum(len(d['x']) for d in new+previous),both_orders=B.tolist(),curvature=bend,areas=a.tolist(),
         spatial_global_D_bounds=[float(h) for _,_,h in outer.groups],material_global_D_bound=float(M.bound))
    # Inspect all saved two-jets at extra times, applying the new physical groups exactly once.
    for k,g in enumerate(shared):
        lookup={tuple(pair):i for i,pair in enumerate(zip(g['x'],g['u'],strict=True))}
        for idx in (1,3,6,7,10,13,15):
            e=read(src/f'additional-between-time-joint-spindle-material-check-{idx}-{k}.npz');t=float(e['time'])
            W=e['W'].copy();G=g['metric'][[lookup[v] for v in zip(e['x'],e['u'],strict=True)]]
            cr=np.cross(W[1],W[2]);cr/=np.linalg.norm(cr,axis=1)[:,None]
            for f,c,guard in outer.active(t):
                if f is not outer.groups[0][0]:W,cr=phys.spatial.tm.apply(W,cr,f,c)
            T=fit.tangent(W);L=np.linalg.inv(np.linalg.cholesky(G));peak=float(abs(np.linalg.eigvalsh(L@(T@T.transpose(0,2,1))@L.transpose(0,2,1))-1).max())
            np.savez_compressed(out/f'joined-additional-time-material-world-{idx}-{k}.npz',x=e['x'],u=e['u'],W=W,t=t,G=G,source='actual retained material and all newly accepted spatial maps')
            emit('additional_time',layout=k,time=t,points=len(W[0]),frozen_common_error=peak)
    # New points around the physical peak exposed by the complete material map at the previous anchor.
    d6=[read(src/f'joint-seventeen-material-trial-0-6-{k}.npz') for k in (0,1)]
    for i,d in enumerate(d6):
        idx=int(np.argmax(abs(d['K']).max(axis=1)))
        emit('original_new_material_peak',layout=i,frame=6,x=float(d['x'][idx]),u=float(d['u'][idx]),X=d['W'][0,idx].tolist(),curvatures=d['K'][idx].tolist())
    x,u=phys.supplemental_points(d6,shared);extra=blocks(M,float(times[6]),x,u)
    np.savez_compressed(out/'new-spindle-surface-around-the-source-of-the-materially-exposed-middle-curvature.npz',**extra)
    H=M.hard(float(times[6]));cover,fill=M.clearance(H[:2],1.49,.723,192,29)
    hard=dict(X=H[0],N=H[1],cover=cover,fill=float(fill))
    np.savez_compressed(out/'new-registered-hard-cap-and-waist-at-the-exposed-middle-curvature.npz',**hard)
    B,a,bend=phys.measures(d6+[extra],refs,hard,orientation)
    emit('actual_middle_cloud',frame=6,time=float(times[6]),new_points=len(x),total=sum(len(d['x']) for d in d6+[extra]),curvature=bend,rolling=B.tolist(),areas=a.tolist())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
