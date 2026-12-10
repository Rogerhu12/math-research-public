"""Solve one full ambient scalar field against the metric and physical shape constraints of a nonconstant sphere envelope."""
import numpy as np
from scipy.sparse import csr_matrix,block_diag,vstack,hstack,eye,triu,diags
from scipy.linalg import eigh
from scipy.spatial import cKDTree
import osqp
from true_radius_material_rows import rows as material_rows,SIZE,CDEN
from positive_envelope_coframe import frame_rows
from flint import arb
from ambient_quartic_jets import AmbientQuartic,response_columns
from finite_cylindrical_world_cones import spectrum,period_data
from actual_second_contact_full_envelope import positive_mass
from parallel_envelope import power_pairs
from physical_conormal_world import focal
from affine_conformal_rows import Periods


def metric_rows(S,grid,target,with_active=False):
    _,dT,_,_=response_columns(S)
    L=np.linalg.inv(np.linalg.cholesky(target));T=L@S.T
    dT=np.einsum('pij,pjak->piak',L,dT)
    G=T@T.swapaxes(-1,-2)-np.eye(2)
    D=np.einsum('piak,pja->pijk',dT,T);D=D+D.swapaxes(1,2)
    w=np.sqrt(2.)
    F=vstack([grid.sparse(D[:,0,0]),grid.sparse(w*D[:,0,1]),grid.sparse(D[:,1,1])],format='csr')
    res=np.r_[G[:,0,0],w*G[:,0,1],G[:,1,1]]
    ev,V=np.linalg.eigh(G);sign=np.array([-1.,1.]);e=ev*sign
    i,j=np.unravel_index(np.argsort(e.ravel())[-200:],e.shape)
    v=V[i,:,j];Gd=sign[j,None]*np.einsum('pi,pijk,pj->pk',v,D[i],v)
    ans=(F,res,grid.sparse(Gd,i),e[i,j])
    return (*ans,(i,j,(L.swapaxes(-1,-2)@V)[i,:,j])) if with_active else ans


def geometry_rows(S,grid,r):
    _,dT,dnu,dN=response_columns(S);k,i,dK=focal(S.T,S.N,dT,dN,180)
    bank=[grid.sparse(r*r*dK,i)];bound=[1.-r*r*k-3e-6]
    for off,ii,jj,d,d2,power in power_pairs(S,S.F,S.n,r,cKDTree(S.X)):
        inds=np.argsort(power)[:180]
        i,j,d,d2,power=ii[inds],jj[inds],d[inds],d2[inds],power[inds]
        a=np.einsum('pkm,pk->pm',dnu[i],d)
        a*=((S.f[i]+off)*2/d2)[:,None]
        a[:,0]+=2*(np.einsum('pi,pi->p',d,S.n[i])+S.f[i]+off)/d2
        mat=grid.sparse(a,i)-diags(2*(S.f[j]+off)/d2)@grid.rows[0][j]
        bank.append(-mat);bound.append(power-2e-6)
    return vstack(bank,format='csr'),np.concatenate(bound)


def invariants(S,grid,shape,href,area0,mass0):
    du=response_columns(S);T=S.T;G=T@T.swapaxes(-1,-2);J=np.sqrt(np.linalg.det(G))
    P=Periods(T.reshape(*shape,2,3));ev,v=eigh(P.H,href);h=np.log(ev)
    area=np.log(J.mean()/area0)
    aj=grid.integral(J[:,None]*np.einsum('pia,piam->pm',np.linalg.solve(G,T),du[1])/J.sum())
    rows=[]
    for d in v.T:
        u=(P.D@d[...,None])[...,0];iv=(P.inverse@u[...,None])[...,0];val=d@P.H@d
        st=.5*np.einsum('...i,...i->...',u,iv)[...,None,None]*P.inverse-iv[...,None]*iv[...,None,:]
        load=(2*P.density[...,None,None]*(st@P.T)/(J.size*val)).reshape(*T.shape)
        rows.append(grid.integral(np.einsum('pia,piam->pm',load,du[1])))
    mass,K=positive_mass(S.n,S.N);v=.5*(1+K/np.hypot(K,.01))/len(K)
    local=np.einsum('pi,pim->pm',np.cross(S.N[:,1],S.n),du[3][:,0])+np.einsum('pi,pim->pm',np.cross(S.n,S.N[:,0]),du[3][:,1])
    return np.vstack([*rows,aj,grid.integral(v[:,None]*local)]),np.r_[h,area,mass-mass0]


def node(A,t,q,geo,hq,shape,H,href,area0,mass0,caps):
    S=A.frame(t,q);G=AmbientQuartic(S.X);n=G.size
    w=G.differences()
    F,res,signed,peak,active=metric_rows(S,G,H,True)
    Mmat,sm,pe=material_rows(A,t,q,H,S,active)
    if np.max(abs(pe-peak))>3e-12:raise ArithmeticError('world and material spectral rows disagree')
    F=hstack((F,Mmat),format='csr');signed=hstack((signed,sm),format='csr')
    nm=2*SIZE[0]*SIZE[1];dim=n+nm
    Z=A.frame(t,geo);GG=AmbientQuartic(Z.X);C,cc=geometry_rows(Z,GG,A.r)
    B=A.frame(t,hq);hh=AmbientQuartic(B.X);V,vr=invariants(B,hh,shape,href,area0,mass0)
    C=hstack((C,csr_matrix((C.shape[0],nm))),format="csr");V=np.pad(V,((0,0),(0,nm)))
    w=hstack((w,csr_matrix((w.shape[0],nm))),format="csr")
    N=len(q)
    # The squared Frobenius energy is accumulated in all three entries with a common spatial weight.
    err=np.linalg.norm(res.reshape(3,N),axis=0);weight=1+2*(err/max(.03,err.max()))**4
    W=np.tile(weight,3)/N
    frame,fr,_=frame_rows(A,t,q,H,S)
    F=vstack((F,frame),format='csr');res=np.r_[res,fr];W=np.r_[W,.6*W]
    pen=np.array([.32,.32,2.,.008])
    Q=F.T@diags(W)@F+.022*(w.T@w)+.004*eye(dim)
    cost=np.r_[F.T@(W*res),.28,np.zeros(len(pen))]
    # The four integral responses touch most coefficients. Auxiliary residuals keep
    # their exact squared penalties without filling the whole physical Hessian.
    quad=block_diag((Q,csr_matrix((1,1)),diags(pen)),format='csc')
    cons=[];lo=[];up=[]
    def add(z,tt,l,u):
        cons.append(hstack((z,csr_matrix(np.broadcast_to(tt,(z.shape[0],1)))),format='csr'))
        lo.extend(np.broadcast_to(l,(z.shape[0],)));up.extend(np.broadcast_to(u,(z.shape[0],)))
    add(signed,-1.,-np.inf,-peak);add(C,0.,-np.inf,cc)
    limits=np.r_[caps[0],caps[0],caps[1],caps[2]]+np.array([2e-7,2e-7,2e-7,2e-6])
    add(csr_matrix(V),0.,-limits-vr,limits-vr)
    factors=G.terminal_factors(A.frame(t,A.mark_points).X) if t==1 else np.ones(n)
    grad_budget=max(0.,min(.29,.83-float(A.slope)))
    diffcap=grad_budget*G.length/(np.sqrt(3.)*G.n)
    allowed=min(.033,diffcap)*(factors==1)
    # The final exact geometric mask is also applied at evaluation.
    mt=min(.012,.54/(2*max(SIZE)+1.72/A.marks.radius))
    allowed=np.r_[allowed,np.full(nm,mt)]
    add(eye(dim,format='csr'),0.,-allowed,allowed)
    add(w,0.,-diffcap,diffcap)
    add(csr_matrix((1,dim)),1.,0.,peak.max()+1e-7)
    base=vstack(cons,format='csr');residual=csr_matrix(V)
    physical=hstack((base,csr_matrix((base.shape[0],len(pen)))),format='csr')
    equality=hstack((residual,csr_matrix((len(pen),1)),-eye(len(pen))),format='csr')
    M=vstack((physical,equality),format='csc');lo.extend(-vr);up.extend(-vr)
    solver=osqp.OSQP();solver.setup(P=triu(quad,format='csc'),q=cost,A=M,l=np.array(lo),u=np.array(up),verbose=False,
                                    eps_abs=6e-7,eps_rel=6e-7,max_iter=4500,polishing=True)
    sol=solver.solve();val=sol.x;violation=np.inf
    if val is not None and np.isfinite(val).all():
        a=M@val;violation=float(max(np.max(a-up),np.max(lo-a),0.))
    if violation<8e-5:
        coeff=np.int64(np.rint(np.clip(val[:dim],-allowed,allowed)*(2**31)))
        coeff[n:]=2*np.int64(np.rint(np.clip(val[n:dim],-allowed[n:],allowed[n:])*CDEN))
    else:coeff=np.zeros(dim,dtype=np.int64)
    return coeff,dict(status=int(sol.info.status_val),iters=int(sol.info.iter),violation=violation,
                      peak=float(peak.max()),physical_rows=M.shape[0],variables=dim,upper=float(abs(coeff).max()/(2**31)))
