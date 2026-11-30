"""Tensor contraction of the exact original clamped radial and angular position maps."""
import numpy as np
from scipy.sparse.linalg import LinearOperator
class Maps:
    def __init__(self,pairs):
        self.factors=[(r,a.toarray()) for r,a in pairs]
        self.width=self.factors[0][0].shape[1]*self.factors[0][1].shape[1]
    def __matmul__(self,c):
        d=c.shape[-1];out=[]
        for r,a in self.factors:
            nr,nu=r.shape[1],a.shape[1]
            h=(r@c.reshape(nr,nu*d)).reshape(r.shape[0],nu,d)
            out.append(np.einsum('tkd,uk->tud',h,a,optimize=True).reshape(-1,d))
        return np.vstack(out)
    def adj(self,y):
        d=y.shape[-1];i=0;out=0.
        for r,a in self.factors:
            n=r.shape[0]*a.shape[0]
            z=np.einsum('tud,uk->tkd',y[i:i+n].reshape(r.shape[0],a.shape[0],d),a,optimize=True)
            out=out+(r.T@z.reshape(r.shape[0],-1)).reshape(-1,d);i+=n
        if i!=len(y):raise ValueError('incomplete angular grid')
        return out
    def squared(self,weight):
        i=0;out=0.
        for r,a in self.factors:
            n=r.shape[0]*a.shape[0];w=weight[i:i+n].reshape(r.shape[0],a.shape[0])
            out=out+(r.power(2).T@(w@(a*a))).ravel();i+=n
        return out

def operator(g,v,u,weight,reg):
    _,s,t,*_=g.B;sw=np.sqrt(weight/weight.mean());n=len(v);d=s.width
    if np.max(abs(g.b))!=0:raise ValueError('this tensor preconditioner is for the diagonal rotational metric')
    scale=1/np.maximum(1e-9,np.sqrt(s.squared(g.l**2)+t.squared(g.m**2)+reg**2));rt=np.sqrt(2.)
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    def mv(x):
        c=x.reshape(d,3)*scale[:,None];dv=(s@c)*g.l[:,None];du=(t@c)*g.m[:,None]
        res=np.stack([dot(dv,v),(dot(dv,u)+dot(du,v))/rt,dot(du,u)],axis=1)
        return np.r_[(sw[:,None]*res).ravel(),(reg*c).ravel()]
    def adj(y):
        a,b,c=(y[:3*n].reshape(-1,3)*sw[:,None]).T
        dv=a[:,None]*v+b[:,None]*u/rt;du=b[:,None]*v/rt+c[:,None]*u
        z=s.adj(g.l[:,None]*dv)+t.adj(g.m[:,None]*du)+reg*y[3*n:].reshape(d,3)
        return (z*scale[:,None]).ravel()
    return LinearOperator((3*(n+d),3*d),matvec=mv,rmatvec=adj,dtype=float),sw,scale

def fixture():
    from scipy.sparse import csr_matrix,kron,vstack
    rng=np.random.default_rng(804);pairs=[(csr_matrix(rng.normal(size=(n,17))),csr_matrix(rng.normal(size=(u,25)))) for n,u in [(7,19),(13,24)]]
    K=vstack([kron(r,a) for r,a in pairs]).tocsr();m=Maps(pairs)
    c=rng.normal(size=(K.shape[1],3));y=rng.normal(size=(K.shape[0],3));h=rng.random(K.shape[0])
    errors=[np.abs(K@c-m@c).max(),np.abs(K.T@y-m.adj(y)).max(),np.abs(K.power(2).T@h-m.squared(h)).max()]
    assert max(errors)<1e-11;print(errors)
if __name__=='__main__':fixture()
