"""Read five fixed native bridges, then change their physical polar supports and measure the new marked energies."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_release_the_artificial_lower_donor_stopping_distance_while_preserving_both_real_meridians_and_the_full_material_registration as fix
import r939_limit_new_positive_polar_support_steps_by_the_registrations_curvatures_and_both_moving_ball_contacts_of_the_same_rotated_bridges as update
from r939_restore_the_exact_world_positions_tangents_and_mass_on_both_dirichlet_meshes_of_the_five_released_spindles import root

full=update.full;section=full.section;phys=section.phys


def grid(body,layers,layout,space,ht,c,phase):
    x,u=root.old.compare.old.layout(*layout)
    parts=[]
    for j in range(0,len(x),800):
        m=slice(j,j+800);parts.append(root.compose(body,layers,x[m],u[m],True))
    F={key:np.concatenate([p[key] for p in parts]) for key in ('X','T','acc','N')}
    return full.make_work(F,space,ht,c,phase),x,u,F


def material_hessian(F,raw,J):
    # The registration keeps the original height and position angle before the true ambient height map.
    # Their second derivatives follow from the original Cartesian six-jet without differentiating a normal.
    X,T,A=raw['X'],raw['T'],raw['acc']
    R=np.linalg.norm(X[:,:2],axis=1);er=X[:,:2]/R[:,None];et=np.c_[-er[:,1],er[:,0]]
    Ri=np.einsum('ni,nji->nj',er,T[:,:,:2]);bi=J[:,:,1]
    bij=(np.einsum('ni,njki->njk',et,A[:,:,:,:2])-Ri[:,:,None]*bi[:,None,:]-bi[:,:,None]*Ri[:,None,:])/R[:,None,None]
    H=np.stack((A[:,:,:,2],bij),axis=3)
    return np.einsum('nia,njb,nabk->nijk',J,J,F['acc'])+np.einsum('nija,nak->nijk',H,F['T'])


def near(world,space,ht,c,phase,op,discretization):
    nr,nu,offset=discretization
    lo,hi=world.p.lo,world.p.hi
    distance=np.r_[np.linspace(.00015,.009,18),np.linspace(.010,.034,12),np.linspace(.037,.13,9)]
    zs=np.unique(np.clip(np.r_[np.linspace(lo,hi,nr),lo+distance,hi-distance,space.space.t],lo,hi))
    ang=(np.arange(nu)+offset)*2*np.pi/nu
    phi=np.unique(np.r_[ang,[0.,np.pi/2],np.pi/2-np.array([.007,.026,.059,.084])])
    z,phi=np.meshgrid(zs,phi,indexing='ij');z=z.ravel();phi=phi.ravel();vals=[]
    for j in range(0,len(z),600):vals.append(world.support(z[j:j+600],phi[j:j+600]))
    H=np.concatenate(vals,axis=1);P=section.polar_from_support(H);beta=phi+np.arctan2(H[3],H[0])
    J=np.broadcast_to(np.eye(2),(len(z),2,2))
    return full.Points(P,z,beta,J,space,ht,c,phase)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['polar_shapes'];po=cfg['physical_yaw'];book={'rows':[]};begin=time.perf_counter()
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));data=json.dumps(book,default=root.scalar,allow_nan=False)
        p=out/'summary.tmp';p.write_text(data);p.replace(out/'summary.json')
        print('POLAR_ENERGY_WORLD',k,json.dumps(row,default=root.scalar,allow_nan=False),flush=True)
    bodies,_=root.restore(cfg,src,emit);height=phys.Height(po['lo'],po['hi'],po['knots'])
    with np.load(src/'five-frame-material-family.npz') as f:kn=f['knots'];na=int(f['angular']);mc=f['coeff'];entry=float(f['entry_bound'])
    g_refs={};e_refs={}
    for i,body in enumerate(bodies):
        w=body.s.w
        with np.load(src/f'actual-physical-definition-{i}.npz') as f:
            post=f['shape'];phase=float(f['phase']);release=fix.Released(w,cfg['source_repair'])
            release.weights=f['clock_weights'].copy();w.support=release.support
        layers=[]
        if i:
            for co in mc[i]:
                obj=root.Layer(kn,na,entry);obj.c[:]=co;layers.append(obj)
        with np.load(src/cfg['hard_inputs'][i]['name']) as f:
            cl=root.model.parent.hard_cloud(w.p,(f['hardX'],f['hardN']))
        hard=phys.hard_transform(cl.hardX,cl.hardN,height,post,phase)
        lo=w.p.lo+o['height_pad'];hi=w.p.hi-o['height_pad']
        spec=dict(o,height_window=(lo,hi),inner_heights=(lo+(hi-lo)*np.asarray(o['radial_knots'])).tolist())
        space,df=section.sections(w,w.p,spec);c=np.zeros(space.shape)
        emit('positive_sections',dict(time=i/4,physical_heights=[lo,hi],targets=list(space.shape),
             sampled_polar_radius=[df[:,0].min(),df[:,1].max()],physical_cap_yaw=phase))
        with np.load(src/f'physical-dirichlet-quadrature-1-{i}.npz') as f:energy=full.Energy(f,space,height,post,phase)
        if not i:e_refs[1]=energy.origin['U'],energy.origin['L']
        U0,L0=e_refs[1]
        work,x,u,raw=grid(body,layers,o['work'],space,height,post,phase)
        W=work.geometry(c);prior=phys.move(raw,height.table(raw['X'][:,2]),post,phase)
        err=float(np.max(abs(W['Imat']-prior['I'])));errK=float(np.max(abs(W['K']-prior['K'])))
        if err>4e-8 or errK>2e-7:raise ArithmeticError(f'Cartesian gauge reconstruction: {err}, {errK}')
        if not i:g_refs['work']=W['Imat']
        emit('base_recovery',dict(time=i/4,metric_max_difference=err,curvature_max_difference=errK))
        band=near(w,space,height,post,phase,o,o['band']);R=energy.origin
        if i==o['fd_frame']:
            emit('finite_difference',dict(time=i/4,**full.gauge_energy_test(energy,c,U0,L0)))
        if i:
            for it in range(o['steps']):
                c,R,read=update.next_shape(work,band,energy,R,c,g_refs['work'],U0,L0,hard,o)
                d=read.pop('direction',np.zeros_like(c))
                np.savez_compressed(out/f'polar-step-{i}-{it}.npz',direction=d,selected_controls=c,rate=read['rate'])
                emit('physical_step',dict(time=i/4,iteration=it,**read))
                if read['rate']==0.:break
        workratio,_=full.step.energy.spectrum(R,U0,L0)
        ww,_,_,_=update.metrics(work,band,c,g_refs['work'],hard,o)
        emit('working_final',dict(time=i/4,ratio=workratio,metrics=ww,**space.density(c)))
        np.savez_compressed(out/f'positive-polar-body-{i}.npz',post=post,phase=phase,original_stop_weights=release.weights,
              knots=space.space.t,degree=5,active_indices=space.keep,target_coeff=space.coeff,frequencies=space.harmonics,
              controls=c,old_material=mc[i])
        del energy
        # The independent lower/upper transition grid has new physical heights and new phase-shifted bearings.
        validation=near(w,space,height,post,phase,o,o['held_band']);K=validation.geometry(c)
        j=np.argmax(np.max(abs(K['K']),axis=1))
        emit('held_transition',dict(time=i/4,curvature=abs(K['K']).max(),z=validation.z[j],beta=validation.beta[j],
              min_q=K['q'].min(),min_polar_curvature=K['polar_density'].min()))
        for l,ga in enumerate(o['held']):
            data,x,u,raw=grid(body,layers,ga,space,height,post,phase);F=data.geometry(c)
            if not i:g_refs[l]=F['Imat']
            cl=phys.cloud(F['X'],F['N'],hard,o['radius_tube']);m=full.compare(F,g_refs[l])
            emit('held_whole',dict(time=i/4,index=l,metric=m,cloud=cl))
            np.savez_compressed(out/f'polar-registered-{i}-{l}.npz',x=x,u=u,X=F['X'],T=F['Tmat'],N=F['N'],K=F['K'],
                 polar_traces=space.read(data.P,data.table,c),physical_chart=F['T'],acc=material_hessian(F,raw,data.J),G0=g_refs[l],I=F['Imat'])
        with np.load(src/f'physical-dirichlet-quadrature-2-{i}.npz') as f:fine=full.Energy(f,space,height,post,phase)
        refined=fine.solve(c)
        if not i:e_refs[2]=refined['U'],refined['L']
        ratio,rows=full.step.energy.spectrum(refined,*e_refs[2])
        emit('held_energy',dict(time=i/4,ratio=ratio,values=[(v['branch'],v['value']) for v in rows]))
        np.savez_compressed(out/f'polar-direct-energy-{i}.npz',U=refined['U'],L=refined['L'],primal=refined['pot'],
              stream=refined['stream'],flux=refined['flux'],controls=c,quadrature_weights=fine.weights,world_tangents=refined['T'],
              physical_bearings=fine.points.beta)
    emit('complete',dict(seconds=time.perf_counter()-begin,files=[dict(name=f.name,bytes=f.stat().st_size,
           sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
