"""Read the retained polar fields and translate each upper cap using real changes of the vertical speed."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
import r939_apply_the_positive_polar_gauge_diameter_bound_to_an_actual_cartesian_six_jet_before_releasing_the_upper_spindle_height as size

import r939_close_both_the_true_area_and_scalar_capacity_by_two_physical_vertical_speed_profiles_that_translate_the_actual_upper_cap as pose
import r939_move_the_four_terminal_spindle_bridges_by_independent_angular_curvature_fields_while_comparing_to_the_true_initial_surface_on_both_registered_meshes as polar

root=polar.root;full=polar.full;section=polar.section;phys=polar.phys


def fine_geometry(d,definition,height):
    knots=definition['knots'];degree=int(definition['degree']);m=len(knots)-degree-1
    basis=section.Space(BSpline(knots,np.eye(m),degree,extrapolate=False),definition['active_indices'],
                        definition['target_coeff'],definition['frequencies'])
    c=definition['controls'];post=definition['post'];phase=float(definition['phase'])
    X=d['base_X'];theta=np.arctan2(X[:,1],X[:,0]);z=X[:,2]
    P=basis.read(section.polar_from_support(d['base_support'].T),basis.table(z,theta),c)
    parent=section.spatial(P,z,theta);F=phys.move(parent,height.table(z),post,phase)
    return F,d['base_chart']


def hard_change(hard,profile,c):
    X,N=hard;W=profile.table(X[:,2]);v,s,d=W@c
    Y=X.copy();Y[:,2]+=v
    n=N.copy();n[:,2]/=1+s;n/=np.linalg.norm(n,axis=1)[:,None]
    return Y,n


def geometry_read(frame,G0,hard,profile,c,op):
    Y=pose.vertical_state(frame,profile.table(frame['X'][:,2]),c)
    L=np.linalg.inv(np.linalg.cholesky(G0));mu=np.linalg.eigvalsh(L@Y['I']@L.transpose(0,2,1))
    cl=phys.cloud(Y['X'],Y['N'],hard_change(hard,profile,c),op['r'])
    return Y,dict(gram=abs(mu-1).max(),curvature=abs(Y['K']).max(),mu=[mu.min(),mu.max()],cloud=cl)


def bending_on_full_quadrature(F,tab,c):
    value,s,slope=tab@c;m=1+s;X,T,A,N=F['X'],F['T'],F['acc'],F['N']
    G=T@T.transpose(0,2,1);dz=T[:,:,2];outer=dz[:,:,None]*dz[:,None,:]
    YG=G+(s*(2+s))[:,None,None]*outer
    length=np.sqrt(N[:,0]**2+N[:,1]**2+(N[:,2]/m)**2)
    II=-np.einsum('nijk,nk->nij',A,N)
    II=(II-(N[:,2]*slope/m)[:,None,None]*outer)/length[:,None,None]
    det=np.linalg.det(YG)
    trace=(YG[:,0,0]*II[:,1,1]+YG[:,1,1]*II[:,0,0]-2*YG[:,0,1]*II[:,0,1])/det
    product=np.linalg.det(II)/det
    delta=np.sqrt(np.maximum(0.,trace**2/4-product));K=np.stack((trace/2-delta,trace/2+delta),axis=1)
    j=np.argmax(np.max(abs(K),axis=1));return dict(peak=abs(K[j]).max(),pair=K[j],where=X[j]+np.array([0.,0.,value[j]]),
        max_sampled_height_change=float(value.max()),minimum_vertical_speed=float(m.min()),maximum_vertical_speed=float(m.max()))


def compare(U,L,U0,L0):
    f=eigh(L,U0,eigvals_only=True)[-1];r=eigh(L0,U,eigvals_only=True)[-1]
    return dict(full_forward=f,full_reverse=r,worst=max(f,r),scalar_forward=L[0,0]/U0[0,0],scalar_reverse=L0[0,0]/U[0,0])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['moving_hard_height'];po=cfg['physical_yaw'];book={'rows':[]};begin=time.perf_counter()
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));text=json.dumps(book,default=root.scalar,allow_nan=False)
        path=out/'progress.tmp';path.write_text(text);path.replace(out/'summary.json')
        print('TRUE_CAP_HEIGHT',k,json.dumps(row,default=root.scalar,allow_nan=False),flush=True)
    bodies,_=root.restore(cfg,src,emit);height=phys.Height(po['lo'],po['hi'],po['knots'])
    profile=pose.Profile(*op['window'],op['degree'],op['indices']);refs={};g0={};targets={}
    for i,body in enumerate(bodies):
        with np.load(src/f'positive-polar-body-{i}.npz') as d:definition={k:d[k] for k in d.files}
        with np.load(src/f'polar-direct-energy-{i}.npz') as d:
            rf=dict(upper=d['U'],lower=d['L'],primal=d['primal'],stream=d['stream'],flux=d['flux'])
            savedT=d['world_tangents']
        with np.load(src/f'physical-dirichlet-quadrature-2-{i}.npz') as d:
            F,J=fine_geometry(d,definition,height);T=J@F['T'];err=float(abs(T-savedT).max())
            if err>5e-9:raise ArithmeticError(f'The retained angular world changed its physical material tangent: {err}')
            original_H=op['initial_pole']+(i/4)*op['pole_slope'];budget=original_H+op['extra_radius']
            F,clip=size.capped(F,budget,op['gauge_width']);T=J@F['T']
            mesh=pose.Mesh(d,T,rf,profile.table(F['X'][:,2]))
            if clip['affected']:
                rf=mesh.optimized(np.zeros(len(op['indices'])),force=True)
                mesh=pose.Mesh(d,T,rf,profile.table(F['X'][:,2]))
            emit('physical_ball_gauge',dict(time=i/4,mesh=2,budget=budget,**clip))
        with np.load(src/cfg['hard_inputs'][i]['name']) as d:
            cl=root.model.parent.hard_cloud(body.s.w.p,(d['hardX'],d['hardN']))
        hard=phys.hard_transform(cl.hardX,cl.hardN,height,definition['post'],float(definition['phase']))
        hX=hard[0];hRatio=np.linalg.norm(hX[:,:2],axis=1)/np.sqrt(budget**2-hX[:,2]**2)
        if np.max((hRatio-1)/(hRatio+1))>=-op['gauge_width']:raise ArithmeticError('The hard collars enter the clipping transition')
        old=[];savedcoords=[]
        for l in range(2):
            with np.load(src/f'polar-registered-{i}-{l}.npz') as d:
                model,clipped=size.capped({k:d[k] for k in ('X','T','N','K','acc','I')},budget,op['gauge_width'])
                old.append(model);savedcoords.append((d['x'],d['u']))
                if not i:g0[l]=model['I']
                emit('registered_ball_gauge',dict(time=i/4,index=l,**clipped))
        zero=np.zeros(len(op['indices']))
        if not i:
            targets[2]=mesh.area_read(zero);refs[2]=rf['upper'],rf['lower']
        A0=targets[2];U0,L0=refs[2]
        candidates=[]
        if i:
            candidates,hist=pose.candidates(mesh,A0,U0,op);emit('area_and_capacity_sections',dict(time=i/4,**hist))
        candidates.append(dict(controls=zero,columns=[],upper_difference=rf['upper'][0,0]-U0[0,0],
                              area_difference=mesh.area_read(zero)-A0,matched_upper=(i==0)))
        tested=[];fulltab=profile.table(F['X'][:,2]);endpoint=profile.table(np.array([op['window'][1]]))[0,0]
        for k,rec in enumerate(candidates):
            c=rec['controls'];Y,m=geometry_read(old[1],g0[1],hard,profile,c,op)
            bend=bending_on_full_quadrature(F,fulltab,c)
            height_shift=endpoint@c
            score=m['gram']+op['bend_weight']*max(bend['peak']-op['B'],0.)+op['ball_weight']*sum(max(a['depth'],0.) for a in m['cloud']['ordered'])
            tested.append(dict(candidate=k,controls=c,score=score,cap_height_shift=height_shift,measure=m,bend=bend,
                    area_difference=rec['area_difference'],relative_capacity=rec['upper_difference']/U0[0,0],matched_upper=rec['matched_upper']))
        before=tested[-1];limit=op['allow_geometry_loss'];eligible=[v for v in tested if v['score']<=before['score']+limit
                                      and (i!=4 or original_H+v['cap_height_shift']>op['initial_pole']+op['extra_radius']+op['terminal_pole_gap'])]
        def priority(v):
            pinned=abs(v['area_difference'])/A0+abs(v['relative_capacity'])
            return (int(not v['matched_upper']), round(pinned,6),v['score'])
        chosen=min(eligible,key=priority);ci=chosen['candidate'];c=chosen['controls'];rec=candidates[ci]
        emit('true_height_candidates',dict(time=i/4,nodes=len(T),tangent_error=err,before=before,chosen=ci,candidates=tested))
        R=mesh.optimized(c);read=compare(R['upper'],R['lower'],U0,L0)
        endpoint_checks=[]
        if rec.get('endpoint_controls') is not None:
            for a in rec['endpoint_controls']:
                Z=mesh.optimized(a);endpoint_checks.append(dict(controls=a,area=mesh.area_read(a),upper=Z['upper'][0,0],lower=Z['lower'][0,0]))
        for l in range(2):
            Y,m=geometry_read(old[l],g0[l],hard,profile,c,op);x,u=savedcoords[l]
            np.savez_compressed(out/f'pose-height-material-{i}-{l}.npz',x=x,u=u,G0=g0[l],**Y)
            emit('whole_material',dict(time=i/4,index=l,**m))
        emit('area_capacity_and_boundary_forms',dict(time=i/4,area=mesh.area_read(c),area0=A0,
               optimized_upper=R['upper'][0,0],optimized_lower=R['lower'][0,0],initial_upper=U0[0,0],
               initial_lower=L0[0,0],full=read,area_root_endpoint_checks=endpoint_checks,extra_upper_height=endpoint@c,
               true_new_pole_height=original_H+endpoint@c,initial_diameter_upper=2*(op['initial_pole']+op['extra_radius'])))
        np.savez_compressed(out/f'calibrated-cap-height-{i}.npz',controls=c,profile_window=op['window'],budget=budget,gauge_width=op['gauge_width'],degree=op['degree'],
                   indices=op['indices'],angular_parent=definition['controls'],metric0=g0[1],**R)
        # Second mesh obtains actual energies for the newly moved height. Zero-change states reuse stored parent values if available.
        if i and not np.any(c):continue
        with np.load(src/f'physical-dirichlet-quadrature-1-{i}.npz') as d:
            F1,J1=fine_geometry(d,definition,height);F1,clip1=size.capped(F1,budget,op['gauge_width']);T1=J1@F1['T']
            base={k:d[k] for k in ('upper','lower','primal','stream','flux')}
            m1=pose.Mesh(d,T1,base,profile.table(F1['X'][:,2]));r1=m1.optimized(c,force=bool(clip1['affected']))
            emit('physical_ball_gauge',dict(time=i/4,mesh=1,budget=budget,**clip1))
            if not i:targets[1]=m1.area_read(zero);refs[1]=r1['upper'],r1['lower']
            u1,l1=refs[1];emit('independent_coarse',dict(time=i/4,area=m1.area_read(c),area0=targets[1],
                upper=r1['upper'][0,0],lower=r1['lower'][0,0],initial_upper=u1[0,0],initial_lower=l1[0,0],full=compare(r1['upper'],r1['lower'],u1,l1)))
    emit('complete',dict(seconds=time.perf_counter()-begin,files=[dict(name=p.name,bytes=p.stat().st_size,
              sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))


if __name__=='__main__':main()
