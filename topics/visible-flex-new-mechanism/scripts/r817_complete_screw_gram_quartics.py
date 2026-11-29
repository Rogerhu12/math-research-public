"""Complete 28-monomial RMS matrices for R817 and bounded simultaneous six-coordinate trials.

The maps in this file have no empirical fit coefficients. Each matrix comes
from original material rows and their exact quadratic identity. Scientific
callers retain the zero-field measurements and reevaluate all selected real fields.
"""
import itertools
import numpy as np
from scipy.optimize import minimize
from r817_world_screw_and_all_position_jets import PAIRS,K_columns


def gram_piece(P,W,T,radial_residual,mixed_residual,radial_factor,center):
    """All quadratic and linear coefficients on a native tile; constant energy paid globally."""
    C=K_columns(P,center)*np.asarray(radial_factor)[...,None,None]
    C=C.reshape(-1,3,6);W=np.asarray(W).reshape(-1,3);T=np.asarray(T).reshape(-1,3)
    r=np.asarray(radial_residual).ravel();m=np.asarray(mixed_residual).ravel()
    if not len(r)==len(m)==len(C)==len(W)==len(T):raise ValueError('Mismatched actual material labels.')
    A=np.empty((len(r),27));A[:,:6]=2*np.einsum('rki,rk->ri',C,W)
    for k,(i,j) in enumerate(PAIRS):
        A[:,6+k]=(1 if i==j else 2)*np.einsum('rk,rk->r',C[:,:,i],C[:,:,j])
    B=np.einsum('rki,rk->ri',C,T)
    S=np.zeros((28,28))
    S[0,1:]=r@A;S[0,1:7]+=m@B;S[1:,0]=S[0,1:]
    S[1:,1:]=A.T@A;S[1:7,1:7]+=B.T@B
    return dict(terms=S,rank_matrix=np.einsum('rki,rkj->ij',C,C),radial_points=len(r))


def assemble(base,parts):
    n=len(base);S=np.zeros((28,28));S[0,0]=float(base@base)
    C=np.zeros((6,6));nr=0
    for z in parts:
        S+=z['terms'];C+=z['rank_matrix'];nr+=z['radial_points']
    if n<=0 or nr<=0:raise ValueError('Empty original residual set or screw window.')
    lam=np.linalg.eigvalsh(C/n)
    return dict(matrix=S/n,rows=n,radial_points=nr,rank_matrix=C/n,eigenvalues=lam,
                quartic_coercivity=(n/nr)*max(0.,float(lam[0]))**2,
                measured_rank_positive=bool(lam[0]>np.finfo(float).eps*6*max(1.,lam[-1])))


def monomials(x):
    x=np.asarray(x,float);m=np.empty(28);m[0]=1.;m[1:7]=x
    m[7:]=[x[i]*x[j] for i,j in PAIRS]
    dm=np.zeros((28,6));dm[1:7]=np.eye(6)
    for k,(i,j) in enumerate(PAIRS):
        dm[7+k,i]+=x[j];dm[7+k,j]+=x[i]
    return m,dm


def eval_all(S,x):
    m,dm=monomials(x);u=S@m
    return u@m,2*u@dm


def expansion(S,d):
    m,_=monomials(d);V=np.zeros((3,28));V[0,0]=1.;V[1,1:7]=d;V[2,7:]=m[7:]
    M=V@S@V.T
    return np.array([M[0,0],2*M[0,1],M[1,1]+2*M[0,2],2*M[1,2],M[2,2]])


def origin_gradient_and_hessian(S):
    g=2*S[0,1:7];H=2*S[1:7,1:7].copy()
    for k,(i,j) in enumerate(PAIRS):
        H[i,j]+=2*S[0,7+k];H[j,i]+=2*S[0,7+k]
    return g,H


def roots_inside(v,lo,hi):
    c=np.trim_zeros(np.asarray(v),'b')
    if len(c)<2:return []
    roots=np.polynomial.polynomial.polyroots(c)
    return [float(z.real) for z in roots if abs(z.imag)<1.e-9 and lo<z.real<hi]


def best_line(S,d,limit):
    c=np.stack([expansion(z,d) for z in S]);steps={0.,-limit,limit}
    for v in c:steps.update(roots_inside(np.polynomial.polynomial.polyder(v),-limit,limit))
    for a,b in itertools.combinations(c,2):steps.update(roots_inside(a-b,-limit,limit))
    t=np.asarray(sorted(steps));y=np.stack([np.polynomial.polynomial.polyval(t,v) for v in c])
    i=int(np.argmin(np.max(y,axis=0)))
    return dict(coefficients=c,steps=t,all_mse=y,chosen=t[i]*d,chosen_mse=y[:,i])


def candidates(S,limit):
    """Retain signed coordinate lines, all mixed pairs, signed spectra and six-dimensional optimizations."""
    S=np.asarray(S,float)
    if S.shape!=(4,28,28) or not np.isfinite(S).all() or not np.isfinite(limit) or limit<=0.:
        raise ValueError('Four complete finite physical models and a positive search radius required.')
    slopes=[];hess=[]
    for M in S:
        g,H=origin_gradient_and_hessian(M);slopes.append(g);hess.append(H)
    slopes=np.array(slopes);hess=np.array(hess);directions=[]
    def add(name,v):
        size=np.linalg.norm(v)
        if size==0.:return
        a=np.asarray(v)/size
        if any(abs(a@old)>1.-5.e-14 for _,old in directions):return
        directions.append((name,a))
    eye=np.eye(6)
    for i in range(6):add('coordinate_'+str(i),eye[i])
    for i,j in itertools.combinations(range(6),2):
        for sg in (-1,1):add('pair_'+str((i,j,sg)),eye[i]+sg*eye[j])
    for k,g in enumerate(slopes):add('gradient_'+str(k),g)
    add('mean_gradient',np.mean(slopes,axis=0))
    U,sv,Vt=np.linalg.svd(slopes,full_matrices=True)
    rank=int(np.sum(sv>np.finfo(float).eps*max(slopes.shape)*max(sv[0],1.e-300)));null=Vt[rank:].T
    spectra=[]
    for i,H in enumerate([*hess,np.mean(hess,axis=0)]):
        eig,V=np.linalg.eigh(H);spectra.append((eig,V))
        for j,v in enumerate(V.T):add('H_'+str((i,j)),v)
        if null.shape[1]:
            ne,nV=np.linalg.eigh(null.T@H@null)
            for j,v in enumerate((null@nV).T):add('null_H_'+str((i,j)),v)
    lines=[dict(name=name,direction=d,**best_line(S,d,limit)) for name,d in directions]
    lines.sort(key=lambda z:float(z['chosen_mse'].max()))
    initial=[np.zeros(6)]
    for z in lines:
        v=z['chosen']
        if len(initial)>=5:break
        if not any(np.array_equal(v,b) for b in initial):initial.append(v)
    def energy(z):return eval_all(S,z[:6])
    def constraint(z):return z[-1]-energy(z)[0]
    def jac(z):return np.column_stack((-energy(z)[1],np.ones(4)))
    runs=[];choices=list(initial)
    for v in initial:
        e=energy(np.r_[v,0.])[0];start=np.r_[v,np.max(e)]
        opt=minimize(lambda z:z[-1],start,method='SLSQP',jac=lambda z:np.r_[np.zeros(6),1.],
              bounds=[(-limit,limit)]*6+[(0.,None)],
              constraints=[dict(type='ineq',fun=constraint,jac=jac)],
              options=dict(maxiter=120,ftol=1.e-13))
        x=opt.x[:6]
        if np.isfinite(x).all() and np.max(abs(x))<=limit*(1.+1.e-8):
            e1=eval_all(S,x)[0]
            runs.append(dict(x=x,mse=e1,epigraph=float(opt.x[-1]),status=int(opt.status),success=bool(opt.success)))
            if not any(np.array_equal(x,b) for b in choices):choices.append(x)
    return dict(models=S,limit=limit,gradients=slopes,hessians=hess,signed_spectra=spectra,
                slope_singular_values=sv,slope_right_vectors=Vt,gradient_null=null,
                signed_lines=lines,actual_candidates=np.array(choices),simultaneous=runs)
