"""Third derivative and full material second derivative of the analytic entropy-level projection."""
import json
from pathlib import Path
import numpy as np


def third_derivative(field,x,mean):
    """D³H in world coordinates, from the third central moment of the Gibbs sites."""
    p=field.probability(x,mean)
    d=field.A[p['ids']]-p['mean']
    L=np.linalg.inv(np.eye(3)+2*field.b*p['covariance']/field.epsilon)
    projected=d@L
    return -4/(field.R*field.epsilon**2)*np.einsum(
        'n,ni,nj,nk->ijk',p['weights'],projected,projected,projected,optimize=True)


def projection_six(field,solver,input_six,*,start,warm):
    W=np.asarray(input_six)
    yy,a,_,report=solver(W[:,0],start=start,warm_mean=warm,differential=False)
    g=a['gradient'];H=a['hessian']
    lam=np.einsum('ni,ni->n',W[:,0]-yy,g)/np.sum(g*g,axis=1)
    K=solver.kkt(a,lam)
    opposite=np.zeros((len(W),4,2));opposite[:,:3]=W[:,1:3].transpose(0,2,1)
    deriv=np.linalg.solve(K,opposite)
    T=deriv[:,:3,:].transpose(0,2,1);dl=deriv[:,3,:]
    D3=np.stack([third_derivative(field,x,m) for x,m in zip(yy,a['mean'])])
    rhs=np.zeros((len(W),4,3))
    for j,(m,n) in enumerate(((0,0),(0,1),(1,1))):
        Hm=np.einsum('nij,nj->ni',H,T[:,m])
        Hn=np.einsum('nij,nj->ni',H,T[:,n])
        cubic=np.einsum('nijk,nj,nk->ni',D3,T[:,m],T[:,n])
        rhs[:,:3,j]=W[:,3+j]-dl[:,m,None]*Hn-dl[:,n,None]*Hm-lam[:,None]*cubic
        rhs[:,3,j]=-np.einsum('ni,ni->n',T[:,m],Hn)
    second=np.linalg.solve(K,rhs)[:,:3,:].transpose(0,2,1)
    return np.concatenate([yy[:,None],T,second],axis=1),a,report


def test_actual_dual_curve(field,points,means):
    out=[]
    rng=np.random.default_rng(34355)
    for x,m in zip(points,means):
        v=rng.normal(size=3);v/=np.linalg.norm(v)
        p=field.probability(x,m,full=True)
        w=p['weights'];active=w>1.e-30
        A=field.A[p['ids']][active];weights=w[active];weights=weights/weights.sum()
        center=weights@A
        d=A-center
        C=(d*weights[:,None]).T@d
        LH=np.linalg.inv(np.eye(3)+2*field.b*C/field.epsilon)
        beta=2*(LH@v)/field.epsilon
        score=d@beta
        sdf=np.sqrt(np.dot(weights,score**2))
        T=third_derivative(field,x,m)
        truth=np.einsum('ijk,k->ij',T,v)
        def H(step):
            h=step*score
            ww=weights*np.exp(h-h.max())
            ww/=ww.sum()
            dd=A-ww@A;cov=(dd*ww[:,None]).T@dd
            LL=np.linalg.inv(np.eye(3)+2*field.b*cov/field.epsilon)
            J=2/field.epsilon*(cov@LL)
            return (np.eye(3)-(J+J.T)/2)/field.R
        errors=[]
        for t in (.06,.03,.015,.0075):
            h=t/max(np.max(abs(score)),sdf,1.)
            fd=(H(h)-H(-h))/(2*h)
            err=float(np.linalg.norm(fd-truth)/max(1.,np.linalg.norm(truth)))
            errors.append([float(h),err])
        out.append(dict(physical_origin_shift=float(field.b*np.linalg.norm(m-center)),norm=float(np.linalg.norm(truth)),
                        errors=errors))
    return out
