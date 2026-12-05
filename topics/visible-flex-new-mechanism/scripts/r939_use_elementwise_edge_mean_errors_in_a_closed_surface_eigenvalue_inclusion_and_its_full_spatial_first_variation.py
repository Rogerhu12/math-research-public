"""Facewise CR eigenvalue inclusion and Cartesian derivative on a closed PL surface."""
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import LinearOperator, eigsh, splu


def prepare(X, F, constant, energy_weight=1., mass_weight=1.):
    X, F = np.asarray(X), np.asarray(F, dtype=int)
    sides = X[F[:,1:]] - X[F[:,:1]]
    G = sides @ sides.transpose(0,2,1)
    area = np.linalg.det(G)**.5/2
    if not np.all(area > 0):
        raise ValueError("Degenerate triangle")
    inverse = np.linalg.inv(G)
    pair = np.sort(F[:,[[1,2],[0,2],[0,1]]], axis=2)
    _, edge, counts = np.unique(pair.reshape(-1,2), axis=0, return_inverse=True, return_counts=True)
    if np.any(counts != 2):
        raise ValueError("A closed mesh with two faces at each edge is required")
    edge = edge.reshape(-1,3)
    m = int(edge.max())+1
    a, b, C = (np.broadcast_to(np.asarray(v,dtype=float), len(F)) for v in
               (energy_weight, mass_weight, constant))
    if np.any(a<=0) or np.any(b<=0) or np.any(C<=0):
        raise ValueError("Positive comparison weights and error constants are required")
    rays = np.array([[1.,0.],[0.,1.],[1.,-1.]])
    lens = np.einsum('ki,tij,kj->tk',rays,G,rays)
    which = np.argmax(lens,axis=1)
    h2 = lens[np.arange(len(F)),which]
    c2 = C*h2
    D = a*area/(3*c2)
    mass = b*area/3
    grad = np.array([[2.,2.],[-2.,0.],[0.,-2.]])
    block = (a*area)[:,None,None]*(grad @ inverse @ grad.T)
    K = coo_matrix((block.ravel(),
                    (np.repeat(edge,3,axis=1).ravel(), np.tile(edge,(1,3)).ravel())),
                   shape=(m,m)).tocsc()
    return dict(X=X,F=F,G=G,sides=sides,inverse=inverse,area=area,edge=edge,
                a=a,b=b,C=C,grad=grad,rays=rays[which],h2=h2,c2=c2,D=D,mass=mass,K=K)


def solve(P, number, shift=1., tol=2e-11):
    """Return finite Ritz eigenpairs for the comparison pencil, including its zero mode."""
    edge = P['edge']
    count = P['K'].shape[0]
    idx = edge.ravel()
    D, m = P['D'], P['mass']
    den = D+shift*m
    H = P['K'] + diags(np.bincount(idx, weights=np.repeat(D*shift*m/den,3), minlength=count))
    factor = splu(H.tocsc())
    alpha, beta = np.sqrt(m)*D/den, m/den
    def matvec(w):
        u=np.asarray(w).reshape(-1,3)
        rhs=np.bincount(idx,weights=(alpha[:,None]*u).ravel(),minlength=count)
        v=factor.solve(rhs)
        return (beta[:,None]*u+alpha[:,None]*v[edge]).ravel()
    T=LinearOperator((len(idx),len(idx)),matvec=matvec,dtype=float)
    start=np.cos((np.arange(len(idx))+.231)*.731)+.1
    rec,W=eigsh(T,k=number,which='LA',v0=start,tol=tol)
    order=np.argsort(-rec); rec=rec[order]; W=W[:,order]
    val=1/rec-shift
    pole=float(np.min(D/m))
    Y=W.reshape(len(edge),3,number)/np.sqrt(m)[:,None,None]
    # Reconstruct the minimum-energy common edge field with exactly the same shifted factorization.
    V=[]
    residual=[]
    for k,(rho,w) in enumerate(zip(rec,W.T)):
        rhs=np.bincount(idx,weights=(alpha[:,None]*w.reshape(-1,3)).ravel(),minlength=count)
        V.append(factor.solve(rhs)/rho)
        residual.append(float(np.linalg.norm(matvec(w)-rho*w)))
    return dict(values=val,lower_candidates=np.minimum(val,pole),first_local_pole=pole,
                edge_fields=np.asarray(V).T,broken_fields=Y,
                reciprocal_residual=np.asarray(residual))


def spatial_load(P,S,k):
    """Frozen projection weights, simple eigenmode, and one active longest edge per face."""
    lam=S['values'][k]
    if lam>=S['first_local_pole']: raise ValueError("The comparison uses the local-pole cap")
    local=S['edge_fields'][:,k][P['edge']]
    y=S['broken_fields'][:,:,k]
    dv=local @ P['grad']
    flux=np.einsum('nij,nj->ni',P['inverse'],dv)
    stiff=P['a']*P['area']*np.einsum('ni,ni->n',dv,flux)
    aux=P['D']*np.sum((y-local)**2,axis=1)
    vol=P['mass']*np.sum(y*y,axis=1)
    Q=.5*(stiff+aux-lam*vol)[:,None,None]*P['inverse']
    Q-=(P['a']*P['area'])[:,None,None]*flux[:,:,None]*flux[:,None,:]
    Q-=(aux/P['h2'])[:,None,None]*P['rays'][:,:,None]*P['rays'][:,None,:]
    forces=2*Q@P['sides']
    grad=np.zeros_like(P['X'])
    np.add.at(grad,P['F'][:,0],-forces.sum(axis=1))
    np.add.at(grad,P['F'][:,1],forces[:,0])
    np.add.at(grad,P['F'][:,2],forces[:,1])
    return Q,grad


def check_kernel():
    """One anisotropic octahedral example exercises both the condensed and full pencils."""
    from scipy.linalg import eigh
    from scipy.sparse import csr_matrix
    X=np.array([[1.14,.01,-.02],[-.97,.04,.03],[.02,.89,.04],[.01,-1.03,-.07],
                [.03,-.02,.83],[-.05,.02,-1.22]])
    F=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],
                [2,0,5],[1,2,5],[3,1,5],[0,3,5]])
    P=prepare(X,F,.012)
    S=solve(P,5)
    row=np.arange(3*len(F))
    R=csr_matrix((np.ones(len(row)),(row,P['edge'].ravel())),shape=(len(row),P['K'].shape[0])).toarray()
    d=np.repeat(P['D'],3);m=np.repeat(P['mass'],3)
    V=P['K'].toarray()+R.T @ (d[:,None]*R)
    Z=np.diag(d)-(d[:,None]*R) @ np.linalg.solve(V,R.T*d[None,:])
    ref=eigh(Z,np.diag(m),eigvals_only=True)[:5]
    vertex=np.arange(len(X))[:,None]
    direction=np.sin(.37+vertex*np.array([.61,.87,1.13]))/3
    k=1
    Q,force=spatial_load(P,S,k)
    target=float(np.sum(force*direction))
    errs=[]
    for step in [1e-4,2e-5]:
        a=solve(prepare(X+step*direction,F,.012),k+1)['values'][k]
        b=solve(prepare(X-step*direction,F,.012),k+1)['values'][k]
        errs.append(abs((a-b)/(2*step)-target))
    results=dict(condensation_error=float(np.max(abs(S['values']-ref))),
                 fd_errors=errs,scale_error=float(abs(np.sum(X*force)+2*S['values'][k])),
                 translation_error=float(np.linalg.norm(force.sum(axis=0))))
    if max(results['condensation_error'],errs[-1],results['scale_error'],results['translation_error'])>3e-6:
        raise ArithmeticError(results)
    return results
