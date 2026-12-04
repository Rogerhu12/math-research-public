"""Spherical radial geometry and a convex physical-radius step with a frozen world velocity."""
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev

def dot(a,b):return np.sum(a*b,axis=-1)
def pack(T):return np.stack((T[...,0,0],T[...,0,1],T[...,1,1]),axis=-1)
def matrix(h):
    a=np.empty(h.shape[:-1]+(2,2));a[...,0,0]=h[...,0];a[...,0,1]=a[...,1,0]=h[...,1];a[...,1,1]=h[...,2];return a
def normalized(g,T):
    A=np.linalg.inv(np.linalg.cholesky(g))
    return np.einsum('nai,nij,nbj->nab',A,T,A)

def spherical_geometry(W):
    X,S,U,SS,SU,UU=W.reshape(6,-1,3);R=np.linalg.norm(X,axis=1);n=X/R[:,None]
    Rs=dot(n,S);Ru=dot(n,U)
    Rss=(dot(S,S)+dot(X,SS)-Rs*Rs)/R
    Rsu=(dot(S,U)+dot(X,SU)-Rs*Ru)/R
    Ruu=(dot(U,U)+dot(X,UU)-Ru*Ru)/R
    ns=(S-n*Rs[:,None])/R[:,None];nu=(U-n*Ru[:,None])/R[:,None]
    nss=(SS-n*Rss[:,None]-2*ns*Rs[:,None])/R[:,None]
    nsu=(SU-n*Rsu[:,None]-ns*Ru[:,None]-nu*Rs[:,None])/R[:,None]
    nuu=(UU-n*Ruu[:,None]-2*nu*Ru[:,None])/R[:,None]
    sigma=np.empty((len(R),2,2))
    sigma[:,0,0]=dot(ns,ns);sigma[:,0,1]=sigma[:,1,0]=dot(ns,nu);sigma[:,1,1]=dot(nu,nu)
    inverse=np.linalg.inv(sigma);L=np.linalg.inv(np.linalg.cholesky(sigma))
    first=np.stack((ns,nu),axis=1);second=np.stack((nss,nsu,nuu),axis=1)
    gamma=np.einsum('nab,nbi,nji->nja',inverse,first,second)
    orth=np.einsum('nai,nik->nak',L,first)
    k=np.stack((1/R,-Rs/R**2,-Ru/R**2,2*Rs**2/R**3-Rss/R**2,
                2*Rs*Ru/R**3-Rsu/R**2,2*Ru**2/R**3-Ruu/R**2),axis=1)
    return dict(n=n,nine=np.stack((n,ns,nu,nss,nsu,nuu)),sigma=sigma,L=L,gamma=gamma,orth=orth,k=k,
                minimum_spherical_metric_eigenvalue=float(np.linalg.eigvalsh(sigma).min()))

def scalar_basis(x,u,L,nrad,degree,collar):
    t=np.clip((x-collar)/(1-2*collar),0,1);inside=(x>collar)&(x<1-collar)
    p=Polynomial([0,1]);env=256*p**4*(1-p)**4
    RR=[];D1=[];D2=[]
    for j in range(nrad):
        q=env*Chebyshev.basis(j,domain=[0.,1.]).convert(kind=Polynomial)
        RR.append(np.where(inside,q(t),0));D1.append(np.where(inside,q.deriv()(t)/(L*(1-2*collar)),0))
        D2.append(np.where(inside,q.deriv(2)(t)/(L*(1-2*collar))**2,0))
    RR,D1,D2=(np.array(a).T for a in (RR,D1,D2))
    F=[np.ones_like(u)];F1=[np.zeros_like(u)];F2=[np.zeros_like(u)]
    for j in range(1,degree+1):
        F.extend((np.cos(j*u),np.sin(j*u)));F1.extend((-j*np.sin(j*u),j*np.cos(j*u)));F2.extend((-j*j*np.cos(j*u),-j*j*np.sin(j*u)))
    F,F1,F2=(np.array(a).T for a in (F,F1,F2))
    def tensor(a,b):return np.einsum('ri,uj->ruij',a,b).reshape(len(x)*len(u),-1)
    return np.stack((tensor(RR,F),tensor(D1,F),tensor(RR,F1),tensor(D2,F),tensor(D1,F1),tensor(RR,F2)),axis=1)

def scalar_forms(S,F):
    # F has (point, six material partials, column), with column zero the fixed base.
    k=F[:,0];grad=np.einsum('nai,nij->naj',S['L'],F[:,1:3])
    H=F[:,3:6]-np.einsum('nji,nik->njk',S['gamma'],F[:,1:3])
    A=S['L'];a,b,c=A[:,0,0,None],A[:,1,0,None],A[:,1,1,None]
    H0,H1,H2=H[:,0],H[:,1],H[:,2]
    Hbar=np.stack((a*a*H0+k,a*(b*H0+c*H1),b*b*H0+2*b*c*H1+c*c*H2+k),axis=1)
    return k,grad,Hbar

def world_velocity_fields(S,V,Vs,Vu):
    dB=np.einsum('nai,nik->nak',S['L'],np.stack((Vs,Vu),axis=1))
    A0=np.einsum('nai,nbi->nab',S['orth'],dB);A0=(A0+A0.transpose(0,2,1))/2
    return dict(B=V,Bs=Vs,Bu=Vu,A=pack(A0),beta=np.einsum('ni,nai->na',S['n'],dB),
                tangent=np.einsum('ni,nai->na',V,S['orth']),normal=dot(V,S['n']))

def world_velocity(W,v,vs,vu,S):
    X,A,B,C,D,E=W.reshape(6,-1,3)
    V=A*v[:,0,None]+B*v[:,1,None]
    Vs=C*v[:,0,None]+D*v[:,1,None]+A*vs[:,0,None]+B*vs[:,1,None]
    Vu=D*v[:,0,None]+E*v[:,1,None]+A*vu[:,0,None]+B*vu[:,1,None]
    return world_velocity_fields(S,V,Vs,Vu)

def strain_forms(S,V,F):
    k,grad,H=scalar_forms(S,F);b=V['beta'];A=V['A'];T=V['tangent']
    C=np.stack((k*A[:,0,None]-grad[:,0]*b[:,0,None],
                k*A[:,1,None]-.5*(grad[:,0]*b[:,1,None]+grad[:,1]*b[:,0,None]),
                k*A[:,2,None]-grad[:,1]*b[:,1,None]),axis=1)
    D=k*V['normal'][:,None]+grad[:,0]*T[:,0,None]+grad[:,1]*T[:,1,None]
    return dict(k=k,grad=grad,H=H,C=C,D=D)

def true_read(A,co,V):
    k=A['k']@co;grad=np.einsum('nij,j->ni',A['grad'],co)
    H=matrix(np.einsum('nij,j->ni',A['H'],co));C=matrix(np.einsum('nij,j->ni',A['C'],co));D=A['D']@co
    p=np.sqrt(k*k+dot(grad,grad));z=grad/k[:,None]
    G=(np.eye(2)[None]+np.einsum('ni,nj->nij',z,z))/k[:,None,None]**2
    II=H/(k*p)[:,None,None]
    strain=C/k[:,None,None]**2-D[:,None,None]*H/(k*p*p)[:,None,None]
    eig=np.linalg.eigvalsh(normalized(G,II));e=np.linalg.eigvalsh(normalized(G,strain));eta=np.max(abs(e),axis=1)
    b=D/p;speed=np.sqrt(np.maximum(0,dot(V['B'],V['B'])-b*b))
    record=dict(maximum_normalized_half_lie=float(eta.max()),half_lie_quantiles=np.quantile(eta,[.5,.9,.99]).tolist(),
                maximum_absolute_principal_curvature=float(np.max(abs(eig))),minimum_support=float(np.min(1/p)),
                maximum_origin_radius=float(np.max(1/k)),maximum_normal_component=float(np.max(abs(b))),
                maximum_tangential_spatial_speed=float(speed.max()),minimum_radius_reciprocal=float(k.min()))
    return record,dict(k=k,gradient=grad,pnorm=p,curvatures=eig,eta=eta,normal_component=b)

def trust_geometry(A,V,cfg):
    n=A['k'].shape[0];co=np.zeros(A['k'].shape[1]);co[0]=1;old,raw=true_read(A,co,V)
    k=A['k'][:,0];z=A['grad'][:,:,0]/k[:,None];zn=np.linalg.norm(z,axis=1)
    H=matrix(A['H'][:,:,0]);delta=np.full(n,cfg['gradient_trust']);eye=np.eye(2)[None]
    shrinking=np.zeros(n,dtype=int)
    for j in range(48):
        M=eye+np.einsum('ni,nj->nij',z,z)-2*(zn*delta)[:,None,None]*eye
        c=np.sqrt(1+np.maximum(zn-delta,0)**2);bound=cfg['curvature_budget']*c[:,None,None]*M
        margin=np.minimum(np.linalg.eigvalsh(bound-H)[:,0],np.linalg.eigvalsh(bound+H)[:,0])
        good=(np.linalg.eigvalsh(M)[:,0]>.05)&(margin>1e-9)
        if good.all():break
        delta=np.where(good,delta,delta/2);shrinking+=~good
    if not good.all():raise ArithmeticError('The old spatial field lacks the strict curvature margin needed for the radial cone')
    low=np.maximum(1/cfg['bounding_radius'],(1-cfg['relative_radius_trust'])*k)
    high=(1+cfg['relative_radius_trust'])*k
    if np.max(raw['pnorm'])>1/cfg['tube_radius']+1e-9 or np.min(high-low)<0:
        raise ArithmeticError('The old field misses the support or radius guard')
    return dict(z=z,M=pack(M),c=c,delta=delta,low=low,high=high,halvings=shrinking),old

def solve_radius(A,V,cfg):
    import cvxpy as cp
    import time
    start=time.perf_counter_ns();guard,old=trust_geometry(A,V,cfg)
    nv=A['k'].shape[1]-1;n=A['k'].shape[0]
    scale=np.maximum(1e-5,np.sqrt(np.mean(A['H'][:,:,1:]**2,axis=(0,1))+np.mean(A['grad'][:,:,1:]**2,axis=(0,1))))
    a=cp.Variable(nv);etaT=cp.Variable(nonneg=True);etaN=cp.Variable(nonneg=True)
    def affine(q):return q[:,0]+(q[:,1:]/scale)@a
    k=affine(A['k']);g=[affine(A['grad'][:,i]) for i in range(2)]
    H=[affine(A['H'][:,i]) for i in range(3)]
    C=[affine(A['C'][:,i]) for i in range(3)];D=affine(A['D'])
    def columns(q):return cp.hstack([cp.reshape(w,(n,1),order='C') for w in q])
    con=[k>=guard['low'],k<=guard['high'],cp.abs(a)<=cfg['scaled_coefficient_bound']]
    labels=['lower_radius','upper_radius','coefficient_bound']
    con.append(cp.SOC(np.full(n,1/cfg['tube_radius']),columns([k,*g]),axis=1));labels.append('normal_support')
    con.append(cp.SOC(cp.multiply(guard['delta'],k),
        columns([g[i]-cp.multiply(guard['z'][:,i],k) for i in range(2)]),axis=1));labels.append('spherical_gradient_trust')
    def matrix_bound(b,T,label):
        for sign in (-1,1):
            h=[b[i]+sign*T[i] for i in range(3)]
            con.append(cp.SOC(h[0]+h[2],columns([h[0]-h[2],2*h[1]]),axis=1));labels.append(label+str(sign))
    matrix_bound([cp.multiply(guard['M'][:,i],etaT) for i in range(3)],C,'tangential_strain')
    matrix_bound([cfg['curvature_budget']*guard['c']*guard['M'][:,i] for i in range(3)],H,'actual_curvature')
    nd=guard['c']*guard['low']
    con.extend((D<=cp.multiply(nd,etaN),-D<=cp.multiply(nd,etaN)));labels.extend(('normal_velocity_plus','normal_velocity_minus'))
    problem=cp.Problem(cp.Minimize(etaT+cfg['curvature_budget']*etaN+cfg['coefficient_ridge']*cp.sum_squares(a)),con)
    if not problem.is_dcp():raise ArithmeticError('The physical radius program is not convex')
    a.value=np.zeros(nv)
    value=problem.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_gap_rel=1e-9,tol_feas=1e-9,max_iter=350,verbose=False)
    rec=dict(status=problem.status,objective=None if value is None or not np.isfinite(value) else float(value),
             elapsed_ns=time.perf_counter_ns()-start,solver_iterations=problem.solver_stats.num_iters,
             variable_count=nv+2,working_points=n,base_actual=old,
             gradient_trust_range=[float(guard['delta'].min()),float(guard['delta'].max())],
             maximum_trust_halvings=int(guard['halvings'].max()))
    co=np.zeros(nv+1);co[0]=1
    if a.value is not None:
        co[1:]=a.value/scale;rec.update(eta_tangential=float(etaT.value),eta_normal=float(etaN.value),
            certified_by_cones_if_uniform=float(etaT.value+cfg['curvature_budget']*etaN.value),
            finite_constraint_violations={name:float(np.max(q.violation())) for name,q in zip(labels,con)})
    return co,rec,guard,scale

def actual_six(S,F,co):
    K=np.einsum('nij,j->ni',F,co);k,ks,ku,kss,ksu,kuu=K.T
    n,ns,nu,nss,nsu,nuu=S['nine'];q=1/k
    X=n*q[:,None];Xs=ns*q[:,None]-n*(ks*q*q)[:,None];Xu=nu*q[:,None]-n*(ku*q*q)[:,None]
    Xss=nss*q[:,None]-2*ns*(ks*q*q)[:,None]-n*(kss*q*q)[:,None]+2*n*(ks*ks*q**3)[:,None]
    Xsu=nsu*q[:,None]-ns*(ku*q*q)[:,None]-nu*(ks*q*q)[:,None]-n*(ksu*q*q)[:,None]+2*n*(ks*ku*q**3)[:,None]
    Xuu=nuu*q[:,None]-2*nu*(ku*q*q)[:,None]-n*(kuu*q*q)[:,None]+2*n*(ku*ku*q**3)[:,None]
    return np.stack((X,Xs,Xu,Xss,Xsu,Xuu))
