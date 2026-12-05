"""Take genuine steps on the smaller moving cap with two physical shears and a distributed positive vertical speed."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import make_interp_spline,BSpline
from scipy.optimize import brentq
import r939_eliminate_the_whole_cap_area_equation_while_varying_the_two_articulate_horizontal_shear_fields_and_both_marked_boundary_energies as fitter
import r939_calibrate_the_entire_moving_cap_height_on_the_measured_continuous_horizontal_spindle_and_verify_both_corrected_material_adapters as smaller

shape=fitter.shape
energy=smaller.energy
horizontal=smaller.fit
balanced=smaller.balanced


def source(mesh,lev,j,model,folder):
    if j in (4,8,12,16):
        return horizontal.archive(folder/f'balanced-{lev}-{j}.npz')
    s=j/16;H=model.parent
    F=smaller.base(mesh,lev,s,H.C,H.knots,np.array([H.parameters['h'],H.parameters['lift']]),folder)
    V=balanced.Vertical(F,mesh.w,mesh.area0,model.lo,model.hi)
    Y=V.read(float(model.spline(s)))
    Y['hard_trace']=mesh.rotate(j)[0]
    return Y


def ball(stage,Y,hard,shift,top,number,seed):
    X,N=hard;X=X.copy();upper=X[:,2]>top
    X[upper,2]+=shift
    return horizontal.sampled_contacts(stage,Y,(X,N),number,seed)


def read_check(st,C):
    rng=np.random.default_rng(9157);D=rng.normal(size=C.shape);D[:,:st.nphys]*=.4;D/=np.linalg.norm(D)
    mid=.0015*D;eps=2.2e-6
    rec,rows,Y,_,_=st.read(mid,True);data=[st.read(mid+sg*eps*D) for sg in (1,-1)]
    v=st.band@D
    errors={}
    # Fixed ray (for curvature) and separated eigenbranches (for the energy orders).
    for i,label in ((0,'energy'),(1,'curvature'),(2,'material')):
        for side in (range(2) if i==0 else range(1)):
            selected=[r for r in rows if r[0]==i]
            if i==0:
                row=selected[3*side+2];fd=(data[0][0]['energy'][side]-data[1][0]['energy'][side])/(2*eps)
            elif i==1:
                row=max(selected,key=lambda z:z[1]);jj,kk=np.unravel_index(abs(Y['K']).argmax(),Y['K'].shape)
                fd=st.r*np.sign(Y['K'][jj,kk])*(data[0][2]['K'][jj,kk]-data[1][2]['K'][jj,kk])/(2*eps)
            else:
                row=max(selected,key=lambda z:z[1]);fd=(data[0][0]['log_gram']-data[1][0]['log_gram'])/(2*eps)
            analytic=float(row[2]@v)
            errors[label+str(side)]=abs(analytic-fd)/max(1.,abs(analytic),abs(fd))
    if max(errors.values())>1e-4:raise ArithmeticError(f'Full physical shape differential mismatch: {errors}')
    return errors


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['two_shears']
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();reports=[]
    def emit(kind,data):
        reports.append(dict(kind=kind,**data));p=out/'summary.tmp'
        p.write_text(json.dumps(dict(rows=reports),default=energy.scalar,allow_nan=False));p.replace(out/'summary.json')
        print('POSITIVE_SHEAR_WORLD',kind,json.dumps(data,default=energy.scalar,allow_nan=False),flush=True)
    model=balanced.BalancedMovie(cfg,folder)
    pos=model.parent.motion.open_floor+min(0.,float(model.spline.c.min()))
    if not cfg['single_movie']['lower_hard_ceiling']<min(op['z_grid'][0],op['speed_grid'][0]) or not max(op['z_grid'][-1],op['speed_grid'][-1])<pos:
        raise ValueError('New shears or positive physical speeds reach a hard open collar')
    meshes={lev:energy.Mesh(horizontal.archive(folder/f'bounded-reference-{lev}-mesh-0.npz'),cfg['single_movie']) for lev in ('coarse','fine')}
    train=[fitter.Stage(source(meshes['coarse'],'coarse',j,model,folder),meshes['coarse'],j,op) for j in op['times']]
    n=train[0].nphys+len(train[0].speed.m);C=np.zeros((2,n))
    ts={j:brentq(lambda t:energy.ease(t)-j/16,0,1) for j in range(1,17)}
    hard={j:model.hard(t) for j,t in ts.items()}
    init=model.parent.motion.H-model.parent.motion.initial_radius
    base_end=model.parent.parameters['lift']+float(model.spline(1))
    def contacts(data):
        return np.array([ball(f,d[2],hard[f.j],d[0]['cap_shift'],op['speed_grid'][-1],op['work_contacts'],7804+f.j) for f,d in zip(train,data)])
    def score(rr):
        comp=fitter.components(rr,op['r']);return float(np.asarray(op['weights'])@(comp.mean(axis=0)+comp.max(axis=0)))
    emit('fd',read_check(train[-1],C))
    data=[f.read(C,True,True) for f in train]
    current=[d[0] for d in data];base=initial=score(current);prior_balls=contacts(data);start_balls=prior_balls.copy()
    emit('initial',dict(score=base,frames=current,balls=prior_balls,controls=n*2,prior_terminal_lift=base_end))
    accepted=0;stalls=0
    for i in range(op['steps']):
        D,pred=fitter.direction(data,train,C,np.array(op['weights']),op['trust'][stalls])
        ok=False;trials=[]
        for rate in op['rates']:
            new=C+rate*D
            try:rr=[f.read(new) for f in train]
            except (ArithmeticError,ValueError) as exc:
                trials.append(dict(rate=rate,failed=str(exc)));continue
            vals=[d[0] for d in rr];score2=score(vals);comp=fitter.components(vals,op['r']);oldc=fitter.components(current,op['r'])
            reasons=[]
            for k,name in enumerate(('boundary','curvature','material')):
                if comp[:,k].max()>oldc[:,k].max()+op['leeway'][k]:reasons.append(name)
            if base_end+vals[-1]['cap_shift']<op['min_end_lift'] or base_end+vals[-1]['cap_shift']>op['max_end_lift']:reasons.append('hard_pose')
            if score2>=base-op['gain']:reasons.append('objective')
            co=None
            if not reasons:
                co=contacts(rr)
                if np.any(co>np.maximum(prior_balls,0)+op['ball_leeway']):reasons.append('ordered_balls')
            trials.append(dict(rate=rate,reasons=reasons,score=score2,frames=vals,balls=co))
            if not reasons:
                C=new;base=score2;prior_balls=co;current=vals;ok=True;accepted+=1;break
        np.savez_compressed(out/f'new-physical-shear-step-{i}.npz',C=C,D=D,rate=rate if ok else 0)
        emit('step',dict(iteration=i,accepted=rate if ok else 0,linear=pred,trials=trials))
        stalls=0 if ok else stalls+1
        if stalls==len(op['trust']):break
        if ok:data=[f.read(C,True) for f in train]
    del data,train
    roots=[0.];cached={}
    for j in range(1,17):
        m=meshes['coarse'];F=source(m,'coarse',j,model,folder)
        st=fitter.Stage(F,m,j,op);p=st.band@C
        sh=shape.Shear(F,p[:st.nphys].reshape(st.sh),op['z_grid'],op['horizontal_grid'])
        d,_=st.speed.coefficients(sh.Y,p[st.nphys:],m.w,m.area0);roots.append(d);cached[j]=F
    spline=make_interp_spline(np.arange(17)/16,roots,bc_type='natural')
    np.savez_compressed(out/'complete-two-shear-positive-speed-movie.npz',controls=C,z_grid=op['z_grid'],horizontal_grid=op['horizontal_grid'],
        speed_grid=op['speed_grid'],natural_knots=spline.t,natural_controls=spline.c,degree=spline.k,roots=roots)
    for lev,m in meshes.items():
        for j in range(1,17):
            F=cached.pop(j) if lev=='coarse' else source(m,lev,j,model,folder)
            st=fitter.Stage(F,m,j,op)
            rr,_,Y,fields,_=st.read(C,fixed_d=float(spline(j/16)))
            co=ball(st,Y,hard[j],rr['cap_shift'],op['speed_grid'][-1],op['held_contacts'],9901+j)
            hyp=horizontal.fitting.invariants(m,dict(hard_trace=F['hard_trace']),fields[0],fields[1],j)
            idx,eig=np.unravel_index(np.abs(Y['K']).argmax(),Y['K'].shape)
            rr.update(peak=dict(source_x=float(m.d['x'][idx]),source_u=float(m.d['u'][idx]),
                      actual_u=float((m.d['u'][idx]-j*2*np.pi/64)%(2*np.pi)),
                      old_z=float(F['X'][idx,2]),new_z=float(Y['X'][idx,2]),normal_z=float(Y['N'][idx,2]),
                      signed=float(Y['K'][idx,eig])))
            if lev=='fine' and j in (8,16):
                ix=np.unique(np.r_[idx,np.linspace(1,len(m.w)-2,13).astype(int)])
                basefield=model.eval(ts[j],m.d['x'][ix],m.d['u'][ix]-j*2*np.pi/64,True)
                param=st.band@C
                actual=shape.Shear(basefield,param[:st.nphys].reshape(st.sh),op['z_grid'],op['horizontal_grid']).Y
                hspeed=fitter.speeds.PositiveHeight(actual['X'][:,2],op['speed_grid'])
                true=hspeed.apply(actual,np.exp(param[st.nphys:]+spline(j/16)))
                errs={key:float(np.max(abs(true[key]-Y[key][ix]))) for key in ('X','T','N','K','II')}
                if max(errs.values())>8e-7:raise ArithmeticError(f'Full material jets fail the same physical tensor comparison: {errs}')
                emit('full_jets',dict(step=j,errors=errs))
            height=model.parent.parameters['lift']*j/16+float(model.spline(j/16))+rr['cap_shift']
            emit('actual',dict(level=lev,total_lift=height,lower_terminal_hausdorff_if_endpoint=max(0.,init+height),
                                ordered_balls=co,**rr,**hyp))
            if j in op['keep']:
                U,L,pot,stream,flux=fields
                np.savez_compressed(out/f'positive-two-shear-{lev}-{j}.npz',X=Y['X'],T=Y['T'],N=Y['N'],K=Y['K'],G=Y['G'],II=Y['II'],
                    upper=U,lower=L,primal=pot,stream=stream,flux=flux,hard_trace=F['hard_trace'],
                    **{k:m.d[k] for k in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})
    emit('complete',dict(accepted=accepted,seconds=time.perf_counter()-start,initial_objective=initial,final_objective=base,
                files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
