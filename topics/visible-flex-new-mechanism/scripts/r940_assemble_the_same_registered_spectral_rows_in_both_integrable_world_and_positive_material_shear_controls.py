"""Joint linear action of one true world spline perturbation and two ordered, anchored material shears with the same physical time basis."""
import numpy as np
from scipy.linalg import eigh
from large_periodic_world_loads import ND
from positive_registered_final_world import SIZE,CDEN,regs,layer,det_margin
from selected_embedded_reference import frame,material
from affine_conformal_rows import Basis,mix
from full_spline_active_program import signed
RATIO=.22
NM=2*SIZE[0]*SIZE[1]
DIM=ND+NM

def spectrum_rows(K,ts,g,t,v):
    e,W,ids=v.spectral();q=g['q'];m=g['locks'];G,dG=regs(t,K,ts,g,q,g['extra'],m,2)
    L=g['Hinv'];ev,V=np.linalg.eigh(L@G@L.swapaxes(-1,-2));E=np.column_stack((1-ev[:,0],ev[:,1]-1)).ravel()
    if np.max(np.abs(E[ids]-e))>2e-9:raise ArithmeticError('material/world spectral rows disagree')
    s=ids//2;k=ids%2;sg=(2*k-1)[:,None]
    eig=(L.swapaxes(-1,-2)@V)[s,:,k];u=(G[s]@eig[...,None])[...,0]
    nz=Basis(q[s],*SIZE,1);eta,grad,_,ix=m.mask(q[s],t)
    anchors=Basis(m.q,*SIZE,0).b[0].tocsr()[ix].toarray()
    v0=nz.b[0].toarray()-anchors*(1-eta)[:,None]
    d=[nz.b[j+1].toarray()+anchors*grad[:,j,None] for j in range(2)]
    der=d[0]*eig[:,0,None]+d[1]*eig[:,1,None]
    adv=np.einsum('pi,paij,pj->pa',eig,dG[s],eig)
    A=np.hstack([sg*(v0*adv[:,j,None]+2*der*u[:,j,None]) for j in range(2)])
    return e,np.hstack((W,RATIO*A))

def extended(a):return np.pad(a,((0,0),(0,NM)))
def motions(ends,proj):
    return [(v,np.r_[a,np.zeros(NM)],np.r_[b,np.zeros(NM)],limit) for v,a,b,limit in signed(ends,proj)]

def spaces(rows,motion,n,rank=36):
    gram=np.zeros((n,DIM,DIM));mass=np.zeros(n)
    for sup,values,loads in rows:
        block=np.vstack([L/np.maximum(1e-10,np.linalg.norm(L,axis=1))[:,None]/np.sqrt(len(L)) for L in loads]);C=block.T@block
        for i,a in sup.items():gram[i]+=a*a*C;mass[i]+=a
    if np.min(mass)<=0:raise ArithmeticError('unsupported time block')
    for i in (0,n-1):
        for m in motion:
            v=m[1 if i==0 else 2];gram[i]+=np.outer(v,v)/max(1e-12,v@v)
    out=[]
    for C in gram:
        _,V=eigh(C,subset_by_index=[DIM-rank,DIM-1],driver='evr');V=V[:,::-1]
        out.append(V/np.max(abs(V),axis=0))
    return np.stack(out)

def material_ticks(ts,nodes,D,gain):
    f=np.stack([np.interp(ts,nodes,c) for c in D.T],axis=1)
    return np.rint(gain*RATIO*CDEN*f).astype(np.int64).reshape(len(ts),2,*SIZE).transpose(0,2,3,1)

def front(q,t,ts,C,marks):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    layer(z,J,U,mix(ts,t,C)/CDEN,marks,t)
    return z,J

def combined(q,t,g,ts,C):
    z,J=front(q,t,ts,C,g['locks']);x,P=material(z,t,g)
    return x,J@P

def bank_after(K,ts,g,q,A,times,C):
    G=np.empty((len(times),len(q),2,2))
    for i,t in enumerate(times):
        z,J=front(q,t,ts,C,g['locks']);V,_=frame(K,ts,t,g,z,A);V=J@V;G[i]=V@V.swapaxes(-1,-2)
    return G

def audit_at(K,ts,t,g,proj):
    """Differentiate the joint value directly by unrounded opposite trials at the same physical time."""
    from large_periodic_world_loads import Values,NPTS
    rng=np.random.default_rng(94032);P=mix(ts,t,K);v=Values(P,t,g,proj);e,J=spectrum_rows(K,ts,g,t,v)
    _,_,ids=v.spectral();w=rng.normal(size=DIM);w/=max(abs(w));h=2e-6
    raw=(proj.P@w[:ND].reshape(NPTS,3)).reshape(P.shape)
    from affine_conformal_rows import DEN,rational_jets
    from positive_registered_final_world import actual_error
    vals=[]
    for sign in (-1,1):
        Z=P/DEN+sign*h*raw;z=g['q'].copy();L=np.broadcast_to(np.eye(2),(len(z),2,2)).copy();U=np.zeros((len(z),2,2,2))
        f=(sign*h*RATIO*w[ND:]).reshape(2,*SIZE).transpose(1,2,0)
        layer(z,L,U,f,g['locks'],t);y,j=material(z,t,g)
        Y=rational_jets(Basis(y,*Z.shape[:2],1).jets(Z),v.b);area=rational_jets(g['BA'].jets(Z),v.b)
        scale=np.sqrt(g['astar']/np.linalg.norm(np.cross(area[:,1],area[:,2]),axis=1).mean())
        T=scale*(L@j@Y[:,1:3]);vals.append(actual_error(T@T.swapaxes(-1,-2),g['Hinv']).ravel()[ids])
    err=float(np.max(abs((vals[1]-vals[0])/(2*h)-J@w)))
    if err>4e-5:raise ArithmeticError(('joint material and world differential',t,err))
    return [float(t),err]
