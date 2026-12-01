"""Choose one common translating frame per true edge and project closed two-axis coframes into its free XYZ fields."""
import numpy as np
from scipy.optimize import linprog
from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import time_derivatives
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import envelope,xyz_weights
from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import product
from r938_one_twist_circle_of_two_material_axes_between_the_actual_helical_endpoint_frames import interpolate
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import weights


def select_frame(blocks, times, limit, max_sites):
    """Select V from finite proposals using true transverse spectra on both grids at every listed fraction."""
    spectra=[];design=[]
    for block in blocks:
        W=block.mesh.W
        for t in times:
            value,speed=time_derivatives(block.grid,np.full(len(W),t),1)
            T=W@value[:,1:3];_,sv,frame=np.linalg.svd(T,full_matrices=True)
            spectrum=sv**2;b=speed[:,0]
            amp=envelope(block.rate,t)[:,0]
            spectra.append((T,b,amp))
            take=np.argsort(spectrum[:,0])[-max_sites:]
            design.append((spectrum[take],frame[take],b[take],amp[take]))
    eig=np.concatenate([x[0] for x in design]);frame=np.concatenate([x[1] for x in design])
    b=np.concatenate([x[2] for x in design]);amp=np.concatenate([x[3] for x in design])
    def assess(v):
        allerr=[]
        for T,velocity,weight in spectra:
            U=velocity+weight[:,None]*v
            scale=np.max(abs(U),axis=1);moving=scale>0.
            n=np.divide(U,scale[:,None],out=np.zeros_like(U),where=moving[:,None])
            n[moving]/=np.linalg.norm(n[moving],axis=1)[:,None]
            P=T-(T@n[:,:,None])*n[:,None]
            ev=np.linalg.eigvalsh(P@P.swapaxes(1,2))
            err=abs(ev[:,1]-1.)
            err[~moving]=np.maximum(err[~moving],abs(ev[~moving,0]-1.))
            allerr.append(err)
        err=np.concatenate(allerr);k=max(1,len(err)//50)
        return (float(err.max()),float(np.mean(np.partition(err,-k)[-k:])),float(np.max(abs(v))))
    candidates=[np.zeros(3)]
    # For each sheet of an upper transverse cone, inscribed angular tangent inequalities give
    # finite LP proposals. The actual transverse spectrum over all observations chooses among them.
    upper=max(1.000001,1.+.55*(float(eig[:,0].max())-1.))
    use=(eig[:,1]<upper)&(upper<eig[:,0])
    if np.any(use):
        E=eig[use];F=frame[use];b0=b[use]
        signs=np.array((1.,-1.))
        seeds=[np.zeros(3),*list(np.concatenate((np.eye(3),-np.eye(3)))*limit)]
        theta=np.arange(12)*(2.*np.pi/12)
        a=np.sqrt((E[:,0]-upper)/(upper-E[:,1]));c=np.sqrt((E[:,0]-upper)/upper)
        U=(a[:,None,None]*F[:,1,None]*np.cos(theta)[None,:,None]
           +c[:,None,None]*F[:,2,None]*np.sin(theta)[None,:,None])
        for seed in seeds:
            sign=signs[(np.einsum('ni,ni->n',F[:,0],b0+amp[use,None]*seed)<0.).astype(int)]
            M=U-(sign[:,None]*F[:,0])[:,None]
            rhs=-np.einsum('nki,ni->nk',M,b0).ravel()
            A=np.column_stack(((amp[use,None,None]*M).reshape(-1,3),-np.ones(len(rhs))))
            sol=linprog([0.,0.,0.,1.],A_ub=A,b_ub=rhs,
                        bounds=[(-limit,limit)]*3+[(0.,None)],method='highs')
            if sol.success:candidates.append(sol.x[:3].copy())
    scores=[assess(x) for x in candidates];picked=min(range(len(scores)),key=scores.__getitem__)
    return candidates[picked],dict(trial_frames=len(candidates),moving_frame=candidates[picked].tolist(),
            baseline=scores[0],chosen=scores[picked],upper_proposal=upper,used_cones=int(np.sum(use)),
            observations=sum(len(y) for _,y,_ in spectra),scope='sampled translated transverse spectra over both complete grids')


def circle_mode(blocks, times, trust, sites):
    """Project one finite two-axis target into interior time modes; every spatial correction is an actual XYZ field."""
    n=blocks[0].spatial.shape[2];N=np.zeros((6*n,6*n));rhs=np.zeros((6*n,3));report=[]
    for block in blocks:
        T=np.einsum('nai,rnij->rnaj',block.mesh.W,block.grid[:,:,1:3],optimize=True)
        # Both different ends and all intermediate fractions contribute to choosing observations.
        bad=np.zeros(T.shape[1])
        for t in (0.,*times,1.):
            F=np.tensordot(weights(float(t)),T,axes=(0,0));ev=np.linalg.eigvalsh(F@F.swapaxes(1,2))
            bad=np.maximum(bad,np.maximum(1.-ev[:,0],ev[:,1]-1.))
        ids=np.unique(np.r_[np.argsort(bad)[-sites:],np.linspace(0,len(bad)-1,min(sites,len(bad)),dtype=int)])
        target,note=interpolate(T[:,ids],times)
        for h in times:
            S=product(envelope(block.rate[ids],h),block.spatial[ids]);B=block.mesh.W[ids]@S[:,1:3]
            delta=np.tensordot(weights(float(h)),target-T[:,ids],axes=(0,0))
            ww=xyz_weights(h)[:-1]
            J=np.einsum('i,nak->naik',ww,B).reshape(-1,6*n)
            N+=J.T@J/len(ids);rhs+=J.T@delta.reshape(-1,3)/len(ids)
        report.append(dict(material_labels=len(ids),**note))
    scale=np.sqrt(np.maximum(1.e-8,np.diag(N)))
    d=np.linalg.solve(N/(scale[:,None]*scale[None])+1.e-3*np.eye(6*n),rhs/scale[:,None])/scale[:,None]
    d=d.reshape(6,n,3);d*=min(1.,trust/max(1.e-14,float(np.max(abs(d)))))
    return np.concatenate((d,np.zeros((1,n,3)))),report


def mix(base,mode,rows,clocks,peaks,active,guard):
    """A joint direction and the projected frame proposal can assist or oppose each other."""
    cx=np.zeros_like(clocks);shape=np.zeros_like(mode)
    if base is not None:cx,shape=base
    # Running with weight 0 on the existing motion leaves each signed circle coefficient available.
    A=[];b=[];slot={e:i for i,e in enumerate(active)}
    for kind,value,e,C,Z in rows:
        i=slot[e];db=float(C@cx[i]+np.sum(Z*shape[i]));dm=float(np.sum(Z*mode[i]))
        r=np.zeros(6);r[:2]=[db/peaks[kind],dm/peaks[kind]];r[2+kind]=-1.
        A.append(r);b.append(-value/peaks[kind])
    if not A:return base,dict(proposal='no physical observations')
    result=linprog([0.,0.,1.,.50,.65,.45],A_ub=A,b_ub=b,
                   bounds=[(0.,1.),(-1.,1.)]+[(0.,1.08)]*4,method='highs')
    if not result.success:return base,dict(status=int(result.status),message=result.message)
    a,b=result.x[:2]
    choice=(a*cx,a*shape+b*mode)
    if float(np.max(np.sum(abs((clocks+choice[0])[:,:-5]),axis=1)))>guard+1.e-8:
        return base,dict(reason='mixed proposal exceeded available clock variation')
    return choice,dict(generic=float(a),projected_circle=float(b),normalized_prediction=result.x[2:].tolist())
