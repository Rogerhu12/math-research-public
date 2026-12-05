"""Improve a full polar immersion on its selected metric by changing its physical jets and two positive labels."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from scipy.sparse import csr_matrix,eye,hstack,vstack

import r938_change_the_first_and_second_cartesian_jets_at_actual_principal_stretch_bend_and_ball_witnesses_of_the_complete_polar_surface as patches
import r938_compose_two_positive_polar_material_coordinates_and_differentiate_both_complete_stretches_under_a_world_jet_change as labels
import r938_correct_a_whole_polar_material_foliation_and_certify_the_gauss_curvature_of_its_reciprocal_radius as fol
import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as stored
import r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims as forms
from r938_change_the_first_and_second_cartesian_jets_at_actual_principal_stretch_bend_and_ball_witnesses_of_the_complete_polar_surface import maps,ring
import r938_measure_the_signed_gauss_area_in_intrinsic_capacity_coordinates_and_differentiate_its_complete_shape_and_trial_fields as gauss
import r938_select_one_complete_positive_reference_for_the_physical_capacity_curvature_fields_while_preserving_both_hard_openings_and_the_full_material_strain_bounds as radialfit
import r938_measure_the_entire_intrinsic_metric_defect_from_one_capacity_potential_and_project_the_signed_gauss_density_onto_radial_functions as one


def load_npz(src,record):
    f=src/record.get('local_name',record['name'])
    with f.open('rb') as stream:
        if f.stat().st_size!=record['bytes'] or hashlib.file_digest(stream,'sha256').hexdigest()!=record['sha256']:
            raise ValueError('Input mismatch '+str(f))
    return np.load(f,allow_pickle=False)


def registered_density(clock):
    """A finite interpolation of K_* P_*² in normalized conformal latitude of this stored reference."""
    mesh=np.unique(np.r_[np.linspace(0.,1.,1537),clock.rk])
    q=mesh[(mesh>=0.)&(mesh<=1.)];left,right=q[:-1],q[1:]
    def integral(left,right,k):
        t,w=np.polynomial.legendre.leggauss(k)
        x=(left[:,None]*(1-t)+right[:,None]*(1+t))/2
        P,lam,*_=clock.first(x.ravel())
        return (right-left)*((lam/P).reshape(x.shape)@w)/2
    cells=integral(left,right,6)
    t=np.r_[0.,np.cumsum(cells)];total=float(t[-1])
    v=t/total
    P=clock.first(q)[0];kp=clock.curvature(q)*P**2
    interp=PchipInterpolator(v,kp)
    d=interp.derivative()
    def density(v):
        u=np.clip(v,0.,1.)
        return interp(u)+(v-u)*d(u),d(u)
    mid=.5*(left+right);Pmid=clock.first(mid)[0]
    exact=clock.curvature(mid)*Pmid**2
    direct=(t[:-1]+integral(left,mid,6))/total
    report=dict(conformal_length=total,target_modulus_order_difference=abs(total-float(integral(left,right,9).sum())),
                target_density_midpoint_error=float(abs(interp(direct)-exact).max()),
                knot_count=len(q))
    return (total,density,(1.,1.)),report,dict(source_radius=q,normalized_conformal_radius=v,
                                             curvature_times_squared_radius=kp)


def restore_harmonic_fields(form,W,archive):
    """Recover the archived trace forms and both trial fields; solve only the selected two shape rays."""
    from scipy.linalg import cho_factor,cho_solve
    compact='physical_weights' not in archive
    if compact and not all(key in archive for key in ('upper','lower','weights','capacity','angle','signed_gauss_weights')):
        raise ValueError('Incomplete archived principal-stage response')
    if 'working_indices' in archive and not np.array_equal(form.ids,archive['working_indices']):
        raise ValueError('The stored response has different physical quadrature indices')
    tangent=W[1:3].transpose(1,0,2)
    gram=tangent@tangent.transpose(0,2,1);inv=np.linalg.inv(gram)
    measure=form.mass*np.sqrt(np.linalg.det(gram))
    mass_error=float(np.max(np.abs(measure-archive['weights' if compact else 'physical_weights'])))
    if mass_error>1e-10:raise ValueError('The physical quadrature of the saved two trial fields changed')
    high=archive['upper'];low=archive['lower']
    cap=archive['capacity' if compact else 'capacity_trial'];angle=archive['angle' if compact else 'free_degree_one_angle']
    if compact:
        gauss_error=float(np.max(np.abs(gauss.geometry(W,form.mass)['gauss_weights']-archive['signed_gauss_weights'])))
        if gauss_error>1e-9:raise ValueError('The current curvature quadrature differs from its archived field')
    # The constant-boundary-difference stream has flux 2*pi; its lower energy equals (2*pi)^2/E_angle.
    free_energy=float(archive['free_angle_energy']) if 'free_angle_energy' in archive else (2*np.pi)**2/low[0,0]
    basic=dict(high=high,low=low)
    rotation=form.strongest_rotation(basic);ratio,_,S,v=rotation
    Gx,Gu=form.G
    A=inv*measure[:,None,None]
    H=Gx.T@(A[:,0,0,None]*Gx+A[:,0,1,None]*Gu)+Gu.T@(A[:,1,0,None]*Gx+A[:,1,1,None]*Gu)
    H=(H+H.T)/2
    fact=cho_factor(H[np.ix_(form.ii,form.ii)],lower=True)
    free=form.full[:-1]
    degree=cho_factor(H[np.ix_(free,free)],lower=True)
    cv=np.linalg.lstsq(form.capacity_basis,cap-form.capacity_lift,rcond=None)[0]
    ca=np.linalg.lstsq(form.degree_basis[:,free],angle-form.working_angle,rcond=None)[0]
    cap_grad=np.stack((1+Gx[:,form.ii]@cv,Gu[:,form.ii]@cv),axis=1)
    angle_grad=np.stack((Gx[:,free]@ca,1+Gu[:,free]@ca),axis=1)
    lift=np.stack([v0@(S@v) for v0 in form.lift],axis=1)
    rhs=sum(G[:,form.ii].T@(A[:,i,0]*lift[:,0]+A[:,i,1]*lift[:,1]) for i,G in enumerate(form.G))
    hc=cho_solve(fact,-rhs)
    gradH=lift+np.stack([G[:,form.ii]@hc for G in form.G],axis=1)
    dc=cho_solve(cho_factor(H[np.ix_(form.full,form.full)],lower=True),form.B[form.full]@v)
    gradL=np.stack([G[:,form.full]@dc for G in form.G],axis=1)
    energy=lambda p:float(np.einsum('ni,nij,nj->',p,A,p))
    defects=[abs(energy(gradL)-v@low@v),abs(energy(gradH)-(S@v)@high@(S@v)),
             abs(energy(cap_grad)-high[0,0]),abs(energy(angle_grad)-free_energy),
             float(np.max(np.abs(form.capacity_lift+form.capacity_basis@cv-cap))),
             float(np.max(np.abs(form.working_angle+form.degree_basis[:,free]@ca-angle)))]
    if max(defects)>5e-7:raise ValueError(('The old trial fields or selected boundary gradients changed',defects))
    sol=dict(high=high,low=low,capacity_trial=cap,angle=angle,measure=measure,tangent=tangent,inverse=inv,
             angle_grad=angle_grad,angle_energy=free_energy,stiffness_factor=fact,
             degree_free=degree,gradient_high=cap_grad[:,:,None],archived_rays=(gradL,gradH))
    audit=dict(physical_weight_difference=mass_error,selected_ray_and_trial_value_differences=defects,
               restored_response_dimension=len(high),new_primal_and_stream_shape_rays=1)
    return sol,rotation,audit


def curvature_load_centers(layouts,forms,reference,hard_end,counts,radii,saved=None):
    """Select second-jet directions from the *prescribed* signed curvature residual of the actual world.
    At an isolated center, a normal quadratic changes K in proportion to the other principal curvature.
    """
    import r938_measure_the_signed_gauss_area_in_intrinsic_capacity_coordinates_and_differentiate_its_complete_shape_and_trial_fields as gauss
    import r938_measure_the_entire_intrinsic_metric_defect_from_one_capacity_potential_and_project_the_signed_gauss_density_onto_radial_functions as one
    pool=[];energies=[];ready=[]
    for i,(st,form) in enumerate(zip(layouts,forms)):
        Z,Q,A=st[:3];ids=form.ids;W=Z[:,ids]
        physical=np.stack([maps.compose(W[:,:,k],Q[:,ids],A[:,ids]) for k in range(3)],axis=2)
        audit=None
        if saved is None:
            sol=form.solve(physical);rotation=form.strongest_rotation(sol)
        else:
            sol,rotation,audit=restore_harmonic_fields(form,physical,saved[i])
        geo=gauss.geometry(physical,form.mass)
        info,state=one.measure(sol,geo,reference=reference)
        info['unconstrained_radial_variance']=one.measure(sol,geo)[0]['signed_square_residual']
        ready.append((sol,rotation,geo,gauss.moments(geo,sol['capacity_trial'],sol['angle']),info,state))
        free=(Q[0,ids]>hard_end+.003)&(Q[0,ids]<.996)&(W[0,:,2]>.502)
        N,k,dirs=patches.geometry(W)
        other=np.argmax(abs(k),axis=1);weak=1-other
        score=abs(state['delta']*k[np.arange(len(ids)),other])
        mass=sol['measure']*state['b']*state['delta']**2
        hot=np.flatnonzero(free)
        for i in (hot[np.argsort(score[hot])[-min(950,len(hot)):]] if counts else []):
            pool.append((float(score[i]),W[0,i],dirs[i,weak[i]],N[i]))
        energies.append(dict(restored_response=audit,free_fraction=float(mass[free].sum()/max(float(mass.sum()),1e-16)),
                             maximum_local_weight=float(score.max()),minimum_squared_speed=info['minimum_squared_speed']))
    R=np.array([np.diag((i,j,1.)) for i in (-1.,1.) for j in (-1.,1.)])
    ctr=[];axis=[];normal=[];size=[]
    for score,C,v,n in sorted(pool,key=lambda item:-item[0]):
        width=radii[len(ctr)%len(radii)]
        if ctr and np.min(np.linalg.norm(np.array(ctr)[:,None,:]-(R@C)[None,:,:],axis=2))<.64*width:continue
        ctr.append(C);axis.append(v);normal.append(n);size.append(width)
        if len(ctr)>=counts:break
    return dict(centers=np.array(ctr).reshape(-1,3),vectors=np.array(axis).reshape(-1,3),
                directions=np.array(normal).reshape(-1,3),radii=np.array(size),
                orders=np.full(len(ctr),2,int),groups=np.full(len(ctr),6,int)),energies,ready


class Layout:
    def __init__(self,st,definition,basis,clock,hard,r,hard_end,boundary,reference):
        self.Z,self.Q,self.A,self.x,self.u=st
        self.q,self.a=self.Q[0],self.A[0]
        self.hard=hard;self.r=r;self.clock=clock;self.basis=basis;self.boundary=boundary;self.reference=reference
        self.bank=patches.CartesianBank(self.Z,self.q,hard_end,definition)
        if 'normal_knots' in definition:
            from r939_decompose_the_full_polar_strain_and_move_the_surface_by_a_smooth_normal_field_and_two_material_coordinates import NormalBank,JointBank
            self.bank=JointBank(self.bank,NormalBank(self.Z,self.q,self.a,hard_end,definition))
        self.read_poisson='poisson_knots' in definition
        if self.read_poisson:
            global spatial_hopf
            import r939_read_the_full_material_hopf_differential_and_its_tangential_poisson_source_in_the_fixed_polar_reference as spatial_hopf
            from r939_decompose_the_full_polar_strain_and_move_the_surface_by_a_smooth_normal_field_and_two_material_coordinates import JointBank
            from r939_correct_the_actual_cartesian_conductivity_residual_by_a_smooth_poisson_field_on_both_registered_material_layouts import PoissonBank
            self.bank=JointBank(self.bank,PoissonBank(self.Z,self.q,self.a,hard_end,definition))
        self.nb=self.bank.size;self.n=self.nb+basis.size

    def read(self,coef):
        W=self.bank.apply(coef[:self.nb])
        chart=labels.Coordinates(self.basis,coef[self.nb:])
        Q,A=chart.jets(self.q,self.a)
        Z,j=ring.shared.material_jets(W,Q,A)
        g,(fr,e,V)=maps.metric_read(Z,self.clock,Q[0])
        k,N=ring.physical.curvature(W)
        radius=np.linalg.norm(W[0],axis=1)
        hardmax=float(np.linalg.norm(self.hard[0],axis=1).max())
        rid=int(radius.argmax());rr=max(self.r,hardmax/5,radius[rid]/5)
        hits=ring.contacts(W,N,self.hard,rr,92)
        horiz=np.einsum('ij,ij->i',W[0,:,:2],N[:,:2])-rr*np.sum(N[:,:2]**2,axis=1)
        values=[np.max(abs(np.log(e)),axis=1),np.max(abs(k),axis=1)*rr-1,-horiz/rr,radius/1.85-1]
        peaks=np.array([values[0].max(),values[1].max(),hits[0]['depth'].max()/rr,hits[1]['depth'].max()/rr,
                        values[2].max(),values[3].max()])
        gram=fr@fr.transpose(0,2,1)
        radial_error=abs(np.linalg.det(gram)/gram[:,1,1]-1)
        corr=abs(gram[:,0,1])/np.sqrt(gram[:,0,0]*gram[:,1,1])
        iy=int(radial_error.argmax());ic=int(corr.argmax())
        rec=dict(angular_free_radial_lower=float(radial_error[iy]),radial_obstruction_site=[float(Q[0,iy]),float(A[0,iy])],
                 both_radial_metric_factors_free_lower=float(corr[ic]),fixed_labels_shear_site=[float(Q[0,ic]),float(A[0,ic])],
                 gram=g['gram'],eigen=[g['min_eigen'],g['max_eigen']],curvature=float(abs(k).max()),
                curvature_site=[float(Q[0,values[1].argmax()]),float(A[0,values[1].argmax()])],
                balls=[float(h['depth'].max()) for h in hits],minimum_horizontal=float(horiz.min()),
                radius=float(radius[rid]),sampled_diameter=10*max(hardmax/5,radius[rid]/5),tested_radius=rr,
                minimum_new_jacobian=float(j.min()),sampled_points=len(self.q),
                move=float(np.linalg.norm(W[0]-self.Z[0],axis=1).max()),
                radial_move=float(abs(Q[0]-self.q).max()),angle_move=float(abs(A[0]-self.a).max()))
        if self.read_poisson:
            sampled=spatial_hopf.data(Z,Q[0],self.clock)
            diagnostic=spatial_hopf.summary(sampled)
            diagnostic['eigenvalue_identity_error']=float(abs(sampled['relative_eigenvalues']-e).max())
            if diagnostic['eigenvalue_identity_error']>1e-7:raise ArithmeticError('Hopf/Gram frame mismatch')
            rec['hopf']=diagnostic
        return dict(W=W,Q=Q,A=A,Z=Z,N=N,k=k,e=e,horizontal=horiz,hits=hits,values=values,rid=rid,
                    rec=rec,peak=peaks)

    def boundary_read(self,out,with_row=False):
        form=self.boundary;ids=form.ids
        W=out['W'][:,ids];Q=self.Q[:,ids];A=self.A[:,ids]
        if '_energy' not in out:
            physical=np.stack([maps.compose(W[:,:,j],Q,A) for j in range(3)],axis=2)
            sol=form.solve(physical);rot=form.strongest_rotation(sol)
            geo=gauss.geometry(physical,form.mass)
            moments=gauss.moments(geo,sol['capacity_trial'],sol['angle'])
            radial_free,_=one.measure(sol,geo)
            one_info,one_data=one.measure(sol,geo,reference=self.reference)
            one_info['unconstrained_radial_variance']=radial_free['signed_square_residual']
            out['_energy']=(sol,rot,geo,moments,one_info,one_data)
        sol,(ratio,phase,S,f),geo,moments,one_info,one_data=out['_energy']
        value=float((ratio-1)/(ratio+1))
        out['rec']['two_boundary_epsilon']=value
        out['rec']['physical_quadrature_area']=float(sol['measure'].sum())
        leading=max(moments['moments'],key=lambda z:z['amplitude'])
        out['peak']=np.r_[out['peak'][:6],value,leading['amplitude'],np.log1p(one_data['R'])]
        out['rec']['one_capacity_variance']=one_info['signed_square_residual']
        out['rec']['unconstrained_radial_variance']=one_info['unconstrained_radial_variance']
        out['rec']['conditional_fixed_log_gram']=one_info['conditional_log_gram_upper']
        out['rec']['one_capacity_minimum_speed_squared']=one_info['minimum_squared_speed']
        out['rec']['signed_gauss_area']=moments['signed_total']
        out['rec']['leading_intrinsic_gauss_moment']=leading
        if not with_row:return
        def stress(grad):
            a=np.einsum('nij,nj->ni',sol['inverse'],grad)
            ray=np.einsum('ni,nic->nc',a,sol['tangent'])
            energy=np.sum(a*grad,axis=1)
            return (energy[:,None,None]*(sol['inverse']@sol['tangent'])-2*a[:,:,None]*ray[:,None,:])*sol['measure'][:,None,None]
        if 'archived_rays' in sol:
            low_ray,high_ray=sol['archived_rays']
        else:
            low_ray,high_ray=sol['gradient_low']@f,sol['gradient_high']@(S@f)
        source=-2*(stress(low_ray)+ratio*stress(high_ray))/(1+ratio)**2
        active=gauss.trial_stresses(form,sol,geo,leading['mode'],leading['profile'])
        phase_vector=np.asarray(leading['cosine_sine'])/max(leading['amplitude'],1e-15)
        signed=0.;weak=0.
        for coef,(v,direct,by_parts) in zip(phase_vector,active):
            signed+=coef*direct;weak+=coef*by_parts
        scalar=one.linear(form,sol,geo,one_data)/(1+one_data['R'])
        row=np.zeros(self.n);gauss_row=np.zeros(self.n);weak_row=np.zeros(self.n);scalar_row=np.zeros(self.n)
        for i in range(0,len(ids),180):
            sl=slice(i,i+180);D=self.bank.directions_at(ids[sl])
            dW=np.stack([D[1]*Q[k,sl,None,None]+D[2]*A[k,sl,None,None] for k in (1,2)],axis=1)
            row[:self.nb]+=np.einsum('nic,nicm->m',source[sl],dW)
            weak_row[:self.nb]+=np.einsum('nic,nicm->m',weak[sl],dW)
            gauss_row[:self.nb]+=np.einsum('nic,nicm->m',signed[sl,:2],dW)
            scalar_row[:self.nb]+=np.einsum('nic,nicm->m',scalar[sl,:2],dW)
            for j,k,at in ((1,1,3),(1,2,4),(2,2,5)):
                hess=(D[1]*Q[at,sl,None,None]+D[2]*A[at,sl,None,None]+
                      D[3]*(Q[j,sl]*Q[k,sl])[:,None,None]+D[5]*(A[j,sl]*A[k,sl])[:,None,None]+
                      D[4]*(Q[j,sl]*A[k,sl]+Q[k,sl]*A[j,sl])[:,None,None])
                gauss_row[:self.nb]+=np.einsum('nc,ncm->m',signed[sl,at-1],hess)
                scalar_row[:self.nb]+=np.einsum('nc,ncm->m',scalar[sl,at-1],hess)
        out['obstruction_row']=(6,np.array([value]),row[None])
        out['gauss_row']=(7,np.array([leading['amplitude']]),gauss_row[None])
        out['scalar_row']=(8,np.array([np.log1p(one_data['R'])]),scalar_row[None])
        out['weak_gauss_row']=weak_row;out['phase']=phase
        return sol,S,f,row

    def rows(self,c,out):
        W=out['W'];rr=out['rec']['tested_radius'];dr=np.zeros(self.n)
        if rr>self.r and rr*5<=out['rec']['radius']+1e-12:
            ii=np.array([out['rid']]);t=W[0,ii[0]]
            dr[:self.nb]=t@self.bank.directions_at(ii)[0,0]/(5*np.linalg.norm(t))
        groups=[];ids=[]
        for vals in out['values']:
            ids.extend(ring.diverse(vals,W,80));ids.extend(np.argsort(vals)[-30:])
        ids=np.unique(ids);chart=labels.Coordinates(self.basis,c[self.nb:])
        pad=lambda a:np.pad(a,((0,0),(0,self.n-self.nb)))
        for sample in np.array_split(ids,max(1,int(np.ceil(len(ids)/96)))):
            w=W[:,sample];D=self.bank.directions_at(sample)
            Q,A,dQ,dA=chart.jets(self.q[sample],self.a[sample],True)
            for value,grad in labels.gram_rows(out['Z'][:,sample],self.clock,Q,A,dQ,dA,D):
                for sg in (-1.,1.):groups.append((0,sg*value,sg*grad))
            k,N,dk,dN=ring.physical.curvature(w,D)
            for j in range(2):
                for sg in (-1.,1.):
                    groups.append((1,sg*rr*k[:,j]-1,sg*rr*pad(dk[:,j])+sg*k[:,j,None]*dr))
            X=w[0];h0=np.einsum('ni,ni->n',X[:,:2],N[:,:2])
            dh=np.einsum('ni,nij->nj',N[:,:2],D[0,:,:2])+np.einsum('ni,nij->nj',X[:,:2]-2*rr*N[:,:2],dN[:,:2])
            groups.append((4,-out['horizontal'][sample]/rr,-pad(dh)/rr+h0[:,None]*dr/rr**2))
            radius=np.linalg.norm(X,axis=1)
            groups.append((5,radius/1.85-1,pad(np.einsum('ni,nij->nj',X,D[0]))/radius[:,None]/1.85))
        for k,hs in enumerate(out['hits']):
            n=len(self.q);base=hs['base']
            allids=np.unique(np.r_[hs['i']%base,hs['j']%base]);active=allids[allids<n]
            if len(active)==0:continue
            D=self.bank.directions_at(active);_,_,_,dn=ring.physical.curvature(W[:,active],D)
            h=dict(hs)
            for key in ('i','j'):
                x=hs[key]%base
                h[key]=np.where(x<n,np.searchsorted(active,x),len(active))+(hs[key]>=base)*(len(active)+1)
            h['base']=len(active)+1
            N=np.vstack((out['N'],self.hard[1]))[hs['i']%base]*np.where((hs['i']>=base)[:,None],[1.,1.,-1.],1.)
            radial=1-hs['sign']*np.einsum('ni,ni->n',N,hs['ray'])-hs['depth']/rr
            derivative=pad(ring.hit_columns(h,D,dn,rr))/rr+radial[:,None]*dr/rr
            groups.append((2+k,hs['depth']/rr,derivative))
        groups.extend((out['obstruction_row'],out['gauss_row'],out['scalar_row']))
        return groups

    def saved(self,out):
        W,Q,A=out['W'],out['Q'],out['A']
        work=np.stack([maps.compose(W[:,:,j],self.Q,self.A) for j in range(3)],axis=2)
        q=maps.compose(Q,self.Q,self.A);a=maps.compose(A,self.Q,self.A)
        return dict(material_six=out['Z'],working_six=work,material_x_jet=q,material_u_jet=a,working_x=self.x,
                    working_u=self.u,actual_normal=out['N'],principal_curvatures=out['k'],
                    metric_eigenvalues=out['e'],horizontal=out['horizontal'])


def finite_shape_blocks(model,state,cap=45):
    """Convex finite-step bounds on true bends and on both signs of each selected spatial chord."""
    W=state['W'];rr=state['rec']['tested_radius'];N=state['N']
    values=state['values'][1]
    ids=np.unique(np.r_[ring.diverse(values,W,cap),np.argsort(values)[-cap:]])
    D=model.bank.directions_at(ids)
    angles=np.array([0.,np.pi/4,np.pi/2])
    bends=finite.Bends(W[:,ids],rr,angles)
    acc=[];lin=[]
    for col in range(model.nb):
        a,d=bends.column(D[:,:,:,col]);acc.append(a);lin.append(d)
    limit=max(1.,1.+state['peak'][1])+.0009
    blocks=[(bends.base,np.stack(acc,axis=-1),np.full(len(bends.base),limit),limit*np.stack(lin,axis=-1),'curvature')]
    # A fixed hard source uses any orthonormal basis of its actual measured tangent plane.
    pairs=np.concatenate([np.column_stack((hs['i'],hs['j'])) for hs in state['hits']])
    base=len(model.q)+len(model.hard[0]);unique=np.unique(pairs%base)
    free=unique[unique<len(model.q)];hard=unique[unique>=len(model.q)]-len(model.q)
    Z=np.zeros((6,len(unique),3));delta=np.zeros((*Z.shape,model.nb))
    Z[:,:len(free)]=W[:,free];delta[:,:len(free)]=model.bank.directions_at(free)
    if len(hard):
        zh=Z[:,len(free):];zh[0]=model.hard[0][hard];nh=model.hard[1][hard]
        axis=np.eye(3)[np.argmin(np.abs(nh),axis=1)]
        e=np.cross(nh,axis);e/=np.linalg.norm(e,axis=1)[:,None]
        zh[1]=e;zh[2]=np.cross(e,nh)
    ix=np.searchsorted(unique,pairs%base)
    signs=np.ones((*ix.shape,3));signs[:,:,2]=np.where(pairs>=base,-1.,1.)
    chord=finite.Chords(Z,ix,signs,rr)
    acc=[];lin=[]
    for col in range(model.nb):
        a,d=chord.column(delta[:,:,:,col]);acc.append(a);lin.append(d)
    depth=min(.99,max(0.,float(max(state['peak'][2:4])))+.0004)
    # For both signs, depth/r <= d iff 2r |N.chord| <= |chord|^2 + (2d-d²)r².
    rhs=np.maximum(1+(2*depth-depth*depth)*rr**2*chord.inv,np.linalg.norm(chord.base,axis=1)+1e-9)
    blocks.append((chord.base,np.stack(acc,axis=-1),rhs,np.stack(lin,axis=-1),'balls'))
    return blocks


def separate_binary_forms(A,D,L,dL,x):
    """Separate every tangent ray at each selected site using its degree-two trigonometric determinant."""
    cols=D.shape[-1]
    A=A.reshape(-1,3,3);D=D.reshape(-1,3,3,cols)
    L=L.reshape(-1,3);dL=dL.reshape(-1,3,cols)
    vec=A+np.einsum('nijk,k->nij',D,x)
    rhs=L+dL@x
    V=np.concatenate((rhs[:,:,None],vec),axis=2)
    mean=(V[:,0]+V[:,2])/2
    cos=(V[:,0]-V[:,2])/2
    sin=V[:,1]-mean
    signature=np.array([1.,-1.,-1.,-1.])
    product=lambda a,b:np.einsum('ni,i,ni->n',a,signature,b)
    p=product(mean,cos);q=product(mean,sin)
    d=product(sin,sin)-product(cos,cos);e=product(cos,sin)
    poly=np.column_stack((e-q,-2*(p+d),-6*e,2*(d-p),q+e))
    selected=[]
    for i,pol in enumerate(poly):
        # Include pi, the missing tangent-half-angle endpoint, and the minimum of the affine right side.
        theta=np.r_[np.arange(12)*np.pi/6,np.arctan2(sin[i,0],cos[i,0])+np.pi]
        mx=np.max(abs(pol))
        if mx>0:
            roots=np.roots(pol/mx)
            real=roots.real[abs(roots.imag)<=2e-8*(1+abs(roots.real))]
            theta=np.r_[theta,2*np.arctan(real)]
        s=np.sin(theta);c=np.cos(theta)
        coeff=np.column_stack(((1+c-s)/2,s,(1-c-s)/2))
        v=coeff@V[i]
        excess=np.linalg.norm(v[:,1:],axis=1)-v[:,0]
        selected.append(coeff[int(np.argmax(excess))])
    sel=np.asarray(selected)
    return (np.einsum('ni,nij->nj',sel,A),np.einsum('ni,nijm->njm',sel,D),
            np.einsum('ni,ni->n',sel,L),np.einsum('ni,nim->nm',sel,dL))


def finite_supports(blocks,step,n,threshold=2e-7):
    """Separate the finite SOC at a trial step in physical coefficient units."""
    row=[];rhs=[];gaps={}
    for A,D,L,dL,name in blocks:
        nb=D.shape[-1];x=step[:nb]
        if name=='curvature':A,D,L,dL=separate_binary_forms(A,D,L,dL,x)
        V=A+np.einsum('nij,j->ni',D,x);size=np.linalg.norm(V,axis=1)
        gap=size-L-dL@x;gaps[name]=max(gaps.get(name,0.),float(np.max(gap,initial=0.)))
        bad=np.flatnonzero(gap>threshold)
        if not len(bad):continue
        use=bad[np.argsort(gap[bad])[-24:]]
        unit=V[use]/np.maximum(size[use,None],1e-100)
        C=np.einsum('ni,nij->nj',unit,D[use])-dL[use]
        row.append(np.pad(C,((0,0),(0,n-nb))))
        rhs.append(L[use]-np.einsum('ni,ni->n',unit,A[use]))
    return row,rhs,gaps


def direction(groups,peak,den,trust,variant,extra=(),row_cap=42,bounded=False):
    n=len(trust);ng=len(peak);rows=[];rhs=[];group_ids=[];selected_vectors=[];selected_values=[]
    for g,v,J in groups:
        ids=np.argsort(v)[-row_cap:]
        sl=np.zeros((len(ids),ng));sl[:,g]=-1
        rows.append(hstack((csr_matrix(J[ids]*trust/den[g]),csr_matrix(sl),csr_matrix((len(ids),n))),format='csr'))
        rhs.extend(-v[ids]/den[g]);group_ids.extend([g]*len(ids))
        k=int(v.argmax());selected_values.append(float(v[k]));selected_vectors.append(J[k]*trust/den[g])
    core_count=len(rhs)
    for M,z in extra:
        rows.append(hstack((csr_matrix(M*trust),csr_matrix((len(M),ng+n))),format='csr'));rhs.extend(z)
    I=eye(n);Z=csr_matrix((n,ng))
    rows.extend((hstack((I,Z,-I)),hstack((-I,Z,-I))))
    maxima=np.maximum(peak,0.)/den
    importance=np.exp(2*(maxima-maxima.max()));importance/=importance.sum()
    strength=np.array([1.35,1.,1.,1.,.25,.25,1.12,.22,.55]) if variant==0 else np.array([1.,1.5,1.3,1.2,.35,.35,.95,.25,.68])
    weight=(.14+importance)*strength
    upper=(np.maximum(0.,peak)+np.array([.0015,.002,.001,.0007,.0003,.0003,.00002,.002,.007]))/den
    res=linprog(np.r_[np.zeros(n),weight,np.full(n,.015/n)],A_ub=vstack(rows,format='csr'),
                b_ub=np.r_[rhs,np.zeros(2*n)],bounds=[(-1,1)]*n+[(0,float(v)) for v in upper]+[(0,1)]*n,
                method='highs-ipm' if bounded else 'highs',options={'time_limit':45.} if bounded else None)
    if not res.success:
        if bounded and row_cap>15:
            step,ep,rec=direction(groups,peak,den,trust,variant,extra,15,True)
            rec['larger_master_failure']={'status':int(res.status),'message':str(res.message),'rows':core_count}
            return step,ep,rec
        if bounded:
            return np.zeros(n),np.asarray(peak),dict(solver_failure=dict(status=int(res.status),message=str(res.message),row_cap=row_cap))
        raise ArithmeticError(res.message)
    dual=np.asarray(res.ineqlin.marginals[:core_count])
    which=np.asarray(group_ids);v=np.asarray(selected_values);D=np.asarray(selected_vectors)
    pos=np.r_[0,np.cumsum([min(row_cap,len(g[1])) for g in groups])[:-1]]
    family=which[pos];active=[]
    for j in range(ng):
        ids=np.flatnonzero(family==j)
        active.append(D[ids[np.argmax(v[ids])]] if len(ids) else np.zeros(n))
    diagnostics=dict(cut_count_by_family=np.bincount(which,minlength=ng).tolist(),
        dual_weight_by_family=np.bincount(which,weights=-dual,minlength=ng).tolist(),
        normalized_worst_ray_gradient_norms=np.linalg.norm(active,axis=1).tolist(),
        normalized_worst_ray_singular_values=np.linalg.svd(active,compute_uv=False).tolist())
    return res.x[:n]*trust,res.x[n:n+ng]*den,diagnostics


def clamped_gauss_moments(sol,geo,clock,reference_T,radial_mesh,eps=1e-6):
    """Quadrature diagnostics on the new complete field for the two-sided signed moment bound."""
    tau=2*np.pi
    p,l,logp,_=clock.first(radial_mesh)
    slope=float(np.max(np.abs(2*p*logp/l)))
    pmax=float(p.max())
    area=np.asarray(sol['measure'])
    Kweight=geo['gauss_weights']
    curvature_l2=float(np.sqrt(np.sum(Kweight**2/area)))
    potential=sol['capacity_trial']
    angle=sol['angle']
    modulus_ratio=np.sqrt((1+eps)/(1-eps))
    distortion=modulus_ratio-1
    jacobian_error=2*distortion+(18*distortion/(1-18*distortion))**2
    log_bound=(-np.log1p(-eps)+slope*reference_T/np.pi*(1+jacobian_error)*distortion
               +jacobian_error+jacobian_error**2)
    true_T_bounds=(reference_T/modulus_ratio,reference_T*modulus_ratio)
    E_v=float(sol['high'][0,0])
    E_angle=float(sol['angle_energy'])
    lower=max(tau**2/E_angle,tau/true_T_bounds[1])
    upper=min(E_v,tau/true_T_bounds[0])
    modes=[]
    trial_T=tau/E_v
    cap_grad=sol['gradient_high'][:,:,0]
    b=np.einsum('ni,nij,nj->n',cap_grad,sol['inverse'],cap_grad)
    can_weight=area*trial_T*b/tau
    positive=b>0
    log_density=-np.log(trial_T**2*b[positive])
    shift=float(np.average(log_density,weights=can_weight[positive]))
    H4=float(np.sum(can_weight[positive]*(log_density-shift)**4)**.25)
    weights=(np.sin(np.pi*potential)**2)*Kweight/tau
    for m in range(1,7):
        moment=weights@np.exp(1j*m*angle)
        physical=max((2*np.pi**2/T+m*m*T)*log_bound/2 for T in true_T_bounds)
        error=None
        if lower<=upper:
            error=(curvature_l2*pmax*np.sqrt((1+eps)*modulus_ratio)/tau
                   *(reference_T*np.sqrt(max(E_v-lower,0.))
                     +m*max(1.,reference_T/np.pi)*np.sqrt(max(E_angle-tau**2/upper,0.))))
        b0=2*np.pi**2/trial_T**2+m*m;b1=4*np.pi**3/trial_T**3+m*m*np.pi/trial_T
        all_metrics=trial_T/2*(b0*(-np.log1p(-eps)+jacobian_error+jacobian_error**2)+np.sqrt(1+jacobian_error)*H4*(b0*jacobian_error+distortion*(trial_T*b1/np.pi+m*b0*max(1.,modulus_ratio*trial_T/np.pi))))
        modes.append(dict(order=m,all_radii_bound_using_trial_capacity=float(all_metrics),cosine_sine=[float(moment.real),float(moment.imag)],amplitude=float(abs(moment)),
                          bound_on_true_canonical_moment=float(physical),
                          trial_energy_correction=None if error is None else float(error)))
    return dict(relative_tolerance=eps,reference_T=reference_T,physical_curvature_l2=curvature_l2,
                reference_log_squared_radius_lipschitz_sample=slope,reference_max_radius_sample=pmax,
                primal_actual_trial=E_v,angle_actual_trial=E_angle,trial_T=trial_T,trial_H4=H4,trial_log_density_shift=shift,canonical_quadrature_mass=float(can_weight.sum()),capacity_intersection=[lower,upper],modes=modes,
                scope='Finite spatial quadrature and radial sampling. Empty capacity intersection is a separate finite energy diagnostic.')


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];start=time.perf_counter_ns()
    if op.get('finite_physical_cuts',False):
        global finite
        import r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests as finite
    def write_obj(name,**arr):
        f=out/name;np.savez_compressed(f,**arr)
        with f.open('rb') as raw:return dict(name=name,bytes=f.stat().st_size,sha256=hashlib.file_digest(raw,'sha256').hexdigest())
    doc=dict(stages=[])
    def record():
        doc['inner_ns']=time.perf_counter_ns()-start
        f=out/'pending.json';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def emit(name,z):print('POLAR_PRINCIPAL_JET_WORLD',name,json.dumps(z,allow_nan=False),flush=True)
    world,_,hard,*_=ring.previous.reconstruct(src,op)
    with load_npz(src,op['continued_conformal_clock']) as z:
        parent=stored.ConformalClock(world.selected,z['knots'],z['coefficients'])
    original_input='original_registered_definition' in op or 'prior_principal_stage' in op
    if original_input:
        clock=fol.Radius(parent,parent.knots);clock.c[:]=0.
        active_reference=op['continued_conformal_clock']['sha256']
        if 'prior_principal_stage' in op:
            with load_npz(src,op['prior_principal_stage']) as prior:
                if str(prior['metric_definition'])!=op.get('parent_active_conformal_reference',op['continued_conformal_clock'])['sha256']:raise ValueError('The previous principal stage used another reference')
            parent_definition=op['prior_principal_stage']['sha256']
        else:parent_definition=op['original_registered_definition']['sha256']
    else:
        with load_npz(src,op['cone_definition']) as z:
            clock=fol.Radius(parent,z['radius_knots']);clock.c[:]=z['reciprocal_coefficients']
            if str(z['previous_metric'])!=op['continued_conformal_clock']['sha256']:raise ValueError('Reference identity')
        active_reference=op['cone_definition']['sha256'];parent_definition=active_reference
    raw_clock=clock;raw_reference=active_reference;starting_sigma=None
    def recover_conformal(record):
        with load_npz(src,record) as reference_data:
            if str(reference_data['previous_reference'])!=raw_reference:raise ValueError('Conformal reference chain changed')
            knots=reference_data['spline_knots']
            metric=radialfit.Metric(raw_clock,*reference_data['hard_open_interval_sides'],intervals=len(np.unique(knots))-1)
            if not np.array_equal(metric.basis.t,knots):raise ValueError('Different conformal support knots')
            metric.c[:]=reference_data['interior_coefficients']
            metric.rk=np.unique(np.r_[raw_clock.rk,knots]);metric.L=raw_clock.L;metric.xh=raw_clock.xh
            return metric
    inherited_sigma=None
    if 'parent_active_conformal_reference' in op:
        inherited_sigma=recover_conformal(op['parent_active_conformal_reference'])
        if 'accepted_common_conformal_reference' not in op:raise ValueError('The active continuation metric was not specified')
    if 'accepted_common_conformal_reference' in op:
        record_metric=op['accepted_common_conformal_reference']
        if inherited_sigma is not None and op['parent_active_conformal_reference']['sha256']==record_metric['sha256']:
            clock=inherited_sigma
        else:clock=recover_conformal(record_metric)
        starting_sigma=clock;active_reference=record_metric['sha256']
    sites=[];parents=[]
    for file in op['last_surfaces']:
        with load_npz(src,file) as f:
            if str(f['definition'])!=parent_definition:raise ValueError('Source chart identity')
            sites.append([f[key] for key in ('material_six','material_x_jet','material_u_jet','working_x','working_u')])
            inherited=f['metric_eigenvalues']
            if starting_sigma is not None:
                sigma=starting_sigma.B(f['material_x_jet'][0])@starting_sigma.c
                if inherited_sigma is not None:sigma-=inherited_sigma.B(f['material_x_jet'][0])@inherited_sigma.c
                inherited=inherited*np.exp(-2*sigma)[:,None]
            parents.append([float(abs(inherited-1).max()),float(abs(f['principal_curvatures']).max())])
    reference,ref_report,ref_values=registered_density(clock)
    ref_report['object']=write_obj('principal-fixed-conformal-density.npz',**ref_values)
    ref_report['selected_modulus_discrepancy']=abs(op['cone_modulus']-reference[0]);doc['reference_density']=ref_report
    r=op['tube_radius']
    basis=maps.CoordinateBasis(op['new_label_knots'],op['principal_label_modes'])
    widths=op['principal_widths'];counts=op['principal_counts']
    saved=None;form_input=sites
    if 'archived_boundary_data' in op:
        saved=[];form_input=[]
        for response_file,old in zip(op['archived_boundary_data'],op['original_lift_inputs']):
            with load_npz(src,response_file) as z:saved.append({k:z[k] for k in z.files})
            with load_npz(src,old) as z:form_input.append([z[k] for k in ('material_six','material_x_jet','material_u_jet','working_x','working_u')])
    retained_forms=[forms.BoundaryForms(st,57+8*i,101+8*i,13,12,4) for i,st in enumerate(form_input)]
    eps=1e-5;den=None
    for ib,iterations in enumerate(op['principal_iterations']):
        recovered_centers=ib==0 and 'recovered_centers' in op
        if recovered_centers:
            with np.load(src/op['recovered_centers'],allow_pickle=False) as z:definition={k:z[k] for k in z.files}
            if np.bincount(definition['groups'],minlength=7).tolist()!=counts+[16]:raise ValueError('Incomplete recovered center bank')
        else:
            definition=patches.pick([(st[0],st[1][0]) for st in sites],clock,hard,r,world.xh,counts,widths)
        extra,force_reports,energies=curvature_load_centers(sites,retained_forms,reference,world.xh,0 if recovered_centers else 16,(.14,.21,.3,.41),saved if ib==0 else None)
        if not recovered_centers:
            for key,values in extra.items():definition[key]=np.concatenate((definition[key],values),axis=0)
        distributed=op.get('distributed_normal_field',False)
        normal_fit=None;decomposition=None;distributed_step=None
        poisson=op.get('poisson_shape',False)
        if poisson and distributed:raise ValueError('Choose the physical Galerkin field for this stage')
        if poisson:
            import r939_correct_the_actual_cartesian_conductivity_residual_by_a_smooth_poisson_field_on_both_registered_material_layouts as spatial_poisson
            source_knots=np.array([max(.114,world.xh+.003),.147,.183,.231,.298,.378,.472,.575,.680,.775,.852,.914,.957,.986])
            new_params,poisson_report,operators=spatial_poisson.projection(sites,retained_forms,clock,world.xh,source_knots,curvature_bound=1./r)
            definition.update(new_params)
        if distributed:
            import r939_decompose_the_full_polar_strain_and_move_the_surface_by_a_smooth_normal_field_and_two_material_coordinates as whole_normal
            new_params,normal_fit=whole_normal.fit_normal(sites,retained_forms,np.linspace(0.,1.,20),9)
            definition.update(new_params)
            definition['shape_normal_knots']=np.array([max(.114,world.xh+.003),.158,.216,.294,.389,.503,.639,.77,.881,.949,.986])
            definition['shape_normal_modes']=4
        model=[Layout(st,definition,basis,clock,hard,r,world.xh,form,reference) for st,form in zip(sites,retained_forms)]
        nb=model[0].nb;n=model[0].n;c=np.zeros(n)
        read=[m.read(c) for m in model]
        for m,w,energy in zip(model,read,energies):
            w['_energy']=energy;m.boundary_read(w,True)
        p=maxima(read)
        if ib==0:
            if max(max(abs(z['rec']['gram']-a[0]),abs(z['rec']['curvature']-a[1])) for z,a in zip(read,parents))>2e-7:
                raise ArithmeticError('The selected registered parent was not reproduced')
            den=np.maximum(p,[.05,.06,.014,.005,.006,.008,.012,.02,.03]);doc['initial']=[z['rec'] for z in read]
        ws=write_obj('principal-centers-'+str(ib)+'.npz',**definition)
        group=dict(centers=ws,initial_curvature_loads=force_reports,recovered_centers=recovered_centers,rows=np.bincount(definition['groups'],minlength=6).tolist(),iterations=[])
        if poisson:
            poisson_size=model[0].bank.normal.size
            distributed_step=np.r_[np.zeros(nb-poisson_size),np.ones(poisson_size),np.zeros(n-nb)]
            group['poisson']=poisson_report;group['poisson_curvature_bound']=1./r
            for i,layout in enumerate(model):
                wave=np.tile(np.r_[np.ones(3),np.zeros(3)],3)
                for name,proposal in [('conductivity',wave),('normal_source',1.-wave)]:
                    part=layout.bank.apply(np.r_[np.zeros(nb-poisson_size),proposal])
                    operators[name+'_unit_jet_change_'+str(i)]=np.linalg.norm(part-layout.Z,axis=2).max(axis=1)
                trial=layout.bank.apply(distributed_step[:nb])
                zero=spatial_hopf.data(layout.Z,layout.q,clock)
                moved=spatial_hopf.data(trial,layout.q,clock)
                for key in ('hopf','trace','tangential_source','area_density'):
                    operators['start_'+key+'_'+str(i)]=zero[key]
                    operators['unit_'+key+'_'+str(i)]=moved[key]
                operators['unit_jet_change_'+str(i)]=np.linalg.norm(trial-layout.Z,axis=2).max(axis=1)
                operators['unit_xyz_change_'+str(i)]=np.max(abs(trial[0]-layout.Z[0]),axis=0)
            group['poisson_operators']=write_obj('cartesian-poisson-projection-'+str(ib)+'.npz',**operators)
        if distributed:
            decomposition,weighted=whole_normal.decompose(sites,retained_forms,clock,basis,[m.bank.normal for m in model])
            distributed_step=np.r_[np.zeros(len(definition['orders'])),weighted['actual_shape_and_label_direction']]
            group['strain']=decomposition
            group['normal_fit']=normal_fit
            for index,layout in enumerate(model):
                weighted['physical_hard_gate_'+str(index)]=layout.bank.normal.gate_values
                weighted['ungated_normal_fit_error_'+str(index)]=layout.bank.normal.ungated_normal_error
            group['strain_fields']=write_obj('distributed-whole-strain-'+str(ib)+'.npz',**weighted)
        doc['stages'].append(group);emit('start',dict(stage=ib,groups=group['rows'],strain=decomposition,initial=[z['rec'] for z in read]));record()
        orders=definition['orders']
        scale=np.r_[np.choose(orders,[.035,.22,.7]),np.full(nb-len(orders),.85 if poisson else .023),np.full(basis.count[0],.00065),np.full(basis.count[1],.00175)]
        # One complete physical and material variation, independently centered on real traces.
        idx=np.unique(np.linspace(170,len(model[0].q)-200,175,dtype=int));m=model[0];q=m.q[idx];a=m.a[idx]
        vec=scale*np.sin(np.arange(n)*.618+.27);u=m.bank.directions_at(idx)
        w=m.Z[:,idx];dw=np.einsum('kncj,j->knc',u,vec[:nb])
        ch=labels.Coordinates(basis,c[nb:]);Q,A,dQ,dA=ch.jets(q,a,True)
        z,_=ring.shared.material_jets(w,Q,A)
        deriv=np.array([v[1]@vec for v in labels.gram_rows(z,clock,Q,A,dQ,dA,u)])
        eig=maps.metric_read(z,clock,Q[0])[1][1];separated=abs(eig[:,1]-eig[:,0])>1e-6
        kk,_,kgrad,_=ring.physical.curvature(w,u)
        vals=[];ks=[]
        for sign in (-1,1):
            chart=labels.Coordinates(basis,sign*eps*vec[nb:]);Q,A=chart.jets(q,a)
            W=w+sign*eps*dw;z,_=ring.shared.material_jets(W,Q,A)
            vals.append(np.log(maps.metric_read(z,clock,Q[0])[1][1]).T)
            ks.append(ring.physical.curvature(W)[0])
        de=float(abs(((vals[1]-vals[0])/(2*eps)-deriv)[:,separated]).max(initial=0.))
        dist=abs(kk[:,0]-kk[:,1]);good=dist>1e-5
        dk=float(abs(((ks[1]-ks[0])/(2*eps)-kgrad@vec[:nb])[good]).max())
        group['difference']=dict(log_eigen=de,curvature=dk,separated_stretches=int(separated.sum()),nonumbilic=int(good.sum()))
        if max(de,dk)>1e-5:raise ArithmeticError('Principal shape or triangular-label derivative failed')
        # Freeze the selected rotation and Rayleigh test vector while re-solving both trial problems.
        if ib==0:
            m=model[0];sl=m.boundary.ids
            qs,az=m.Q[:,sl],m.A[:,sl];W0=m.Z[:,sl]
            dW=np.concatenate([np.einsum('kncj,j->knc',m.bank.directions_at(ids),vec[:nb])
                               for ids in np.array_split(sl,max(1,int(np.ceil(len(sl)/150))))],axis=1)
            def matrix(W):
                physical=np.stack([maps.compose(W[:,:,j],qs,az) for j in range(3)],axis=2)
                return m.boundary.solve(physical)
            _,(rho,_,S0,v),_,_,_,_=read[0]['_energy'];sv=S0@v
            def value(bank):
                r0=(v@bank['low']@v)/(sv@bank['high']@sv)
                return (r0-1)/(r0+1)
            lead=read[0]['rec']['leading_intrinsic_gauss_moment']
            co=np.asarray(lead['cosine_sine'])/max(lead['amplitude'],1e-15)
            def two(W):
                bank=matrix(W)
                physical=np.stack([maps.compose(W[:,:,j],qs,az) for j in range(3)],axis=2)
                geo=gauss.geometry(physical,m.boundary.mass)
                h=gauss.test(bank['capacity_trial'],bank['angle'],lead['mode'],lead['profile'])[0]
                return np.array([value(bank),geo['gauss_weights']@h@co/gauss.TAU,np.log1p(one.measure(bank,geo,reference=reference)[1]['R'])])
            delta,gauss_delta,one_delta=(two(W0+eps*dW)-two(W0-eps*dW))/(2*eps)
            group['difference']['one_capacity_complete']=abs(float(one_delta-read[0]['scalar_row'][2][0]@vec))
            if group['difference']['one_capacity_complete']>2e-6*max(1.,abs(one_delta)):raise ArithmeticError('The one-capacity physical or adjoint derivative failed')
            group['difference']['direct_signed_gauss_area']=abs(float(gauss_delta-read[0]['gauss_row'][2][0]@vec))
            group['difference']['integrated_by_parts_gauss_quadrature']=abs(float(gauss_delta-read[0]['weak_gauss_row']@vec))
            if group['difference']['direct_signed_gauss_area']>2e-6:raise ArithmeticError('The signed Gauss area derivative failed')
            analytic=float(read[0]['obstruction_row'][2][0]@vec)
            group['difference']['fixed_boundary_ray']=abs(delta-analytic)
            if abs(delta-analytic)>2e-6:raise ArithmeticError('The actual normalized boundary derivative failed')
        trust=.8;stale=0;used=set()
        for it in range(iterations):
            groups=[]
            for m,state in zip(model,read):groups.extend(m.rows(c,state))
            blocks=[]
            if op.get('finite_physical_cuts',False):
                for m,state in zip(model,read):blocks.extend(finite_shape_blocks(m,state))
            cuts=[];finite_reports=[]
            if it==0 and distributed_step is not None:
                # Evaluate the full physical two-dimensional least-squares proposal once, then return to the constrained solve.
                ratio=float(np.max(abs(distributed_step)/(trust*scale)))
                step=distributed_step/max(1.,ratio)
                ep=np.full(len(p),-np.inf)
                for k,v,J in groups:ep[k]=max(ep[k],float(np.max(v+J@step)))
                lp=dict(proposal='cartesian_poisson_projection' if poisson else 'distributed_full_strain',maximum_unscaled_coefficient_ratio=ratio)
                if blocks:
                    _,_,gap=finite_supports(blocks,step,n)
                    finite_reports.append(dict(pass_index=0,maximum_excess=gap))
            else:
                for ex in range(5 if blocks else 1):
                    step,ep,lp=direction(groups,p,den,trust*scale,stale%2,cuts,bounded=bool(blocks))
                    if not blocks or 'solver_failure' in lp:break
                    ar,br,gap=finite_supports(blocks,step,n)
                    finite_reports.append(dict(pass_index=ex,maximum_excess=gap,new_rows=sum(len(z) for z in br)))
                    if not ar:break
                    cuts.extend(zip(ar,br))
                lp['proposal']='joint_spatial_and_material_exchange'
            lp['finite_physical_cones']=finite_reports
            key=hashlib.sha256(c.tobytes()+step.tobytes()).hexdigest()
            if key in used or np.max(abs(step)/scale)<1e-9:
                group['stopped_direction']=dict(index=it,duplicate=key in used,linearization=lp)
                emit('stopped',dict(stage=ib,index=it,linearization=lp));record()
                if it==0 and distributed_step is not None:
                    group['zero_distributed_direction']=True
                    continue
                break
            used.add(key);old=merit(p,den);trials=[];accepted=None
            for amp in (1.,.55,.25,.1,.04,.016):
                y=c+amp*step;der=labels.Coordinates(basis,y[nb:]).lower_derivatives()
                ticket=dict(amplitude=amp,monotone=[float(x) for x in der])
                trials.append(ticket)
                if min(der)<=.08:
                    ticket['rejected']=['material_orientation'];continue
                if blocks:
                    _,_,fgap=finite_supports(blocks,amp*step,n)
                    ticket['finite_physical_excess']=fgap
                    if max(fgap.values(),default=0.)>3e-6:
                        ticket['rejected']=['finite_shape_covariant_or_chord_bound'];continue
                new=[m.read(y) for m in model];actual=maxima(new)
                growth=actual-np.maximum(0,p[:6])
                guard=np.flatnonzero(growth>np.array([.0008,.0014,.00065,.00045,.00025,.0002]))
                reasons=[('gram','curvature','first_ball','second_ball','horizontal','radius')[j] for j in guard]
                if not reasons:
                    for m,w in zip(model,new):m.boundary_read(w)
                    actual=maxima(new)
                    if actual[6]>p[6]+1e-5:reasons.append('complete_two_boundary_response')
                    if actual[7]>p[7]+.0015:reasons.append('signed_gauss_area')
                    if actual[8]>p[8]+.005:reasons.append('one_capacity_variance')
                    score=merit(actual,den)
                    if score>=old-2e-6:reasons.append('joint_merit')
                else:score=None
                ticket.update(read=[z['rec'] for z in new],score=score,rejected=reasons)
                if not reasons:
                    read=new;c=y;p=actual;accepted=amp
                    for m,w in zip(model,read):m.boundary_read(w,True)
                    break
            f=write_obj('principal-direction-'+str(ib)+'-'+str(it)+'.npz',physical_and_material_direction=step,
                        accepted_coefficients=c,linear_upper=ep)
            group['iterations'].append(dict(index=it,accepted=accepted,trust=trust,definition=f,linearization=lp,trials=trials))
            emit('step',dict(stage=ib,index=it,accepted=accepted,read=[z['rec'] for z in read],
                             rejected=[t['rejected'] for t in trials]));record()
            if accepted is not None and (distributed or poisson):
                count=sum(v['accepted'] is not None for v in group['iterations'])
                # Coefficients of every accepted step already have individual immutable files.
                # Also retain a rolling pair of all six spatial and material jets.
                if count==1 or count%4==0:
                    cp=write_obj('distributed-latest-stage-'+str(ib)+'.npz',**definition,coeff=c,
                         label_modes=op['principal_label_modes'],label_knots=basis.knots,
                         parent_files=[st['name'] for st in op['last_surfaces']],stage=ib,metric_definition=active_reference)
                    fields=[write_obj('distributed-latest-field-'+str(ib)+'-'+str(k)+'.npz',**m.saved(result),
                                      definition=cp['sha256']) for k,(m,result) in enumerate(zip(model,read))]
                    group['last_full_checkpoint']=dict(accepted=count,iteration=it,definition=cp,fields=fields)
                    record()
            if accepted is None:stale+=1;trust*=.47
            else:stale=0;trust=min(1.9,trust*(1.2 if accepted>=.5 else .85))
            if stale>=3:break
        group['definition']=write_obj('principal-stage-'+str(ib)+'.npz',**definition,coeff=c,label_modes=op['principal_label_modes'],
                                     label_knots=basis.knots,parent_files=[st['name'] for st in op['last_surfaces']],
                                     stage=ib,metric_definition=active_reference)
        current=[m.saved(z) for m,z in zip(model,read)]
        group['held']=[z['rec'] for z in read]
        sites=[[z[k] for k in ('material_six','material_x_jet','material_u_jet','working_x','working_u')] for z in current]
        for i,z in enumerate(current):
            obj=write_obj('actual-polar-principal-world-'+str(ib)+'-'+str(i)+'.npz',**z,definition=group['definition']['sha256'])
            group.setdefault('fields',[]).append(obj)
        record()
    total_T=op['cone_modulus'];doc['boundary']=[];capacities=[];original_material=[]
    for i,st in enumerate(sites):
        bf=retained_forms[i]
        working=np.stack([maps.compose(st[0][:,:,j],st[1],st[2]) for j in range(3)],axis=2)
        sol=bf.solve(working[:,bf.ids])
        geo=gauss.geometry(working[:,bf.ids],bf.mass)
        fixed_info,fixed_data=one.measure(sol,geo,reference=reference)
        capacities.append((sol['measure'],fixed_data));original_material.append((st[1][0],maps.metric_read(st[0],clock,st[1][0])[1][1]))
        optimum=bf.fit_phase_modulus(sol,total_T)
        obj=write_obj('principal-polar-two-boundary-energies-'+str(i)+'.npz',lower=sol['low'],upper=sol['high'],
                      working_indices=bf.ids,free_angle_energy=sol['angle_energy'],fixed_reference=bf.reference(total_T,0.),capacity=sol['capacity_trial'],angle=sol['angle'],weights=sol['measure'],
                      signed_gauss_weights=gauss.geometry(working[:,bf.ids],bf.mass)['gauss_weights'])
        signed_test=clamped_gauss_moments(sol,geo,clock,total_T,ref_values['source_radius'])
        doc['boundary'].append(dict(area=float(sol['measure'].sum()),one_capacity=fixed_info,clamped_signed_moments=signed_test,gaussian_moments=gauss.moments(
                              gauss.geometry(working[:,bf.ids],bf.mass),sol['capacity_trial'],sol['angle']),all_reference_lower=optimum['all_clocks_epsilon_lower'],
                              single_boundary_lower=optimum['single_rim_phase_lower_epsilon'],object=obj))
    # This new reference is evaluated separately; the two complete physical stages above kept their original metric.
    new_metric,new_report=radialfit.select(clock,ref_values,reference,capacities,original_material,
                                          (max(world.xh+.006,.115),.989),1/.36**2)
    certified_metric=new_metric
    if starting_sigma is not None:
        if not np.array_equal(starting_sigma.basis.t,new_metric.basis.t):raise ValueError('The two conformal spline bases differ')
        certified_metric=radialfit.Metric(raw_clock,*[new_metric.basis.t[0],new_metric.basis.t[-1]],intervals=len(np.unique(new_metric.basis.t))-1)
        certified_metric.c[:]=starting_sigma.c+new_metric.c
        new_report['increment_relative_to_metric']=active_reference
        new_report['cumulative_reference_coefficient_max']=float(abs(certified_metric.c).max())
    with load_npz(src,op['parent_world']) as z:
        new_report['whole_reference_enclosure']=radialfit.enclose_selected_polar_reference(
            certified_metric,z['parameters'][:3],op.get('conformal_proof_depth',3))
    new_report['definition']=write_obj('one-alternative-common-positive-radial-polar-metric.npz',
        spline_knots=new_metric.basis.t,spline_degree=new_metric.basis.k,interior_coefficients=certified_metric.c,
        previous_reference=raw_reference,hard_open_interval_sides=[max(world.xh+.006,.115),.989])
    doc['alternative_reference']=new_report
    record();emit('complete',dict(alternative_reference=new_report,stages=[dict(held=g['held'],fields=g['fields'],definition=g['definition'],
                                      accepted=sum(v['accepted'] is not None for v in g['iterations'])) for g in doc['stages']],
                                 boundary=doc['boundary'],inner_ns=doc['inner_ns']))


def maxima(states):
    return np.max([v['peak'] for v in states],axis=0)


def merit(p,den):
    a=np.maximum(0,p)/den
    m=a.max()
    return float(m+np.log(np.exp(3.5*(a-m)).sum())/3.5+.12*a.sum())


if __name__=='__main__':main()
