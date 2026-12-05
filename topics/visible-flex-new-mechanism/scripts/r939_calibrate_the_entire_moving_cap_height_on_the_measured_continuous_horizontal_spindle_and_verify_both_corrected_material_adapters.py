"""Calibrate one new whole cap-height motion, then read its full marked metric and energies at independent times."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq
import r939_translate_the_complete_nonround_hard_cap_by_a_smooth_area_calibrated_height_on_the_true_continuous_horizontal_spindle_motion as balanced
import r939_step_the_true_horizontal_sections_of_the_entire_spindle_motion_while_preserving_the_marked_caps_and_measuring_every_area_and_boundary_energy as fit

old=balanced.stored;energy=fit.energy
keys=('X','T','N','II','K','G')


def base(mesh,lev,s,C,grid,endpoint,folder):
    if s*16 in (8,12,16):
        with np.load(folder/f'corrected-{lev}-{int(s*16)}.npz') as d:
            return {k:d[k] for k in keys}
    F=mesh.geometry(s,endpoint)
    field=fit.fitting.SectionField(F['X'][:,2],grid)
    Y=field.apply(F,s*C)
    return {k:Y[k] for k in keys}


def probes(model,folder,out,emit):
    # Source quadrature angles are eta=u+phase, whereas joint archives store the forwarded common labels.
    for j in (8,16):
        with np.load(folder/f'corrected-coarse-{j}.npz') as d:
            ix=np.unique(np.linspace(21,len(d['x'])-22,19).astype(int))
            x=d['x'][ix];u=d['u'][ix]-j*2*np.pi/64
            t=brentq(lambda t:energy.ease(t)-j/16,0,1)
            Y=model.eval(t,x,u,True)
            ii=-np.einsum('nijk,nk->nij',Y['acc'],Y['N'])
            diff={k:float(abs(Y[k]-d[k][ix]).max()) for k in ('X','T','N','K')}
            diff['II']=float(abs(ii-d['II'][ix]).max())
            if max(diff.values())>8e-7:raise ArithmeticError(f'Horizontal common-coordinate reconstruction differs: {diff}')
            emit('horizontal_adapter',dict(step=j,errors=diff))
    cfg=model.cfg_for_joint
    joint=old.RestoredMovie(cfg,folder,'joint')
    for j in (2,8):
        with np.load(folder/f'coupled-time-{j}-layout-0.npz') as d:
            ix=np.unique(np.linspace(9,len(d['x'])-10,15).astype(int));X=d['common_x'][ix];U=d['common_u'][ix]
            Z=joint.eval(j/8,X,U,True)
            diff={k:float(abs(Z[k]-d[target][ix]).max()) for k,target in
                  (('X','X'),('T','common_T'),('acc','common_acc'),('K','K'),('N','N'))}
            if max(diff.values())>8e-7:raise ArithmeticError(f'Joint common-coordinate reconstruction differs: {diff}')
            emit('joint_adapter',dict(step=j,errors=diff))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['area_height']
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    rows=[];start=time.perf_counter()
    def emit(kind,data):
        rows.append(dict(kind=kind,**data));t=out/'summary.tmp'
        t.write_text(json.dumps(dict(rows=rows),default=energy.scalar,allow_nan=False));t.replace(out/'summary.json')
        print('TRUE_CAP_AREA_HEIGHT',kind,json.dumps(data,default=energy.scalar,allow_nan=False),flush=True)
    M=old.RestoredMovie(cfg,folder,'horizontal');M.cfg_for_joint=cfg
    probes(M,folder,out,emit)
    C=M.C;grid=M.knots;lo,hi=op['window'];p=M.parameters
    if not cfg['single_movie']['lower_hard_ceiling']<lo<hi<M.motion.open_floor:
        raise ValueError('A true hard collar reaches a nonconstant part of the new height')
    endpoint=np.array([p['h'],p['lift']]);r=op['r']
    meshes={k:energy.Mesh(fit.archive(folder/f'bounded-reference-{k}-mesh-0.npz'),cfg['single_movie']) for k in ('coarse','fine')}
    phases=np.arange(17)/16;deltas=[0.];cached={}
    for j,s in enumerate(phases[1:],start=1):
        m=meshes['coarse'];F=base(m,'coarse',s,C,grid,endpoint,folder);cached[j]=F
        V=balanced.Vertical(F,m.w,m.area0,lo,hi);dd=V.root(op['bracket']);deltas.append(dd)
        emit('coarse_root',dict(step=j,new_total_lift=s*p['lift']+dd,height_correction=dd,
             prior_area=V.area(0.),new_area=V.area(dd),reference_area=m.area0,area_derivative=V.derivative(dd)))
    spline=make_interp_spline(phases,deltas,k=3,bc_type='natural')
    mind=1+min(0.,float(spline.c.min()))*35/(16*(hi-lo))
    if mind<=0 or min(M.motion.cap.cap_floor,M.motion.open_floor)<hi or abs(spline(0))>3e-13:
        raise ArithmeticError('The new fixed time spline cannot be used throughout the full space')
    end_lift=float(p['lift']+spline(1))
    np.savez_compressed(out/'area-calibrated-entire-cap-translation.npz',degree=spline.k,time_knots=spline.t,time_controls=spline.c,
        full_height_window=[lo,hi],ease_stations=phases,height_delta=deltas,old_endpoint=endpoint,new_terminal_lift=end_lift)
    emit('definition',dict(old_lift=p['lift'],terminal_lift=end_lift,minimum_vertical_derivative=mind,
         lower_unmarked=max(0.,M.motion.H+end_lift-M.motion.initial_radius),maximum_height_control=float(abs(spline.c).max())))
    # Give the public callable model precisely the new saved definition without recreating its already restored parent.
    new=object.__new__(balanced.BalancedMovie)
    new.parent=M;new.initial=M.initial;new.spline=spline;new.lo=lo;new.hi=hi
    for lev,m in meshes.items():
        for i in range(1,33):
            s=i/32;j=i//2;t=brentq(lambda t:energy.ease(t)-s,0,1);d=float(spline(s))
            F=cached[j] if lev=='coarse' and i%2==0 else base(m,lev,s,C,grid,endpoint,folder)
            if lev=='coarse' and i%2==0:del cached[j]
            V=balanced.Vertical(F,m.w,m.area0,lo,hi);Y=V.read(d)
            rr=dict(level=lev,ease=s,time=t,height=d+s*p['lift'],area_ratio=V.area(d)/m.area0,
                    area_root=V.root(op['bracket']),area_derivative=V.derivative(d),kappa=float(abs(Y['K']).max()))
            if abs(rr['area_ratio']-(m.w@Y['d'])/m.area0)>3e-13:raise ArithmeticError('Scalar area and full tensor determinant disagree')
            if i%2:
                emit('between_nodes',rr);continue
            P=m.rotate(j)[0];A=(Y['d'][:,None,None]*Y['inv']).reshape(-1,m.nq,2,2).mean(axis=1)
            U,L,primal,stream,flux,_=m.solve(A,P)
            G0=fit.fitting.shifted_reference(m,j);white=np.linalg.inv(np.linalg.cholesky(G0))
            mu=np.linalg.eigvalsh(white@Y['G']@white.transpose(0,2,1))
            stage=type('Stage',(),{'r':r})()
            balls=fit.sampled_contacts(stage,Y,new.hard(t),op['contacts'],4517+j)
            ratios=[z[0] for z in m.spectral(U,L)];sub=fit.fitting.invariants(m,dict(hard_trace=P),U,L,j)
            rr.update(ordered_balls=balls,gram=float(abs(mu-1).max()),mu=[float(mu.min()),float(mu.max())],
                      both_energy=ratios,**sub);emit('actual',rr)
            if j in op['keep']:
                np.savez_compressed(out/f'balanced-{lev}-{j}.npz',X=Y['X'],T=Y['T'],N=Y['N'],II=Y['II'],G=Y['G'],K=Y['K'],
                    upper=U,lower=L,hard_trace=P,primal=primal,stream=stream,flux=flux,
                    **{k:m.d[k] for k in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})
            if lev=='fine' and j in (8,16):
                ix=np.linspace(42,len(m.w)-43,20).astype(int)
                Z=new.eval(t,m.d['x'][ix],m.d['u'][ix]-j*2*np.pi/64,True)
                dif={k:float(abs(Z[k]-Y[k][ix]).max()) for k in ('X','T','K','N')}
                dif['II']=float(abs(-np.einsum('nijk,nk->nij',Z['acc'],Z['N'])-Y['II'][ix]).max())
                if max(dif.values())>8e-7:raise ArithmeticError(f'New full six-jet has another physical tensor: {dif}')
                emit('balanced_adapter',dict(step=j,errors=dif))
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
         sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
