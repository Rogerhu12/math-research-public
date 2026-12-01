"""Joint physical Cartesian updates of an integrable periodic projection on both conjugate legs."""
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_complete_positions_from_the_high_order_rotation_words_of_a_projective_sphere import temporal_factors


def time_columns(path,time,ids):
    _,d,g=temporal_factors(time,path.k,path.degree)
    if path.endpoint_gap is not None:
        p=np.zeros(2*path.degree);p[::2]=(-1.)**np.arange(1,path.degree+1)-1
        d=d-g*p
    if time==np.pi:
        d=np.zeros_like(d)
        if path.endpoint_gap is None:d[::2]=(-1.)**np.arange(1,path.degree+1)-1
    return d[ids]


def proxy(path,t,active):
    ch=path.chart;y=path.six(t);p=ch.P[:,:,active]
    return SimpleNamespace(X=y,L=ch.L,labels=ch.labels,weights=ch.weights,P=p,
            V=np.zeros_like(ch.V),dim=1+3*len(active),six=lambda dummy:y)


def full_rows(pair,turn,phases,active,temporal,opt,want_direction=False,upper_D=None):
    """Both material endpoints move. Finite D derivatives use the active initial diameter pair."""
    a,b=[proxy(p,np.pi,active) for p in pair]
    if want_direction:
        ax,dD,r,J=anchor(a,b,turn,None,opt,True)
        pe=time_columns(pair[0],np.pi,temporal)
        jac=lambda M,tp: (tp[None,:,None]*M[:,None,1:]).reshape(len(M),len(tp)*(M.shape[1]-1))
        endpoint_D=(pe[:,None]*dD[None,1:]).ravel()
        nd=len(endpoint_D);H=np.zeros((nd,nd));v=np.zeros(nd)
        if len(r):
            z=jac(J,pe);H+=z.T@z;v-=z.T@r
    else:ax=anchor(a,b,turn,None,opt,False)
    radius=.1*ax['D'] if upper_D is None else float(np.nextafter(float(Q(upper_D)/10),np.inf))
    obs=[]
    for side,path in enumerate(pair):
        for t in phases:
            body=proxy(path,t,active)
            if want_direction:
                o,r,J,dr=physical(body,None,radius,opt,True)
                z=jac(J,time_columns(path,t,temporal))
                if upper_D is None:z+=.1*dr[:,None]*endpoint_D[None,:]
                H+=z.T@z;v-=z.T@r
            else:o=physical(body,None,radius,opt)
            o.update(leg=side,angle=float(t));obs.append(o)
    summary=dict(anchor=ax,eta=max(v['eta'] for v in obs),curvature=max(v['curvature_ratio'] for v in obs),
            ball_gap=min(v['ball_gap'] for v in obs),distinct=min(v['closest_distinct_sample'] for v in obs),
            material_lower_over_sample_D=ax['material_ratio_to_observed_D'],radius=radius,
            phase_details=obs)
    return (summary,H,v) if want_direction else summary


def score(rows):
    eta=max(r['eta'] for r in rows);curv=max(r['curvature'] for r in rows)
    ball=min(r['ball_gap'] for r in rows);mat=min(r['material_lower_over_sample_D'] for r in rows)
    return eta+1.2*max(0.,curv-1.)+2.*np.sqrt(max(0.,-ball))+2.7*max(0.,.31-mat)


def actual_steps(build,co,grids,active,tids,phases,opt,rounds=2):
    hist=[];out=np.array(co,copy=True)
    for step in range(rounds):
        H=None;v=None;base=[]
        for g in grids:
            pair=[build(ch,out) for ch in g[:2]]
            r,A,b=full_rows(pair,g[2],phases,active,tids,opt,True)
            H=A if H is None else H+A;v=b if v is None else v+b;base.append(r)
        diag=np.maximum(np.sqrt(np.maximum(np.diag(H),0)),.02)
        cf=cho_factor(H/diag[:,None]/diag[None,:]+.08**2*np.eye(len(diag)),lower=True)
        direction=(cho_solve(cf,v/diag)/diag).reshape(len(tids),len(active),3)
        direction*=min(1.,.3/max(1.e-15,np.linalg.norm(direction)))
        best=(score(base),out,0.);tests=[]
        for step_size in (1.,.45,.15,.04):
            trial=out.copy()
            trial[tids[:,None],active[None,:]]+=step_size*direction
            try:
                observed=[full_rows([build(ch,trial) for ch in g[:2]],g[2],phases,active,tids,opt) for g in grids]
                loss=score(observed);tests.append(dict(step=step_size,score=loss,grids=observed))
                if loss<best[0]:best=(loss,trial,step_size)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                tests.append(dict(step=step_size,error=repr(exc)))
        hist.append(dict(which=step,base=base,selected_step=best[2],trials=tests));out=best[1]
        if not best[2]:break
    return out,hist


def final_ends(world,chartpair,body,paths,config):
    reads=[p.six(np.pi)[:,0] for p in paths]
    reg=registration(*reads,rounds=config['rounds'])
    return endpoint(body,chartpair[0],reg,config)
