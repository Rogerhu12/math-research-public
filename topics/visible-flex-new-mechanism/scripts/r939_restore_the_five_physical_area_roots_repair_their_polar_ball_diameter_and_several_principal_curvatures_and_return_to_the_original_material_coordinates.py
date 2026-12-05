"""Recover the five actual area roots and their free material maps without repeating the earlier linear programs."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet
import r939_close_the_five_physical_bridge_areas_in_two_actual_curvature_budgets_and_register_the_accepted_surfaces_by_full_positive_area_coordinates as parent
import r939_reduce_distinct_principal_curvature_peaks_while_preserving_both_real_mirrors_of_a_polar_ball_bounded_annulus as local
geo=local.geo;model=parent.prior;old=parent.old;mix=parent.mix

def transform(F,p,level):
    X=F['X'];T=F['frame'];A=F['acc']
    jets=[Jet(X[:,i],T[:,0,i],T[:,1,i],A[:,0,0,i],A[:,0,1,i],A[:,1,1,i]) for i in range(3)]
    xx,yy,z=jets;R=(xx*xx+yy*yy).power(.5);V=geo.clamp(R,z,p.raw.right.H,p.lo,p.hi,level)
    mult=V/R;B=np.stack(((mult*xx).a,(mult*yy).a,z.a),axis=-1)
    Ts=B[1:3].transpose(1,0,2);Ac=B[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    N=np.cross(Ts[:,1],Ts[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    orientation=np.sign(np.einsum('ni,ni->n',N,F['N']))
    if np.any(orientation!=orientation[0]):raise ValueError('New physical normal orientation changes')
    N=N*orientation[:,None];I=Ts@Ts.transpose(0,2,1);II=-np.einsum('nijk,nk->nij',Ac,N)
    inv=np.linalg.inv(np.linalg.cholesky(I));ev=np.linalg.eigvalsh(inv@II@inv.transpose(0,2,1))
    return dict(X=B[0],T=Ts,N=N,acc=Ac,I=I,K=ev,mult=mult.a[0])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['polar_ball'];op=dict(cfg['outer'],**cfg['transport']);started=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));raw=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'partial.tmp').write_text(raw);(out/'summary.tmp').write_text(raw);(out/'summary.tmp').replace(out/'summary.json')
        print('POLAR_BALL',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    initial_density=None;G=[None,None]
    for i in range(5):
        w,body,prev,hard=model.restore(folder,i,cfg,op);p=w.p
        with np.load(folder/f'meridian-map-{i}.npz') as m:
            base=model.clock.Basis(np.unique(m['knots'])[1:-1],m['cut']);den=model.clock.Density(base,m['coeff'])
            if i==0:initial_density=den
            tr=model.clock.Transport(initial_density,den,float(m['amplitude']))
        with np.load(folder/f'new-outer-and-material-{i}.npz') as m:
            if not np.array_equal(m['parent_weights'],w.inner.weights):raise ValueError('Minkowski parent differs')
            f=model.blank(cfg);f.c[:]=m['labels']
        surf=parent.Registered(mix.Surface(body,prev,tr),f)
        with np.load(folder/f'area-equation-{i}.npz') as m:
            initial=m['shape'];d=m['direction'].reshape(w.co.shape);target=float(m['target'])
            diff=np.max(abs(m['parent']+m['amplitude']*d-initial))
            if diff>5e-14:raise ValueError('Archived area equation does not reconstruct its physical coefficients')
        w.delta=initial
        raw_support=w.support
        z,phi=local.grid(w,op,opt['screen']);H=raw_support(z,phi);all_tests=[];candidates=[]
        for level in opt['levels']:
            try:
                me,records=geo.two_mirrors(w,level,9)
                F=geo.physical(H+geo.mirror_change(z,phi,p.lo,p.hi,me),z,phi,p,level)
                score=float(np.max(abs(F['K'])));horizontal=float(F['horizontal'].min())
                data=dict(level=level,mirror=records,peak=score,positive_horizontal=horizontal,radius=np.linalg.norm(F['X'],axis=1).max())
                if horizontal>0.:candidates.append((score,level,me))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:data=dict(level=level,error=str(e))
            all_tests.append(data)
        emit('bounded_sections',dict(time=p.t,parent_reconstruction=diff,tests=all_tests))
        if not candidates:raise ValueError('All actual physical ball settings lost a mirror root or horizontal convexity')
        _,level,me=min(candidates,key=lambda s:s[0])
        sites,co,rep=local.work(w,me,level,op,opt['screen'],opt['peak_count'])
        emit('spatial_bends',dict(time=p.t,level=level,**rep))
        def with_local(zz,aa):return raw_support(zz,aa)+local.summed(zz,aa,sites,co)
        w.support=with_local
        corrections=[]
        for n,order in opt['quadrature']:
            rule=geo.AreaRule(w,d,me,level,n,order,old.compare.paths.hard_area)
            prev_c=corrections[-1]['amplitude'] if corrections else 0.
            before=rule.value(prev_c);c=rule.root(target);value=rule.value(c)
            corrections.append(dict(quadrant_angles=n,radial_order=order,prior_amplitude=prev_c,prior_area=before,
                                    amplitude=c,area=value,points=len(rule.z),hard=rule.hard))
            del rule
        w.delta=initial+c*d
        # A distinct full circle with its own nodes tests both the quadrant symmetry and radial convergence.
        n,order=opt['held_area']
        held=geo.AreaRule(w,np.zeros_like(d),me,level,n,order,old.compare.paths.hard_area,quadrant=False)
        area_check=held.value(0.);del held
        emit('area',dict(time=p.t,target=target,equations=corrections,held_area=area_check,correction=c))
        def final_support(zz,aa):
            return with_local(zz,aa)+geo.mirror_change(zz,aa,p.lo,p.hi,me)
        w.support=final_support
        np.savez_compressed(out/f'polar-ball-definition-{i}.npz',shape=w.co,parent=initial,area_direction=d,area_correction=c,
                target=target,level=level,mirror=me,sites=np.asarray(sites),peak_coeff=co,material=f.c,
                H=p.raw.right.H,section_heights=np.array([p.lo,p.hi]))
        for l,layout in enumerate(op['held']):
            x,u=old.compare.old.layout(*layout);F=transform(surf.eval(x,u,True),p,level)
            if G[l] is None:G[l]=F['I']
            zz,aa=local.grid(w,op,op['held_geometry'][l]);H=w.support(zz,aa);Y=geo.physical(H,zz,aa,p,level)
            j=np.unravel_index(abs(Y['K']).argmax(),Y['K'].shape)[0];maxr=np.linalg.norm(Y['X'],axis=1)
            result=dict(time=p.t,layout=l,metric=model.measure(G[l],F['I']),area=area_check,cloud=old.compare.old.geometry_cloud(hard,Y),
                        shape_peak=abs(Y['K']).max(),peak_site=[zz[j],aa[j]],material_peak=abs(F['K']).max(),
                        max_radius=float(max(maxr.max(),np.linalg.norm(hard.hardX,axis=1).max())),horizontal_numerator=Y['horizontal'].min(),
                        support_radius=H[5].min(),max_gauge_contraction=float(1.-np.min(F['mult'])))
            np.savez_compressed(out/f'bounded-free-material-{l}-{i}.npz',x=x,u=u,**F)
            emit('held',result)
        del surf,body,hard,with_local,final_support,w
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=s.name,bytes=s.stat().st_size,sha256=hashlib.sha256(s.read_bytes()).hexdigest()) for s in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
