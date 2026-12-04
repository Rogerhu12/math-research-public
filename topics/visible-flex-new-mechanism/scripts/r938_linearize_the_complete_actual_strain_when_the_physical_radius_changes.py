"""Linearize the complete actual metric-normalized Lie strain with respect to physical reciprocal radius."""
import time
import numpy as np
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R

def matrices(A,co):
    k=A['k']@co;g=np.einsum('nij,j->ni',A['grad'],co)
    H=R.matrix(np.einsum('nij,j->ni',A['H'],co))
    C=R.matrix(np.einsum('nij,j->ni',A['C'],co));D=A['D']@co
    p2=k*k+R.dot(g,g);z=g/k[:,None]
    G=(np.eye(2)[None]+np.einsum('ni,nj->nij',z,z))/k[:,None,None]**2
    T=C/k[:,None,None]**2-D[:,None,None]*H/(k*p2)[:,None,None]
    return G,T

def congruence(L,T):
    return np.einsum('nai,nijk,nbj->nabk',L,T,L)

def linearized(A):
    k=A['k'][:,0];g=A['grad'][:,:,0]
    H=R.matrix(A['H'][:,:,0]);C=R.matrix(A['C'][:,:,0]);D=A['D'][:,0]
    dk=A['k'][:,1:];dg=A['grad'][:,:,1:];dD=A['D'][:,1:]
    dH=R.matrix(A['H'][:,:,1:].transpose(0,2,1)).transpose(0,2,3,1)
    dC=R.matrix(A['C'][:,:,1:].transpose(0,2,1)).transpose(0,2,3,1)
    p2=k*k+R.dot(g,g);dp2=2*k[:,None]*dk+2*np.einsum('ni,nik->nk',g,dg)
    base=np.zeros(A['k'].shape[1]);base[0]=1;G,T=matrices(A,base)
    L=np.linalg.inv(np.linalg.cholesky(G));H0=congruence(L,T[:,:,:,None])[:,:,:,0]
    dT=dC/k[:,None,None,None]**2-2*C[:,:,:,None]*dk[:,None,None,:]/k[:,None,None,None]**3
    dT-=H[:,:,:,None]*dD[:,None,None,:]/(k*p2)[:,None,None,None]
    dT-=D[:,None,None,None]*dH/(k*p2)[:,None,None,None]
    dT+=D[:,None,None,None]*H[:,:,:,None]*(dk/(k*k*p2)[:,None]+dp2/(k*p2*p2)[:,None])[:,None,None,:]
    gg=np.einsum('ni,nj->nij',g,g)
    dG=-2*np.eye(2)[None,:,:,None]*dk[:,None,None,:]/k[:,None,None,None]**3
    dG+=(np.einsum('nik,nj->nijk',dg,g)+np.einsum('ni,njk->nijk',g,dg))/k[:,None,None,None]**4
    dG-=4*gg[:,:,:,None]*dk[:,None,None,:]/k[:,None,None,None]**5
    dTb=congruence(L,dT);dGb=congruence(L,dG)
    dZ=dTb-.5*(np.einsum('nabk,nbc->nack',dGb,H0)+np.einsum('nab,nbck->nack',H0,dGb))
    Z=np.concatenate((R.pack(H0)[:,:,None],np.stack((dZ[:,0,0],dZ[:,0,1],dZ[:,1,1]),axis=1)),axis=2)
    return Z,L

def symmetric_read(A,co,L):
    G,T=matrices(A,co);M=congruence(L,G[:,:,:,None])[:,:,:,0]
    S=congruence(L,T[:,:,:,None])[:,:,:,0];w,V=np.linalg.eigh(M)
    Q=np.einsum('nai,ni,nbi->nab',V,1/np.sqrt(w),V)
    return Q@S@Q

def derivative_check(A,Z,L):
    n=A['k'].shape[1];base=np.zeros(n);base[0]=1;records=[]
    ids=np.unique(np.linspace(1,n-1,3,dtype=int))
    for j in ids:
        scale=max(1.,float(np.max(abs(A['H'][:,:,j]))))
        d=np.zeros(n);d[j]=1/scale;h=2e-5
        quotient=(symmetric_read(A,base+h*d,L)-symmetric_read(A,base-h*d,L))/(2*h)
        expected=R.matrix(Z[:,:,j]/scale)
        records.append(dict(column=int(j),step=h/scale,absolute_matrix_derivative_error=float(np.max(abs(quotient-expected))),
                            derivative_scale=float(np.max(abs(expected)))))
    if max(x['absolute_matrix_derivative_error'] for x in records)>2e-6:
        raise ArithmeticError('The full physical strain derivative does not agree with its actual metric normalization')
    return records

def solve(A,V,cfg):
    import cvxpy as cp
    start=time.perf_counter_ns();guard,old=R.trust_geometry(A,V,cfg)
    Z,L=linearized(A);check=derivative_check(A,Z,L)
    nv=A['k'].shape[1]-1;n=len(A['k'])
    scale=np.maximum(1e-5,np.sqrt(np.mean(A['H'][:,:,1:]**2,axis=(0,1))+np.mean(A['grad'][:,:,1:]**2,axis=(0,1))))
    a=cp.Variable(nv);eta=cp.Variable(nonneg=True)
    def aff(q):return q[:,0]+(q[:,1:]/scale)@a
    k=aff(A['k']);g=[aff(A['grad'][:,i]) for i in range(2)]
    H=[aff(A['H'][:,i]) for i in range(3)];T=[aff(Z[:,i]) for i in range(3)]
    def cols(q):return cp.hstack([cp.reshape(w,(n,1),order='C') for w in q])
    con=[k>=guard['low'],k<=guard['high'],cp.abs(a)<=cfg['scaled_coefficient_bound']]
    labels=['lower_radius','upper_radius','coefficient_bound']
    con.append(cp.SOC(np.full(n,1/cfg['tube_radius']),cols([k,*g]),axis=1));labels.append('normal_support')
    con.append(cp.SOC(cp.multiply(guard['delta'],k),cols([g[i]-cp.multiply(guard['z'][:,i],k) for i in range(2)]),axis=1))
    labels.append('spherical_gradient_trust')
    def bound(b,T,label):
        for sign in (-1,1):
            q=[b[i]+sign*T[i] for i in range(3)]
            con.append(cp.SOC(q[0]+q[2],cols([q[0]-q[2],2*q[1]]),axis=1));labels.append(label+str(sign))
    bound([eta,0,eta],T,'linearized_actual_strain')
    bound([cfg['curvature_budget']*guard['c']*guard['M'][:,i] for i in range(3)],H,'actual_curvature')
    pr=cp.Problem(cp.Minimize(eta+cfg['coefficient_ridge']*cp.sum_squares(a)),con)
    if not pr.is_dcp():raise ArithmeticError('Nonconvex physical radius program')
    value=pr.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_gap_rel=1e-9,tol_feas=1e-9,max_iter=350)
    co=np.zeros(nv+1);co[0]=1
    rec=dict(status=pr.status,objective=None if value is None or not np.isfinite(value) else float(value),
        elapsed_ns=time.perf_counter_ns()-start,solver_iterations=pr.solver_stats.num_iters,
        base_actual=old,derivative_check=check,points=n,variables=nv+1,
        gradient_trust_range=[float(guard['delta'].min()),float(guard['delta'].max())])
    if a.value is not None:
        co[1:]=a.value/scale;rec['linearized_eta']=float(eta.value)
        rec['finite_constraint_violations']={label:float(np.max(q.violation())) for label,q in zip(labels,con)}
    return co,rec,Z,guard,scale
