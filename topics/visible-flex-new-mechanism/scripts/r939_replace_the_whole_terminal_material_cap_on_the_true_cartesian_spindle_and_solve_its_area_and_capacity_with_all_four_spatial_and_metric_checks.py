"""Use the true cap parameter and a broad vertical translation as independent controls on a complete spindle."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap
import r939_close_one_area_equation_while_varying_the_complete_spindle_cap_and_measure_the_actual_capacity_derivative_on_the_same_area_level as level
import r939_restore_the_cartesian_spindle_movie_and_evaluate_a_common_material_cap_phase_on_its_initial_induced_metric as movie

root=movie.root;prior=movie.restored.prior


def pack_form(d):
    return {k:d[k] for k in ('upper','lower','primal','stream','flux')}


def fixed_world(d):
    return dict(X=d['X'],T=d['physical_T'],acc=d['physical_acc'],N=d['N'])


def open_model(w,rng,opt):
    c=w.cap
    return cap.Replacement(float(c.S),float(c.h),float(c.alpha),w.pole,w.yaw,rng,opt['shape_window'],opt['open_pad'])


def choose_samples(d,amount):
    T=d['T'];g=d['target_G'];Q=np.linalg.inv(np.linalg.cholesky(g))@T
    err=abs(np.linalg.eigvalsh(Q@Q.transpose(0,2,1))-1).max(axis=1)
    k=abs(d['K']).max(axis=1)
    return np.unique(np.r_[np.arange(0,len(T),max(1,len(T)//amount)),np.argsort(err)[-28:],np.argsort(k)[-28:]])


def material(Y,G):
    L=np.linalg.inv(np.linalg.cholesky(G));mu=np.linalg.eigvalsh(L@Y['I']@L.transpose(0,2,1))
    return float(abs(mu-1).max()),[float(mu.min()),float(mu.max())]


def antipodal_cap_witness(S,h,H,alpha):
    # Source plus horizontal half-turn plus reflection in the waist gives each true spatial antipode.
    a=np.linspace(0,alpha,41)
    x=S*cap.integrals(a,h)[0]
    z0=H-S*h*(1-np.cos(a))
    y=S*h*np.sin(a/h)
    z1=H-S*h*(1-np.cos(a/h))
    radii=np.stack((np.hypot(x,z0),np.hypot(y,z1)))
    axis,j=np.unravel_index(np.argmax(radii),radii.shape)
    return dict(radius=float(radii[axis,j]),alpha=float(a[j]),axis=int(axis),
                point_before_yaw=([float(x[j]),0.,float(z0[j])] if axis==0 else [0.,float(y[j]),float(z1[j])]))


def score(gram,bend,dn,da,dc,ball,op):
    v=np.array([gram,max(0.,bend-op['B']),max(0.,dn-1.),abs(da),abs(dc),max(ball,0.)])
    return float(np.asarray(op['weights'])@v)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['whole_cap'];book={'rows':[]};begin=time.perf_counter()
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));raw=json.dumps(book,default=root.scalar,allow_nan=False)
        path=out/'summary.tmp';path.write_text(raw);path.replace(out/'summary.json')
        print('WHOLE_CAP_REPLACEMENT',k,json.dumps(row,default=root.scalar,allow_nan=False),flush=True)
    base=movie.restored.restore(cfg,folder,emit)
    zero=movie.World(folder,base[0],0);w=movie.World(folder,base[4],4)
    with np.load(folder/'cartesian-spindle-quadrature-2-0.npz') as d:
        initial=pack_form(d);A0=d['weights']@np.sqrt(np.linalg.det(d['G']))
    C0=initial['upper'][0,0]
    with np.load(folder/'cartesian-spindle-quadrature-2-4.npz') as packed:
        d={k:packed[k] for k in packed.files}
    model=open_model(w,op['terminal_shape_range'],op)
    lift=level.Lift(*op['height_window'])
    F=fixed_world(d);J=d['physical_J']
    scan=level.AreaSlice(d,pack_form(d),F,J,model,lift,A0)
    # Locate the true upper material circle of the stored bridge in the old spindle chart.
    angles=2*np.pi*(np.arange(257)+.179)/257
    edge=w.eval(np.ones_like(angles),angles,True)
    a,b=np.cos(w.yaw),np.sin(w.yaw)
    xx=edge['X'][:,0]*a+edge['X'][:,1]*b
    yy=-edge['X'][:,0]*b+edge['X'][:,1]*a
    eta=cap.inverse_elliptical(cap.Jet(xx),w.cap.S,w.cap.h,model.vmax).a[0]
    dz=edge['X'][:,2]-w.pole+w.cap.S*w.cap.h
    theta=np.arctan2(yy,dz);radius=np.hypot(yy,dz)
    radial_cap_error=float(abs(radius-w.cap.S*w.cap.h*np.cos(eta)).max())
    disk_cos=np.cos(eta)*np.cos(w.cap.h*theta)
    alpha_error=float(abs(disk_cos-np.cos(w.cap.alpha)).max())
    hard_angle=np.arctan2(np.cos(eta)*np.sin(w.cap.h*theta),np.sin(eta))
    phase=np.unwrap(hard_angle-angles)
    emit('true_material_rim',dict(cap_radius_error=radial_cap_error,intrinsic_cut_cos_error=alpha_error,
             angular_phase_range=[phase.min(),phase.max()],real_height_range=[edge['X'][:,2].min(),edge['X'][:,2].max()]))
    if max(radial_cap_error,alpha_error)>2e-6:
        raise ArithmeticError('The stored upper hard material circle differs from the proposed spindle donor')
    print('WHOLE_CAP_REPLACEMENT analytic hard test',flush=True)
    for hcheck in [op['terminal_shape_range'][0],w.cap.h,op['terminal_shape_range'][1]]:
        emit('hard_cap',dict(h=hcheck,min_vertical_jacobian=model.lower_jacobian(hcheck),
              minimum_cap_height=model.cap_floor,errors=cap.on_hard(model,hcheck)))
    if model.lower_jacobian(max(op['terminal_shape_range'],key=lambda h:abs(h-w.cap.h)))<=0:
        raise ValueError('The requested full physical interval is not certified globally monotone')
    lo,hi=op['vertical_range']
    if 1+35*lo/(16*(lift.hi-lift.lo))<=0:raise ValueError('Upper translation can reverse height')
    found=[]
    def area_point(h):
        l=scan.close(h,lo,hi)
        if l is None:return None
        C,_=scan.scalar(h,l)
        return (float(h),float(l),float(C/C0-1))
    for h in np.unique(np.r_[np.linspace(*op['terminal_shape_range'],op['scan_count']),w.cap.h]):
        point=area_point(h)
        if point is not None:found.append(point)
    emit('actual_area_level',dict(area_target=A0,primal_capacity_target=C0,samples=found))
    probes=[]
    for a,b in zip(found[:-1],found[1:]):
        if a[2]*b[2]>0:continue
        def f(h):
            q=area_point(h)
            if q is None:raise ValueError('An area root is unavailable between the two tested shape parameters')
            return q[2]
        h=brentq(f,a[0],b[0],xtol=op['root_xtol'])
        q=area_point(h);probes.append((q[0],q[1],'double_root'))
        emit('double_root',dict(left=a,right=b,root=q,schur=scan.differential(q[0],q[1])))
    if found:
        f=min(found,key=lambda a:abs(a[2]))
        slope=scan.differential(f[0],f[1])
        step=op['derivative_step']
        hh=float(np.clip(f[0],model.low+2*step,model.high-2*step))
        q=area_point(hh);minus=area_point(hh-step);plus=area_point(hh+step)
        if q and minus and plus:
            slope=scan.differential(q[0],q[1])
            cfd=(plus[2]-minus[2])*C0/(2*step)
            hfd=(plus[1]-minus[1])/(2*step)
            emit('area_level_derivative_test',dict(at=q,capacity=[slope['capacity_along_area'],cfd],
                    lift=[slope['height_along_area'],hfd]))
            if max(abs(cfd-slope['capacity_along_area'])/max(1,abs(cfd)),abs(hfd-slope['height_along_area']))>7e-5:
                raise ArithmeticError('The derivative on the physical area level disagrees with its independently rerooted finite difference')
        for x in sorted(found,key=lambda a:abs(a[2]))[:op['near_roots']]:
            probes.append((x[0],x[1],'area_root'))
        for x in found[::op['off_level_stride']]:
            probes.append((x[0],.5*x[1],'half_height'))
    for h in op['fixed_height_probes']:
        probes.append((h,0.,'anisotropy_only'))
    for h,l in op['visible_separation_probes']:
        probes.append((h,l,'larger_diameter'))
    probes.insert(0,(w.cap.h,0.,'original'))
    with np.load(folder/'joint-independent-material-4-0.npz') as orig:
        idx=choose_samples(orig,op['material_points'])
        material_base={k:orig[k][idx] for k in ('X','T','acc','N','x','u','target_G')}
    cchart=model.bind(material_base)
    shifts=op['upper_phase_steps'];phases=np.asarray(shifts)*2*np.pi/64
    matrices=[movie.trace_rotation(d['hard_trace'],v) for v in shifts]
    refm=[movie.target_metric(zero,w,material_base['x'],material_base['u'],v,op['phase_window']) if v else material_base['target_G'] for v in phases]
    tested=[];seen=set()
    for h,l,origin in probes:
        pair=(round(float(h),8),round(float(l),9))
        if pair in seen:continue
        seen.add(pair)
        R=scan.all_forms(h,l)
        C=R['upper'][0,0];da=scan.area(h,l)/A0-1
        Y=scan.actual(h,l);bend=float(abs(Y['K']).max())
        W=cchart.read(h);W=level.pose.vertical_state(W,lift.table(W['X'][:,2]),np.array([l]))
        hard=w.hard_normals(model,h,l,lift)
        cl=prior.phys.cloud(W['X'],W['N'],hard,op['r'])
        ball=max(x['depth'] for x in cl['ordered'])
        values=[]
        for k,(phi,G,rot) in enumerate(zip(phases,refm,matrices)):
            gram,mu=material(W,G);dval=movie.ratios(R,initial,rot)
            merit=score(gram,bend,max(dval),da,C/C0-1,ball,op)
            values.append(dict(shift=shifts[k],angle=phi,gram=gram,mu=mu,energy=dval,merit=merit))
        row=dict(h=h,lift=l,origin=origin,area_error=da,capacity_error=C/C0-1,curvature=bend,
                 pole_height=w.pole+l,cap_witness=antipodal_cap_witness(w.cap.S,h,w.pole+l,w.cap.alpha),cloud=cl,phases=values,min_jacobian=model.lower_jacobian(h))
        emit('physical_candidate',row)
        if row['cap_witness']['radius']<op['terminal_cap_radius_floor']:continue
        for q in values:
            if origin=='original' and q['shift']==0:before=dict(row,**q)
            tested.append(dict(row,**q))
    eligible=[i for i in tested if i['curvature']<=before['curvature']+op['curvature_leeway'] and
              max(i['energy'])<=max(before['energy'])+op['energy_leeway'] and i['gram']<=before['gram']+op['gram_leeway']]
    best=min(eligible,key=lambda i:i['merit'])
    # Keep a distinct real trial even if the combined geometric guard selects the original.
    alternatives=[i for i in tested if abs(i['h']-w.cap.h)>1e-4]
    alternative=min(alternatives,key=lambda i:i['merit']) if alternatives else None
    emit('selection',dict(baseline=before,best=best,distinct_physical_trial=alternative))
    selected=[('selected',best)]
    if alternative is not None and (best['h'],best['lift'],best['shift'])!=(alternative['h'],alternative['lift'],alternative['shift']):
        selected.append(('distinct-physical',alternative))
    for name,p in selected:
        h,l,phase=p['h'],p['lift'],p['angle']
        R=scan.all_forms(h,l);Y=scan.actual(h,l);II=J@Y['II']@J.transpose(0,2,1) if 'II' in Y else J@(-np.einsum('nijk,nk->nij',Y['acc'],Y['N']))@J.transpose(0,2,1)
        trueT=J@Y['T']
        np.savez_compressed(out/f'{name}-terminal-cap-definition.npz',h=h,lift=l,angle=phase,
                cap_model=[w.cap.S,w.cap.h,w.cap.alpha,w.pole,w.yaw],shape_window=op['shape_window'],
                cap_range=op['terminal_shape_range'],height_window=op['height_window'],open_pad=model.open-w.cap.alpha,
                phase_window=op['phase_window'])
        np.savez_compressed(out/f'{name}-true-terminal-energy-geometry.npz',X=Y['X'],T=trueT,G=trueT@trueT.transpose(0,2,1),
            N=Y['N'],K=Y['K'],II=II,physical_T=Y['T'],physical_acc=Y['acc'],physical_J=J,**R,
            **{k:d[k] for k in ('x','u','weights','area','hard_trace','triangle','gradient','radial_grid','barycentric')})
        # Re-evaluate the selected physical change on the independent coarse mesh. Retain full mass data.
        path1=folder/'cartesian-spindle-quadrature-1-4.npz'
        if path1.exists() or h!=model.h0 or l:
            if path1.exists():
                with np.load(path1) as z1:d1={k:z1[k] for k in z1.files}
                F1=fixed_world(d1);J1=d1['physical_J'];r_old=pack_form(d1)
            else:
                with np.load(folder/'physical-dirichlet-quadrature-1-4.npz') as z1:d1={k:z1[k] for k in z1.files}
                P1,J1=w.body.quadrature(d1);F1=w.space.make(P1).read(w.c);r_old=pack_form(d1)
            with np.load(folder/'cartesian-spindle-quadrature-1-0.npz') as zi:
                ref1=pack_form(zi);A1=zi['weights']@np.sqrt(np.linalg.det(zi['G']))
            line=level.AreaSlice(d1,r_old,F1,J1,model,lift,A1)
            r1=line.all_forms(h,l)
            rr=movie.ratios(r1,ref1,movie.trace_rotation(d1['hard_trace'],p['shift']))
            V1=line.actual(h,l);T1=J1@V1['T']
            I1=T1@T1.transpose(0,2,1)
            II1=J1@(-np.einsum('nijk,nk->nij',V1['acc'],V1['N']))@J1.transpose(0,2,1)
            emit('independent_energy',dict(kind_of_shape=name,area_error=line.area(h,l)/A1-1,capacity_error=r1['upper'][0,0]/ref1['upper'][0,0]-1,
                    direct_ratios=rr,curvature=abs(V1['K']).max()))
            np.savez_compressed(out/f'{name}-coarse-energy-geometry.npz',X=V1['X'],T=T1,G=I1,II=II1,N=V1['N'],K=V1['K'],
                  **{k:d1[k] for k in ('x','u','weights','area','hard_trace','triangle','gradient','radial_grid','barycentric')},**r1)
        for ix,lay in enumerate(op['independent']):
            x,u=root.old.compare.old.layout(*lay)
            F=w.eval(x,u,True);G=movie.target_metric(zero,w,x,u,phase,op['phase_window'])
            Y=model.bind(F).read(h);Y=level.pose.vertical_state(Y,lift.table(Y['X'][:,2]),np.array([l]))
            e,mu=material(Y,G);hard=w.hard_normals(model,h,l,lift)
            cl=prior.phys.cloud(Y['X'],Y['N'],hard,op['r'])
            emit('independent_material',dict(kind_of_shape=name,index=ix,gram=e,mu=mu,curvature=abs(Y['K']).max(),cloud=cl))
            np.savez_compressed(out/f'{name}-real-material-{ix}.npz',x=x,u=u,target_G=G,**Y)
    emit('complete',dict(seconds=time.perf_counter()-begin,files=[dict(name=f.name,bytes=f.stat().st_size,
             sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
