"""Finite convex branches for a common integrable material gradient at several physical phases."""
import numpy as np
from scipy.optimize import linprog
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def cone_rows(bend,S,phases,g,D,co):
    R=np.linalg.inv(np.linalg.cholesky(g));u=bend.coordinate(S,co);s=u[:,0]
    f=bend.material_field(S)[1]
    grad=u[:,1:3];jac=s[:,None,None]*(1.-s[:,None,None])*f[:,1:3]+(1.-2.*s)[:,None,None]*grad[:,:,None]*f[:,0,None,:]
    gc=(R@grad[:,:,None])[:,:,0];J=R@jac;groups=[]
    for t,x in phases:
        y=bend.apply(x,S,t,co);err,K,*_=spectra(y,g)
        worst=np.max(np.abs(err),axis=1);curv=np.max(np.abs(K),axis=1)*(.1*D)
        v=bend.rotated_velocity(x,u,t);l=np.linalg.norm(v,axis=1)
        selected=np.flatnonzero((l>1.e-9*bend.d)&(s>1.e-7)&(s<1.-1.e-7))
        if not len(selected):continue
        ids=selected[np.unique(np.r_[np.argsort(worst[selected])[-75:],np.argsort(curv[selected])[-25:],
                                      np.linspace(0,len(selected)-1,min(45,len(selected)),dtype=int)])]
        T=x[ids,1:3];R0=R[ids];U=R0@T
        beta=(U@v[ids,:,None])[:,:,0]/l[ids,None]
        V=np.eye(2)[None]-U@U.swapaxes(1,2)+beta[:,:,None]*beta[:,None,:]
        eig,frame=np.linalg.eigh(V)
        s0=frame.swapaxes(1,2)@(l[ids,None,None]*gc[ids,:,None]+beta[:,:,None])
        ds=frame.swapaxes(1,2)@(l[ids,None,None]*J[ids])
        alt=frame.swapaxes(1,2)@beta[:,:,None]
        groups.append((eig,s0[:,:,0],ds,alt[:,:,0],ids,t))
    return groups


@measured('B0_global_integrable_material_logit_steps_from_common_point_gradient_spectral_cones')
def cone_offer(bend,S,source,g,D,co,ratio,reflected=False):
    groups=cone_rows(bend,S,source,g,D,co);n=len(co)
    if not groups:return None,dict(error='no nonzero rotation velocities on a free material gradient')
    eig=np.concatenate([v[0] for v in groups]);a=np.concatenate([v[1] for v in groups]);J=np.concatenate([v[2] for v in groups])
    alt=np.concatenate([v[3] for v in groups]);lower=float(np.max(np.abs(eig[:,0])))
    raw=a[:,:,None]*a[:,None,:]-np.eye(2)[None]*eig[:,None,:]
    baseline=float(np.max(np.abs(np.linalg.eigvalsh(raw))))
    eta=max(ratio*baseline,lower+max(1e-8,1e-9*lower))
    high=np.sqrt(eta+eig);sel=eig[:,1]>eta
    gap=eta-eig[sel,0];excess=eig[sel,1]-eta
    sign=np.where((alt if reflected else a)[sel,1]>=0.,1.,-1.)
    if reflected:sign=-sign
    B=bend.material_field(S)[1][:,0]
    inequalities=[];bounds=[]
    def values(z):
        q=z/high;upper=np.linalg.norm(q,axis=1)-1.
        lo=z[sel];v=np.sqrt(excess)*np.hypot(1.,lo[:,0]/np.sqrt(gap))-sign*lo[:,1]
        return upper,v
    def add(x):
        z=a+np.einsum('nik,k->ni',J,x);upper,lower_side=values(z)
        UU=np.argsort(upper)[-min(44,len(upper)):]
        q=z[UU]/high[UU];norm=np.linalg.norm(q,axis=1);der=q/(high[UU]*np.maximum(norm[:,None],1.e-14))
        up=np.einsum('ni,nik->nk',der,J[UU])
        inequalities.extend(up);bounds.extend(up@x-upper[UU])
        if len(lower_side):
            kk=np.argsort(lower_side)[-min(44,len(lower_side)):]
            lo=z[sel][kk]
            m=np.sqrt(excess[kk])*lo[:,0]/(gap[kk]*np.hypot(1.,lo[:,0]/np.sqrt(gap[kk])))
            low=m[:,None]*J[sel][kk,0]-sign[kk,None]*J[sel][kk,1]
            inequalities.extend(low);bounds.extend(low@x-lower_side[kk])
        return max(float(upper.max()),float(lower_side.max(initial=-np.inf)))
    x=np.zeros(n);best=x.copy();initial=add(x);best_score=initial;track=[]
    for it in range(7):
        A=np.column_stack((np.asarray(inequalities),-np.ones(len(bounds))))
        # The value trust region is imposed at all supplied actual labels, separately
        # from the model metric constraints. Every accumulated cut uses a common coefficient vector.
        tr=np.column_stack((B,np.zeros(len(B))))
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack((A,tr,-tr)),
                   b_ub=np.r_[bounds,np.full(2*len(B),1.)],bounds=[(-.60,.60)]*n+[(-1.,None)],method='highs')
        if not lp.success:break
        x=lp.x[:-1];score=add(x);track.append(dict(model=float(lp.fun),observed=score))
        if score<best_score:best=x.copy();best_score=score
        if score<=lp.fun+1.e-6:break
    rec=dict(fixed_value_local_floor=lower,current_selected_metric_error=baseline,goal_eta=eta,reflected=reflected,
             initial_conic_slack=initial,best_conic_slack=best_score,cuts=track,active_phase_labels=[(v[-1],v[-2]) for v in groups])
    return (co+best if best_score<initial-1e-9 else None),rec
