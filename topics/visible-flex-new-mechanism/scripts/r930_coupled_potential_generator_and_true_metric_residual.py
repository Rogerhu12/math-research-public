"""The fitted full Killing Hessian, both generator discrepancies, the actual Lie tensor and every phase Gram."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r885_complete_named_scientific_operands import aid
from r930_full_killing_potential_and_shape_columns import surface,rows,measured_operator,fitted_center,fitted_column
from r930_registered_cartesian_surface_and_full_orbit import grids,scalar_modes,metric,covariance
from r930_two_monotone_maps_and_exact_circle_action import Action
from r930_complete_marked_whole_sphere_and_contacts import snapshot


def fixed_rule(n):
    return 2*np.pi*np.arange(n)/n,np.full(n,1./n)


def base_lift(world,x,p,n,d=None):
    angles,w=fixed_rule(n)
    Y=world.raw(x[:,None],angles[None,:])
    DY=np.zeros_like(Y) if d is None else world.original_column(d,x[:,None],angles[None,:])
    f=surface(Y,DY)
    def make(m,dm):
        z=np.zeros((len(x),len(p),5))
        z[...,0]=(m@w)[:,None];z[...,2]=(dm@w)[:,None]
        return z
    return make(f['mu'],f['mu_gradient'][...,0]),make(f['dmu'],f['dmu_gradient'][...,0])


def potential(world,x,p,wx,wp,cfg,d=None,center=None):
    y=world.raw(x[:,None],p[None,:])
    dy=np.zeros_like(y) if d is None else world.original_column(d,x[:,None],p[None,:])
    lift,dlift=base_lift(world,x,p,cfg['target_angles'],d)
    basis=scalar_modes(x,p,*cfg['scalar_basis'])
    op=measured_operator(y,dy,basis,wp,wx,(lift,dlift))
    center=fitted_center(op,cfg['ridge']) if center is None else center
    a=center['amplitudes'];shape=lift.shape
    psi=lift+np.einsum('k,k...->...',a,basis,optimize=True)
    resid=center['residual'].reshape(*shape[:-1],2)/op['physical_factor'][...,None]
    out=dict(center=center,signed_hessian=resid,psi=psi,area_lift=lift,
             physical_weights=op['physical_factor'])
    if d is not None:
        delta=fitted_column(op,center)
        r=delta['residual'].reshape(*shape[:-1],2)
        out.update(delta_psi=dlift+np.einsum('k,k...->...',delta['amplitudes'],basis,optimize=True),
                   delta_amplitudes=delta['amplitudes'],
                   delta_hessian=(r-resid*op['delta_physical_factor'][...,None])/op['physical_factor'][...,None])
    return out


def generator(world,x,p,psi,action_direction=None):
    raw=world.raw(x[:,None],p[None,:]);matrix=metric(raw)
    X,P=np.broadcast_arrays(x[:,None],p[None,:])
    if action_direction is None:A=world.action
    else:A=Action(world.action.degrees,world.action_q,action_direction)
    y,alpha,_,R=A.forward(variable(X,(1,0,0)),variable(P,(0,1,0)))
    def at(z,i,j,d=0):
        return np.broadcast_to(z.at(i,j,d),X.shape)
    a,b=at(y,1,0),at(y,0,1);r=at(R,0,0)
    if np.min(a)<=0 or np.min(r)<=0:
        raise ValueError('material action orientation failed on full raw mesh')
    mu=np.linalg.norm(np.cross(raw[...,1,:],raw[...,2,:]),axis=-1)
    v=np.stack((-b/(a*r),1/r),axis=-1)
    dr=at(R,0,0,1);da=at(y,1,0,1);db=at(y,0,1,1)
    def derivative(ay,by,ry):
        return np.stack((-(by-b*ay/a)/(a*r)+b*ry/(a*r*r),-ry/r**2),axis=-1)
    vq=derivative(da,db,dr)
    vu=derivative(at(y,2,0),at(y,1,1),at(R,1,0))
    vp=derivative(at(y,1,1),at(y,0,2),at(R,0,1))
    # -i_v(mu du ^ dphi) = (mu*v_phi, -mu*v_u) in raw coordinates.
    k=psi[...,:2]-mu[...,None]*np.stack((v[...,1],-v[...,0]),axis=-1)
    dk=-mu[...,None]*np.stack((vq[...,1],-vq[...,0]),axis=-1)
    def physical_ones(forms):
        return np.linalg.solve(np.linalg.cholesky(matrix),forms[...,None])[...,0]
    dX=raw[...,1:3,:]
    Yuu,Yup,Ypp=np.moveaxis(raw[...,3:,:],-2,0)
    u1,u2=v[...,0,None],v[...,1,None]
    transported=np.stack((Yuu*u1+Yup*u2,Yup*u1+Ypp*u2),axis=-2)
    transported+=np.stack((vu,vp),axis=-2)@dX
    lie=transported@dX.swapaxes(-1,-2)
    lie=lie+lie.swapaxes(-1,-2)
    L=np.linalg.cholesky(matrix)
    raised=np.linalg.solve(L,lie)
    raised=np.linalg.solve(L,raised.swapaxes(-1,-2)).swapaxes(-1,-2)
    lr=np.stack((raised[...,0,0],np.sqrt(2.)*raised[...,0,1],raised[...,1,1]),axis=-1)
    return dict(velocity=v,relative_lie=lr,one_form=k,orthonormal_one_form=physical_ones(k),
                action_direction=physical_ones(dk),radial_gradient=a,positive_relative_speed=r)


def normalized(block):
    a=np.asarray(block,dtype=float)
    return a.ravel()/np.sqrt(a.size)


class Observations:
    def __init__(self,book,cfg,independent):
        self.book=book;self.cfg=cfg;self.independent=independent
        self.order,count=cfg['ind' if independent else 'work']
        self.x,self.p,self.wx,self.wp=grids(self.order,count,independent)
        self.id=[cfg,independent]

    def fit(self,world,d=None):
        key=[world.tag()[:3],self.id]
        def fit():
            return potential(world,self.x,self.p,self.wx,self.wp,self.cfg)
        pc=self.book.unit('R930_full_measured_potential_fit_and_unpenalized_Hessian',key,fit)
        if d is None:return pc
        def derivative():
            return potential(world,self.x,self.p,self.wx,self.wp,self.cfg,d,pc['center'])
        return self.book.unit('R930_exact_shape_column_of_refitted_potential_and_measure',[key,list(d)],derivative)

    def common_potential(self,world,training):
        key=[world.tag()[:3],self.id,training.id]
        def read():
            a=training.fit(world)['center']['amplitudes']
            pc=self.fit(world)
            k=scalar_modes(self.x,self.p,*self.cfg['scalar_basis'])
            psi=pc['area_lift']+np.einsum('k,k...->...',a,k,optimize=True)
            Y=world.raw(self.x[:,None],self.p[None,:]);field=surface(Y,np.zeros_like(Y))
            hessian=rows(field,psi,np.zeros_like(psi))[0]
            g=generator(world,self.x,self.p,psi)
            return dict(psi=psi,hessian=hessian,one_form=g['orthonormal_one_form'],
                        independent_psi_gap=psi-pc['psi'],
                        independent_hessian_gap=hessian-pc['signed_hessian'])
        return self.book.unit('R930_same_fitted_work_potential_on_independent_complete_labels',key,read)

    def align(self,world):
        key=[world.tag(),self.id]
        def solve():
            pc=self.fit(world);opts=world.action.names
            base=generator(world,self.x,self.p,pc['psi'])['orthonormal_one_form']
            cols=[]
            for i in range(len(opts)):
                d=np.zeros(len(opts));d[i]=1.
                col=self.book.unit('R930_both_physical_generator_discrepancy_columns',[key,opts[i]],
                    lambda:generator(world,self.x,self.p,pc['psi'],d)['action_direction'])
                cols.append(normalized(col))
            A=np.stack(cols,axis=1);U,s,V=np.linalg.svd(A,full_matrices=False)
            step=-V.T@((s/(s*s+self.cfg['ridge']))*(U.T@normalized(base)))
            return dict(step=step,residual=base,spectrum=s,full_columns=A)
        return self.book.unit('R930_two_physical_generator_equations_initial_action',key,solve)

    def read(self,world,frozen,phases,shell=True):
        key=[world.tag(),None if frozen is None else frozen.tag(),self.id,list(phases),shell]
        def read():
            pc=self.fit(world);psi=pc['psi']
            gen=generator(world,self.x,self.p,psi)
            angles,w=fixed_rule(self.cfg['target_angles'])
            ref=world if frozen is None else frozen
            M=ref.mean_metric(self.x,angles,w)[:,None,:,:]
            G=[];physical=[];sixes=[];all_eigs=[];hard_six=[];shell_meta=[]
            for beta in phases:
                Z=world.orbit(self.x[:,None],self.p[None,:],beta)['six']
                three,eig=covariance(metric(Z),M)
                G.append(three);all_eigs.append(eig);sixes.append(Z)
                if shell:
                    obs=snapshot(world,self.x,self.p,beta,self.order)
                    gap=[v['squared_clearance']/obs['tested_radius']**2 for v in obs['finite_ball_witnesses']]
                    curvature=obs['curvature_times_budget']
                    hard_six.append(obs['all_four_actual_seam_differences'])
                    physical.append(np.r_[np.minimum(gap,0.),max(curvature-1.,0.),
                        max(.3*obs['diameter_continuous_upper']-obs['held_motion_continuous_lower'],0.),
                        max(.2*obs['diameter_continuous_upper']-obs['grip_diameter'],0.),
                        [np.max(np.abs(v)) for v in obs['hard_gram']]])
                    shell_meta.append(dict(chi=obs['chi'],curvature=curvature,ordered=obs['finite_ball_witnesses'],
                            antipodal_pl_lower=obs['finite_antipodal_image_enclosure'],
                            diameter_upper=obs['diameter_continuous_upper'],held_lower=obs['held_motion_continuous_lower'],
                            tau=obs['tested_radius'],known_geometry=obs['corrected_reach_continuously_proved']))
            physical=np.asarray(physical)
            blocks=[pc['signed_hessian'],gen['orthonormal_one_form'],gen['relative_lie'],np.asarray(G)]
            if shell:blocks.extend((physical,np.asarray(hard_six)))
            if not all(np.isfinite(v).all() for v in blocks+sixes):raise ArithmeticError('nonfinite complete R930 observation')
            return dict(rows=np.concatenate([normalized(v) for v in blocks]),hessian=blocks[0],
                        generator_one_form=blocks[1],generator_covariant=gen['one_form'],
                        actual_lie=blocks[2],three_gram=blocks[3],physical=physical,hard_six=np.asarray(hard_six),
                        potential_spectrum=pc['center']['singular_values'],phase_six=np.asarray(sixes),
                        eta=float(np.max(np.abs(all_eigs))),target=M[:,0],physical_summaries=shell_meta,
                        peak_shape_debit=float(np.max(np.abs(physical))) if shell else None,
                        full_angle_enclosure=False)
        return self.book.unit('R930_true_Hessian_both_generator_rows_actual_Lie_and_every_phase_Gram',key,read)
