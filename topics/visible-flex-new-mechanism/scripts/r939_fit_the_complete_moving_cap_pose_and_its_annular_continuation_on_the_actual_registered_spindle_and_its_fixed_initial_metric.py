"""Fit true cap poses to the saved complete two-jet of each independently registered physical frame."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.optimize import linprog
from types import SimpleNamespace
import r939_transport_all_physical_donor_cloud_points_through_the_recorded_ambient_fields_and_measure_the_registered_spherical_disk_separately as donor
import r939_rotate_the_whole_marked_spindle_cap_in_three_dimensions_about_its_translated_true_pole_and_differentiate_the_complete_annulus as spatial
import r939_restore_either_fresh_or_archived_full_material_jets_of_the_timed_oblique_strain_repairs_on_the_same_bounded_initial_sphere as timed
import r939_repair_the_true_fine_spindle_metric_peaks_by_timed_oblique_shears_and_checked_physical_curvature_targets as earlier
import r939_evaluate_finite_actual_curvature_and_rolling_ball_supports_for_overlapping_cartesian_shape_increments as cone


def read(name):
    with np.load(name,allow_pickle=False) as f:
        return {k:f[k] for k in f.files}


def from_w(W):
    X=W[0];T=W[1:3].transpose(1,0,2)
    H=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(len(X),2,2,3)
    return spatial.frame(dict(X=X,T=T,acc=H))


def recut(F,ids):
    return {k:F[k][ids] for k in ('X','T','acc')}


def jets(F):
    H=F['acc']
    return np.stack((F['X'],F['T'][:,0],F['T'][:,1],H[:,0,0],H[:,0,1],H[:,1,1]))


def compose_prior(movie,F,s):
    first=movie.parent
    q=s*first.C[0]+4*s*(1-s)*first.C[1]+first.time(s)*first.v
    patch=timed.previous.patch.Patches
    Y=patch(F,first.definition).read(q)
    q=(timed.timed.clock(s)@movie.C+movie.time(s)*movie.v)*np.repeat(timed.timed.gates(s,movie.period),6)
    return patch(Y,movie.regions).read(q)


class Layout:
    def __init__(self,d,movie,s):
        self.base=compose_prior(movie,from_w(d['W']),s)
        self.g0=d['reference_G'];self.L=np.linalg.inv(np.linalg.cholesky(self.g0))
        self.x,self.u=d['x'],d['u']
        self.q=d.get('q');self.angle=d.get('angle');self.orientation=1.

    def metrics(self,Y,ids=None):
        W=self.L if ids is None else self.L[ids]
        e=np.linalg.eigvalsh(W@Y['G']@W.transpose(0,2,1))
        return np.column_stack((1-e[:,0],e[:,1]-1)),np.max(abs(Y['K']),axis=1)


def psi(F,c,pose):
    return spatial.frame(spatial.pose(F,c,**pose))


def initial_pole(movie,t,s):
    height=movie.parent.parent.parent
    balanced=height.parent
    _,rates=height.parameters(t)
    return np.array([0.,0.,balanced.parent.motion.H+s*balanced.parent.parameters['lift']+balanced.spline(s)+height.masses@(rates-1.)])


def subset_scores(layout,c,pose,idx):
    Y=psi(recut(layout.base,idx),c,pose)
    return layout.metrics(Y,idx)


def area(F,c,pose):
    T=spatial.tangents(F,c,**pose)
    return F['weights']@np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)/F['area0']


def hard_contact(layout,Y,XN,c,pose,limit,seed):
    hard=spatial.hard(*XN,c,**pose)
    stage=SimpleNamespace(r=.357)
    return np.array(earlier.previous.horizontal.sampled_contacts(stage,dict(Y,N=layout.orientation*Y['N']),hard,limit,seed))


def matrix_grads(fn,c,eps):
    return np.stack([(fn(c+e)-fn(c-e))/(2*eps) for e in np.eye(len(c))*eps],axis=-1)


def pose_jet_check(F,c,pose):
    ids=np.linspace(0,len(F['X'])-1,75,dtype=int)
    Q=recut(F,ids);Y=psi(Q,c,pose)
    v=np.array([.81,-.43])
    T=np.einsum('i,nij->nj',v,Q['T']);H=np.einsum('i,j,nijk->nk',v,v,Q['acc'])
    T1=np.einsum('i,nij->nj',v,Y['T']);H1=np.einsum('i,j,nijk->nk',v,v,Y['acc'])
    err=[]
    for h in (1e-4,3e-5):
        ends=[spatial.pose(dict(**{k:Q[k] for k in ('T','acc')},X=Q['X']+sg*h*T+.5*h*h*H),c,**pose)['X'] for sg in (1,-1)]
        err.append([float(abs((ends[0]-ends[1])/(2*h)-T1).max()),float(abs((ends[0]+ends[1]-2*Y['X'])/h**2-H1).max())])
    if min(a[0] for a in err)>1e-5 or min(a[1] for a in err)>5e-5:
        raise ArithmeticError(('pose jet check',err))
    return err


def cone_test(F):
    k=len(F['X'])//2
    W,P=cone.frame(F['T'][k],F['N'][k]);b=W@F['II'][k]@W.T
    v=np.array([.6,.8]);obj=cone.Ray(P,F['N'][k],b,v,1,1/.357)
    z=np.linspace(-.01,.014,9);value,grad,ell=obj.read(z)
    fd=matrix_grads(lambda a:np.asarray(obj.read(a)[0]),z,3e-6)
    u1,u2,V=z.reshape(3,3)
    n=np.cross(P[0]+u1,P[1]+u2);length=np.linalg.norm(n)
    D=(v@b@v)*(n@F['N'][k])-n@V
    true=(1/.357)*length*np.linalg.norm(v@(P+np.stack((u1,u2))))**2+D
    if np.max(abs(fd-grad))>4e-7 or true<value-1e-11:
        raise ArithmeticError('Finite curvature support value or derivative exceeds its true target')
    return dict(gap=float(true-value),gradient_error=float(abs(fd-grad).max()),ell=float(ell))


def area_mesh(folder,j,level):
    d=read(folder/f'matched-strain-spindle-{level}-{j}.npz')
    weights=d['weights'];G0=d['reference_G']
    d['acc']=-d['II'][:,:,:,None]*d['N'][:,None,None,:]
    d['area0']=weights@np.sqrt(np.linalg.det(G0))
    return d


def measures(frame,layout,c,pose,hard,samples,seed):
    Y=psi(layout.base,c,pose);g,k=layout.metrics(Y)
    q=int(np.argmax(g)//2)
    return dict(peak=float(g.max()),lambda_min=float(1-g[:,0].max()),lambda_max=float(1+g[:,1].max()),
                curvature=float(k.max()),worst=[float(layout.x[q]),float(layout.u[q])],
                ordered=hard_contact(layout,Y,hard,c,pose,samples,seed).tolist()),Y


def fixed_pressure(folder,movie,s,model,pose):
    d=read(folder/f'model-{model}-data.npz');z=read(folder/f'model-{model}-solution-0.npz')
    Q=z['metric_covector'];ids=np.flatnonzero(np.max(abs(Q),axis=(1,2))>0)
    if len(ids)>950:ids=ids[np.argsort(np.max(abs(Q[ids]),axis=(1,2)))[-950:]]
    Y=compose_prior(movie,from_w(d['base_W'][:,ids]),s);Q=Q[ids]
    def result(c):
        U=spatial.tangents(Y,c,**pose);return np.einsum('nij,nij->',Q,U@U.transpose(0,2,1))
    return result


def optimize(i,op,layout,validation,coarse,hard,pose,controls,prior,emit,out):
    c=controls[i];n=len(c);r=op['r'];trust=np.asarray(op['trust'])*np.ones(n)
    seed=7040+i
    current,_=measures(i,layout,c,pose,hard,op['ball_work'],seed)
    start_score=current.copy();curarea=float(area(coarse,c,pose))
    startarea=curarea
    floors=np.array(current['ordered']);peak0=current['curvature']
    zero=c.copy()
    def merit(rec):
        return rec['peak']+op['bend_weight']*max(0,r*rec['curvature']-1)
    for it in range(op['steps']):
        Y=psi(layout.base,c,pose);g,k=layout.metrics(Y)
        hot=np.unique(np.r_[np.argsort(g[:,0])[-80:],np.argsort(g[:,1])[-130:],np.argsort(k)[-130:],
                            np.linspace(0,len(k)-1,180,dtype=int)])
        def values(v):
            a,b=subset_scores(layout,v,pose,hot)
            return np.r_[a[:,0],a[:,1],r*b]
        vals=values(c);grad=matrix_grads(values,c,op['fd'])
        m=len(hot);J=np.zeros((3*m,n+2));J[:,:n]=grad;J[:2*m,n]=-1;J[2*m:,n+1]=-1
        rhs=-vals
        basea=area(coarse,c,pose)
        # Only the first derivatives enter area; compute them on the actual parent quadrature.
        da=matrix_grads(lambda v:np.asarray(area(coarse,v,pose)),c,op['fd'])
        extra=np.zeros((2,n+2));extra[0,:n]=da;extra[1,:n]=-da
        J=np.vstack((J,extra));margin=op['area_guard']
        rhs=np.r_[rhs,1+margin-basea,basea-1+margin]
        force=np.zeros(n) if prior is None else matrix_grads(prior,c,op['fd'])
        obj=np.r_[op['pressure_weight']*force/max(1.,np.linalg.norm(force)),1.,op['bend_weight']]
        bounds=[(max(-a,-op['absolute']-v),min(a,op['absolute']-v)) for a,v in zip(trust,c)]+[(0,None),(1,None)]
        lp=linprog(obj,A_ub=J,b_ub=rhs,bounds=bounds,method='highs')
        if not lp.success:
            emit('stop',dict(frame=i,iteration=it,reason=lp.message));break
        direction=lp.x[:n];trials=[];got=False
        for rate in op['rates']:
            trial=c+rate*direction
            rec,_=measures(i,layout,trial,pose,hard,op['ball_work'],seed)
            ar=area(coarse,trial,pose)
            reasons=[]
            if merit(rec)>=merit(current)-2e-6:reasons.append('joint actual peak')
            if rec['peak']>current['peak']+op['gram_guard']:reasons.append('material peak')
            if rec['curvature']>max(1/r,peak0)+op['bend_guard']:reasons.append('physical curvature')
            if max(abs(ar-1),abs(ar-startarea))>op['area_guard']+5e-6:reasons.append('true area')
            if np.any(np.array(rec['ordered'])>np.maximum(0.,floors)+op['ball_guard']):reasons.append('ordered balls')
            trials.append(dict(rate=rate,actual=rec,area=float(ar),reasons=reasons))
            if not reasons:
                c[:]=trial;current=rec;curarea=ar;got=True;break
        emit('step',dict(frame=i,iteration=it,accepted=trials[-1]['rate'] if got else 0.,
                         predicted=lp.fun,work_cuts=len(J),pressure_norm=float(np.linalg.norm(force)),trials=trials))
        np.savez_compressed(out/f'pose-model-{i}-{it}.npz',c=c,direction=direction,hot=hot,rhs=rhs,cuts=J,
                            pressure=force,primal=lp.x,dual=lp.ineqlin.marginals)
        if not got:
            trust*=.42
            if max(trust)<.0015:break
        np.savez_compressed(out/'whole-time-rigid-cap-pose-and-open-collar-world.npz',controls=controls,
                            height=pose['height'],radii=pose['radii'])
    emit('result',dict(frame=i,initial=start_score,final=current,area=curarea,real_motion=bool(np.any(c!=zero))))


def energy_after(folder,c,j,level,pose):
    d=read(folder/f'matched-strain-spindle-{level}-{j}.npz')
    n=d['weights'].size;tri=d['triangle'];nq=n//len(tri)
    origin=folder/f'bounded-reference-{level}-mesh-0.npz'
    with np.load(origin) as o:U0,L0=o['upper'],o['lower']
    m=earlier.previous.energy.Mesh.__new__(earlier.previous.energy.Mesh)
    m.area=d['area'];m.grad=d['gradient'];m.tri=tri;m.U0=U0;m.L0=L0
    m.na=len(d['hard_trace'])//2;m.n=len(d['radial_grid'])*m.na
    m.rows=np.repeat(tri,3,axis=1).ravel();m.cols=np.tile(tri,(1,3)).ravel()
    if not np.any(c):
        U,L=d['upper'],d['lower'];fields=[d[k] for k in ('primal','stream','flux')]
        rate=d['G'];solves=0
    else:
        T=spatial.tangents(d,c,**pose);rate=T@T.transpose(0,2,1)
        den=np.sqrt(np.linalg.det(rate))
        A=(den[:,None,None]*np.linalg.inv(rate)).reshape(-1,nq,2,2).mean(axis=1)
        U,L,*fields=m.solve(A,d['hard_trace']);fields=fields[:3];solves=2
    metrics=[z[0] for z in m.spectral(U,L)]
    area=float(d['weights']@np.sqrt(np.linalg.det(rate))/(d['weights']@np.sqrt(np.linalg.det(d['reference_G']))))
    return dict(area=area,boundary_ratios=metrics,new_systems=solves),dict(G=rate,upper=U,lower=L,primal=fields[0],stream=fields[1],flux=fields[2])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4])
    op=cfg['upper_pose'];movie=timed.Movie(cfg,folder);rows=[];start=time.perf_counter()
    def emit(kind,data):
        rows.append(dict(kind=kind,**data))
        s=json.dumps(dict(rows=rows),allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist())
        (out/'summary.tmp').write_text(s);(out/'summary.tmp').replace(out/'summary.json')
        print('REGISTERED_FULL_CAP_POSE',kind,json.dumps(data,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist()),flush=True)
    times=op['physical_times'];height=np.asarray(op['height']);radii=np.asarray(op['radii'])
    width=2*len(height)+3*len(radii);C=np.zeros((5,width))
    # By material geodesic distance the entire cap and its open collar fit the inner ball.
    if min(radii[:,0])<=cfg['single_movie']['S']*(cfg['single_movie']['cut']+cfg['single_movie']['open_pad']):
        raise ArithmeticError('The cap radius does not contain the analytic open collar')
    if min(height[:,0])<=.061 or max(height[:,1])>=1.053 or max(radii[:,1])>=1.77015-.061:
        raise ArithmeticError('The polar support enters a hard transition')
    for i in (4,2,3,1):
        s=i/4;t=times[i]
        name=('covered-baseline-1.npz' if i==1 else f'covered-selected-{i}-{1 if i==3 else 0}.npz')
        ld=Layout(read(folder/name),movie,s);P=initial_pole(movie,t,s)
        pose=dict(pole=P,height=height,radii=radii)
        hard=donor.recover(movie,t,s)
        rb=movie.parent.parent.parent;bm=rb.parent.parent
        old_cloud=movie.hard(t)
        h=(1-s)*bm.motion.h0+s*bm.parameters['h'];yaw=bm.motion.cap.yaw+s*bm.parameters['yaw']
        registered,theta,level=donor.disk_ids(hard[0],P,cfg['single_movie']['S'],h,yaw,.732)
        upper=hard[0][:,2]>1.;rho=np.linalg.norm(hard[0]-P,axis=1)
        true=upper&registered;extra=upper&~registered
        if not true.any() or rho[true].max()>1.0906805:raise ArithmeticError('True marked disk violates its intrinsic radial bound')
        emit('donors',dict(frame=i,upper_samples=int(upper.sum()),on_true_open_disk=int(true.sum()),extended_samples=int(extra.sum()),
                           true_max_chord=float(rho[true].max()),all_upper_max_chord=float(rho[upper].max()),
                           outside_rigid_zone=int(np.sum(upper&(rho>=min(radii[:,0])))),max_theta=float(theta[upper].max()),
                           parent_cloud_X_difference=float(abs(old_cloud[0]-hard[0]).max()),parent_cloud_N_difference=float(abs(old_cloud[1]-hard[1]).max())))
        # The cap's exact pole is supplied by the actual continuous height controls.
        upper=hard[0][:,2]>1.;close=np.min(np.linalg.norm(hard[0][upper]-P,axis=1))
        if close>.065:raise ArithmeticError(('No archived cap point near its true pole',P,close))
        probe=np.linspace(0,len(ld.x)-1,21,dtype=int);ix=probe if ld.q is not None else probe[:0]
        transport={}
        if len(ix):
            orig=movie.eval(t,ld.q[ix],ld.angle[ix],True)
            pos=float(np.max(abs(orig['X']-ld.base['X'][ix])))
            ndot=np.einsum('ij,ij->i',orig['N'],ld.base['N'][ix])
            ld.orientation=float(np.sign(np.mean(ndot)))
            if pos>5e-7 or np.min(ld.orientation*ndot)<1-1e-6:
                raise ArithmeticError(('Registered mobile-image audit',pos,ndot.min(),ndot.max()))
            transport=dict(X=pos,orientation=ld.orientation,normal_agreement=float(np.min(ld.orientation*ndot)))
        smooth_checks=pose_jet_check(ld.base,.017*np.cos(np.arange(width)),pose)
        tfast=spatial.tangents(recut(ld.base,probe),.014*np.sin(np.arange(width)),**pose)
        twhole=spatial.pose(recut(ld.base,probe),.014*np.sin(np.arange(width)),**pose)['T']
        if np.max(abs(tfast-twhole))>2e-11:raise ArithmeticError('Area and physical two-jet chart disagree')
        coarse=area_mesh(folder,4*i,'coarse')
        pressure=None if i==1 else fixed_pressure(folder,movie,s,str(i)+'-'+str(int(i==3)),pose)
        emit('start',dict(frame=i,ease=s,true_pole=P.tolist(),minimum_sampled_pole_distance=float(close),
                          reconstruction=transport,independent_differences=smooth_checks,finite_support=cone_test(ld.base),
                          area_tangent_difference=float(abs(tfast-twhole).max()),points=len(ld.x)))
        optimize(i,op,ld,None,coarse,hard,pose,C,pressure,emit,out)
        for k in [-1,0,1,2]:
            l=ld if k<0 else Layout(read(folder/f'independent-{k}-{i}.npz'),movie,s)
            l.orientation=ld.orientation
            zero,Y0=measures(i,l,np.zeros(width),pose,hard,op['ball_held'],6081+i)
            final,Y=measures(i,l,C[i],pose,hard,op['ball_held'],6081+i)
            np.savez_compressed(out/f'posed-original-material-{i}-{k}.npz',x=l.x,u=l.u,W=jets(Y),
                                reference_G=l.g0,base_W=jets(Y0),outward_normal=l.orientation*Y['N'],q=l.x if l.q is None else l.q,
                                angle=l.u if l.angle is None else l.angle)
            emit('layout',dict(frame=i,layout=k,points=len(l.x),before=zero,after=final,
                     physical_displacement=float(np.linalg.norm(Y['X']-Y0['X'],axis=1).max())))
        for lev in ('coarse','fine'):
            result,fields=energy_after(folder,C[i],4*i,lev,pose)
            np.savez_compressed(out/f'posed-boundary-energy-{i}-{lev}.npz',**fields)
            emit('energy',dict(frame=i,layout=lev,**result))
    np.savez_compressed(out/'whole-time-rigid-cap-pose-and-open-collar-world.npz',controls=C,height=height,radii=radii)
    files=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as f:files.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    emit('complete',dict(seconds=time.perf_counter()-start,controls=C.tolist(),files=files))


if __name__=='__main__':
    main()
