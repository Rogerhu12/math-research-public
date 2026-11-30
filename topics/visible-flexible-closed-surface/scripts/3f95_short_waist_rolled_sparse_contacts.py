"""Solve the same physical contact LP with sparse Jacobian rows and streamed Riesz inverses."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack


def pack(pairs):
    return [(csr_matrix(J.reshape(len(y),-1)),y) for J,y in pairs]


def prices(rows,walls,metric,newton,peak,return_vector):
    pairs=rows+walls
    jac=vstack([j for j,y in pairs],format='csr')
    b=np.concatenate([y for j,y in pairs])
    nc=sum(len(y) for j,y in rows)
    n=len(b)
    shape=(2*metric.nr,newton.size//(2*metric.nr*3),3)
    def solve_rows(a):
        return metric.inverse(a.reshape((-1,*shape))).reshape(len(a),-1)
    gram=np.empty((n,n))
    for lo in range(0,n,8):
        hi=min(n,lo+8)
        gram[:,lo:hi]=jac@solve_rows(jac[lo:hi].toarray()).T
    assert np.max(abs(gram-gram.T))<2e-9*max(1,np.max(abs(gram)))
    norms=np.sqrt(np.maximum(1e-18,np.diag(gram)))
    scales=peak/np.median(norms[:nc])/norms
    green=gram*scales
    physical=[newton] if return_vector is None else [newton,return_vector]
    A=np.column_stack([green,-green,*[jac@v.ravel() for v in physical],-np.r_[np.ones(nc),np.zeros(n-nc)]])/peak
    objective=np.r_[np.full(2*n,1e-5),np.zeros(len(physical)),1.]
    A=np.vstack([A,np.r_[np.ones(2*n),np.zeros(len(physical)+1)]])
    bounds=[(0,None)]*(2*n)+[(-1,1)]+[(0,1)]*(len(physical)-1)+[(0,None)]
    def propose(radius):
        result=linprog(objective,A_ub=A,b_ub=np.r_[-b/peak,radius],bounds=bounds,method='highs')
        if not result.success:return None
        x=result.x
        weights=(x[:n]-x[n:2*n])*scales
        beta=x[2*n:-1]
        z=solve_rows(np.asarray(jac.T@weights)[None,:]).reshape(newton.shape)
        delta=z+sum(q*v for q,v in zip(beta,physical))
        return delta,float(beta[0]) if len(beta)==1 else beta.tolist(),float(x[-1])
    return propose
