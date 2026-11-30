"""Affine measurements of all relative Gram tensors and both rigid components using one coefficient moment."""
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import davenport


def moments(X,Y,component):
    ids=np.asarray(component['vertices'],int);w=np.asarray(component['weights'],float);w=w/w.sum()
    if np.min(w)<0 or not np.isfinite(w).all():raise ValueError('invalid material weights')
    # Rows of the endpoint matrices are spatial coordinates; the final dimension includes the constant.
    X=X[ids];Y=Y[ids]
    X=X-np.tensordot(w,X,axes=1);Y=Y-np.tensordot(w,Y,axes=1)
    u=np.einsum('n,nij,nil->jl',w,X,X)+np.einsum('n,nij,nil->jl',w,Y,Y)
    cov=np.einsum('n,nao,nbp->opab',w,Y,X)
    h=int(component['parity'])
    if h not in (-1,1):raise ValueError('bad determinant component')
    mats=u[:,:,None,None]*np.eye(4)-2*davenport(cov*np.array([1.,1.,h]))
    return h,(mats+mats.swapaxes(0,1))*.5


def squared_diameter_witness(X,W,chunk):
    # Works during separation even if an outer iterate is not yet positive semidefinite.
    A=np.ascontiguousarray((X@W).reshape(len(X),-1))
    B=np.ascontiguousarray(X.reshape(len(X),-1));self_dot=np.einsum('ni,ni->n',A,B)
    best=(-np.inf,0,0)
    for start in range(0,len(X),chunk):
        i=slice(start,min(start+chunk,len(X)))
        G=self_dot[i,None]+self_dot[None,:]-2*A[i]@B.T
        a,b=np.unravel_index(np.argmax(G),G.shape)
        if G[a,b]>best[0]:best=(float(G[a,b]),int(start+a),int(b))
    ds,i,j=best;diff=X[i]-X[j]
    return ds,(i,j),diff.T@diff


def sigma_members(W,tiny):
    mu=W[0,1:];S=W[1:,1:]-np.outer(mu,mu)
    e,V=np.linalg.eigh(S);p=np.maximum(0.,e)
    C=np.block([[np.ones((1,1)),mu[None]],[mu[:,None],np.outer(mu,mu)+(V*p)@V.T]])
    ids=np.flatnonzero(p>tiny);r=len(ids);bank=[('mean',mu)]
    if r:
        for j in ids:
            dx=np.sqrt(r*p[j])*V[:,j]
            bank.extend(((str(j)+' positive',mu+dx),(str(j)+' negative',mu-dx)))
    return C,e,bank


def solve(shapes,orbits,phys,trust,cfg):
    # shapes contains real normalized tangent matrices n x 2 x 3 x (k+1).
    # orbits contains the complete initial arrays, matching final arrays and the measured parity weights.
    k=shapes[0].shape[-1]-1;i,j=np.triu_indices(k+1);i=i[1:];j=j[1:]
    f=1+(i!=j);nm=len(i)
    names=('metric','rigid_component','curvature','ball','inner_diameter')
    sidx={key:nm+n for n,key in enumerate(names)};w=np.asarray(cfg['weights']).copy();nv=nm+len(names)
    systems=[];rhs=[];history=[]
    def row(mat,name=None,total=0.):
        mat=(mat+mat.T)*.5
        z=np.zeros(nv);z[:nm]=mat[i,j]*f
        if name is not None:z[sidx[name]]=-1.
        systems.append(z);rhs.append(-float(total+mat[0,0]))
    def un(v):
        W=np.zeros((k+1,k+1));W[0,0]=1.;W[i,j]=v[:nm];W[j,i]=v[:nm];return W
    prelim=[];scale=[]
    for X,Y,info in orbits:
        Ms=[moments(X,Y,x) for x in info['components']]
        if set(h for h,M in Ms)!={1,-1}:raise ValueError('both parities must use the same comparison time')
        d,pair,_=squared_diameter_witness(X,np.diag([1.]+[0.]*k),cfg['diameter_chunk'])
        if not d>0:raise ValueError('invalid initial physical diameter')
        prelim.append(Ms);scale.append(d)
    for key,off,g in phys:
        if key not in sidx or key in ('metric','rigid_component'):continue
        M=np.zeros((k+1,k+1));M[0,1:]=M[1:,0]=g*.5
        row(M,key,off)
    rad=cfg['required_material_ratio'];norms=np.diag([0.]+[1.]*k)
    row(norms,None,-cfg['total_square'])
    def oracle(W,add):
        e,V=np.linalg.eigh(W);peak={name:0. for name in names};par=[];chords=[]
        if add:
            for col in np.flatnonzero(e<-cfg['psd_tolerance']):
                a=V[:,col];row(-np.outer(a,a))
        for F in shapes:
            G=np.einsum('naij,jl,nbil->nab',F,W,F,optimize=True)
            ev,E=np.linalg.eigh(G)
            for ix,sg in ((0,-1),(1,1)):
                z=sg*(ev[:,ix]-1.);peak['metric']=max(peak['metric'],float(np.max(z)))
                if add:
                    for a in np.argsort(z)[-cfg['cuts']:]:
                        T=np.einsum('i,ijk->jk',E[a,:,ix],F[a]);row(sg*T.T@T,'metric',-sg)
        for (X,Y,info),mats,d0 in zip(orbits,prelim,scale):
            d,p,D=squared_diameter_witness(X,W,cfg['diameter_chunk']);chords.append([p,d])
            for h,H in mats:
                a,u=np.linalg.eigh(np.einsum('ij,ijab->ab',W,H))
                gap=(rad**2*d-a[0])/d0
                if add:
                    B=np.einsum('i,mnij,j->mn',u[:,0],H,u[:,0])
                    row((rad**2*D-B)/d0,'rigid_component')
                peak['rigid_component']=max(peak['rigid_component'],float(gap))
                par.append(dict(parity=h,minimum=float(a[0]),diameter_squared=d,ratio_debit=float(gap)))
        for key,off,g in phys:
            if key in sidx and key not in ('metric','rigid_component'):
                peak[key]=max(peak[key],float(off+g@W[0,1:]))
        score=sum(w[n]*peak[key] for n,key in enumerate(names))
        score+=cfg['trace_cost']*np.trace(W[1:,1:])
        return float(score),peak,e.tolist(),par,chords
    W0=np.diag([1.]+[0.]*k);base=oracle(W0,True)
    bounds=[]
    for a,b in zip(i,j):
        if a==b:bounds.append((0.,trust[b-1]**2))
        elif a==0:bounds.append((-trust[b-1],trust[b-1]))
        else:bounds.append((-trust[a-1]*trust[b-1],trust[a-1]*trust[b-1]))
    bounds+=[(0,None)]*len(names)
    obj=np.r_[cfg['trace_cost']*(i==j),w]
    best=None;score=np.inf
    for step in range(cfg['rounds']):
        lp=linprog(obj,A_ub=sparse.csr_matrix(np.asarray(systems)),b_ub=np.asarray(rhs),bounds=bounds,
              method='highs',options={'time_limit':cfg['lp_seconds']})
        if lp.x is None:
            history.append(dict(status=int(lp.status),reason=lp.message));break
        W=un(lp.x);_,peak,e,par,chords=oracle(W,True)
        C,ev,bank=sigma_members(W,cfg['round_tolerance'])
        full,pc,_,pares,ds=oracle(C,False)
        history.append(dict(iteration=step,relaxed_lp=float(lp.fun),uncorrected_peaks=peak,
              whole_spectrum=e,schur_spectrum=ev.tolist(),projected_objective=full,
              projected_peaks=pc,projected_material=pares,projected_diameter=ds,cut_count=len(rhs)))
        if full<score:score,best=full,(C,bank)
        if lp.success and min(e)>=-cfg['psd_tolerance'] and full<=lp.fun+cfg['gap']:break
    if best is None:return [],dict(center=base[1],history=history)
    return best[1],dict(center=base[1],history=history,positive_matrix=best[0].tolist(),
           selected_finite_mean_uniform_certificate=False,individual_physical_replay_required=True)
