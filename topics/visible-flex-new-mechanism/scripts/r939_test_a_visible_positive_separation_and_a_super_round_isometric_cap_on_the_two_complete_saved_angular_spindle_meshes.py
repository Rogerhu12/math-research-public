"""One fixed new super-round cap and two new vertical choices on the physical parent of the Cartesian solve."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap
import r939_close_one_area_equation_while_varying_the_complete_spindle_cap_and_measure_the_actual_capacity_derivative_on_the_same_area_level as level
import r939_restore_the_whole_curvature_redistributed_spindle_bridge_at_arbitrary_material_points_through_the_true_cap_height_change as restored

root=restored.root;prior=restored.prior


def hard_transform(surface,model,h,l,lift):
    X,N=surface.hard;ax=np.zeros_like(N);ax[np.arange(len(N)),np.argmin(abs(N),axis=1)]=1.
    e=np.cross(N,ax);e/=np.linalg.norm(e,axis=1)[:,None]
    T=np.stack((e,np.cross(N,e)),axis=1)
    q=model.bind(dict(X=X,T=T,acc=np.zeros((len(N),2,2,3)),N=N)).read(h)
    return prior.hard_change((q['X'],q['N']),lift,np.array([l]))


def measure(W,G0):
    L=np.linalg.inv(np.linalg.cholesky(G0));mu=np.linalg.eigvalsh(L@W['I']@L.transpose(0,2,1))
    return dict(gram=abs(mu-1).max(),mu=[mu.min(),mu.max()],curvature=abs(W['K']).max())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['visible_h'];book={'rows':[]};start=time.perf_counter()
    def emit(k,r):
        book['rows'].append(dict(kind=k,**r));s=json.dumps(book,default=root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(s);p.replace(out/'summary.json');print('VISIBLE_SUPERROUND',k,json.dumps(r,default=root.scalar,allow_nan=False),flush=True)
    bodies=restored.restore(cfg,folder,emit)
    initial=bodies[0];world=bodies[4]
    old=world.body.s.w.p.raw.right;h=op['new_h']
    H=old.H+float(world.profile.table(np.array([world.profile.hi]))[0,0]@world.cap['controls'])
    model=cap.Replacement(old.S,old.h,old.alpha,H,world.phase,op['h_range'],op['transition'],op['open_pad'])
    lift=level.Lift(*op['lift_window'])
    emit('true_donor',dict(S=old.S,h0=old.h,h=h,alpha=old.alpha,pole=H,cap_floor=model.cap_floor,
             vertical_derivative_lower=model.lower_jacobian(h),hard_two_jet=cap.on_hard(model,h)))
    # Read the actual upper registered circle separately from the analytic native disk check.
    u=(np.arange(193)+.23)*2*np.pi/193;F=world.eval(np.ones_like(u),u,True)
    aa,bb=np.cos(world.phase),np.sin(world.phase)
    x=aa*F['X'][:,0]+bb*F['X'][:,1];y=-bb*F['X'][:,0]+aa*F['X'][:,1]
    v=cap.inverse_elliptical(cap.Jet(x),old.S,old.h,model.vmax).a[0]
    zz=F['X'][:,2]-H+old.S*old.h;a=np.arctan2(y,zz);radius=np.hypot(y,zz)
    rerr=abs(radius-old.S*old.h*np.cos(v)).max();aerr=abs(np.cos(v)*np.cos(old.h*a)-np.cos(old.alpha)).max()
    emit('actual_upper_circle',dict(radius_error=rerr,cos_cut_error=aerr,height=[F['X'][:,2].min(),F['X'][:,2].max()]))
    if max(rerr,aerr)>3e-6:raise ArithmeticError('The known open cap and the independent true material rim do not agree')
    # The working choices are new physical worlds. Restore the previously optimized inputs on the fine grid.
    selections=[('visible',op['pole_increase']),('cap_only',0.)]
    for lev in (2,1):
        for i,surface in ((0,initial),(4,world)):
            with np.load(folder/f'physical-dirichlet-quadrature-{lev}-{i}.npz') as z:
                Q,J=surface.quadrature(z)
                d={k:z[k] for k in ('x','u','hard_trace','radial_grid','gradient','area','triangle','weights','barycentric')}
                if lev==2:
                    with np.load(folder/f'calibrated-cap-height-{i}.npz') as r:
                        forms={k:r[k] for k in ('upper','lower','primal','stream','flux')}
                else:
                    # These are used unchanged only at the initial state. Every terminal coarse read is a new h.
                    forms={k:z[k] for k in ('upper','lower','primal','stream','flux')}
                if i==0:
                    T=J@Q['T'];A0=float(d['weights']@np.sqrt(np.linalg.det(T@T.transpose(0,2,1))))
                    init=forms;continue
                line=level.AreaSlice(d,forms,Q,J,model,lift,A0)
                c0=init['upper'][0,0]
                if lev==2:
                    l=line.close(h,*op['bracket'])
                    if l is not None:selections.append(('area_matched',l))
                    htest=h
                    if l is None:
                        emit('area_bracket',dict(level=lev,area0=A0,area_min=line.area(h,op['bracket'][0]),area_max=line.area(h,op['bracket'][1])))
                    else:
                        deriv=line.differential(h,l)
                        test=[]
                        for h1 in (htest-op['fd_step'],htest+op['fd_step']):
                            l1=line.close(h1,*op['bracket'])
                            if l1 is None:break
                            test.append((l1,line.scalar(h1,l1)[0]))
                        if len(test)==2:
                            fd=(np.array(test[1])-np.array(test[0]))/(2*op['fd_step'])
                            analytic=[deriv['height_along_area'],deriv['capacity_along_area']]
                            emit('shape_derivative',dict(exact_mesh_area=A0,matched_lift=l,analytic=analytic,fd=fd))
                            if np.max(abs(fd-analytic)/np.maximum(1,abs(fd)))>7e-5:raise ArithmeticError('New physical cap derivative at matched area failed')
                for name,l in selections:
                    Y=line.actual(h,l);R=line.all_forms(h,l);T=J@Y['T']
                    G=T@T.transpose(0,2,1);II=J@(-np.einsum('nijk,nk->nij',Y['acc'],Y['N']))@J.transpose(0,2,1)
                    compare=prior.compare(R['upper'],R['lower'],init['upper'],init['lower'])
                    j=np.unravel_index(np.argmax(abs(Y['K'])),Y['K'].shape)[0]
                    emit('actual_two_meshes',dict(level=lev,trial=name,h=h,lift=l,area=line.area(h,l),area0=A0,
                            capacity=R['upper'][0,0],capacity0=c0,lower=R['lower'][0,0],ratios=compare,
                            peak_curvature=abs(Y['K'][j]).max(),peak_xyz=Y['X'][j],
                            pole_hausdorff_lower=H+l-op['initial_radius'],max_sample_radius=np.linalg.norm(Y['X'],axis=1).max()))
                    np.savez_compressed(out/f'{name}-new-cap-physical-mesh-{lev}.npz',
                            X=Y['X'],T=T,G=G,II=II,K=Y['K'],N=Y['N'],physical_T=Y['T'],physical_acc=Y['acc'],physical_J=J,**R,**d)
    for name,l in selections:
        hard=hard_transform(world,model,h,l,lift)
        for j in range(2):
            with np.load(folder/f'pose-height-material-4-{j}.npz') as d,np.load(folder/f'pose-height-material-0-{j}.npz') as ref:
                F={k:d[k] for k in ('X','T','acc','N')}
                P=model.bind(F).read(h);W=level.pose.vertical_state(P,lift.table(P['X'][:,2]),np.array([l]))
                read=measure(W,ref['I']);cloud=prior.phys.cloud(W['X'],W['N'],hard,op['r'])
                emit('registered_material',dict(trial=name,index=j,**read,cloud=cloud))
                np.savez_compressed(out/f'{name}-new-cap-material-{j}.npz',**W,x=d['x'],u=d['u'],target_G=ref['I'])
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
             sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
