"""Alternate full-circle arclength and real Cartesian changes with the frozen R935 tensor held fixed."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r885_complete_named_scientific_operands import raw,sha,put
from r935_a_flat_full_return_and_bounded_curvature_short_rotational_material import Curved,make,JUNCTION
from r935_arclength_on_the_pointwise_short_raw_reference import Registration
from r935_full_shape_and_material_search_on_the_circumference_reference import geometric,physical_ok,criteria,improve
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,snapshot
from r935_true_point_polar_correction_and_full_step_gram_bounds import Grid
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface,scaled,component_columns
from r935_public_all_coefficients_periodic_spatial_solve import schedule,linear_system,jac_check,finite_report

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


from fractions import Fraction
from numpy.polynomial.legendre import leggauss


def floatq(v):return float(Fraction(v))


def hard(F,y,p,k):
    y=np.full(p.shape,y,float);q=F.orbit(y,p,0.)['six'];M=F.reference(np.array([y[0]]))
    d,f,m=[float(M[key][0]) for key in ('material_radius','F','m')]
    U=(q[:,1]-f/d**2*q[:,2])*(d/m);T=q[:,2]/d
    tangent=np.sqrt(1-(k/d)**2)*U+(k/d)*T
    return q[:,0],tangent,np.max(abs(np.linalg.norm(tangent,axis=1)-1.))


def compare(F,row,count,offset,tau,eta):
    k,L,b=row['k'],row['length'],row['drift'];p=2*np.pi*(np.arange(count)+offset)/count
    A,W,ea=hard(F,0.,p,k);B,V,eb=hard(F,1.,p+b,k)
    if max(ea,eb)>1e-7:raise ValueError('reconstructed hard tangent disagrees with the specified metric')
    diff=B-A;c=np.linalg.norm(diff,axis=1);j=int(np.argmax(c))
    unit=diff/np.maximum(c[:,None],1e-100)
    candidates=[unit,unit-.12*W,unit-.12*V,unit-.12*(W+V),
                np.broadcast_to([0.,0.,1.],unit.shape)]
    best=None
    for e in candidates:
        e=e/np.linalg.norm(e,axis=1)[:,None]
        a=np.arccos(np.clip(np.sum(W*e,axis=1),-1.,1.));b1=np.arccos(np.clip(np.sum(V*e,axis=1),-1.,1.))
        valid=tau*(a+b1)<=L
        h=np.sum(e*diff,axis=1)+tau*(a+b1-np.sin(a)-np.sin(b1))-L
        h=np.where(valid,h,-np.inf)
        jj=int(np.argmax(h))
        if np.isfinite(h[jj]) and (best is None or h[jj]>best['exact_excess']):
            best=dict(exact_excess=float(h[jj]),start_angle=float(p[jj]),end_angle=float(p[jj]+row['drift']),
                      P0=A[jj].tolist(),P1=B[jj].tolist(),T0=W[jj].tolist(),T1=V[jj].tolist(),
                      e=e[jj].tolist(),endpoint_angles=[float(a[jj]),float(b1[jj])])
    return dict(**row,angles=count,offset=offset,chord=float(c[j]),relative_lower_if_exact_numbers=float((c[j]/L)**2-1),
                tolerance_chord_excess=float(c[j]-np.sqrt(1.+eta)*L),material=[float(p[j]),float(p[j]+row['drift'])],
                P0=A[j].tolist(),P1=B[j].tolist(),hard_unit_debit=float(max(ea,eb)),exact_turning=best)



def hard_geometry(F):
    # The actual circles, tangents and target are read at the same material labels.
    receipts=[];worst_chord=None;worst_turn=None
    peaks=[floatq(r[0]) for r in F.desc['return_speed_terms']]
    cuts=np.unique(np.r_[F.sample_knots,1.-np.asarray(peaks),np.linspace(float(JUNCTION),1.,33)])
    for order,count,off in [(6,65,.17),(10,98,.39)]:
        z,w=leggauss(order);half=np.diff(cuts)/2
        y=((cuts[:-1]+cuts[1:])[:,None]/2+half[:,None]*z).ravel();weights=(half[:,None]*w).ravel()
        M=F.reference(y);d,m=M['material_radius'],M['m']
        H=float(weights@(m/d));area=float(2.*np.pi*(weights@m))
        for k in (0.,.24,-.24,.48,-.48,.68,-.68):
            den=np.sqrt(d*d-k*k);length=float(weights@(m/den))
            row=dict(k=k,length=length,drift=float(weights@(m*k/(d*d*den))))
            rec=compare(F,row,count,off,.0705,1.e-6)
            rec.update(rule=order,radial_length=H,one_wing_area=area);receipts.append(rec)
            if worst_chord is None or rec['tolerance_chord_excess']>worst_chord['tolerance_chord_excess']:worst_chord=rec
            ev=rec['exact_turning']
            if ev is not None and (worst_turn is None or ev['exact_excess']>worst_turn['exact_excess']):worst_turn=ev
    return dict(readings=receipts,worst_chord=worst_chord,worst_turn=worst_turn,
                conditional_turn_radius=.0705,directed_quadrature=False,exact_shortness_separately_constructed=True)


def invariants(d):
    T=d.six[:,1:3];obs=d.grid;speed=np.linalg.norm(T[:,1],axis=1)
    proj=np.sum(T[:,0]*T[:,1],axis=1)/speed**2
    normal_tangent=T[:,0]-proj[:,None]*T[:,1]
    M=obs.L@obs.L.swapaxes(1,2);radius=np.sqrt(M[:,1,1])
    fixed_meridian=np.linalg.det(M)/M[:,1,1]
    radial=np.sum(normal_tangent**2,axis=1)/fixed_meridian
    cols=component_columns((d.h[1]-scaled(d.h[2],proj),),(2*normal_tangent/fixed_meridian[:,None],))
    nr,na=obs.shape
    average=sp.kron(sp.eye(nr,format='csr'),sp.csr_matrix(obs.angular_weights[None,:]),format='csr')
    arc=average@(speed/radius)
    circle=average@component_columns((d.h[2],),(T[:,1]/(speed*radius)[:,None],))
    return dict(radial=radial,arc=arc,radial_derivative=cols,circle_derivative=circle)


def solve(diffs,level,curvature_limit):
    values=[invariants(d) for d in diffs]
    J=sp.vstack([d.jac for d in diffs],format='csr')
    r=np.concatenate([d.rows(d.grid.B@d.grid.B.swapaxes(1,2)) for d in diffs])
    jrad=sp.vstack([v['radial_derivative'] for v in values])
    jc=sp.vstack([v['circle_derivative'] for v in values])
    rr=np.concatenate([v['radial']-1 for v in values]);rc=np.concatenate([v['arc']-1 for v in values])
    b=sp.vstack([d.physical_bending() for d in diffs]);bend=sp.block_diag((b,b,b),format='csr')
    curvature=[];kres=[]
    for d in diffs:
        for k in range(2):
            near=abs(d.curv[:,k])>level['curvature_warning']*curvature_limit
            if near.any():
                v=d.curv[near,k]/curvature_limit
                curvature.append(d.curv_row(k)[near]/curvature_limit)
                kres.append(np.sign(v)*np.maximum(abs(v)-level['curvature_target'],0.))
    kk=sp.vstack(curvature) if curvature else sp.csr_matrix((0,J.shape[1]))
    kr=np.concatenate(kres) if kres else np.array([])
    saved=[];candidates=[]
    # Every local polar frame is taken from the same current full mesh. The global
    # least-squares problem projects this exact target frame field onto actual gradients
    # of a single clamped, periodic Cartesian surface (plus measured curvature rows).
    tangent_rows=[];polar_rhs=[];polar_weights=[]
    for d in diffs:
        u,singular,vt=np.linalg.svd(d.grid.B,full_matrices=False)
        Q=u@vt;difference=Q-d.grid.B
        for q in range(2):
            tangent_rows.append(sp.block_diag((d.units[q],)*3,format='csr'))
            polar_rhs.append(difference[:,q,:].T.ravel())
            distance=np.max(abs(singular-1.),axis=1)
            polar_weights.append(np.tile(np.sqrt(1.+8.*(distance/max(float(distance.max()),1e-12))**2),3))
    H=sp.vstack(tangent_rows,format='csr');right=np.concatenate(polar_rhs);w=np.concatenate(polar_weights)
    pol=H.multiply(w[:,None]).tocsr()
    phi0=float(np.dot(w*right,w*right))
    for trade in level['polar_bending']:
        A=sp.vstack((pol,trade*bend,2.5*kk),format='csr')
        rhs=np.r_[w*right,np.zeros(bend.shape[0]),-2.5*kr]
        norm=np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel())
        inv=1./np.maximum(norm,level['column_floor'])
        z=lsmr(A.multiply(inv[None,:]).tocsr(),rhs,damp=level['ridge'],maxiter=level['lsmr_steps'],
               atol=level['linear_tol'],btol=level['linear_tol'])
        co=(z[0]*inv).reshape(3,-1).T
        if not np.isfinite(co).all():raise ArithmeticError('nonfinite global polar gradient projection')
        size=float(np.max(np.linalg.norm(co,axis=1)))
        if size>level['displacement']:co*=level['displacement']/size
        saved.append(dict(method='full polar gradient projection',bending=trade,iterations=int(z[2]),
                          unknowns=int(A.shape[1]),rows=int(A.shape[0]),residual=float(z[3])))
        for scale in level['fractions']:
            cc=scale*co
            actual=[finite_report(d,cc) for d in diffs]
            qgap=w*(H@cc.T.ravel()-right);major=float(np.dot(qgap,qgap))
            candidates.append((criteria(actual),cc,dict(method='full polar gradient projection',bending=trade,scale=scale,
                current_polar_potential=phi0,upper_trial_polar_potential=major),actual))
    for wj,wr,wc,wh in level['invariant_weights']:
        A=sp.vstack((wj*J,wr*jrad,wc*jc,wh*bend,2.5*kk),format='csr')
        rhs=-np.r_[wj*r,wr*rr,wc*rc,np.zeros(bend.shape[0]),2.5*kr]
        norm=np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel())
        inv=1./np.maximum(norm,level['column_floor'])
        q=lsmr(A.multiply(inv[None,:]).tocsr(),rhs,damp=level['ridge'],maxiter=level['lsmr_steps'],
               atol=level['linear_tol'],btol=level['linear_tol'])
        co=(q[0]*inv).reshape(3,-1).T
        if not np.isfinite(co).all():raise ArithmeticError('nonfinite spatial increment')
        size=float(np.max(np.linalg.norm(co,axis=1)))
        if size>level['displacement']:co*=level['displacement']/size
        saved.append(dict(weights=[wj,wr,wc,wh],status=int(q[1]),iterations=int(q[2]),linear_residual=float(q[3]),
                          unknowns=int(A.shape[1]),rows=int(A.shape[0]),curvature_rows=int(kk.shape[0])))
        for scale in level['fractions']:
            cc=scale*co
            actual=[finite_report(d,cc) for d in diffs]
            candidates.append((criteria(actual),cc,dict(weights=[wj,wr,wc,wh],scale=scale),actual))
    return values,saved,candidates


def score(S,nets,phases):return [Grid(S,z,phases) for z in nets]


def geometry_passes(z):
    return all(np.isfinite([r['max_violation'],r['max_seam']]).all() and r['max_violation']<=1e-7 and r['max_seam']<=1e-7 and not r['unidentified_vertex_coincidences'] for r in z)


def physical_summary(z):
    return [(r['max_violation'],r['max_seam'],r['unidentified_vertex_coincidences']) for r in z]


def run(cfg):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    b=PublicRun(cfg['seconds'],cfg['cache_mb'])
    st=dict(initial='actual zero-control R937 complete shell in raw coordinates',
            history=[],operators=[],trials=[],stages=[],continuous_certificate=False)
    save=lambda:put(out/'summary.json',st)
    try:
        desc=b.unit('whole folded flat return and curvature-limited upper metric',cfg['majorant'],lambda:make(cfg['majorant']))
        F=Curved(b,desc);st['fixed']=sha(raw(desc));st['material_descriptor']=desc
        print('frozen short tensor',st['fixed'],'K bound',desc['curvature_bound'],'bridge cells',desc['certificate_cells'],
              'radius at fold',floatq(desc['return_at_bridge']),'plateau',floatq(desc['bridge_plateau']),flush=True)
        st['hard_geometry']=hard_geometry(F)
        print('hard geometry',st['hard_geometry']['worst_chord'],st['hard_geometry']['worst_turn'],flush=True)
        seed=Shell(F,[],[]);S=seed
        save()
        partitions=set([0.,1.]);usage={}
        for j,lev in enumerate(cfg['levels']):
            partitions.update(lev['radial_knots']);partitions.update(np.linspace(0.,1.,lev['radial_intervals']+1))
            basis=Basis(sorted(partitions),lev['angular_modes'])
            nets=[schedule(b,lev,k,cfg,basis) for k in range(3)]
            angles=np.linspace(0.,np.pi,lev['phases']).tolist()
            nodes=np.unique(np.r_[basis.breaks,np.linspace(0.,1.,37),F.sample_knots,np.linspace(float(JUNCTION),1.,29)])
            for i in range(lev['iterations']):
                G=score(S,nets[:2],angles);before=[g.report() for g in G];old_geom=geometric(S,nets[:2],angles)
                print('center',j,i,[(r['eta'],r['location'],r['physical_at_worst']) for r in before],physical_summary(old_geom),flush=True)
                if not st['history'] and any(r['minimum']<=0. or np.max(np.linalg.eigvalsh(g.B@g.B.swapaxes(1,2))[:,-1])>1.0000001 for r,g in zip(before,G,strict=True)):
                    raise ArithmeticError('raw short candidate failed finite positive-metric upper check')
                if criteria(before)[0]<=lev['goal']:break
                best=None
                if usage.get(j,0)<lev['max_registration_steps']:
                    sources=[('current',S)]
                    for name,surface in sources:
                        choices=[]
                        for identity,blend,twist,normal in lev['registrations']:
                            try:
                                A=Registration(surface,nodes,lev['speed_modes'],lev['speed_angles'],
                                               cfg['speed_floor'],blend,twist,identity,normal)
                                ag=score(A,nets[:2],angles);a=[g.report() for g in ag]
                                rec=dict(kind='registration',source=name,identity_angle=identity,blend=blend,
                                         twist=twist,normalize=normal,knots=nodes.tolist(),fit=A.fit,training=a,
                                         preserves_selected_source_image=(normal==0.))
                                st['trials'].append(rec)
                                print('true global chart',j,i,name,identity,blend,twist,normal,criteria(a),
                                      A.fit['raw_schur_peak'],flush=True)
                                if improve(a,before):choices.append((criteria(a),A,rec,ag))
                            except FAIL as e:
                                st['trials'].append(dict(kind='invalid arclength candidate',source=name,reason=str(e)))
                        for _,A,rec,ag in sorted(choices,key=lambda t:t[0]):
                            geom=geometric(A,nets[:2],angles);rec['geometry']=geom
                            if geometry_passes(geom):
                                st['history'].append(dict(kind='registration',source=rec['source'],
                                    identity_angle=rec['identity_angle'],blend=rec['blend'],twist=rec['twist'],
                                    normalize=rec['normalize'],knots=nodes.tolist(),speed_modes=lev['speed_modes'],
                                    speed_angles=lev['speed_angles']))
                                S=A;G=ag;before=rec['training'];old_geom=geom;best='registration'
                                usage[j]=usage.get(j,0)+1
                                print('accepted full chart',j,i,criteria(before),rec['fit']['raw_schur_peak'],flush=True)
                                break
                        save()
                        if best is not None:break
                save()
                D=linear_system(G,S,basis);checks=jac_check(G,D,S,basis,cfg['directions'],cfg['signed_step'])
                if not np.isfinite(checks).all() or max(checks)>cfg['jac_tol']:
                    st['operators'].append(dict(level=j,it=i,signed=checks,reason='signed spatial Jacobian'));save();break
                K=1./max(p['radius'] for z in old_geom for p in z['phases'])
                vals,receipt,proposals=solve(D,lev,K)
                st['operators'].append(dict(level=j,it=i,signed=checks,systems=receipt,
                    radial_schur=[[float(v['radial'].min()),float(v['radial'].max())] for v in vals],
                    radius_ratios=[[float(v['arc'].min()),float(v['arc'].max())] for v in vals]))
                for _,c,params,predicted in sorted(proposals,key=lambda t:t[0]):
                    if not improve(predicted,before):continue
                    T=Surface(S,basis,c);actual=[g.report() for g in score(T,nets[:2],angles)]
                    geom=geometric(T,nets[:2],angles);ok=improve(actual,before) and geometry_passes(geom)
                    st['trials'].append(dict(kind='spatial',level=j,it=i,parameters=params,actual=actual,geometry=geom,passed=ok))
                    print('spatial',j,i,params,criteria(actual),physical_summary(geom),ok,flush=True)
                    if ok:
                        st['history'].append(dict(kind='Cartesian',partition=basis.name,coeff=c.tolist()))
                        S=T;best='Cartesian';break
                save()
                if best is None:break
            grids=[];geom=[]
            for k,n in enumerate(nets):
                ph=angles if k!=2 else np.linspace(0.,np.pi,2*lev['phases']+1).tolist()
                g=Grid(S,n,ph);grids.append(g.report());geom+=geometric(S,[n],ph)
                np.savez_compressed(out/('replayed-grids-%d-%d.npz'%(j,k)),y=g.y,alpha=g.p,
                    physical=g.actual@g.actual.swapaxes(1,2),target=g.L@g.L.swapaxes(1,2))
            st['stages'].append(dict(level=j,all_Gram=grids,all_physical=geom,holdout_used_to_select=False))
            st['meshes']=write_meshes(S,nets[2],angles,out,snapshot);save()
            print('holdout',j,[(v['eta'],v['location'],v['physical_at_worst']) for v in grids],flush=True)
        st['status']='finite schedule completed'
        st['holdout_finite_geometry_pass']=geometry_passes(st['stages'][-1]['all_physical'])
        st['all_time_same_metric_certified']=False
    except Budget as e:st['status']='public time budget at '+str(e)
    except FAIL as e:st['status']='unresolved '+str(e)
    finally:
        st['costs']=dict(b.work);st['calls']=dict(b.calls);save()
        print(st.get('status','unexpected termination'),len(st['history']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    run(json.loads(p.parse_args().config.read_bytes()))
