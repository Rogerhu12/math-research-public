"""Positive spline compositions and a full tensor-log strain variation on a registered cylinder."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr

PER=2*np.pi

def cardinal(t):
    a=1-t
    return (np.column_stack((a**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3))/6,
            np.column_stack((-a*a/2,1.5*t*t-2*t,-1.5*t*t+t+.5,t*t/2)))

class Field:
    def __init__(self,nr,na,first=.025,last=.975):
        self.nr=nr;self.na=na;self.first=first;self.last=last;self.span=last-first
        self.size=(nr-5)*na
        self.c=np.zeros((self.size,2))

    def basis(self,x,u):
        t=(x-self.first)*self.nr/self.span;y=(u%PER)*self.na/PER
        i=np.floor(t).astype(int);j=np.floor(y).astype(int)
        xr,dx=cardinal(t-i);yr,dy=cardinal(y-j)
        dx*=self.nr/self.span;dy*=self.na/PER
        ii=i[:,None,None]+np.arange(-1,3)[None,:,None];jj=j[:,None,None]+np.arange(-1,3)[None,None,:]
        L=np.broadcast_to(np.arange(len(x))[:,None,None],(len(x),4,4))
        ids=(ii-3)*self.na+(jj%self.na)
        live=np.broadcast_to((ii>=3)&(ii<=self.nr-3),ids.shape)
        rc=(L[live],ids[live])
        return tuple(sparse.csr_matrix(((a[:,:,None]*b[:,None,:])[live],rc),shape=(len(x),self.size)) for a,b in ((xr,yr),(dx,yr),(xr,dy)))

    def norm_bound(self):
        z=np.zeros((self.nr+1,self.na,2));z[3:self.nr-2]=self.c.reshape(self.nr-5,self.na,2)
        # Use (x,u/2pi) as Euclidean lift coordinates for the global Lipschitz certificate.
        dx=np.max(abs(np.diff(z,axis=0)),axis=(0,1))*self.nr/self.span
        du=np.max(abs(z-np.roll(z,1,axis=1)),axis=(0,1))*self.na
        return float(np.sqrt(dx@dx+du@du))

    def read(self,x,u):
        B,dx,du=self.basis(x,u);v=B@self.c
        d1=dx@self.c;d2=du@self.c
        D=np.stack((d1,d2),axis=1);D[:,:,1]*=PER
        D[:,0,0]+=1;D[:,1,1]+=1
        return x+v[:,0],u+PER*v[:,1],D

def evaluate(base,fields,x,u):
    P=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    # A new update precomposes the already accepted map.
    for f in reversed(fields):
        x,u,D=f.read(x,u);P=P@D
    I=base(x,u)
    return P@I@P.transpose(0,2,1)

def spectral(G,I):
    l=np.linalg.inv(np.linalg.cholesky(G))
    vals,Q=np.linalg.eigh(l@I@l.transpose(0,2,1));V=l.transpose(0,2,1)@Q
    if vals.min()<=0:raise ValueError('A true form is not positive definite')
    z=np.log(vals)
    return vals,V,z

def measure(G,I):
    v,V,z=spectral(G,I)
    return dict(extrema=[float(v.min()),float(v.max())],sup_log=float(abs(z).max()),gram=float(abs(v-1).max()),
                rms_log=float(np.sqrt(np.mean(z*z))),q995_log=float(np.percentile(abs(z),99.5)))

def direction(base,fields,G,x,u,nr,na,settings,spatial=None,physical_guards=None):
    f=Field(nr,na);B,Bx,Bu=f.basis(x,u);I=evaluate(base,fields,x,u)
    live=np.flatnonzero(np.asarray(B.sum(axis=1)).ravel()>0)
    if not len(live):raise ValueError('The proposed field has no independent working samples')
    eps=3e-6;ders=[]
    for a,b in ((eps,0),(0,eps)):
        d=np.zeros_like(I);xx=x[live];uu=u[live]
        d[live]=(evaluate(base,fields,xx+a,uu+b)-evaluate(base,fields,xx-a,uu-b))/(2*eps)
        ders.append(d)
    v,V,z=spectral(G,I);J=[];R=[]
    weights=(settings['base_weight']+np.max(abs(z),axis=1)**settings['tail_power'])
    weights/=max(1.,np.sqrt(np.mean(weights*weights)))
    for i,j in ((0,0),(0,1),(1,1)):
        vi=V[:,:,i];vj=V[:,:,j]
        if i==j:fre=1/v[:,i]
        else:
            diff=v[:,1]-v[:,0];fre=np.divide(z[:,1]-z[:,0],diff,out=2/v.sum(axis=1),where=diff>1e-8*v[:,1]);fre*=np.sqrt(2.)
        iv=I@vi[:,:,None];jv=I@vj[:,:,None]
        blocks=[]
        for k,scale in ((0,1.),(1,PER)):
            g0=np.einsum('ni,nij,nj->n',vi,ders[k],vj)
            g1=vi[:,0]*jv[:,k,0]+vj[:,0]*iv[:,k,0]
            g2=vi[:,1]*jv[:,k,0]+vj[:,1]*iv[:,k,0]
            factor=scale*weights*fre
            blocks.append(B.multiply((factor*g0)[:,None])+Bx.multiply((factor*g1)[:,None])+Bu.multiply((factor*g2)[:,None]))
        if spatial is not None:
            d=np.einsum('ni,nijd,nj->nd',vi,spatial,vj)
            blocks.append(sparse.csr_matrix((weights*fre)[:,None]*d))
        J.append(sparse.hstack(blocks,format='csr'));R.append(weights*(z[:,i] if i==j else np.zeros(len(x))))
    if physical_guards is not None:
        guard,r=physical_guards
        J.append(sparse.hstack((sparse.csr_matrix((len(r),2*f.size)),sparse.csr_matrix(guard)),format='csr'));R.append(r)
    A=sparse.vstack(J,format='csr');rhs=-np.concatenate(R)
    scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-3)
    out=lsmr(A@sparse.diags(1/scale),rhs,damp=settings['ridge'],atol=2e-6,btol=2e-6,maxiter=180)
    d=out[0]/scale
    f.c=d[:2*f.size].reshape(2,f.size).T.copy()
    bound=f.norm_bound()
    rate=min(1.,settings['jacobian_limit']/max(bound,1e-12))
    f.c*=rate
    d*=rate
    return f,d[2*f.size:],dict(unscaled_bound=bound,certified_derivative=f.norm_bound(),lsmr_stop=int(out[1]),iterations=int(out[2]),predicted_rms=float(np.sqrt(np.mean((A@d-rhs)**2))))
