"""Coupled finite-band search in three physical coordinates and two genuine material coordinates."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_change_the_true_offgrid_principal_bending_and_both_angular_and_radial_labels_of_the_complete_explicit_spindle_sphere as prior


bm=prior.label.basis
trans=bm.T


def tensor(x):
    return x.transpose(1,2,0)


def time_coefficients(t,plan):
    return bm.temporal(float(t),.5,plan['temporal'])


def full_jet_fields(old,X,plan,coeff,t,s,u):
    """Y=(old+Z) after a second triangular positive coordinate change."""
    q,a,dx=prior.label.branches(s,u,t,coeff[:,:,:2],plan,X)
    W=old(t,q,a)
    B=bm.Basis(q,a,X.pole-X.inner*X.S,plan['radial'],plan['angular'],quadrature=False)
    c=np.einsum('t,tnk->nk',time_coefficients(t,plan),coeff[:,:,2:])
    W+=np.stack([k@c for k in B.fields])
    return prior.label.compose(W,dx)


def outer_basis(X,s,u,plan):
    return bm.Basis(s,u,X.pole-X.inner*X.S,plan['radial'],plan['angular'],quadrature=False)


def field_differential(B,j,c):
    v,ds,du=[a@c for a in B.fields[:3]]
    p,q=v[:,:2].T
    out=np.stack([ds[:,2:]+ds[:,0,None]*j[1]+ds[:,1,None]*j[2]+p[:,None]*j[3]+q[:,None]*j[4],
                  du[:,2:]+du[:,0,None]*j[1]+du[:,1,None]*j[2]+p[:,None]*j[4]+q[:,None]*j[5]])
    return tensor(out)


def disp_rows(B,idx,d,y):
    _,bs,bu=B.fields[:3]
    ds=bm.mul(bs[idx],d[:,0])+bm.mul(bu[idx],d[:,1])
    return [bm.mul(ds,y[:,k]) for k in range(3)]


def strain_rows(B,j,idx,d,y,temporal):
    # Pair twice the spatial response of the actual differential with y; temporal Kronecker expansion follows.
    val,bs,bu=B.fields[:3]
    D=bm.mul(bs[idx],d[:,0])+bm.mul(bu[idx],d[:,1])
    A=[]
    for deriv,pair in [(1,(3,4)),(2,(4,5))]:
        slope=((j[pair[0],idx]*d[:,0,None]+j[pair[1],idx]*d[:,1,None])*y).sum(axis=1)
        A.append(bm.mul(D,(j[deriv,idx]*y).sum(axis=1))+bm.mul(val[idx],slope))
    A.extend(disp_rows(B,idx,d,y))
    local=sparse.hstack(A,format='csr')
    return sparse.kron(sparse.csr_matrix(temporal[None]),local,format='csr')


def curvature_rows(B,j,T,cap):
    val,vec,P,g,n=prior.shape.principal(j)
    rows=[];rhs=[]
    for index,sg in [(0,-1),(1,1)]:
        k=val[:,index]
        ids=np.argsort(sg*k)[-12:]
        d=vec[ids,:,index];p=P[ids];v=(p@d[:,:,None])[:,:,0]
        vv=(j[3,ids]*d[:,0,None]**2+2*j[4,ids]*d.prod(axis=1)[:,None]+j[5,ids]*d[:,1,None]**2)
        gamma=np.linalg.solve(g[ids],trans(p)@vv[:,:,None])[:,:,0]
        b,bs,bu,bss,bsu,buu=[m[ids] for m in B.fields]
        dg=bm.mul(bs,d[:,0])+bm.mul(bu,d[:,1])
        cov=bm.mul(bss,d[:,0]**2)+bm.mul(bsu,2*d.prod(axis=1))+bm.mul(buu,d[:,1]**2)-bm.mul(bs,gamma[:,0])-bm.mul(bu,gamma[:,1])
        zero=sparse.csr_matrix(cov.shape)
        A=sparse.hstack([zero,zero]+[sg*(bm.mul(cov,n[ids,h])-bm.mul(dg,2*k[ids]*v[:,h])) for h in range(3)])
        rows.append(sparse.kron(sparse.csr_matrix(T[None]),A,format='csr'));rhs.extend(cap-sg*k[ids])
    return sparse.vstack(rows),np.array(rhs)


def unpack(x,plan,B):
    return x.reshape(plan['temporal']-1,5,B.n).transpose(0,2,1)


def append_slack(M,v):
    return sparse.hstack([M,sparse.csr_matrix(np.full((M.shape[0],1),v))],format='csr')


def controls(B,plan):
    nrad=plan['radial']+3;na=plan['angular'];nt=plan['temporal']-1
    R=sparse.diags([np.ones(nrad-2),-2*np.ones(nrad-2),np.ones(nrad-2)],[0,1,2],shape=(nrad-2,nrad))
    row=np.repeat(np.arange(na),3);col=(row+np.tile([-1,0,1],na))%na
    U=sparse.csr_matrix((np.tile([1.,-2.,1.],na),(row,col)),shape=(na,na))
    L=sparse.vstack([sparse.kron(R,sparse.eye(na)),sparse.kron(sparse.eye(nrad),U)],format='csr')
    G=sparse.kron(sparse.eye(5*nt),L,format='csr')
    bound=np.tile(np.repeat(np.asarray(plan['second_difference']),L.shape[0]),nt)
    allG=[G,-G];allb=[bound,bound]
    # Physical displacement norm at time zero controls the old directed initial diameter.
    T=time_coefficients(0.,plan)
    pick=sparse.hstack([sparse.csr_matrix((3*B.n,2*B.n)),sparse.eye(3*B.n)],format='csr')
    end=sparse.kron(sparse.csr_matrix(T[None]),pick,format='csr')
    b0=np.full(end.shape[0],plan['initial_xyz_component'])
    allG.extend([end,-end]);allb.extend([b0,b0])
    return sparse.vstack(allG,format='csr'),np.concatenate(allb)


def step(X,layout,plan):
    sample=[];A=[];rhs=[]
    for z in layout:
        G=z['reference'];B=outer_basis(X,z['s'],z['u'],plan);R=trans(np.linalg.inv(np.linalg.cholesky(G)))
        for it in range(0,len(z['times']),plan['time_stride']):
            t=z['times'][it];T=time_coefficients(t,plan)
            if abs(T).max()<1e-12:continue
            J=z['world'][it];P=tensor(J[1:3])
            sample.append((B,R,T,J,P))
            a,b=curvature_rows(B,J,T,plan['bend_gate'])
            A.append(append_slack(a,0));rhs.append(b)
    a,b=controls(B,plan);A.append(append_slack(a,0));rhs.append(b)
    bounds=np.tile(np.repeat(plan['coefficient_bound'],B.n),plan['temporal']-1)
    nvar=len(bounds);x=np.zeros(nvar);best=np.inf;winner=x.copy();history=[];last=x.copy()
    for sweep in range(plan['exchange']+1):
        worst=0.;truth=0.;cuts=[];loads=[]
        C=unpack(x,plan,B)
        for B,R,T,J,P in sample:
            D=field_differential(B,J,np.einsum('t,tnk->nk',T,C))
            V=(P+D)@R;W=D@R
            actual=trans(V)@V
            lower=actual-trans(W)@W
            for sg,H in [(1,actual),(-1,lower)]:
                ev,U=np.linalg.eigh(H);idxcol=int(sg>0)
                err=sg*(ev[:,idxcol]-1)
                ids=np.argsort(err)[-plan['rays']:]
                v=(R[ids]@U[ids,:,idxcol,None])[:,:,0]
                y=((P[ids]+(D[ids] if sg>0 else 0))@v[:,:,None])[:,:,0]
                m=strain_rows(B,J,ids,v,2*sg*y,T)
                cuts.append(append_slack(m,-1));loads.append(np.asarray(m@x).ravel()-err[ids])
                worst=max(worst,float(err[ids[-1]]))
            truth=max(truth,float(abs(np.linalg.eigvalsh(actual)-1).max()))
        if worst<best:best=worst;winner=x.copy()
        A.extend(cuts);rhs.extend(loads)
        if sweep==plan['exchange']:
            history.append(dict(upper=worst,surrogate_true=truth));break
        result=linprog(np.r_[np.zeros(nvar),1.],A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(rhs),
                       bounds=[(-v,v) for v in bounds]+[(0,None)],method='highs',
                       options={'time_limit':plan['lp_seconds']})
        history.append(dict(upper=worst,surrogate_true=truth,lp_status=int(result.status),
                            lp_objective=float(result.fun) if result.fun is not None else None,
                            row_count=int(sum(a.shape[0] for a in A))))
        if result.x is None:break
        last=result.x[:-1]
        x=.40*x+.60*last
    choices=[('best',unpack(winner,plan,B))]
    if np.max(abs(last-winner))>1e-8:choices.append(('newest',unpack(last,plan,B)))
    return choices,dict(unknowns=nvar,frames=len(sample),history=history)
