"""Compare and restore whole finite-amplitude registrations of the same physical polar world."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as maps
import r938_solve_for_a_whole_positive_angular_material_label_and_a_free_latitude_radius_in_two_exact_finite_amplitude_cones as cone
import r938_correct_a_whole_polar_material_foliation_and_certify_the_gauss_curvature_of_its_reciprocal_radius as fol
import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as stored


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator']
    begin=time.perf_counter_ns()
    def read(record):
        p=src/record['name']
        with p.open('rb') as f:
            if p.stat().st_size!=record['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=record['sha256']:
                raise ValueError('The addressed physical or radial archive changed')
        return np.load(p)
    def save_npz(name,**fields):
        p=out/name;np.savez_compressed(p,**fields)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    def emit(name,obj):print('POLAR_FULL_ANGLE_AND_RADIAL_FOLIATION',name,json.dumps(obj,allow_nan=False),flush=True)
    report=dict(candidates=[],held=[])
    def save():
        report['inner_ns']=time.perf_counter_ns()-begin
        p=out/'pending-summary.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')

    world,_,hard,*_=ring.previous.reconstruct(src,op)
    with read(op['continued_conformal_clock']) as z:
        base=stored.ConformalClock(world.selected,z['knots'],z['coefficients'])
        p,l,_,_=base.first(z['q'])
        if max(abs(p-z['P']).max(),abs(l-z['lapse']).max())>1e-10:raise ValueError('Original metric identity')
    with np.load(src/op['parent_world']['name']) as archive:cap=archive['parameters'][:3]
    metric=fol.Radius(base,base.knots)
    basis=maps.CoordinateBasis(op['new_label_knots'],op['cone_angular_modes'])
    nrad,nang=basis.count
    nz=len(metric.c);n=nang+nz
    sites=[];meta=[]
    for record in op['last_surfaces']:
        with read(record) as z:
            sites.append([z['material_six'],z['material_x_jet'],z['material_u_jet'],z['working_x'],z['working_u']])
            meta.append(dict(working_six=z['working_six'],normal=z['actual_normal'],
                             principal=z['principal_curvatures'],eigen=z['metric_eigenvalues'],horizontal=z['horizontal']))
    training=[];layouts=[]
    rng=np.random.default_rng(17281)
    for i,(W,Q,A,x,v) in enumerate(sites):
        q,a=Q[0],A[0]
        eu=np.max(abs(meta[i]['eigen']-1),axis=1)
        bins=np.clip((q*80).astype(int),0,79)*64+np.mod((a*64/(2*np.pi)).astype(int),64)
        order=np.argsort(-eu);cell=order[np.unique(bins[order],return_index=True)[1]]
        ids=np.unique(np.r_[cell,rng.choice(len(q),min(len(q),3200),replace=False),order[:400]])
        training.append((W[:,ids],q[ids],a[ids]))
        layouts.append((W,q,a))
    coeff,records=fol.select_radial(training,basis,base,op.get('cone_radial_steps',7))
    report['radial_directions']=records
    emit('radial_search',dict(work=[len(x[1]) for x in training],initial=records[0]['previous'] if records else None,
         accepted=[v['accepted'] for v in records],maximum_coefficient=float(abs(coeff).max())))
    rk=np.unique(np.r_[metric.rk,np.linspace(0,1,1701)])
    B=metric.carrier.basis
    curvature=cone.radial_curvature(base,rk,B(rk),B(rk,1),B(rk,2),nang,-1/.36**2,1/.36**2)
    quadrature,weight=np.polynomial.legendre.leggauss(12)
    cuts=np.unique(np.r_[metric.rk,np.linspace(0,1,321)])
    intervals=np.diff(cuts)/2
    qstar=((cuts[1:]+cuts[:-1])[:,None]/2+intervals[:,None]*quadrature).ravel()
    weights=(intervals[:,None]*weight).ravel();pstar,lstar,*_=base.first(qstar)
    modulus=(weights*lstar/pstar)@B(qstar);equality=np.r_[np.zeros(nang),modulus]
    actual_area_ref=float(2*np.pi*np.sum(weights*lstar*pstar))
    def assemble(stations,rad):
        forms=[]
        for W,q,a in stations:
            w=fol.radial_map(q,a,basis,rad)
            forms.append(cone.assemble(W,w,a,base,basis,B))
        return forms
    def measure(forms,c):
        v=[cone.read(f,c) for f in forms]
        return v,max(t['gram'] if t['orientation'] else 1e6 for t in v)
    zero=np.zeros(n)
    initial=assemble(layouts,np.zeros(nrad))
    old,start_score=measure(initial,zero)
    max_identity=max(abs(old[i]['gram']-abs(meta[i]['eigen']-1).max()) for i in range(len(old)))
    if max_identity>2e-8:raise ValueError('The cone and the inherited material Gram matrices disagree')
    report['initial']=old;best=(start_score,np.zeros(nrad),zero,None)
    emit('initial',dict(held=old,independent_identity=max_identity,modulus=float(np.sum(weights*lstar/pstar)),
                        area=actual_area_ref,shape_and_angle_sizes=[nrad,nang,nz]))
    save()
    for factor in op.get('cone_foliation_amplitudes',[0.,.45,1.]):
        rad=factor*coeff;working=cone.join(assemble(training,rad));held=initial if factor==0 else assemble(layouts,rad)
        fullfloor=max(float(abs(1/f['s2']-1).max()) for f in held)
        for free in (False,True):
            current=zero.copy();_,old_error=measure(held,current)
            workfloor=float(abs(1/working['s2']-1).max())
            banks=np.r_[np.full(nang,.12),np.full(nz,.11 if free else 1e-12)]
            for step in range(op.get('cone_tolerances',4)):
                current_read,threshold=measure(held,current)
                eps=max(workfloor+2e-6,min(old_error-.00004,fullfloor+.48*(threshold-fullfloor)))
                if eps<=0 or eps>=1 or eps>=threshold-2e-5:break
                candidate,res=cone.fit(working,eps,banks,equality,curvature,start=current,
                                     rounds=op.get('cone_exchanges',20),cuts=38)
                if not free:candidate[nang:]=0.
                chosen=None;tickets=[]
                for amp in (1.,.72,.43,.22,.08):
                    y=current+amp*(candidate-current)
                    radial_lower,angle_lower=fol.bounds_on_orientation(basis,rad,y[:nang])
                    if min(radial_lower,angle_lower)<=.15:continue
                    results,grade=measure(held,y)
                    if any(not t['orientation'] for t in results):continue
                    k=cone.curvature_read(curvature,y)
                    d=1+B(qstar)@y[nang:]
                    area=float(2*np.pi*np.sum(weights*lstar*pstar/d))
                    tickets.append(dict(amplitude=amp,gram=grade,gauss=k,radial_derivative_lower=radial_lower,
                                        angle_derivative_lower=angle_lower,quadrature_area=area))
                    if grade>=threshold-1e-6 or max(abs(k[0]),abs(k[1]))>=1/.36**2:continue
                    if chosen is None or grade<chosen[0]:chosen=(grade,y,results)
                report['candidates'].append(dict(foliation=factor,radius_free=free,step=step,target=eps,working=res,
                                         full_lapse_obstruction=fullfloor,amplitudes=tickets))
                if chosen is None:break
                newscore,current,results=chosen
                if newscore<best[0]-1e-6:
                    certificate=None
                    if abs(current[nang:]).max()>1e-11:
                        metric.c[:]=current[nang:]
                        certificate=metric.certificate(cap,op.get('conformal_proof_depth',3))
                        report['candidates'][-1]['target_certificate']=certificate
                        if not certificate['inside_curvature'] or certificate['latitude']['excluded']:continue
                    best=(newscore,rad.copy(),current.copy(),certificate)
                if res['status']!='sampled_feasible' and newscore>threshold-.00005:break
            emit('candidate',dict(foliation=factor,radius_free=free,lapse_floor=fullfloor,
                 last=[(v['step'],v['target'],v['working']['status'],min((a['gram'] for a in v['amplitudes']),default=None))
                       for v in report['candidates'] if v['foliation']==factor and v['radius_free']==free],
                 best=best[0]))
            save()
    _,rad,allcoef,certificate=best;theta=allcoef[:nang];metric.c[:]=allcoef[nang:]
    d=1+B(qstar)@metric.c;P,L,_,_=metric.first(qstar)
    definition=save_npz('complete-positive-angular-and-reciprocal-radius-registration.npz',
          radial_knots=basis.knots,angular_modes=op['cone_angular_modes'],radial_coefficients=rad,
          angular_coefficients=theta,radius_knots=metric.carrier.knots,reciprocal_coefficients=metric.c,
          previous_metric=op['continued_conformal_clock']['sha256'],previous_layouts=[r['sha256'] for r in op['last_surfaces']])
    report['definition']=definition;report['target_certificate']=certificate
    report['radial_results']=dict(lower_derivatives=fol.bounds_on_orientation(basis,rad,theta),
            target_modulus=float(np.sum(weights*L/P)),target_area=float(2*np.pi*np.sum(weights*L*P)),
            modulus_change=float(modulus@metric.c),radial_move=float(abs(rad).max()),
            angular_move=float(abs(theta).max()),target_move=float(abs(metric.c).max()))
    for index,(W,Q,A,x,u) in enumerate(sites):
        q,a=Q[0],A[0]
        R=fol.radial_map(q,a,basis,rad)
        _,aid=fol.identity(q,a)
        phi=np.empty_like(aid)
        for start in range(0,len(q),384):
            i=slice(start,min(len(q),start+384))
            phi[:,i]=basis.design(R[0,i],a[i],1)@theta
        phi+=aid
        PHI=maps.compose(phi,R,aid)
        Z,j=ring.shared.material_jets(W,R,PHI)
        readback,(_,ev,_)=maps.metric_read(Z,metric,R[0]);newQ=maps.compose(R,Q,A);newA=maps.compose(PHI,Q,A)
        cone_read=cone.read(cone.assemble(W,R,a,base,basis,B),allcoef)
        if abs(cone_read['gram']-readback['gram'])>2e-8:raise ArithmeticError('Finite cone and actual six-jet re-registration differ')
        opposite=np.array([1.,1.,-1.]);cloud=Z[0]
        maxradius=float(np.linalg.norm(cloud,axis=1).max())
        Wrec=np.stack([maps.compose(Z[:,:,j0],newQ,newA) for j0 in range(3)],axis=2)
        errors=np.max(np.abs(Wrec-meta[index]['working_six']),axis=(1,2))
        if errors[0]>5e-9:raise ArithmeticError('Spatial source moved under purely material registration')
        obj=save_npz('fully-relabelled-polar-annulus-'+str(index)+'.npz',material_six=Z,working_six=meta[index]['working_six'],
                    working_x=x,working_u=u,material_x_jet=newQ,material_u_jet=newA,actual_normal=meta[index]['normal'],
                    principal_curvatures=meta[index]['principal'],metric_eigenvalues=ev,horizontal=meta[index]['horizontal'],
                    definition=definition['sha256'])
        v=dict(actual=readback,cone=cone_read,inherited_xyz_six_differences=errors.tolist(),object=obj,
               min_jacobian=float(np.min(j)),true_position_change=float(errors[0]),
               physical_label_moves=[float(abs(newQ[0]-q).max()),float(abs(newA[0]-a).max())],
               maximum_sampled_radius=maxradius,maximum_curvature=float(abs(meta[index]['principal']).max()))
        report['held'].append(v);emit('held',v);save()
    emit('complete',dict(held=report['held'],definition=definition,radial_results=report['radial_results'],
                         inner_ns=report['inner_ns']))

if __name__=='__main__':main()
