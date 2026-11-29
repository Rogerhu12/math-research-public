"""Three actual Gram rows and their exact directional quadratics on a fixed R934 target."""
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from scipy.optimize import linprog
from r885_complete_named_scientific_operands import aid,raw,sha
from r925_two_routes_through_the_whole_nonrigid_bridge import GAUSS,anglegaps,cells_by_patch
from r932_released_two_hard_ports_and_whole_geometry import material_grid,parameters,PORTS
from r932_two_cauchy_routes_full_port_columns_and_angular_metric import Reader
from r932_common_closed_phase_flow_and_visible_stationary_caps import full_read
from r934_fixed_registered_orbit_metric_and_boundary_scattering import LEFT,RIGHT,exact_angular_rule

IDENT='R934-same-registered-three-component-target-and-adjustable-Cartesian-world-v1'
ROOT2=np.sqrt(2.)


def metadata(labs,q,meridian_excess,angular_count):
    if tuple(map(tuple,labs[:3]))!=PORTS or len(labs)!=len(q) or not np.isfinite(q).all():
        raise ValueError('invalid original shell input')
    if not isinstance(angular_count,int) or angular_count<3 or Q(meridian_excess)<0:
        raise ValueError('invalid new metric rule')
    p=np.asarray(q[:3],float)
    active=[(lab,val) for lab,val in zip(labs[3:],q[3:],strict=True) if val!=0.]
    return dict(identity=IDENT,labels=[list(lab) for lab,val in active],coefficients=[str(Q(float(val))) for lab,val in active],
        original_port_controls=list(map(float,p)),port=[str(Q(float(x.value))) for x in parameters(p,np.zeros(3))],
        angular_rule=[[str(Q(j,angular_count)),str(Q(1,angular_count))] for j in range(angular_count)],
        meridian_excess=str(Q(meridian_excess)),registration='full original material chart on both open hard collars')


def product(x,y):
    return np.einsum('...i,...i->...',x,y)


def check_arrays(*arrays):
    if not all(np.isfinite(x).all() for x in arrays):raise ArithmeticError('nonfinite complete shell operand')


def world_key(reader,q,frozen):
    if not np.array_equal(q[:3],frozen['original_port_controls']):raise ValueError('changed fixed hard ports')
    return [IDENT,sha(raw(frozen)),reader.key(q)]


def sampling(reader):
    cells=material_grid(reader.order,reader.independent)
    angle=anglegaps(reader.count,reader.independent)
    pp=np.unique(np.r_[angle[:-1],(angle[:-1,None]+np.diff(angle)[:,None]*GAUSS).ravel()])
    for patch,indices in cells_by_patch(cells):
        if patch not in ('bridge','return'):continue
        edges=np.asarray([cells[i][1:] for i in indices],float)
        grid=np.unique(np.r_[edges.ravel(),(edges[:,:1]+np.diff(edges,axis=1)*GAUSS).ravel()])
        yield patch,grid,pp,angle


def reference(reader,frozen,patch,t):
    key=[IDENT,sha(raw(frozen)),patch,aid(t)]
    def work():
        rule=exact_angular_rule(frozen);p=np.array([2*np.pi*float(a) for a,w in rule])
        weights=np.array([float(w) for a,w in rule])
        labs=list(PORTS)+list(map(tuple,frozen['labels']))
        q=np.array([*frozen['original_port_controls'],*[float(Q(v)) for v in frozen['coefficients']]])
        source=Reader(reader.book,labs,reader.order,reader.count,reader.independent)
        Y,_=source.physical(q,np.zeros_like(q),t[:,None],p[None,:],patch)
        u,v=Y[...,1,:],Y[...,2,:]
        E=product(u,u)@weights;B=product(u,v)@weights;C=product(v,v)@weights
        if np.any(C<=0):raise ArithmeticError('degenerate angular target')
        c=B/C
        m=np.sqrt(product(u-c[:,None,None]*v,u-c[:,None,None]*v)@weights)
        x=np.clip((t-float(LEFT))/float(RIGHT-LEFT),0,1)
        m+=float(Q(frozen['meridian_excess']))*140*(x*(1-x))**3/float(RIGHT-LEFT)
        check_arrays(m,E,B,C)
        if np.any(m<=0):raise ArithmeticError('degenerate meridional target')
        return dict(E=m*m+B*c,B=B,C=C,m=m,c=c,D=np.sqrt(C))
    return reader.book.unit('R934_frozen_full_angular_quadrature_metric_at_radial_coordinates',key,work)


def projection(reader,frozen,q,d):
    key=[world_key(reader,q,frozen),aid(d)]
    def work():
        chunks=[];first=[];quadratic=[];positions=[];weights=[];six=[]
        column=len(np.flatnonzero(d))>0
        for patch,t,p,_ in sampling(reader):
            ref=reference(reader,frozen,patch,t)
            Y,Z=reader.physical(q,d,t[:,None],p[None,:],patch)
            def transform(K):
                return ((K[...,1,:]-ref['c'][:,None,None]*K[...,2,:])/ref['m'][:,None,None],
                        K[...,2,:]/ref['D'][:,None,None])
            X,V=transform(Y);A,B=transform(Z)
            def stack(x,y,z):return np.stack([x,ROOT2*y,z],axis=-1).reshape(-1,3)
            chunks.append(stack(product(X,X)-1,product(X,V),product(V,V)-1))
            first.append(stack(2*product(X,A),product(X,B)+product(A,V),2*product(V,B)))
            quadratic.append(stack(product(A,A),product(A,B),product(B,B)))
            positions.append([patch,t,p]);weights.append(ref)
            if not column:six.append(Y)
        y,j,g=map(np.concatenate,(chunks,first,quadratic));check_arrays(y,j,g)
        out=dict(residual=y,tangent=j,quadratic=g,sample_points=positions)
        if not column:out.update(physical_six=six,target_tables=weights)
        return out
    if np.any(d[:3]):raise ValueError('a correction moved the frozen hard port')
    return reader.book.unit('R934_physical_Gram_and_complete_signed_polynomial_of_cartesian_increment',key,work)


def model(reader,frozen,q):
    key=world_key(reader,q,frozen)
    def work():
        base=projection(reader,frozen,q,np.zeros_like(q))
        J=np.stack([projection(reader,frozen,q,d)['tangent'].ravel() for d in np.eye(len(q))[3:]],axis=1)
        s=np.linalg.svd(J,compute_uv=False)
        check_arrays(J,s)
        if s.size==0 or s[0]<=0:raise ArithmeticError('no nonzero physical Cartesian columns')
        return dict(J=J,s=s,base=base['residual'])
    return reader.book.unit('R934_all_adjustable_fixed_target_geometry_columns_and_complete_spectrum',key,work)


def tolerances(rows):
    x,y,z=rows.T;half=(x+z)/2;rad=np.hypot((x-z)/2,y/ROOT2)
    return float(np.max(np.abs(half)+rad)), float(np.sqrt(np.mean(np.sum(rows**2,axis=1))))


def check_direction(reader,frozen,q,m,seed,scales):
    key=[world_key(reader,q,frozen),int(seed),list(scales)]
    def work():
        d=np.r_[np.zeros(3),np.random.default_rng(seed).normal(size=len(q)-3)]
        d/=np.linalg.norm(d)
        real=projection(reader,frozen,q,d);linear=(m['J']@d[3:]).reshape(-1,3)
        j=real['tangent'];o=m['base'];curved=real['quadratic']
        def error(a,b):
            scale=max(np.linalg.norm(a),np.linalg.norm(b),1.e-12)
            v=float(np.linalg.norm(a-b)/scale);check_arrays(v);return v
        checks=[]
        for h in scales:
            left=projection(reader,frozen,q-h*d,np.zeros_like(q))['residual']
            right=projection(reader,frozen,q+h*d,np.zeros_like(q))['residual']
            scale=max(np.linalg.norm(o),np.linalg.norm(h*j),1.)
            checks.append(dict(h=h,centered=error((right-left)/(2*h),j),
                minus_polynomial=float(np.linalg.norm(left-(o-h*j+h*h*curved))/scale),
                plus_polynomial=float(np.linalg.norm(right-(o+h*j+h*h*curved))/scale),
                minus=world_key(reader,q-h*d,frozen),plus=world_key(reader,q+h*d,frozen)))
        return dict(assembled=error(j,linear),direction=d,checks=checks)
    return reader.book.unit('R934_two_actual_sides_and_full_quadratic_direction_verification',key,work)


def correction(readers,frozen,q,models,width,kind):
    key=[[world_key(r,q,frozen) for r in readers],width,kind]
    def work():
        y=np.concatenate([m['base'].ravel() for m in models])
        J=np.concatenate([m['J'] for m in models])
        if kind=='minimax':
            selected=[]
            for m in models:
                a=np.abs(m['base'].ravel());count=min(768,len(a))
                selected.append(np.argpartition(a,-count)[-count:])
            rows=np.concatenate([selected[0],selected[1]+models[0]['base'].size])
            A=J[rows];v=y[rows];ones=np.ones((len(rows),1))
            res=linprog(np.r_[np.zeros(J.shape[1]),1.],A_ub=np.vstack([np.c_[A,-ones],np.c_[-A,-ones]]),
                b_ub=np.r_[-v,v],bounds=[(-width,width)]*J.shape[1]+[(0,None)],method='highs')
            if not res.success:raise ArithmeticError(res.message)
            h=res.x[:-1]
        elif kind=='damped':
            U,s,V=np.linalg.svd(J,full_matrices=False)
            h=-V.T@((U.T@y)*s/(s*s+max(s[0]*1.e-3,1.e-12)**2))
            h/=max(1.,np.max(abs(h))/width)
        else:raise ValueError('unknown physical correction')
        check_arrays(h)
        return np.r_[np.zeros(3),h]
    return readers[0].book.unit('R934_bounded_joint_two_grid_corrector_at_the_same_material',key,work)


def closed(reader,frozen,q,phase_count):
    key=[world_key(reader,q,frozen),phase_count]
    def work():
        coordinates=[];angles=None
        for patch,t,_,p in sampling(reader):
            coordinates.extend((patch,float(v)) for v in t);angles=p
        # The generator is exactly (0,1). Its correction coefficients are an empty table,
        # and full_read's factor-zero branch sets theta=theta0+beta without an ODE integrator.
        velocity=SimpleNamespace(factor=0.,inner=SimpleNamespace(period_debit=0.,t=[],p=[],coef=[],width=0.,start=0.))
        shell=full_read(reader,q,dict(coordinates=coordinates,angles=angles),np.linspace(0,np.pi,phase_count),
                        0,velocity,0.)
        metric=projection(reader,frozen,q,np.zeros_like(q))
        eta,rms=tolerances(metric['residual'])
        direct=[]
        for beta in np.linspace(0,np.pi,phase_count):
            tables=[]
            for patch,t,p,_ in sampling(reader):
                ref=reference(reader,frozen,patch,t)
                Y,_=reader.physical(q,np.zeros_like(q),t[:,None],(p+beta)[None,:],patch)
                # Q(-beta) preserves the Cartesian inner product of both transported tangent vectors.
                U=(Y[...,1,:]-ref['c'][:,None,None]*Y[...,2,:])/ref['m'][:,None,None]
                V=Y[...,2,:]/ref['D'][:,None,None]
                values=np.stack([product(U,U)-1,ROOT2*product(U,V),product(V,V)-1],axis=-1)
                tables.append(dict(patch=patch,radial=t,registered_angle=p,shifted_angle=p+beta,three=values))
            allrows=np.concatenate([r['three'].reshape(-1,3) for r in tables])
            check_arrays(allrows)
            pe,pr=tolerances(allrows);direct.append(dict(beta=float(beta),eta=pe,rms=pr,patches=tables))
        status=dict(phase_zero_registered_target_error=eta,metric_rms=rms,
          all_sampled_times_against_frozen_metric=max(v['eta'] for v in direct),
          largest_time_rms_against_frozen_metric=max(v['rms'] for v in direct),
          minimum_ball_squared=shell['minimum_sampled_ball_squared_clearance'],
          peak_k_tau=shell['peak_sampled_principal_curvature_times_radius'],
          finite_held=shell['antipodal_pl_box_distance_lower'],finite_D=shell['finite_pl_diameter_upper'],
          held_lower=shell['continuous_held_witness_lower'],diameter_upper=shell['continuous_diameter_upper'])
        check_arrays(*status.values())
        return dict(summary=status,all_phases=shell,registered_metric_at_each_phase=direct,target=key[0][1],phase_angles=list(np.linspace(0,np.pi,phase_count)))
    return reader.book.unit('R934_closed_double_moving_shell_both_caps_and_two_ordered_balls',key,work)
