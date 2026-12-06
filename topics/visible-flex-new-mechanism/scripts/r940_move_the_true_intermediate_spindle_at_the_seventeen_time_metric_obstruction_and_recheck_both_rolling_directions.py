"""Change the actual surface at the new worst pair of times in the seventeen-time spindle test."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
import r940_restore_the_nine_time_spindle_with_all_compact_seventh_frame_fields_fitted_to_the_common_tensors_and_signed_curvatures as family
import r940_fit_a_real_penultimate_spindle_map_by_local_positive_tensor_cones_for_all_nine_frames_and_signed_focal_constraints as spatial


def sampled_surface(movie,t,x,u):
    packs=[];normals=[]
    for start in range(0,len(x),512):
        subset=slice(start,start+512)
        F=movie.eval(t,x[subset],u[subset],True)
        packs.append(family.core.pack(F));normals.append(F['N'])
    W=np.concatenate(packs,axis=1);N=np.concatenate(normals)
    form,_,_=family.core.area.forms(W,N)
    return dict(x=x,u=u,W=W,N=N,G=form['G'],K=form['K'],II=form['II'])


def supplemental_points(layouts,reference_table):
    radial,angular=np.meshgrid(np.linspace(.009,.991,45),2*np.pi*(np.arange(57)+.393)/57,indexing='ij')
    xs=[radial.ravel()];us=[angular.ravel()];chosen=[]
    for d,g in zip(layouts,reference_table,strict=True):
        for score in (abs(d['K']).max(axis=1),g['actual_error']):
            count=0
            for i in np.argsort(score)[::-1]:
                x=d['x'][i];u=d['u'][i]
                if any(abs(x-y)<.009 and abs((u-a+np.pi)%(2*np.pi)-np.pi)<.12 for y,a in chosen):continue
                chosen.append((x,u));count+=1
                dr,du=np.meshgrid(np.linspace(-.0045,.0045,6),np.linspace(-.056,.056,6),indexing='ij')
                xs.append(np.clip(x+dr.ravel(),.00001,.99999));us.append((u+du.ravel())%(2*np.pi))
                if count==8:break
    return np.concatenate(xs),np.concatenate(us)


def measures(states,refs,hard,sign):
    positions=np.vstack([*[d['W'][0] for d in states],hard['X']])
    normals=np.vstack([*[sign*d['N'] for d in states],hard['N']])
    mirror=np.array([1.,1.,-1.])
    P=np.vstack((positions,positions*mirror));N=np.vstack((normals,normals*mirror))
    _,ids=np.unique(P,axis=0,return_index=True)
    roll=spatial.tm.combined.measured.rolling.RollingPairs().read(P[ids],N[ids],spatial.fit.RAD)
    balls=np.array([[t['maximum_inverse_radius'],t['maximum_penetration']] for t in roll['signs']])
    area=np.concatenate([spatial.fit.area(dict(d,weights=r['weights']),r) for d,r in zip(states[:2],refs,strict=True)])
    bend=float(max(abs(d['K']).max() for d in states))
    return balls,area,bend


def main(cfg,src,out):
    clock=time.perf_counter();events=[]
    def emit(event,**kwargs):
        record=dict(event=event,seconds=time.perf_counter()-clock,**kwargs);events.append(record)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_NEW_INTERMEDIATE_SPINDLE_MOVE',json.dumps(record,allow_nan=False),flush=True)
    read=spatial.read;target=7;refs=[];states=[];shared=[]
    for k in (0,1):
        d=read(src/f'complete-new-time-spindle-material-and-fixed-metric-{target}-{k}.npz')
        g=read(src/f'seventeen-time-positive-spindle-tensors-and-comparisons-{k}.npz')
        r=read(src/f'accepted-joint-reference-{k+2}.npz')
        if not np.array_equal(d['G'],g['all_material_tensors'][:,target]) or not np.array_equal(d['x'],r['x']) or not np.array_equal(d['u'],r['u']):
            raise ArithmeticError('Different material labels or physical time')
        states.append(d);shared.append(g);refs.append(r)
    t=float(shared[0]['times'][target])
    if cfg.get('resume_proposal'):
        hard=read(src/'intermediate-moving-hard-cap-and-waist.npz')
        extra=read(src/'intermediate-broad-and-hotspot-initial-registered-world.npz')
        states.append(extra)
    else:
        pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
        M=family.registered(pc,src);hardset=M.hard(t);cover,fill=M.clearance(hardset[:2],1.49,.723,192,29)
        hard=dict(X=hardset[0],N=hardset[1],cover=cover,fill=float(fill))
        xx,uu=supplemental_points(states,shared);extra=sampled_surface(M,t,xx,uu);states.append(extra)
        np.savez_compressed(out/'intermediate-moving-hard-cap-and-waist.npz',**hard)
        np.savez_compressed(out/'intermediate-broad-and-hotspot-initial-registered-world.npz',**extra)
    low=states[0]['x']<=np.min(states[0]['x'])+1.e-10
    signs=np.sum(states[0]['W'][0,low,:2]*states[0]['N'][low,:2],axis=1)
    if signs.min()*signs.max()<=0:raise ArithmeticError('The waist does not orient the physical cloud')
    sign=np.sign(signs[0])
    if cfg.get('resume_proposal'):
        previous=cfg['retained_baseline'];balls=np.array(previous['rolling']);origarea=np.array(previous['areas']);peak=previous['curvature']
    else:balls,origarea,peak=measures(states,refs,hard,sign)
    areas=origarea.copy()
    error=np.array([float(g['actual_error'].max()) for g in shared])
    emit('baseline',time=t,points=[len(d['x']) for d in states],rolling=balls.tolist(),curvature=peak,reference_errors=error.tolist(),areas=areas.tolist())
    accepted=0
    for iteration in range(cfg['maximum_groups']):
        layouts=list(zip(states[:2],shared,strict=True))
        if iteration==0 and cfg.get('resume_proposal'):
            fields,coeff,_=family.base.previous.coefficients(src,[None,cfg['resume_proposal']],False)[8]
            emit('restored_model',physical_fields=len(fields),physical_sites=sum(len(d['x']) for d in states))
        else:
            fields,catalog,info=spatial.prepare(layouts,states,hard);rows=spatial.select(layouts,fields)
            area_data=[(d,r) for d,r in zip(states[:2],refs,strict=True)]
            offsets=[];start=0
            for d,r in area_data:
                n=len(np.atleast_2d(r['weights']));offsets.append((areas-origarea)[start:start+n]);start+=n
            coeff,record,linear=spatial.model(rows,layouts,catalog,fields,area_data,area_offsets=offsets,
                 peak_drop=.013,target_drop=.016,bend_weight=.038,active_slot=target)
            A,b,objective,solution=linear
            sparse.save_npz(out/f'intermediate-seventeen-frame-space-cones-{iteration}.npz',A)
            np.savez_compressed(out/f'intermediate-proposed-physical-field-{iteration}.npz',b=b,objective=objective,solution=solution,**spatial.fit.field_data(fields,coeff))
            emit('model',iteration=iteration,diagnostics=record,support=info)
        if not np.isfinite(coeff).all():break
        for alpha in (1.,.72,.48,.29,.15,.075):
            selected=abs(alpha*coeff)>1.e-10
            fs=[f for f,b in zip(fields,selected,strict=True) if b];cs=alpha*coeff[selected]
            if not fs:continue
            norm=float(sum(abs(c)*f.lip for c,f in zip(cs,fs,strict=True)))
            if norm>=.49:continue
            candidate=[spatial.fit.moved(d,fs,cs) for d in states]
            newballs,newarea,newpeak=measures(candidate,refs,hard,sign)
            revised=[]
            for k,g in enumerate(shared):
                A=g['all_material_tensors'].copy();A[:,target]=candidate[k]['G']
                newg=spatial.reference.common_metric(A,cfg['mu'])
                revised.append(dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=A,**newg))
            newerror=np.array([float(g['actual_error'].max()) for g in revised])
            failures=[]
            if newerror.max()>=error.max()-.00008 or np.any(newerror>error+.0003):failures.append('common_metric')
            if newpeak>peak+.0003:failures.append('physical_curvature')
            if np.any(newballs>balls+np.array([.0003,.0000007])):failures.append('rolling_balls')
            if max(abs(newarea-origarea))>.000012:failures.append('area')
            emit('trial',iteration=iteration,alpha=alpha,reference_errors=newerror.tolist(),curvature=newpeak,
                 rolling=newballs.tolist(),area_change=(newarea-origarea).tolist(),global_derivative_bound=norm,failed=failures)
            if failures:continue
            states=candidate;shared=revised;peak=newpeak;error=newerror;balls=newballs;areas=newarea
            np.savez_compressed(out/f'accepted-intermediate-seventeen-frame-compact-field-{accepted}.npz',**spatial.fit.field_data(fs,cs))
            for i,d in enumerate(states):np.savez_compressed(out/f'latest-intermediate-seventeen-frame-spatial-world-{i}.npz',**d)
            for i,g in enumerate(shared):np.savez_compressed(out/f'latest-intermediate-seventeen-frame-material-tensors-{i}.npz',**g)
            accepted+=1
            break
        else:break
    emit('complete',accepted=accepted,reference_errors=error.tolist(),curvature=peak,rolling=balls.tolist(),areas=areas.tolist())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
