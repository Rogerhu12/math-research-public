"""Finite metric and both-sign ordered normal-ball supports for one common tetrahedral Bernstein correction."""
import numpy as np
from scipy.optimize import minimize
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rows(model,records,base,q,eta):
    allrows=[];limits=[];peak_metric=-np.inf;peak_contact=-np.inf
    for t,X,h,F,pairs in records:
        if t==0.:continue
        M=model.at_time(F,t);y0=model.apply(X,F,t,base);y=model.apply(X,F,t,q)
        L=np.linalg.inv(np.linalg.cholesky(h));A0=L@y0[:,1:3];A=L@y[:,1:3];J=L@M[:,1:3]
        upper=A@A.swapaxes(1,2);lower=A0@A.swapaxes(1,2)+A@A0.swapaxes(1,2)-A0@A0.swapaxes(1,2)
        for hand,mat,old,threshold in ((1.,upper,A,1.+eta),(-1.,lower,A0,eta-1.)):
            ev,vec=np.linalg.eigh(hand*mat);high=ev[:,-1]-threshold;peak_metric=max(peak_metric,float(high.max()))
            ids=np.argsort(high)[-6:];ids=ids[high[ids]>0.]
            if len(ids):
                v=vec[ids,:,-1];j=np.einsum('ni,nim->nm',v,J[ids]);b=np.einsum('ni,nic->nc',v,old[ids])
                allrows.append((2.*hand*j[:,:,None]*b[:,None,:]).reshape(len(ids),-1));limits.append(high[ids])
        if len(pairs):
            i,j=pairs.T;T0=y0[i,1:3];d0=y0[j,0]-y0[i,0];d=y[j,0]-y[i,0]
            alpha=np.linalg.solve(T0@T0.swapaxes(1,2),(T0@d0[:,:,None]))[:,:,0]
            residual=d-(alpha[:,None,:]@y[i,1:3])[:,0];n=np.linalg.norm(residual,axis=1)
            defect=(.2*model.D*n-2.*np.sum(d0*d,axis=1)+np.sum(d0*d0,axis=1))/model.D**2
            base_res=d0-(alpha[:,None,:]@T0)[:,0]
            start=(.2*model.D*np.linalg.norm(base_res,axis=1)-np.sum(d0*d0,axis=1))/model.D**2
            high=defect-.85*np.maximum(0.,start)-1.e-12;peak_contact=max(peak_contact,float(high.max()))
            ii=np.argsort(high)[-8:];ii=ii[high[ii]>0.]
            if len(ii):
                U=M[j[ii],0]-M[i[ii],0];W=U-np.einsum('nh,nhm->nm',alpha[ii],M[i[ii],1:3])
                right=np.divide(residual[ii],n[ii,None],out=np.zeros_like(residual[ii]),where=n[ii,None]>0.)
                grad=(.2*model.D*W[:,:,None]*right[:,None,:]-2.*U[:,:,None]*d0[ii,None,:])/model.D**2
                allrows.append(grad.reshape(len(ii),-1));limits.append(high[ii])
    if not np.isfinite(peak_contact):peak_contact=None
    if not allrows:return np.zeros((0,q.size)),np.zeros(0),peak_metric,peak_contact
    return np.vstack(allrows),np.concatenate(limits),peak_metric,peak_contact


@measured('B0_true_finite_upper_Gram_lower_support_and_two_normal_orders_in_the_same_spatial_weight_coefficients')
def cuts(model,records,q0,proposal,end_F,end_X,len0,mode,ratio,eta):
    q,_=model.end(end_F,end_X,proposal,len0,ratio,mode)
    if q is None:return None,dict(unavailable_chord=True)
    hist=[]
    for _ in range(5):
        A,b,gm,bm=rows(model,records,q0,q,eta);hist.append((gm,bm,len(b)))
        if not len(b):break
        sel=np.argsort(b)[-min(85,len(b)):];A=A[sel];b=b[sel]
        s=np.maximum(np.linalg.norm(A,axis=1),1.e-11);B=A/s[:,None];rhs=b/s
        gram=B@B.T+2.e-5*np.eye(len(B))
        def loss(v):return .5*v@gram@v-rhs@v
        opt=minimize(loss,np.zeros(len(B)),jac=lambda v:gram@v-rhs,method='L-BFGS-B',
                     bounds=[(0.,None)]*len(B),options=dict(maxiter=100,ftol=1.e-13))
        step=(B.T@opt.x).reshape(q.shape)
        axes=np.max(np.linalg.norm(step,axis=1));step*=min(1.,.2/max(1.e-12,axes))
        if not np.isfinite(step).all():break
        trial,_=model.end(end_F,end_X,q-step,len0,ratio,mode)
        if trial is None:break
        q=trial
    A,b,gm,bm=rows(model,records,q0,q,eta)
    return q,dict(support_iterations=hist,model_relative_tolerance=eta,final_metric_support_excess=gm,
        final_ball_support_excess=bm,all_listed_supports_attained=len(b)==0,
        proof_scope='floating selected points, both normal signs; unlisted points and continuous time require their own checks')
