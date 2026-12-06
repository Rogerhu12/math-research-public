"""Refine the common time mesh once on the actual joined spindle and isolate the responsible material directions."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_join_the_genuine_seventeen_time_positive_material_motion_to_all_six_actual_interior_spindle_maps_and_locate_the_new_middle_focal_peak as joined

fit,read=joined.fit,joined.read


def sample(movie,t,x,u,cache):
    measured={tuple(v):q for q,v in enumerate(zip(cache.get('x',[]),cache.get('u',[]),strict=True))}
    match=np.array([measured.get(v,-1) for v in zip(x,u,strict=True)])
    use=match<0
    W=np.empty((6,len(x),3));unit=np.empty((len(x),3))
    new=joined.blocks(movie,t,x[use],u[use]);W[:,use]=new['W'];unit[use]=new['N']
    if not np.all(use):
        assert np.array_equal(cache['x'][match[~use]],x[~use]) and np.array_equal(cache['u'][match[~use]],u[~use])
        old=cache['W'][:,match[~use]];W[:,~use]=old
        ref=np.cross(new['W'][1],new['W'][2]);s=np.sign(np.sum(ref*new['N'],axis=1))
        if s.min()!=s.max() or s.min()==0:raise ArithmeticError('Inconsistent whole material orientation')
        n=np.cross(old[1],old[2]);unit[~use]=s[0]*n/np.linalg.norm(n,axis=1)[:,None]
    f,_,_=joined.core.area.forms(W,unit)
    return dict(x=x,u=u,W=W,N=unit,G=f['G'],K=f['K'],II=f['II'],time=t),int(use.sum()),int((~use).sum())


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(ev,**kw):
        row=dict(event=ev,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_THIRTY_THREE_TRUE_SPINDLE_TIMES',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=joined.registered(pc,src)
    new_points=reused=0
    for k in (0,1):
        old=read(src/f'joined-seventeen-time-spindle-common-reference-{k}.npz')
        x,u,ts=old['x'],old['u'],old['times'];tnew=np.empty(2*len(ts)-1);tnew[::2]=ts;tnew[1::2]=(ts[:-1]+ts[1:])/2
        A=np.empty((len(x),len(tnew),2,2));A[:,::2]=old['all_material_tensors']
        L=np.linalg.inv(np.linalg.cholesky(old['metric']));frozen=[]
        for j,t in enumerate(tnew[1::2]):
            cached={}
            if j in (1,3,6,7,10,13,15):
                cached=read(src/f'joined-additional-time-material-world-{j}-{k}.npz')
                if float(cached['t'])!=t:raise ArithmeticError('Wrong held-time cache')
            d,source_points,old_points=sample(M,float(t),x,u,cached)
            new_points+=source_points;reused+=old_points;A[:,2*j+1]=d['G']
            eig=np.linalg.eigvalsh(L@d['G']@L.transpose(0,2,1));i=int(np.argmax(abs(eig-1).max(axis=1)))
            frozen.append(float(abs(eig[i]-1).max()))
            np.savez_compressed(out/f'new-middle-of-thirty-three-spindle-times-{j}-{k}.npz',**d)
            emit('real_surface',layout=k,new_index=2*j+1,time=t,source_points=source_points,saved_points=old_points,fixed_reference_error=frozen[-1],x=float(x[i]),u=float(u[i]),
                 curvature=[float(d['K'].min()),float(d['K'].max())])
        q=dict(x=x,u=u,times=tnew,all_material_tensors=A,**joined.phys.spatial.reference.common_metric(A,cfg['mu']))
        np.savez_compressed(out/f'complete-thirty-three-time-spindle-common-tensor-layout-{k}.npz',**q)
        proof=joined.changed.dual.certificate(q,count=4);(out/f'exact-finite-balanced-material-ray-bounds-on-thirty-three-spindle-times-{k}.json').write_text(json.dumps(proof))
        idx=int(np.argmax(q['actual_error']));stress=proof['witnesses'][0]
        emit('common_metric',layout=k,points=len(x),times=len(tnew),original_max=float(old['actual_error'].max()),
             maximum_original_reference_on_new_times=max(frozen),reselected_error=float(q['actual_error'].max()),
             finite_lower=proof['best_finite_lower_display'],finite_upper=proof['upper_display'],
             x=float(x[idx]),u=float(u[idx]),positive_times=[float(tnew[a['time_index']]) for a in stress['numerator']],
             negative_times=[float(tnew[a['time_index']]) for a in stress['denominator']],new_points_to_date=new_points,reused_to_date=reused)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
