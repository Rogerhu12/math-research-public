"""Physical tangents use unit-period material coordinates; the callback returns X and six derivatives in radian coordinates."""
import numpy as np
from scipy.signal import resample
import harm_world as hw
T=2*np.pi
def cardinal(x,n,k=0):
    f=np.fft.fftfreq(n,1/n)
    c=np.exp(1j*T*np.outer(x,f))*(1j*T*f)**k
    return np.fft.fft(c,axis=1).real/n
def interp(a,e,f):
    v=a.reshape(a.shape[:2]+(-1,))
    prod=np.stack([((e@v[:,:,i])*f).sum(axis=1) for i in range(v.shape[2])],axis=-1)
    return prod.reshape((len(e),)+a.shape[2:])
def transpose(e,f,x):
    return e.T@(x[:,None]*f)
class HarmonicChart:
    def __init__(self,W):
        self.P=hw.Periods(T*W[...,1:3,:]);self.n,self.m=self.P.shape
        x=np.stack(np.meshgrid(np.arange(self.n)/self.n+1/8,np.arange(self.m)/self.m,indexing='ij'),-1)
        self.potential=self.P.U-x;self.anchor=self.potential[0,0]
    def values(self,x,der=1,tables=False):
        a=[cardinal(x[:,0],self.n,i) for i in range(der+1)]
        b=[cardinal(x[:,1],self.m,i) for i in range(der+1)]
        z=x+interp(self.potential,a[0],b[0])-self.anchor
        J=np.eye(2)[None,:,:]+np.stack((interp(self.potential,a[1],b[0]),interp(self.potential,a[0],b[1])),-1) if der else None
        if der==2:
            dxx=interp(self.potential,a[2],b[0]);dxy=interp(self.potential,a[1],b[1]);dyy=interp(self.potential,a[0],b[2])
            H=np.stack((dxx,dxy,dxy,dyy),-1).reshape(len(x),2,2,2)
        else:H=None
        return z,J,H,(a,b) if tables else None
    def invert(self,y):
        x=y.copy()
        for step in range(28):
            z,J,_,_=self.values(x);diff=z-y
            err=np.max(abs(diff),axis=1)
            if err.max()<5e-13:return x,float(err.max())
            dir=np.linalg.solve(J,diff[...,None])[...,0]
            done=err<3e-14
            for a in (1,.5,.25,.125,.0625,.03125,.015625,.0078125):
                ids=np.flatnonzero(~done)
                if not len(ids):break
                xx=x[ids]-a*dir[ids];zz=self.values(xx,0)[0];good=np.max(abs(zz-y[ids]),axis=-1)<err[ids]
                ij=ids[good];x[ij]=xx[good];done[ij]=True
            if not done.all():raise ValueError('inverse line search failed at '+str(np.max(err[~done])))
        raise ValueError('inverse not converged')
    def determinant_margin(self,factor=5):
        m,n=self.n,self.m
        a=resample(resample(self.P.D,m*factor,axis=0),n*factor,axis=1)
        d=np.linalg.det(a);h=np.fft.fft2(d)/d.size
        k,l=np.meshgrid(np.fft.fftfreq(d.shape[0],1/d.shape[0]),np.fft.fftfreq(d.shape[1],1/d.shape[1]),indexing='ij')
        # The determinant has frequencies only through twice the original field degree.
        true=(abs(k)<=m-1)&(abs(l)<=n-1)
        dx=np.sum(abs(h[true])*(T*k[true])**2);dy=np.sum(abs(h[true])*(T*l[true])**2)
        margin=d.min()-dx/(8*d.shape[0]**2)-dy/(8*d.shape[1]**2)
        return dict(node_min=float(d.min()),interpolation_lower=float(margin),fft_roundoff_band=float(np.sum(abs(h[~true]))))
class ActualDensity:
    def __init__(self,regular,callback,y):
        self.chart=HarmonicChart(regular);self.y=y
        self.x,self.residual=self.chart.invert(y);_,self.J,H,self.tabs=self.chart.values(self.x,2,True)
        self.inv=np.linalg.inv(self.J);self.det=np.linalg.det(self.J)
        if self.det.min()<=0:raise ValueError('orientation reversed')
        self.W,self.direct=callback(self.x)
        self.T=T*self.W[:,1:3];self.G=self.T@self.T.swapaxes(-1,-2);self.Ginv=np.linalg.inv(self.G)
        cur=(T*T*self.W[:,[3,4,4,5]]).reshape(-1,2,2,3)
        udual=self.Ginv@self.T
        gradlogrho=np.einsum('sip,sijp->sj',udual,cur)
        gradlogdet=np.einsum('sik,skij->sj',self.inv,H)
        self.grad_eta=gradlogrho-gradlogdet
        self.eta=.5*np.linalg.slogdet(self.G)[1]-np.log(self.det)
        self.actual=self.inv.swapaxes(-1,-2)@self.G@self.inv
        self.point_load=udual
    def reverse(self,load):
        e,f=self.tabs;p=self.chart.P
        value=-load[:,None]*np.einsum('sik,si->sk',self.inv,self.grad_eta)
        grad=-load[:,None,None]*self.inv.swapaxes(-1,-2)
        rhs=[]
        for k in range(2):
            rr=transpose(e[0],f[0],value[:,k])+transpose(e[1],f[0],grad[:,k,0])+transpose(e[0],f[1],grad[:,k,1])
            rr[0,0]-=value[:,k].sum()
            rhs.append(rr)
        gradients=np.stack([hw.mod.gradient(p.solve(z),p.k,p.l) for z in rhs],axis=-1)
        b=gradients@p.D.swapaxes(-1,-2);a=-(b+b.swapaxes(-1,-2))/2
        tr=np.sum(a*p.C,axis=(-1,-2))
        S=.5*tr[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@a@p.inverse)
        local=load[:,None,None]*self.point_load
        return 2*S@p.T,local
def pull_to_xyz(derivative,work_basis,node_load,independent_basis,point_load):
    # x is unit-period, all supplied basis first derivatives are in physical radian coordinates.
    out=T*(np.einsum('nmij,nmib->bj',node_load,work_basis[...,1:3,:],optimize=True)+np.einsum('sij,sib->bj',point_load,independent_basis[...,1:3,:],optimize=True))
    if derivative is not None:
        radial=derivative[0];direct=derivative[1];ds=derivative[2]
        coeff=T*(np.sum(node_load*radial[...,1:3,:])+np.sum(point_load*direct[...,1:3,:]))
        out+=coeff*ds.reshape(out.shape)
    return out
