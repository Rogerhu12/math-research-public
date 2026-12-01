"""Use every temporal Gram coefficient in the same Cartesian correction at selected true material labels."""
from types import SimpleNamespace
import numpy as np
from numpy.polynomial.legendre import leggauss
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import Shape,full_numerator,evalp


def sym(a):
    return np.stack((a[:,0,0],np.sqrt(2.)*a[:,0,1],a[:,1,1]),axis=1)


def all_coefficients(c,parent,controls,spec,role,order,columns,step,limit):
    ids=np.unique(np.mod(np.rint(np.arange(min(limit,len(c.X)))*len(c.X)/min(limit,len(c.X))).astype(int)+step,len(c.X)))
    small=SimpleNamespace(**{k:getattr(c,k)[ids] for k in ('X','V','P','L','labels','weights')})
    N,D=full_numerator(small,parent,controls,spec)
    # T=d dN-N dd has degree <= n+d. The linearized Gram products have degree <=4(n+d).
    degree=len(N)+len(D)-2
    nodes,weights=leggauss(2*degree+1)
    mat_weights=np.maximum(small.weights,0)
    if not np.any(mat_weights):raise ValueError('the selected physical chart has no positive weight')
    mat_weights=mat_weights/np.sum(mat_weights)
    K=len(columns);H=np.zeros((K,K));rhs=np.zeros(K);rows=[];old=0.
    for l,r in ((0.,.5),(.5,1.)):
        dref=evalp(D,(l+r)/2)[:,0]
        for node,gauss in zip(nodes,weights,strict=True):
            t=(l+r+(r-l)*node)/2
            w=np.sqrt((r-l)*gauss/2*mat_weights)*(evalp(D,t)[:,0]/dref)**4
            y=Shape(small,t,parent,controls,spec,role,order,columns,(N,D))
            T=small.L@y.X[:,1:3]
            cols=y.P.reshape(len(ids),6,K,3)[:,1:3]
            U=np.einsum('nij,njkd->nikd',small.L,cols)
            err=w[:,None]*sym(T@T.transpose(0,2,1)-np.eye(2))
            grad=np.einsum('nid,njkd->nijk',T,U)
            J=w[:,None,None]*np.stack((2*grad[:,0,0],np.sqrt(2.)*(grad[:,0,1]+grad[:,1,0]),2*grad[:,1,1]),axis=1)
            mat=J.reshape(-1,K);v=err.reshape(-1)
            H+=mat.T@mat;rhs-=mat.T@v;old+=v@v
            rows.append((w,err,T,U))
    return H,rhs,old,rows,ids.tolist(),len(nodes)


def finite_step(rows,dx):
    q=np.zeros(5)
    for w,err,T,U in rows:
        du=np.einsum('nikd,k->nid',U,dx)
        J=du@T.transpose(0,2,1);J=w[:,None]*sym(J+J.transpose(0,2,1))
        K=w[:,None]*sym(du@du.transpose(0,2,1))
        q+=np.asarray([np.sum(err*err),2*np.sum(err*J),np.sum(J*J)+2*np.sum(err*K),2*np.sum(J*K),np.sum(K*K)])
    return q
