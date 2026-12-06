"""Positive periodic quintic angular clocks on all complete physical saddle latitudes."""
import math
import numpy as np
from finite_seams import FiniteLobe
from sewn_native import J,pull,smooth
from ribbon import spin
TAU=2*np.pi
def cards(v,derivative):
    deg=5-derivative;v0=np.asarray(v);t=np.clip(v0,-3,3)+3
    a=sum((-1)**j*math.comb(6,j)*np.maximum(t-j,0.)**deg for j in range(7))/math.factorial(deg)
    return np.where(v0<=-3.,0.,np.where(v0>=3.,1. if derivative==-1 else 0.,a))
class Arc:
    def __init__(self,world,x,n=128):
        self.world=world;self.x=np.array(x);self.n=n;self.du=TAU/n;self.L=world.X[-1]
        u=np.arange(n)*self.du;xg,ug=np.meshgrid(x,u,indexing='ij')
        y=world.evaluate(xg,ug,0.,0.).reshape(len(x),n,6,3)
        diff=np.roll(y,-1,axis=1)-y;d=np.linalg.norm(diff[:,:,0],axis=-1)
        if float(d.min())<=1.e-10:raise ValueError('vanishing real polygon chord')
        tangent=diff[:,:,0]/d[:,:,None];dp=np.sum(tangent*diff[:,:,1],axis=-1)
        dpp=np.sum(tangent*diff[:,:,3],axis=-1)+(np.sum(diff[:,:,1]**2,axis=-1)-dp**2)/d
        v,vr,vrr=[p.mean(axis=1,keepdims=True) for p in (d,dp,dpp)]
        w=d/v;wr=(dp-w*vr)/v;wrr=(dpp-w*vrr-2*wr*vr)/v
        h=.22;z=np.minimum(x,self.L-x)/h;sg=np.where(x<self.L/2,1.,-1.)
        gate=smooth(z)[:,None];g1=(sg*smooth(z,1)/h)[:,None];g2=(smooth(z,2)/h**2)[:,None]
        self.a=np.stack([1+gate*(w-1),g1*(w-1)+gate*wr,g2*(w-1)+2*g1*wr+gate*wrr],axis=-1)
        self.prefix=np.concatenate([np.zeros((len(x),1,3)),np.cumsum(self.a,axis=1)],axis=1)
        self.offset=self.raw(np.arange(len(x)),np.zeros(len(x)))[0]
        self.min_density=float(np.min(self.a[:,:,0]))
        if self.min_density<=0:raise ArithmeticError('angular density is not positive')
    def raw(self,idx,u):
        pos=np.mod(u,TAU)/self.du;start=np.floor(pos-.5).astype(int)-3
        ids=start[:,None]+np.arange(7);t=pos[:,None]-ids-.5;data=self.a[idx[:,None],ids%self.n]
        head=self.prefix[idx,start%self.n]+(start//self.n)[:,None]*self.prefix[idx,-1]
        out=self.du*(head+np.einsum('nj,njk->nk',cards(t,-1),data))
        out[:,0]+=TAU*np.floor(u/TAU)
        h=np.einsum('nj,njk->nk',cards(t,0),data)
        dh=np.einsum('nj,nj->n',cards(t,1),data[:,:,0])/self.du
        return out,h,dh
    def values(self,idx,u):
        a,h,hd=self.raw(idx,u)
        return a-self.offset[idx],h,hd
    def inverse(self,idx,target,u):
        # Because the positive lift fixes zero and adds 2pi per turn, these two material
        # angles bracket the root independently of variation in density or angular phase.
        turn=np.floor(target/TAU)
        lo=turn*TAU;hi=(turn+1)*TAU
        xl=np.clip(u,lo,hi)
        for _ in range(10):
            a,h,_=self.values(idx,xl);r=a[:,0]-target
            done=abs(r)<5.e-13
            if np.all(done):return xl
            hi=np.where((r>0)&~done,xl,hi);lo=np.where((r<0)&~done,xl,lo)
            step=xl-r/h[:,0]
            xl=np.where(done,xl,np.where((step>lo)&(step<hi),step,(lo+hi)/2))
        # Finish only unresolved labels. Every iteration halves a genuine monotone bracket.
        missing=abs(self.values(idx,xl)[0][:,0]-target)>=5.e-13
        if np.any(missing):
            ids=idx[missing];val=target[missing];l=lo[missing];h=hi[missing]
            for _ in range(55):
                m=(l+h)/2;r=self.values(ids,m)[0][:,0]-val
                l=np.where(r<=0,m,l);h=np.where(r>=0,m,h)
            xl[missing]=(l+h)/2
        residual=abs(self.values(idx,xl)[0][:,0]-target)
        if residual.max()>2.e-11:
            j=int(residual.argmax())
            raise ArithmeticError(('positive angular inverse',float(residual[j]),int(idx[j]),float(target[j]),float(xl[j])))
        return xl
    def field(self,u,t,choice):
        xx,uu=np.meshgrid(self.x,u,indexing='ij');idx=np.broadcast_to(np.arange(len(self.x))[:,None],xx.shape).ravel()
        x=xx.ravel();u=uu.ravel();th=np.pi*x/self.L;s=np.sin(th);c=np.cos(th);l=np.pi/self.L
        b=1-choice*s**4;bp=-4*choice*l*s**3*c;bpp=-4*choice*l*l*(3*s*s*c*c-s**4)
        a,h,hu=self.values(idx,u);v=self.inverse(idx,a[:,0]+t*b,u+t*b)
        d,g,gu=self.values(idx,v);vx=(a[:,1]+t*bp-d[:,1])/g[:,0];vu=h[:,0]/g[:,0]
        vxx=(a[:,2]+t*bpp-d[:,2]-2*g[:,1]*vx-gu*vx**2)/g[:,0]
        vxu=(h[:,1]-(g[:,1]+gu*vx)*vu)/g[:,0];vuu=(hu-gu*vu**2)/g[:,0]
        j=J.var(v,2);j.a[1]=vx;j.a[2]=vu;j.a[3]=vxx/2;j.a[4]=vxu;j.a[5]=vuu/2
        Y=self.world.evaluate(x,v,0.,0.)
        return spin(pull(Y,J.var(x,1),j),t)
