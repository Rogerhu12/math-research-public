"""Remove artificial lower clocks and compare actual width, bending, first forms and both boundary energies after real shape steps."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_release_the_artificial_lower_donor_stopping_distance_while_preserving_both_real_meridians_and_the_full_material_registration as fix
import r939_apply_registered_shape_steps_to_both_direct_boundary_energy_ratios_with_true_material_and_principal_curvature_constraints as step

prev=step.previous;root=prev.parent;phys=step.phys;en=step.energy;dn=en.dn

def layout(body,layers,gr):
    x,u=root.old.compare.old.layout(*gr);parts=[]
    for k in range(0,len(x),900):
        a=slice(k,k+900);parts.append(root.compose(body,layers,x[a],u[a],True))
    F={key:np.concatenate([v[key] for v in parts]) for key in ('X','T','acc','N')}
    F.update(x=x,u=u)
    return F

def metrics(F,height,c,yaw):
    Y=phys.move(F,height.table(F['X'][:,2]),c,yaw)
    return Y,prev.reads(F,Y)

def factor(body,height,c,yaw,opt,level,pressure):
    repeat=2**level;edges=np.asarray(opt['radial_breaks']);nbase=opt['base_angles']
    gx=np.r_[np.concatenate([np.linspace(a,b,repeat+1)[:-1] for a,b in zip(edges,edges[1:])]),edges[-1]]
    na=nbase*repeat;P=dn.prolong_boundary(pressure,nbase,na)
    # The inner material coordinates and the registered ones have identical hard traces.
    # Their interior maps differ: allow both discrete energy spaces to converge on the same physical surface.
    C=en.Cache(body.s.inner,height,c,yaw)
    counts=dict(new_actual_initial_first_jet_calls=0,new_actual_initial_points=0)
    arr=dn.assemble(C,gx,na,2,counts);C.finish(arr,na,P)
    return C,gx,arr[-1]

def main():
    src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True);cfg=json.loads(Path(sys.argv[1]).read_text())
    o=cfg['source_repair'];po=cfg['physical_yaw'];do=cfg['new_boundary'];book={'rows':[]};begin=time.perf_counter()
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));b=json.dumps(book,default=root.scalar,allow_nan=False)
        (out/'summary.tmp').write_text(b);(out/'summary.tmp').replace(out/'summary.json')
        print('RELEASED_SPINDLE_DN',k,json.dumps(row,default=root.scalar,allow_nan=False),flush=True)
    bodies,_=root.restore(cfg,src,emit);ht=phys.Height(po['lo'],po['hi'],po['knots'])
    with np.load(src/'five-frame-material-family.npz') as m:kn=m['knots'];na=int(m['angular']);mc=m['coeff'];entry=float(m['entry_bound'])
    with np.load(src/'five-rotated-polar-worlds.npz') as m:controls=m['controls'];phase0=float(m['phase_schedule'])
    with np.load(src/'one-exact-boundary-definition.npz') as m:pressure=m['base_values'];base=int(m['base_angles'])
    if base!=do['base_angles']:raise ValueError('Boundary traces have different origins')
    G_work={};G_hold={};I0={};all_clocks=[];all_coeff=[]
    for i,body in enumerate(bodies):
        t=i/4;phase=phase0*np.sin(np.pi*t/2);c=controls[i].copy();w=body.s.w;release=fix.Released(w,o)
        layers=[]
        if i:
            for co in mc[i]:
                f=root.Layer(kn,na,entry);f.c[:]=co;layers.append(f)
        original=o['witnesses'][i]
        witness=fix.shoulder_acceleration(w,np.array([original[0]]),np.array([original[1]]))
        emit('source_term',dict(time=t,at=original,**witness))
        z,u=fix.grid(w.p,o,*o['fit']);B,V=fix.sample(release,z,u)
        cphi,history=fix.optimize(B,V,z,u,ht,c,phase,o);release.weights=cphi.copy()
        emit('released_stop',dict(time=t,weights=cphi,clocks=o['clocks'],**history))
        del B,V
        z,u=fix.grid(w.p,o,*o['dense']);w.support=release.support;H=[]
        for j in range(0,len(z),500):
            s=slice(j,j+500);H.append(w.support(z[s],u[s]))
        H=np.concatenate(H,axis=1);near=fix.repair.spatial(H,z,u)
        Y=phys.move(near,ht.table(z),c,phase);kmax=abs(Y['K']).max(axis=1);j=kmax.argmax()
        emit('independent_lower_band',dict(time=t,peak=kmax[j],z=z[j],normal_angle=u[j],min_rho=H[5].min(),min_h=H[0].min()))
        # Leave the dense support field reproducible even if a later capacity solve is interrupted.
        np.savez_compressed(out/f'five-new-stops-{i}.npz',weights=cphi,clocks=o['clocks'],release=o['release'],end=o['end'],
                  theta=phase,prev_coeff=c,z=z,phi=u,support=H,curvatures=Y['K'])
        with np.load(src/cfg['hard_inputs'][i]['name']) as m:
            cloud=root.model.parent.hard_cloud(w.p,(m['hardX'],m['hardN']))
        hard=(cloud.hardX,cloud.hardN)
        work=layout(body,layers,do['geometry'])
        if not i:G_work[0]=work['T']@work['T'].transpose(0,2,1)
        work['reference_I']=G_work[0]
        edgeu=2*np.pi*(np.arange(131)+.347)/131;edge=np.r_[np.zeros(131),np.ones(131)];edgeu=np.tile(edgeu,2)
        hard0=body.s.inner.eval(edge,edgeu,False);hard1=root.compose(body,layers,edge,edgeu,False)
        e0=np.max(abs(hard1['X']-hard0['X']));e1=np.max(abs(hard1['T'][:,1]-hard0['frame'][:,1]))
        if max(e0,e1)>1e-9:raise ArithmeticError('Two coordinate systems disagree on the prescribed fixed traces')
        emit('boundary_labels',dict(time=t,position=e0,angular_derivative=e1))
        for level in do['levels']:
            C,gx,meta=factor(body,ht,c,phase,do,level,pressure)
            R=C.solve(c)
            if not i:I0[level]=R['U'],R['L']
            rat,tests=en.spectrum(R,*I0[level])
            emit('two_energy_systems',dict(time=t,level=level,nodes=C.n,points=len(C.X),spectral_ratio=rat,
                 comparisons=[(a['branch'],a['value']) for a in tests],gap=np.max(np.linalg.eigvalsh(R['U']-R['L'])),algebra=R['info']))
            if i and level==do['levels'][0]:
                for it in range(do['steps']):
                    c,rec=step.joint(C,c,I0[level],work,near,ht,hard,do,i==2 and it==0)
                    emit('actual_boundary_shape',dict(time=t,iteration=it,**rec))
                    if rec['rate']==0.:break
                R=C.solve(c);rat,tests=en.spectrum(R,*I0[level])
            factor0=max(1.,rat)
            emit('energy_read',dict(time=t,level=level,ratio=rat,conditional_fixed_eps=(factor0**2-1)/(factor0**2+1),
                                    directed_integrals=False,source_grid=gx,positions=meta['points']))
            np.savez_compressed(out/f'new-direct-energy-{level}-{i}.npz',U=R['U'],L=R['L'],primal=R['pot'],stream=R['stream'],
                    flux=R['flux'],initial_upper=I0[level][0],initial_lower=I0[level][1],radial_grid=gx,base_pressure=pressure,
                    triangle=C.tri,gradient=C.grad,area=C.area,weights=cphi,shape=c,fixed_phase=phase)
            del C,R
        all_clocks.append(cphi);all_coeff.append(c)
        for l,grid in enumerate(do['held']):
            F=layout(body,layers,grid)
            if not i:G_hold[l]=F['T']@F['T'].transpose(0,2,1)
            F['reference_I']=G_hold[l];Y,m=metrics(F,ht,c,phase)
            nh=phys.hard_transform(*hard,ht,c,phase);cl=phys.cloud(Y['X'],Y['N'],nh,po['r'])
            emit('whole',dict(time=t,index=l,metrics=m,cloud=cl,positive=ht.certificate(c)))
            np.savez_compressed(out/f'changed-by-boundary-energies-{i}-{l}.npz',x=F['x'],u=F['u'],initial=G_hold[l],**Y)
        np.savez_compressed(out/f'actual-physical-definition-{i}.npz',time=t,clock_weights=cphi,shape=c,material=mc[i],
                  ambient_knots=ht.knots,phase=phase)
    np.savez_compressed(out/'five-moving-boundary-stress-worlds.npz',weights=all_clocks,shape=all_coeff,old_material=mc,
           configuration=o['clocks'],release=o['release'],end=o['end'],phase0=phase0)
    emit('complete',dict(seconds=time.perf_counter()-begin,files=[dict(name=f.name,bytes=f.stat().st_size,
              sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
