"""A variable spherical envelope based at the exact parallel centers of an existing surface."""
import numpy as np


def tr(M):
    return M.swapaxes(-1,-2)


class Center:
    def __init__(self,F,T,n,N,b):
        self.F=F;self.T=T;self.n=n;self.N=N;self.b=b
        E=np.linalg.solve(np.linalg.cholesky(T@tr(T)),T);self.E=E
        S=-np.linalg.solve(np.linalg.cholesky(T@tr(T)),N)@tr(E)
        S=.5*(S+tr(S));D=np.eye(2)+b*S
        if np.linalg.eigvalsh(D).min()<=0:raise ArithmeticError('unoriented parallel center')
        self.Di=np.linalg.inv(D);self.S=S@self.Di
        self.C=(T-b*N)@tr(E);self.X=F-b*n

    def material_jets(self,h,grad,hes):
        E=self.E;n=self.n;g=(E@grad[:,:,None])[:,:,0]
        H=E@hes@tr(E)+(n*grad).sum(1)[:,None,None]*self.S
        return h,g,H

    def response(self,h,grad,hes):
        h,g,H=self.material_jets(h,grad,hes)
        E=self.E;n=self.n;C=self.C;b=self.b;S=self.S
        dn=-(g[:,None,:]@E)[:,0,:];dJ=g[:,:,None]*n[:,None,:]
        dF=h[:,None]*n+b*dn
        dT=C@((-h[:,None,None]*S-b*H)@E+self.Di@dJ)
        dN=-C@(H@E+S@dJ)
        return dF,dT,dn,dN

    def evaluate(self,h,grad,hes,r=None):
        h,g,H=self.material_jets(h,grad,hes)
        g2=(g*g).sum(1)
        if np.any(g2>=1):raise ArithmeticError('envelope below the normal square root')
        c=np.sqrt(1-g2);f=self.b+h
        n=c[:,None]*self.n-(g[:,None,:]@self.E)[:,0,:]
        A=H+c[:,None,None]*self.S;Q=np.eye(2)-g[:,:,None]*g[:,None,:]
        B=Q-f[:,None,None]*A;J=self.E+(g/c[:,None])[:,:,None]*self.n[:,None,:]
        X=self.X+f[:,None]*n
        T=self.C@B@J;N=-self.C@A@J
        bounds=None
        if r is not None:
            bounds=np.stack([np.linalg.eigvalsh(B+s*r*A)[:,0] for s in (-1,1)],axis=1)
        return X,T,n,N,bounds


def bump(X,center,width,v,M,c):
    """Cubic-or-better cutoff of a constant, a linear mode, or a quadratic jet."""
    z=(X-np.asarray(center))/width;v=np.asarray(v);M=np.asarray(M)
    l=np.maximum(0.,1-(z*z).sum(1));p=c+z@v+.5*np.einsum('pi,ij,pj->p',z,M,z);dp=(v+z@M)/width
    chi=l**4;dg=-8*(l**3)[:,None]*z/width
    dd=(-8*(l**3)[:,None,None]*np.eye(3)+48*(l*l)[:,None,None]*z[:,:,None]*z[:,None,:])/(width*width)
    return chi*p,chi[:,None]*dp+p[:,None]*dg,(chi[:,None,None]*M/(width*width)+p[:,None,None]*dd
                      +dp[:,:,None]*dg[:,None,:]+dg[:,:,None]*dp[:,None,:])

def power_pairs(C,Y,n,r,tree,k=16):
    """Two affine-in-offset endpoint powers, divided by the squared center chord."""
    f=np.einsum('pi,pi->p',Y-C.X,n)
    for l in (-r,r):
        j=tree.query(Y+l*n,k=min(k,len(Y)))[1]
        i=np.broadcast_to(np.arange(len(Y))[:,None],j.shape);keep=i!=j
        i,j=i[keep],j[keep];d=C.X[i]-C.X[j];di=np.einsum('pi,pi->p',d,d)
        if np.any(di<=0):raise ArithmeticError('distinct held material sites have coincident centers')
        nd=np.einsum('pi,pi->p',n[i],d)
        K=1+(2*(f[i]+l)*nd+(f[i]-f[j])*(f[i]+f[j]+2*l))/di
        yield l,i,j,d,di,K


def power_direction(C,l,i,j,d,di,h,dn):
    # Exact first variation at the current physical world f=b.  The center stays fixed.
    nd=np.einsum('pi,pi->p',C.n[i],d)
    delta=h[i]-h[j]+np.einsum('pia,pi->pa',dn[i],d)
    return 2*(nd[:,None]*h[i]+(C.b+l)*delta)/di[:,None]
