"""World-jet projection using a single prescribed shape sign on every positive annulus."""
import numpy as np
from scipy.linalg import lstsq
import r938_exchange_the_actual_metric_curvature_and_moving_normal_ball_extrema_of_the_frozen_spindle_world as prior
sp=prior.sp


def targets(W,param,B,sign,count):
    p,v,acc,lam,prime=param;T,U,N,area=sp.unit_columns(W,lam,p)
    E,_,F=np.linalg.svd(np.stack((T,U),axis=2),full_matrices=False);Q=E@F
    t,u=Q[:,:,0],Q[:,:,1];n=np.cross(u,t)
    H=np.empty((len(p),2,2));H[:,0,0]=sp.dot(W[3],n)/lam**2;H[:,1,1]=sp.dot(W[5],n)/p**2
    H[:,0,1]=H[:,1,0]=sp.dot(W[4],n)/(p*lam)
    eig,vec=np.linalg.eigh(H);K=(v*prime-acc*lam)/(lam**3*p)
    if abs(K).max()>=B*B:raise ArithmeticError('The curvature box is not real')
    old=np.full(len(p),np.inf);fit=np.zeros_like(eig)
    for sigma in (-1,1):
        for w in np.linspace(0.,1.,count):
            A=sigma*((1-w)*np.sqrt(abs(K))+w*B);b=np.divide(K,A,out=np.zeros_like(K),where=abs(A)>1e-16)
            q=np.sort(np.stack((A,b),axis=1),axis=1);cost=np.sum((q-eig)**2,axis=1)
            choose=(cost<old)&((K<=0)|(sigma==sign))
            old[choose]=cost[choose];fit[choose]=q[choose]
    if not np.isfinite(old).all():raise ArithmeticError('No common-sign curvature pair')
    M=(vec*fit[:,None,:])@vec.transpose(0,2,1)
    return np.stack((t,u,M[:,0,0,None]*n,M[:,0,1,None]*n,M[:,1,1,None]*n))


def signed_read(W,params,B,sign):
    p,v,acc,lam,prime=params
    _,_,_,_,ev,V,cur,axes=prior.features(W,p,lam);K=(v*prime-acc*lam)/(lam**3*p)
    good=K>0
    if not np.any(good):raise ArithmeticError('No positive annulus was sampled')
    sk=np.min(sign*cur,axis=1)
    wrong=np.maximum(0.,K/B-sk)
    return dict(gaussian_residual=float(np.max(abs(cur.prod(axis=1)-K))),
        maximum_positive_island_shortfall=float(wrong[good].max()),same_sign_target=int(sign),
        positive_samples=int(good.sum()),samples_with_wrong_sign=int(np.sum(good&(sk<=0))),
        samples_with_two_opposite_to_target=int(np.sum(good&(np.max(sign*cur,axis=1)<0))))


def solve(grid,W,indices,param,B,H,op,weight,sign,extra):
    bas,fac=grid.basis,grid.f
    p,v,acc,lam,prime=(q[indices] for q in param);Y=W[:,indices]
    g,k,n,area,rad=sp.geometry(Y,lam,p);tar=targets(Y,(p,v,acc,lam,prime),B,sign,op['shape_levels'])
    here=grid.given[indices];specific=grid.cauchy[:,indices]
    if here.any():
        tar[:,here]=sp.cov(specific[:,here],p[here],v[here],lam[here],prime[here])
    delta=tar-sp.cov(Y,p,v,lam,prime);G=(1+(g/op['metric_focus'])**2)**.5
    K=(1+(np.maximum(0,k/B-.7)*op['curvature_focus'])**2)**.5
    G=np.minimum(G,4);K=np.minimum(K,5);G[here]*=op['cauchy_first'];K[here]*=op['cauchy_second']
    wt=np.stack((G,G,weight*K,weight*K*2**.5,weight*K));blocks=[];dx=[];stats=[]
    for xyz in range(3):
        C=sp.basis_rows(bas,fac,indices,xyz,p,v,lam,prime)
        A=(wt[:,:,None]*C).reshape(-1,bas.n);b=(wt*delta[:,:,xyz]).ravel()
        if here.any():
            pos=bas.matrix(fac,0,0,xyz,indices[here]);A=np.vstack((A,op['cauchy_position']*pos))
            b=np.r_[b,op['cauchy_position']*(specific[0,here,xyz]-Y[0,here,xyz])]
        norms=np.linalg.norm(A,axis=0).clip(1e-10);D=A/norms
        y,_,rank,sv=lstsq(np.vstack((D,op['damping']*np.eye(bas.n))),np.r_[b,np.zeros(bas.n)],lapack_driver='gelsd');x=y/norms
        info=D.T@D+op['damping']**2*np.eye(bas.n)
        blocks.append(np.linalg.solve(info,np.eye(bas.n))/norms[:,None]/norms[None,:]);dx.append(x)
        stats.append(dict(rank=int(rank),norm=float(np.linalg.norm(A@x-b))))
    answer=np.concatenate(dx);J,b=extra
    if len(b):
        P=np.vstack([a@J[:,j*bas.n:(j+1)*bas.n].T for j,a in enumerate(blocks)])
        f=op['constraint_weight']*np.sqrt(len(indices)/len(b))
        answer+=P@np.linalg.solve(J@P+np.eye(len(b))/f**2,b-J@answer)
    return answer,dict(sites=len(indices),negative_cauchy_targets=int(here.sum()),ball_rows=len(b),coordinates=stats)
