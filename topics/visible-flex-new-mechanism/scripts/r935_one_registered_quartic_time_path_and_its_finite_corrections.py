"""One all-load polynomial in shared Cartesian controls, including the measured earlier endpoint."""
import numpy as np
from r935_global_twofold_stresses_and_higher_spatial_corrections import basis


def enlarge(q,old,modes):
    q=np.asarray(q,dtype=float);out=np.zeros(1+3*len(modes));out[0]=q[0]
    ix={key:i for i,key in enumerate(modes)}
    for k,label in enumerate(old):
        i=ix[tuple(label)];out[1+3*i:4+3*i]=q[1+3*k:4+3*k]
    return out


def path(coeff,h,end,mid):
    z=[coeff[0]]+[coeff[j]*h**j for j in range(1,5)]+[end+mid,-mid]
    return z


def value(poly,t):
    q=poly[-1].copy()
    for v in poly[-2::-1]:q=q*t+v
    return q


def stress_row(S,C,q,ix):
    Z=C.six(q)-C.X;blocks=[]
    for start in range(0,len(ix),16):
        js=ix[start:start+16];width=len(js)
        D=np.zeros((C.dim,width));D[js,np.arange(width)]=1.
        J=basis(C,D)
        blocks.append(S.cross(Z,J)+S.linear_defect(J))
    return np.hstack(blocks)


def refine(C,S,poly,ts,goal,cfg,ix):
    from scipy.linalg import solve
    from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import grade
    N=2*len(ix);HH=np.zeros((N,N));rhs=np.zeros(N)
    for t in ts:
        q=value(poly,t);obs,r,J=grade(C,q,.2,goal if t==1 else 0.,cfg,True)
        cut=S.inspect(C,q);r=np.r_[r,cfg['stress_weight']*cut['whole_residual']/S.eta_mass]
        K=np.vstack((J[:,ix],cfg['stress_weight']*stress_row(S,C,q,ix)/S.eta_mass))
        w=t**5;J=np.column_stack((w*K,w*(1-t)*K));HH+=J.T@J;rhs-=J.T@r
    return HH,rhs


def direction(systems,dim,ix,ridge,trust):
    from scipy.linalg import solve
    HH=sum(v[0] for v in systems);rr=sum(v[1] for v in systems)
    scale=np.maximum(np.sqrt(np.maximum(0,np.diag(HH))),.06)
    H=HH/scale[:,None]/scale[None,:]+ridge**2*np.eye(len(scale))
    d=solve(H,rr/scale,assume_a='pos')/scale
    d*=min(1.,trust/max(1e-12,np.max(np.abs(d))))
    v=np.zeros((2,dim));v[:,ix]=d.reshape(2,-1);return v


def score(C,S,poly,ts,goal,cfg):
    from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import grade
    obs=[];loss=[]
    for t in ts:
        q=value(poly,t);r=grade(C,q,.2,goal if t==1 else 0.,cfg);k=S.inspect(C,q)
        if r['closest_distinct_sample']<1e-10:raise ValueError('two sampled labels have nearly coincident images')
        mu=(np.log1p(r['eta'])+.4*np.log1p(r['rms'])+3.0*max(0.,r['curvature_ratio']-1)
            +4.0*max(0.,-r['min_normal_ball_squared_gap_in_tau_units'])
            +cfg['stress_weight']*np.log1p(k['quadrature_relative_necessary_floor']))
        if t==1:mu+=cfg['amplitude_weight']*max(0.,goal-r['registration_lower'])
        loss.append(mu);obs.append(dict(load=t,physical=r,weak_stress=k))
    return float(max(loss)+.22*np.mean(loss)),obs
