"""Compare two spaces of complete local Gram responses to global world affinities."""
import numpy as np
from scipy.linalg import qr,svd

PAIRS=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))
B=np.zeros((6,3,3))
for i,(a,b) in enumerate(PAIRS):
    B[i,a,b]=B[i,b,a]=1. if a==b else 1./np.sqrt(2.)


def pack(A):
    return np.stack([A[...,0,0],np.sqrt(2.)*A[...,0,1],A[...,1,1]],axis=-1)


def operator(T):
    # (site, Frobenius output dimension, symmetric world dimension).
    return pack(np.einsum('pia,kab,pjb->pkij',T,B,T,optimize=True)).transpose(0,2,1)


def angles(A,C,w):
    a=(np.sqrt(w)[:,None,None]*A).reshape(-1,6)
    c=(np.sqrt(w)[:,None,None]*C).reshape(-1,6)
    qa,ra=qr(a,mode='economic');qc,rc=qr(c,mode='economic')
    if min(np.linalg.svd(ra,compute_uv=False).min(),np.linalg.svd(rc,compute_uv=False).min())<1e-9:
        raise ArithmeticError('the six affine columns require a larger material set')
    u,z,v=svd(qa.T@qc);gamma=float(z[0])
    left=np.linalg.solve(ra,u[:,0]);right=np.linalg.solve(rc,v[0])
    # The difference/sum form also handles angles close to coincidence.
    aa=(A@left);cc=(C@right)
    loss=np.sum((aa-cc)**2,axis=1);scale=np.sum((aa+cc)**2,axis=1)
    value=float(np.sqrt((w@loss)/(w@scale)))
    return value,loss,scale,left,right,gamma


def weighted(A,C,steps=20):
    # Every selected nonnegative weight has an independent validity proof.
    # This finite ascent tightens a lower bound; it is not required for it.
    w=np.full(len(A),1./len(A));best=None;history=[]
    for k in range(steps+1):
        val,loss,scale,l,r,gamma=angles(A,C,w)
        history.append(val)
        if best is None or val>best[0]:best=(val,w.copy(),l,r,gamma)
        if k==steps:break
        grad=loss-val**2*scale
        # Deliberately mix a small floor into the directional distribution.
        idx=np.argsort(-grad)[:max(10,len(w)//25)]
        q=np.full(len(w),.05/len(w));q[idx]+=.95/len(idx)
        turn=None
        for tau in (.25,.12,.06,.03,.015,.007):
            nw=(1-tau)*w+tau*q
            nv=angles(A,C,nw)[0]
            if nv>val+1e-9:
                turn=nw;break
        if turn is None:break
        w=turn
    return best,history


def evidence(T0,T1,A,C,chosen):
    eps,w,left,right,gamma=chosen
    # The differential of the *minimized* quotient needs only a physical
    # derivative of its minimizing pair at a simple largest cosine.
    X=np.einsum('i,ijk->jk',left,B);Y=np.einsum('i,ijk->jk',right,B)
    p=A@left;q=C@right
    p0=np.array([p[:,0],p[:,1]/np.sqrt(2),p[:,1]/np.sqrt(2),p[:,2]]).T.reshape(-1,2,2)
    p1=np.array([q[:,0],q[:,1]/np.sqrt(2),q[:,1]/np.sqrt(2),q[:,2]]).T.reshape(-1,2,2)
    plus=p0+p1;minus=p0-p1
    den=float(w@np.sum((p+q)**2,axis=1))
    l0=w[:,None,None]*(minus-eps**2*plus)/(max(eps,1e-14)*den)
    l1=w[:,None,None]*(-minus-eps**2*plus)/(max(eps,1e-14)*den)
    d0=2*l0@T0@X;d1=2*l1@T1@Y
    # A candidate beta is rigorous once its weighted 12x12 matrix is PSD.
    left0=np.concatenate([A,-C],axis=2)
    plus0=np.concatenate([A,C],axis=2)
    beta=.96*eps
    test=np.einsum('p,pij,pik->jk',w,left0,left0)-beta**2*np.einsum('p,pij,pik->jk',w,plus0,plus0)
    lam=np.linalg.eigvalsh((test+test.T)/2)
    return dict(epsilon=eps,cosine=gamma,beta=beta,matrix_eigen=lam.tolist(),
        minimizing_eigen0=np.linalg.eigvalsh(X).tolist(),minimizing_eigen1=np.linalg.eigvalsh(Y).tolist()),d0,d1


def pressure_table(E,times):
    results=[];cache=operator(E[0]);witness=None;pressure=None
    # No restriction on either physical endpoint affinity is used here.
    for j in sorted(set([len(times)//3,2*len(times)//3,len(times)-1])):
        C=operator(E[j]);best,history=weighted(cache,C)
        proof,d0,d1=evidence(E[0],E[j],cache,C,best)
        proof.update(time=float(times[j]),history=history)
        results.append(proof)
        if witness is None or proof['epsilon']>witness[0]:
            witness=(proof['epsilon'],j,best[1])
            pressure=(d0,d1)
    # Freeze the material block weights for an independently differenced
    # coherent world-tangent probe. No time or position is re-optimized.
    val,j,w=witness;rng=np.random.default_rng(72305)
    a=rng.normal(size=E[0].shape);b=rng.normal(size=E[j].shape)
    a/=np.linalg.norm(a.reshape(len(a),-1),axis=1).max()
    b/=np.linalg.norm(b.reshape(len(b),-1),axis=1).max()
    exact=float(np.sum(pressure[0]*a)+np.sum(pressure[1]*b))
    checks=[]
    for h in (3e-4,1e-4,3e-5):
        f=angles(operator(E[0]+h*a),operator(E[j]+h*b),w)[0]
        g=angles(operator(E[0]-h*a),operator(E[j]-h*b),w)[0]
        checks.append((h,(f-g)/(2*h),abs((f-g)/(2*h)-exact)))
    return results,dict(time=float(times[j]),analytic=exact,checks=checks),witness,pressure
