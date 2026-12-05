"""Replace the complete upper disk across true spindle latitudes, with the saved physical endpoint corrections."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import r939_restore_the_five_physical_spindles_at_arbitrary_common_material_points_with_the_polar_change_and_the_moving_reference_surface as registered
import r939_audit_the_full_tilted_marked_polar_disk_and_differentiate_the_composition_with_a_saved_three_dimensional_cartesian_spindle_field as check

base=registered.coupled;root=base.root;level=base.level;tilt=check.tilt


def pack(d):
    return {k:d[k] for k in ('upper','lower','primal','stream','flux')}


def locate_initial(d):
    T=d['T'];return dict(A=float(d['weights']@np.sqrt(np.linalg.det(T@T.transpose(0,2,1)))),forms=pack(d))


def source(folder,lev):
    with np.load(folder/f'cartesian-spindle-quadrature-{lev}-4.npz') as z:d={k:z[k] for k in z.files}
    F=dict(X=d['X'],T=d['physical_T'],acc=d['physical_acc'],N=d['N'])
    return d,F,d['physical_J']


def adapter_audit(worlds,folder):
    rows=[]
    for i,world in enumerate(worlds):
        with np.load(folder/f'bounded-reference-material-{i}-0.npz') as d:
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,37,dtype=int),np.argmax(abs(d['K']).max(axis=1))])
            q,a,J=d['reference_x'][ids],d['reference_u'][ids],d['reference_J'][ids]
            yy=world.eval(q,a,True)
            H=registered.material_forward(world.world.layer,d['x'][ids],d['u'][ids],world.angle,world.window)[3]
            pull=J@yy['T']
            acc=np.einsum('nia,njb,nabd->nijd',J,J,yy['acc'])+np.einsum('nija,nad->nijd',H,yy['T'])
            err=dict(X=abs(yy['X']-d['X'][ids]).max(),T=abs(pull-d['T'][ids]).max(),acc=abs(acc-d['acc'][ids]).max(),
                     curvature=abs(yy['K']-d['K'][ids]).max(),inverse_radial=abs(yy['native_x']-d['x'][ids]).max())
            if max(err.values())>6e-7:raise ArithmeticError(f'Common-material adapter full recovery: {err}')
            rows.append(err)
    # Centered derivatives on an interior point with an actual nonzero registration shift.
    W=worlds[4]
    x=np.array([.341,.486,.739,.807]);u=np.array([.29,1.87,3.61,5.1])
    f=W.eval(x,u,True);probes=[]
    for step in (1e-4,3e-5,9e-6):
        errs=[]
        for j in (0,1):
            scale=step*(1. if j==0 else 2.7)
            hi=W.eval(x+scale*(j==0),u+scale*(j==1),False)
            lo=W.eval(x-scale*(j==0),u-scale*(j==1),False)
            dT=(hi['T']-lo['T'])/(2*scale)
            errs.append(float(abs(dT-f['acc'][:,j]).max()))
        probes.append(errs)
    return dict(frames=rows,central_difference=probes,finite_difference_within_2e_minus5=max(probes[-1])<2e-5)


def material_value(F,G):
    L=np.linalg.inv(np.linalg.cholesky(G))
    v=np.linalg.eigvalsh(L@F['I']@L.transpose(0,2,1))
    return float(abs(v-1).max()),[float(v.min()),float(v.max())]


def hard_cloud(world,model,angle,h,l,lift):
    X,N=world.world.hard
    b=np.zeros_like(N);b[np.arange(len(N)),np.argmin(abs(N),axis=1)]=1
    e=np.cross(N,b);e/=np.linalg.norm(e,axis=1)[:,None]
    F=dict(X=X,T=np.stack((e,np.cross(N,e)),axis=1),acc=np.zeros((len(N),2,2,3)),N=N)
    Y=model.bind(F,angle).read(h)
    Y=world.field.make(Y).read(world.controls)
    Y=level.pose.vertical_state(Y,lift.table(Y['X'][:,2]),np.array([l]))
    return Y['X'],Y['N']


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['tilted_pole'];folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    book={'rows':[]};start=time.perf_counter()
    def emit(k,b):
        row=dict(kind=k,**b);book['rows'].append(row)
        s=json.dumps(book,default=root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(s);p.replace(out/'summary.json')
        print('TILTED_TRUE_POLE',k,json.dumps(b,default=root.scalar,allow_nan=False),flush=True)
    worlds=registered.restore(cfg,folder,'moving-reference',emit)
    emit('adapter_check',adapter_audit(worlds,folder))
    w=worlds[4];s=w.world.cap.S;H=w.world.pole;cut=w.world.cap.alpha
    initial=[];src=[]
    for lev in (1,2):
        with np.load(folder/f'bounded-reference-{"fine" if lev==2 else "coarse"}-mesh-0.npz') as d:initial.append(locate_initial(d))
        src.append(source(folder,lev))
    material=[]
    for j in (0,1):
        with np.load(folder/f'bounded-reference-material-4-{j}.npz') as d:
            x=d['x'];u=d['u'];G=d['G']
        # Use the physically round qj parent at its own already registered native coordinates.
        # The earlier .981 cap is replaced. The later accepted Cartesian field is applied only once.
        material.append((w.world.eval(x,u,True),G,x,u))
    lift=level.Lift(*op['lift_window'])
    summaries=[];saved_fine={}
    for num,(angle,az) in enumerate(op['poses']):
        model=tilt.Tilted(s,H,cut,w.world.yaw+az,op['cap_range'],op['max_angle'],op['shape_window'],op['lateral'],op['open_pad'])
        shape=check.WithCartesian(model,angle,w.field,w.controls)
        d,F,J=src[1];ref=initial[1]
        fine=level.AreaSlice(d,pack(d),F,J,shape,lift,ref['A'])
        basehard=H-s*(1-np.cos(cut+op['open_pad']))
        zmargin=basehard-max(abs(h-1.) for h in op['cap_range'])*(s+model.dx_per_h*np.sin(op['max_angle']))
        if model.floor<=op['waist_max_height'] or zmargin<=max(w.field.hi,lift.hi):
            raise ArithmeticError('One complete hard collar is outside the unchanged/plateau regions')
        emit('tilt_hard',dict(pose=num,tilt=angle,heading=az,lower_open_height=model.floor,original_upper_height=basehard,
            changed_upper_height=zmargin,saturation_floor=model.model.cap_floor,budget=model.budgets(op['cap_range'][1]),
            checks=[check.hard_audit(model,angle,h) for h in (op['cap_range'][0],op['cap_range'][1])]))
        vals={}
        def point(h):
            key=round(float(h),14)
            if key not in vals:
                l=fine.close(h,*op['lift_range'])
                vals[key]=None if l is None else (float(h),float(l),float(fine.scalar(h,l)[0]/ref['forms']['upper'][0,0]-1.))
            return vals[key]
        samples=[point(h) for h in op['shape_samples']]
        emit('area_level',dict(pose=num,samples=samples))
        tested=[]
        for a,b in zip(samples[:-1],samples[1:]):
            if a is None or b is None or a[2]*b[2]>0:continue
            h=brentq(lambda h:point(h)[2],a[0],b[0],xtol=4e-8)
            v=point(h);tested.append((v[0],v[1],'double_root'))
            emit('double_root',dict(pose=num,root=v,left=a,right=b,derivative=fine.differential(v[0],v[1])))
        available=[q for q in samples if q is not None]
        if available:
            v=min(available,key=lambda q:abs(q[2]));tested.append((v[0],v[1],'closest_sample'))
        tested.extend([(op['near_h'],0.,'small_cap'),(op['visible_h'],op['visible_lift'],'visible')])
        charts=[shape.bind(f) for f,g,x,u in material]
        baseforms=initial[1]['forms']
        for h,l,kind in tested:
            R=fine.all_forms(h,l);saved_fine[(num,h,l)]=R;Y=fine.actual(h,l)
            ratio=base.previous.prior.compare(R['upper'],R['lower'],baseforms['upper'],baseforms['lower'])
            pole=tilt.marked_pole(model,h,angle,l);hc=hard_cloud(w,model,angle,h,l,lift)
            reads=[]
            for chart,(f,g,x,u) in zip(charts,material):
                out0=chart.read(h);held=level.pose.vertical_state(out0,lift.table(out0['X'][:,2]),np.array([l]))
                gram,mu=material_value(held,g)
                cl=base.previous.prior.phys.cloud(held['X'],held['N'],hc,op['r'])
                reads.append(dict(gram=gram,mu=mu,curvature=abs(held['K']).max(),cloud=cl))
            grad=fine.differential(h,l) if kind=='small_cap' else None
            row=dict(pose=num,h=h,lift=l,kind_of_shape=kind,pole=pole,unmarked_lower=max(0.,pole['X'][2]-op['initial_radius']),
                radius_fine=np.linalg.norm(Y['X'],axis=1).max(),curvature=abs(Y['K']).max(),area_error=fine.area(h,l)/ref['A']-1,
                capacity_error=R['upper'][0,0]/baseforms['upper'][0,0]-1,ratios=ratio,material=reads,gradient=grad)
            summaries.append(row);emit('physical_candidate',row)
    eligible=[r for r in summaries if op['poses'][r['pose']][0]!=0 and abs(r['h']-1)>1e-7]
    def quality(r):
        k=max([r['curvature']]+[a['curvature'] for a in r['material']])
        ball=max(a['depth'] for b in r['material'] for a in b['cloud']['ordered'])
        val=[max(a['gram'] for a in r['material']),max(0.,k-op['B']),r['ratios']['worst']-1,abs(r['area_error']),
             abs(r['capacity_error']),max(ball,0.)]
        return float(np.asarray(op['weights'])@val)
    choices=[('tilted',min(eligible,key=quality))]
    eligible_visible=[r for r in eligible if r['unmarked_lower']>=op['visible_lower']]
    if eligible_visible:
        v=min(eligible_visible,key=quality)
        if v is not choices[0][1]:choices.append(('visible',v))
    for name,row in choices:
        num=row['pose'];angle,az=op['poses'][num];h=row['h'];l=row['lift']
        model=tilt.Tilted(s,H,cut,w.world.yaw+az,op['cap_range'],op['max_angle'],op['shape_window'],op['lateral'],op['open_pad'])
        shape=check.WithCartesian(model,angle,w.field,w.controls)
        emit('selected',dict(selection=name,score=quality(row),**row))
        np.savez_compressed(out/f'{name}-material-pole-definition.npz',h=h,lift=l,tilt=angle,yaw=w.world.yaw+az,
            S=s,H=H,cut=cut,cap_range=op['cap_range'],max_angle=op['max_angle'],shape_window=op['shape_window'],
            lateral=op['lateral'],open_pad=op['open_pad'],lift_window=op['lift_window'])
        for lev in (1,2):
            d,F,J=src[lev-1];ref=initial[lev-1]
            ls=level.AreaSlice(d,pack(d),F,J,shape,lift,ref['A'])
            Y=ls.actual(h,l);R=saved_fine[(num,h,l)] if lev==2 else ls.all_forms(h,l)
            T=J@Y['T'];I=T@T.transpose(0,2,1);II=J@(-np.einsum('nijk,nk->nij',Y['acc'],Y['N']))@J.transpose(0,2,1)
            rr=base.previous.prior.compare(R['upper'],R['lower'],ref['forms']['upper'],ref['forms']['lower'])
            emit('two_meshes',dict(selection=name,level=lev,area=ls.area(h,l),area0=ref['A'],capacity=R['upper'][0,0],
                    capacity0=ref['forms']['upper'][0,0],ratios=rr,curvature=abs(Y['K']).max()))
            np.savez_compressed(out/f'{name}-full-polar-mesh-{lev}.npz',X=Y['X'],T=T,G=I,II=II,N=Y['N'],K=Y['K'],
                physical_T=Y['T'],physical_acc=Y['acc'],physical_J=J,**R,**{k:d[k] for k in ('x','u','weights','area','hard_trace','triangle','gradient','radial_grid','barycentric')})
        for j,(f,g,x,u) in enumerate(material):
            Y=shape.bind(f).read(h);Y=level.pose.vertical_state(Y,lift.table(Y['X'][:,2]),np.array([l]))
            np.savez_compressed(out/f'{name}-tilted-material-{j}.npz',x=x,u=u,target_G=g,**Y)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,
        sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
