"""Trial directions and complete finite diagnostics for the jointly chosen R932 shape and material metric."""
import numpy as np
from scipy.optimize import linprog
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import FixedVelocity,full_read

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def model(reader,q):
    o=reader.evaluation(q);cols=[reader.evaluation(q,e) for e in np.eye(len(q))]
    def calc():
        J=np.stack(cols,axis=1);_,s,v=np.linalg.svd(J,full_matrices=False)
        if not np.isfinite(s).all() or s[0]<=0:raise ArithmeticError('singular complete physical operator')
        return dict(J=J,s=s,V=v,residual=o['rows'],jtr=J.T@o['rows'])
    return reader.book.unit('R932_all_signed_physical_columns_and_entire_spectrum',reader.key(q),calc)


def signed(reader,q,m,seed,scales):
    d=np.random.default_rng(seed).normal(size=len(q));d/=np.linalg.norm(d)
    a=m['J']@d;b=reader.evaluation(q,d)
    def relative(x,y):
        value=float(np.linalg.norm(x-y)/max(np.linalg.norm(x),np.linalg.norm(y),1.e-12))
        if not np.isfinite(value):raise ArithmeticError('nonfinite signed relative difference')
        return value
    def calc():
        obs=[]
        for h in scales:
            left=q-h*d;right=q+h*d
            u=reader.evaluation(left)['rows'];v=reader.evaluation(right)['rows'];fd=(v-u)/(2*h)
            obs.append(dict(h=h,error=relative(fd,a),minus=reader.key(left),plus=reader.key(right)))
        return dict(seed=seed,direction=aid(d),analytic=relative(a,b),signed=obs)
    return reader.book.unit('R932_complete_independent_analytic_and_signed_port_world_checks',
                            [reader.key(q),seed,list(scales)],calc)


def proposal(readers,q,models,kind,width,port_width):
    # The same physical design vector is used on two different grids. Each grid
    # contributes its own residual, active constraints, and complete physical columns.
    key=[[r.key(q) for r in readers],kind,width,port_width]
    def calc():
        blocks=[];values=[]
        for r,m in zip(readers,models,strict=True):
            obs=r.evaluation(q);J=m['J'];y=m['residual']
            if kind=='angular_peak':inds=obs['angular_rows']
            elif kind=='route_peak':inds=obs['direct_rows']
            else:inds=np.arange(len(y))
            if kind!='all_ridge':
                n=min(len(inds),384)
                if n<len(inds):inds=inds[np.argpartition(np.abs(y[inds]),-n)[-n:]]
            blocks.append(J[inds]);values.append(y[inds])
        M=np.concatenate(blocks);v=np.concatenate(values)
        scales=np.r_[np.full(3,port_width),np.full(len(q)-3,width)]
        G=M*scales
        if kind=='all_ridge':
            u,s,w=np.linalg.svd(G,full_matrices=False)
            h=-w.T@((u.T@v)*s/(s*s+(max(s[0]*.01,1.e-12))**2))
        else:
            n=len(v);ones=np.ones((n,1));A=np.vstack([np.column_stack((G,-ones)),np.column_stack((-G,-ones))])
            z=linprog(np.r_[np.zeros(len(q)),1.],A_ub=A,b_ub=np.r_[-v,v],
                      bounds=[(-1.,1.)]*len(q)+[(0,None)],method='highs')
            if not z.success:raise ArithmeticError(z.message)
            h=z.x[:-1]
        if not np.isfinite(h).all():raise ArithmeticError('nonfinite all-domain direction')
        return scales*h/max(1.,float(np.linalg.norm(h,ord=np.inf)))
    return readers[0].book.unit('R932_one_bounded_two_grid_all_axis_joint_port_and_bridge_step',key,calc)


def sample(r,q,obs,phase,steps,ref,refobs,factor,tol):
    key=[r.key(q),ref.key(q),float(factor),list(phase),steps,tol]
    def calc():return full_read(r,q,obs,phase,steps,FixedVelocity(ref,q,refobs,factor),tol)
    try:
        a=r.book.unit('R932_same_physical_work_velocity_sampled_on_a_complete_marked_shell',key,calc)
        summary=dict(valid=True,key=key,eta=a['full_phase_eta'],jac=a['minimum_phase_jacobian'],
            ball_squared=a['minimum_sampled_ball_squared_clearance'],k_tau=a['peak_sampled_principal_curvature_times_radius'],
            held=a['antipodal_pl_box_distance_lower'],diameter=a['finite_pl_diameter_upper'],
            held_cont=a['continuous_held_witness_lower'],D_cont=a['continuous_diameter_upper'],
            periodic_debit=a['sampled_periodicity_debit'],basis_displacement=a['base_image_hausdorff_change_upper'])
        if not all(np.isfinite(v) for k,v in summary.items() if k not in ('key','valid')):
            raise ArithmeticError('nonfinite complete contact or flow measurement')
        return summary,a
    except FAIL as e:return dict(valid=False,key=key,error=str(e)),None


def scores(readers,q,phase,steps,ref,factor,tol):
    refobs=ref.evaluation(q);pair=[]
    for r in readers:
        obs=r.evaluation(q);nsteps=steps*(1+int(r.independent))
        common,a=sample(r,q,obs,phase,nsteps,ref,refobs,factor,tol)
        own=common;difference=0.
        if ref.key(q)!=r.key(q):
            own,b=sample(r,q,obs,phase,nsteps,r,obs,factor,tol);difference=None
            if a is not None and b is not None:
                difference=r.book.unit('R932_full_common_and_independent_six_on_identical_material_nodes',
                    [common['key'],own['key']],lambda:max(float(np.max(np.abs(x['complete_world_six']-y['complete_world_six'])))
                         for x,y in zip(a['phases'],b['phases'],strict=True)))
        pair.append(dict(rows=r.key(q),route=obs['full_route_peak'],cap=obs['disk_target_peak'],
                         angular=obs['phase_zero_angular_spread'],rms=obs['rms_scaled'],
                         curvature_debit=obs['direct_geometry_debit'],common=common,own=own,
                         complete_flow_six_difference=difference))
    return pair


def deficits(row):
    if not row['common']['valid'] or not row['own']['valid'] or row['complete_flow_six_difference'] is None:return None
    d=[row['route'],row['cap'],row['rms'],row['curvature_debit']]
    for a in (row['common'],row['own']):
        d.extend([a['eta'],max(0.,a['k_tau']-1),max(0.,-a['ball_squared']),
                  max(0.,.30*a['diameter']-a['held']),max(0.,.20*a['diameter']-.610)])
        if a['jac']<=0:return None
    return np.array(d) if np.isfinite(d).all() and np.isfinite(row['complete_flow_six_difference']) else None


def better(candidate,previous):
    for a,b in zip(candidate,previous,strict=True):
        x,y=deficits(a),deficits(b)
        if x is None:return False
        if y is None:continue
        # Preserve every earned geometry inequality, and the common-velocity strain.
        for i in (3,5,6,7,8,10,11,12,13):
            if x[i]>max(y[i]*(1+1e-5),1.e-11):return False
        if x[4]>y[4]*(1.+1e-5)+1e-9 or x[9]>y[9]*(1.+1e-5)+1e-9:return False
        if np.linalg.norm(x)>=np.linalg.norm(y)-1.e-10*max(1.,np.linalg.norm(y)):return False
    return True


def qualified(pair,tol):
    for row in pair:
        x=deficits(row)
        if x is None or max(x[0],x[1],x[4],x[9],row['complete_flow_six_difference'])>tol:return False
        if any(x[j]>1.e-12 for j in (3,5,6,7,8,10,11,12,13)):return False
        if min(a['held_cont']-.30*a['D_cont'] for a in (row['common'],row['own']))<=0:return False
        if min(.610-.20*a['D_cont'] for a in (row['common'],row['own']))<=0:return False
    return True
