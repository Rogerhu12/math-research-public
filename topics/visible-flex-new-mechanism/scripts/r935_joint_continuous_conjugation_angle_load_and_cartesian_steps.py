"""Joint finite conjugation angle, physical load and Cartesian increments on both complete end images."""
import numpy as np
from scipy.spatial.distance import pdist
from scipy.linalg import solve
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,edges
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import rates
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def angular_rows(C,B,q,cfg):
    A=C.six(q)[:,0];Y=B.six(q);T=Y[:,1:3];Y=Y[:,0];n=B.labels
    u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    v=np.cross(n,u);vel=np.cross(n,np.array([0.,0.,1.]))
    vel=np.einsum('nj,njd->nd',np.column_stack((np.sum(u*vel,axis=1),np.sum(v*vel,axis=1))),T)
    dx=pdist(A);dy=pdist(Y);D=dx.max();j=int(np.argmax(abs(dy-dx)));ii=edges(j,len(Y))
    chord=abs(dy[j]-dx[j])/2;reg=registration(A,Y,rounds=cfg['rounds'])
    out=[];details=[];goal=cfg['goal_fraction']+cfg['macro_margin']
    if chord>=reg['lower'] and min(dx[j],dy[j])>1e-12:
        beta=np.sign(dy[j]-dx[j])*np.dot(Y[ii[0]]-Y[ii[1]],vel[ii[0]]-vel[ii[1]])/(2*dy[j])
        if chord/D<goal:out.append(cfg['amplitude_weight']*beta/D)
        details.append(['chord',float(chord/D),float(beta/D)])
    else:
        for side in reg['components']:
            b=np.sqrt(max(0.,side['lower_squared']))
            if b<1e-12:continue
            ids=side['indices'];err=Y[ids]-A[ids]@side['rotation'].T-side['translation']
            deriv=np.sum((side['weights'][:,None]*err)*vel[ids])/b
            if b/D<goal:out.append(cfg['amplitude_weight']*deriv/D)
            details.append([side['parity'],float(b/D),float(deriv/D)])
    return np.asarray(out),details


def system(ch,peer,p,loads,cfg,ix):
    C,B,R=ch;end=value(p,1.);ax,dD,res,J=anchor(C,B,R,end,cfg,True)
    a,info=angular_rows(C,B,end,cfg)
    if len(a)!=len(res):raise ValueError('inconsistent material witness rows')
    e=rates(p,1.);dim=2+2*len(ix);M=np.zeros((dim,dim));rhs=np.zeros(dim)
    if len(res):
        cols=np.column_stack((a,J@e,J[:,ix],np.zeros((len(res),len(ix)))))
        M+=cols.T@cols;rhs-=cols.T@res
    tau=.1*ax['D'];de=dD@e
    for t in loads:
        q=value(p,t);rate=rates(p,t);w=t**3
        for K in (C,peer):
            _,r,J,dt=physical(K,q,tau,cfg,True)
            cols=np.column_stack((np.zeros(len(r)),J@rate+.1*dt*de,w*J[:,ix]+.1*dt[:,None]*dD[None,ix],w*(1-t)*J[:,ix]))
            M+=cols.T@cols;rhs-=cols.T@r
    return M,rhs,info


def directions(systems,dim,ix,cfg):
    H=sum(x[0] for x in systems);rhs=sum(x[1] for x in systems);scale=np.maximum(np.sqrt(np.maximum(0.,np.diag(H))),.05)
    A=H/scale[:,None]/scale[None,:]+cfg['ridge']**2*np.eye(len(scale))
    x=solve(A,rhs/scale,assume_a='pos')/scale
    x*=min(1.,cfg['angle_trust']/max(1.e-12,abs(x[0])),cfg['load_trust']/max(1.e-12,abs(x[1])),
           cfg['trust']/max(1.e-12,np.max(abs(x[2:]))))
    up=np.zeros((2,dim));up[:,ix]=x[2:].reshape(2,-1)
    return float(x[0]),float(x[1]),up
