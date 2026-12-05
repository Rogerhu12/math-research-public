"""Move complete spindle surfaces and their identifications. Restore original systems for zero physical change."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r939_restore_the_whole_curvature_redistributed_spindle_bridge_at_arbitrary_material_points_through_the_true_cap_height_change as restored
import r939_control_a_true_three_component_ambient_deformation_on_the_spindle_by_a_compact_height_and_bearing_spline_and_its_global_differential as ambient
import r939_select_joint_cartesian_and_material_changes_by_both_physical_curvatures_two_rolling_balls_and_both_hard_energy_orders as joint

prior=restored.prior
root=restored.root


def pull_six(surface,x,u,G0,space,layer,c,a):
    F=surface.eval(x,u,True)
    field=space.make(F,True);W=field.read(c)
    target=joint.metrics.Material(G0,x,u,layer,G0.eval(x,u,True))
    mu,ray=target.read(a,W['I'])
    cl=prior.phys.cloud(W['X'],W['N'],surface.hard,.36)
    y,b,J,H=layer.jet(x,u)
    G=target.target(a)[0]
    report=dict(gram=float(abs(mu-1).max()),mu=[float(mu.min()),float(mu.max())],
                curvature=float(abs(W['K']).max()),cloud=cl,material_determinant=float(np.linalg.det(J).min()))
    return dict(x=x,u=u,target_x=y,target_u=b,target_J=J,target_H=H,target_G=G,
                X=W['X'],T=W['T'],acc=W['acc'],N=W['N'],K=W['K'],I=W['I']),report


def original_forms(folder,i):
    with np.load(folder/f'calibrated-cap-height-{i}.npz') as r:
        return tuple(r[k] for k in ['upper','lower','primal','stream','flux'])


def cached_surface(folder,i,idx):
    with np.load(folder/f'pose-height-material-{i}-{idx}.npz') as d:
        return {k:d[k] for k in ('x','u','X','T','acc','N','I','K')}


def concatenate(rows,ids):
    return {k:np.concatenate([a[k][j] for a,j in zip(rows,ids)]) for k in rows[0]}


def paired_input(folder,i,op):
    original=[cached_surface(folder,i,l) for l in (0,1)]
    zero=[cached_surface(folder,0,l) for l in (0,1)]
    ids=[]
    for a,b in zip(original,zero):
        if not np.array_equal(a['x'],b['x']) or not np.array_equal(a['u'],b['u']):
            raise ArithmeticError('Initial and moving archived material grids differ')
        L=np.linalg.inv(np.linalg.cholesky(b['I']))
        v=np.max(abs(np.linalg.eigvalsh(L@a['I']@L.transpose(0,2,1))-1),axis=1)
        k=np.max(abs(a['K']),axis=1)
        ids.append(np.unique(np.r_[np.arange(0,len(v),max(1,len(v)//op['points_per_layout'])),
                                   np.argsort(v)[-op['starting_hot']:],np.argsort(k)[-op['starting_hot']:]]))
    return concatenate(original,ids),concatenate(zero,ids)


def finite_difference(problem,c,a,state):
    # Take a genuine shape and both label components, and hold only the tested eigenspace vector fixed.
    R=state
    metric,data=problem.read(c,a,R);W,H,mu,V,_=data
    j,k=np.unravel_index(np.argmax(abs(mu-1)),mu.shape)
    v=V[j,:,k];lam=mu[j,k]
    cg,ag=problem.m.row(j,v,lam,W,problem.F,a)
    dc=problem.sym.expand(problem.sym.fold(cg));dc/=max(np.linalg.norm(dc),1e-12)
    da=ag/max(np.linalg.norm(ag),1e-12)
    def ray(d):
        wc=problem.F.read(c+d*dc);G=problem.m.target(a+d*da)[0]
        return float((v@wc['I'][j]@v)/(v@G[j]@v))
    step=4e-7
    deriv=(ray(step)-ray(-step))/(2*step)
    expected=float(np.sum(cg*dc)+np.sum(ag*da))
    j2,k2=np.unravel_index(np.argmax(abs(H['K'])),H['K'].shape)
    bg=problem.guard.bend_row(H,j2,k2);db=problem.sym.expand(problem.sym.fold(bg));db/=max(np.linalg.norm(db),1e-12)
    def curv(d):
        return problem.guard.read(c+d*db)['K'][j2,k2]
    kd=float((curv(step)-curv(-step))/(2*step));ka=float(np.sum(bg*db))
    _,stress=problem.mesh.scalars(R,problem.initial,True)
    dg=stress['capacity'];direction=problem.sym.expand(problem.sym.fold(dg));direction/=max(np.linalg.norm(direction),1e-12)
    cap0=problem.initial['U'][0,0]
    ep=problem.mesh.read(c+step*direction);em=problem.mesh.read(c-step*direction)
    cd=(ep['U'][0,0]-em['U'][0,0])/(2*step*cap0);ce=float(np.sum(dg*direction))
    err=np.array([abs(deriv-expected),abs(kd-ka),abs(cd-ce)])
    if max(err/np.maximum(1.,np.abs([expected,ka,ce])))>9e-5:
        raise ArithmeticError(f'Physical/label derivative check failed: {err}, {(expected,ka,ce)}, {(deriv,kd,cd)}')
    return dict(material=[expected,deriv],signed_curvature=[ka,kd],capacity=[ce,cd],abs_errors=err)


def write_quadrature(out,i,level,d,field,J,c,R):
    W=field.read(c)
    II=-np.einsum('nijk,nk->nij',W['acc'],W['N'])
    T=J@W['T']
    np.savez_compressed(out/f'cartesian-spindle-quadrature-{level}-{i}.npz',
        X=W['X'],T=T,N=W['N'],K=W['K'],II=J@II@J.transpose(0,2,1),G=T@T.transpose(0,2,1),
        physical_T=W['T'],physical_acc=W['acc'],physical_J=J,**{k:d[k] for k in
        ('x','u','weights','triangle','gradient','area','radial_grid','hard_trace','barycentric')},
        upper=R['U'],lower=R['L'],primal=R['pot'],stream=R['stream'],flux=R['flux'])


def main():
    config=json.loads(Path(sys.argv[1]).read_text())
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=config['joint_cartesian'];book={'rows':[]};start=time.perf_counter()
    def emit(kind,row):
        book['rows'].append(dict(kind=kind,**row))
        text=json.dumps(book,default=root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(text);p.replace(out/'summary.json')
        print('JOINT_CARTESIAN',kind,json.dumps(row,default=root.scalar,allow_nan=False),flush=True)
    bodies=restored.restore(config,folder,emit)
    reference=bodies[0];initial=None;initial_coarse=None
    for i,body in enumerate(bodies):
        physical,baseline=paired_input(folder,i,op)
        x,u=physical['x'],physical['u']
        test=np.arange(0,len(x),max(1,len(x)//17))
        recovered=body.eval(x[test],u[test],True)
        errs={k:float(abs(recovered[k]-physical[k][test]).max()) for k in ('X','T','acc','N','K')}
        emit('continuous_recovery',dict(frame=i,errors=errs))
        if max(errs.values())>4e-7:
            raise ArithmeticError(f'Callable physical/material two-jet did not recover saved field: {errs}')
        w=body.body.s.w
        hardZ=body.hard[0][:,2]
        lo=max(w.p.lo+op['collar_pad'],float(hardZ[hardZ<.65].max())+op['collar_pad'])
        hi=min(op['upper_shape_limit'],float(hardZ[hardZ>.65].min())-op['collar_pad'])
        space=ambient.Ambient(lo,hi,op['knots'],op['angular'],op['radial_cutoff'])
        layer=root.Layer(op['label_knots'],op['label_angular'],op['entry_bound'])
        c=np.zeros(space.shape);a=np.zeros_like(layer.c)
        field=space.make(physical)
        labels=joint.metrics.Material(reference,x,u,layer,baseline)
        with np.load(folder/f'physical-dirichlet-quadrature-2-{i}.npz') as packed:
            d={k:packed[k] for k in packed.files if k not in ('base_T','primal','stream','flux','T','G','conductivity','normal_angle','physical_shape','clock_weights')}
        phys,J=body.quadrature(d)
        fine=space.make(phys)
        mesh=joint.metrics.Energy(d,fine,J,original_forms(folder,i))
        R=mesh.read(c)
        if i==0:initial={k:R[k] for k in ('U','L','area')}
        problem=joint.Problem(field,labels,mesh,initial,body.hard,fine,dict(op))
        first,_=problem.read(c,a,R)
        emit('starting_geometry',dict(frame=i,registered_sites=len(x),physical_curvature_sites=len(phys['X']),
                                controls=[space.size*3//2,a.size],z_window=[lo,hi],**first))
        if i==op['fd_frame']:emit('derivative_check',dict(frame=i,**finite_difference(problem,c,a,R)))
        accepted=0;stalls=0
        if i:
            for it in range(op['iterations']):
                for key in ('spatial_trust','minimum_trust','radial_trust'):
                    problem.op[key]=op[key]*([1.,.37,.10][stalls])
                problem.op['label_trust']=op['label_trust']*([1.,.78,.38][stalls])
                problem.op['curvature_sites']=op['curvature_sites']*(1+stalls)
                c,a,R,r,dc,da=problem.step(c,a,R)
                layer.c[:]=a
                np.savez_compressed(out/f'cartesian-and-label-step-{i}-{it}.npz',shape=c,label=a,
                                    spatial_direction=dc,material_direction=da,rate=r['accepted'])
                emit('actual_update',dict(frame=i,iteration=it,**r))
                if r['accepted']:
                    accepted+=1;stalls=0
                else:
                    stalls+=1
                    if stalls==3:break
        layer.c[:]=a;slope,terms=space.bound(c);cert=layer.certificate()
        final,_=problem.read(c,a,R)
        emit('working_final',dict(frame=i,accepted=accepted,ambient_differential=slope,differential_bounds=terms,
                                  material_certificate=cert,**final))
        np.savez_compressed(out/f'joint-definition-{i}.npz',controls=c,knots=space.knots,angular=space.na,
            radial_cutoff=[space.ra,space.rb],label=a,label_knots=layer.k,label_angular=layer.na,label_entry=layer.entry_bound)
        for l,layout in enumerate(op['independent']):
            xh,uh=root.old.compare.old.layout(*layout)
            held,read=pull_six(body,xh,uh,reference,space,layer,c,a)
            np.savez_compressed(out/f'joint-independent-material-{i}-{l}.npz',**held)
            emit('independent_material',dict(frame=i,index=l,**read))
        if i in (0,4):write_quadrature(out,i,2,d,fine,J,c,R)
        del problem,mesh,fine,d,J,phys
        if i not in (0,4):continue
        with np.load(folder/f'physical-dirichlet-quadrature-1-{i}.npz') as d1:
            phys,J=body.quadrature(d1);f1=space.make(phys)
            orig=tuple(d1[k] for k in ('upper','lower','primal','stream','flux'))
            m1=joint.metrics.Energy(d1,f1,J,orig)
            if i and not np.any(c):
                # The original cache predates the parent's nonzero angular controls, so the coarse final
                # system would be an old recomputation. Retain only its already available fine system.
                emit('coarse_skipped',dict(frame=i,reason='no new physical change on previously measured angular world'))
            else:
                r1=m1.read(c)
                if not i:initial_coarse={k:r1[k] for k in ('U','L','area')}
                vals,_=m1.scalars(r1,initial_coarse,False)
                emit('independent_energy',dict(frame=i,**vals))
                write_quadrature(out,i,1,d1,f1,J,c,r1)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
             sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
