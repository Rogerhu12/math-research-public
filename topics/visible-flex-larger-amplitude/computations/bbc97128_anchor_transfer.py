"""Train the global mean-curvature field against the Gauss-driven spatial frame and position errors."""
import numpy as np
from bbc97128_hopf_development import angular
from bbc97128_hopf_moments import Half

def anchor_defect(X,F,II,r,rp):
    FT=F.transpose(0,2,1);M=FT@angular(F)
    omega=np.stack((M[:,2,1]-M[:,1,2],M[:,0,2]-M[:,2,0],M[:,1,0]-M[:,0,1]),axis=1)/2
    v=omega-np.stack((r*II[2],-r*II[1],np.full(len(X),rp)),axis=1)
    d=np.einsum('nij,nj->ni',FT,angular(X))-np.array([0.,r,0.])
    return np.stack((v,d))
def exterior(raw,anchor,nu):
    t=raw['t'];j=int(np.argmin(abs(t-float(anchor['cut']))))
    if abs(t[j]-float(anchor['cut']))>1.e-10:raise ValueError('meridian grid misses the actual numbered core endpoint')
    d=dict(raw)
    for k in ('t','s','y','r','rprime','K','H','b','d'):d[k]=raw[k][j:].copy()
    d['s']-=d['s'][0];d['y']-=d['y'][0];d.pop('expected_one_sided_Hy',None)
    n=len(anchor['X']);stride=n//nu
    if stride*nu!=n:raise ValueError('canonical Cauchy ring must contain the requested material angles')
    d['X0']=anchor['X'][::stride];d['F0']=anchor['F'][::stride];d['II0']=anchor['II'][:,::stride]
    delta=anchor_defect(anchor['X'],anchor['F'],anchor['II'],d['r'][0],d['rprime'][0]);d['initial_transfer']=delta[:,::stride]
    a,b,c=d['II0'];d['H'][0]=(a+c)/2;d['d'][0]=(a-c)/2;d['b'][0]=b
    h=np.fft.rfft(d['H'],axis=1)/nu;q=d['y']/d['y'][-1];truth=d['H'].copy()
    for n in range(1,h.shape[1]):
        start,stop=h[0,n],h[-1,n]
        out=(1-q)*np.exp(-n*d['y'])*start+q*np.exp(-n*(d['y'][-1]-d['y']))*stop
        if n in (2,4):out+=.35*np.sin(np.pi*q)**2*(h[:,n]-out)
        h[:,n]=out
    d['H']=np.fft.irfft(nu*h,n=nu,axis=1)
    d['H'][[0,-1]]=truth[[0,-1]]
    d['removed_internal_H_rms']=float(np.sqrt(np.mean((d['H']-truth)**2)))
    return d

class WithTransfer(Half):
    def __init__(self,data,order,splines):
        super().__init__(data,order,splines)
        self.stations=set(np.unique(np.linspace(1,len(data['s'])-1,18,dtype=int)))
    def transfer_rows(self,x,jac=False):
        H,d,b=[q[:,self.active] for q in self.fields(x)];nT,nU=H.shape;nv=self.n if jac else 0
        W=np.zeros((nT,nU,nv+1,3));G=np.zeros((nT,nU,nv+1));W[:,:,0,0]=b;W[:,:,0,1]=-H-d
        G[:,:,0]=H*H-d*d-b*b-self.data['K'][:,None]
        if jac:
            for idx,cs,sn,A,B,C in self.terms:
                k=slice(1+idx.start,1+idx.stop);ca=cs[self.active][None,:,None];sa=sn[self.active][None,:,None]
                hh=A[:,None,:]*ca;dd=B[:,None,:]*ca;bb=C[:,None,:]*sa
                W[:,:,k,0]=bb;W[:,:,k,1]=-hh-dd
                G[:,:,k]=2*(H[:,:,None]*hh-d[:,:,None]*dd-b[:,:,None]*bb)
        rad=self.data['r'];s=self.data['s']
        Z=np.zeros((2,nU,nv+1,3));Z[:,:,0]=self.data['initial_transfer'][:,self.active]
        def deriv(Z,w,force):
            a=np.cross(Z,w[:,0:1,:])
            if jac:a[:,:,1:]+=np.cross(Z[:,:,0:1,:],w[:,1:,:])
            a[0,:,:,2]-=force
            a[1,:,:,1]+=Z[0,:,:,2];a[1,:,:,2]-=Z[0,:,:,1]
            return a
        rows=[]
        for j,ds in enumerate(np.diff(s)):
            f0=rad[j]*G[j];fb=rad[j+1]*G[j+1];wc=(W[j]+W[j+1])/2;fc=(f0+fb)/2
            k1=deriv(Z,W[j],f0);k2=deriv(Z+ds*k1/2,wc,fc);k3=deriv(Z+ds*k2/2,wc,fc);k4=deriv(Z+ds*k3,W[j+1],fb)
            Z+=ds*(k1+2*k2+2*k3+k4)/6
            if j+1 in self.stations:
                mult=np.sqrt(nT/len(self.stations))*self.w[:,None,None]
                for value,scale in [(Z[0],.45),(Z[1],.85/rad[j+1])]:
                    row=mult*scale*value
                    if jac:rows.append(row[:,1:,:].transpose(0,2,1).reshape(-1,nv))
                    else:rows.append(row[:,0,:].ravel())
        return np.concatenate(rows,axis=0)
    def residual(self,x,jac=False):
        core=super().residual(x,jac);extra=self.transfer_rows(x,jac)
        return np.vstack((core,extra)) if jac else np.r_[core,extra]
