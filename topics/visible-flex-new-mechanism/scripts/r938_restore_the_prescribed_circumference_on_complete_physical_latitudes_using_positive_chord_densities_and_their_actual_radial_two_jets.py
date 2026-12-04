"""A coherent finite circumference map from Cartesian two-jets, on a fixed material metric."""
import numpy as np
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet

TAU=2*np.pi
# Cubic cardinal coefficients by increasing local power; all four B-spline values are nonnegative.
B=np.array([[1,-3,3,-1],[4,0,-6,3],[1,3,3,-3],[0,0,0,1]],float)/6
I=B/np.arange(1,5)
D=B[:,1:]*np.arange(1,4)

def smoothgate(z):return z.power(3)*(10+z*(-15+6*z))

def gate(x,a,b,c,d,amplitude):
    def rise(lo,hi):
        t=(x-lo)/(hi-lo)
        if t<=0:return Jet(0.)
        if t>=1:return Jet(1.)
        return smoothgate(Jet(t,1/(hi-lo),0.))
    return amplitude*rise(a,b)*(1-rise(c,d))

class Polygon:
    def __init__(self,curve,model,x,count):
        self.n=n=count;self.du=h=TAU/n
        u=h*np.arange(n);xx=np.full(n,x)
        X,T,_,A,_,_=curve.evaluate(xx,u)
        Y,Ys,Yss=[np.roll(z,-1,axis=0)-z for z in (X,T,A)]
        dist=np.linalg.norm(Y,axis=1)
        if min(dist)<=1e-12:raise ValueError('A chord of the fixed material partition has collapsed')
        tangent=Y/dist[:,None];d1=np.sum(tangent*Ys,axis=1)
        d2=np.sum(tangent*Yss,axis=1)+(np.sum(Ys*Ys,axis=1)-d1*d1)/dist
        self.samples=np.stack((dist,d1,d2))/h
        self.prefix=np.zeros((3,n+1))
        for j in range(4):
            self.prefix[:,1:]+=h*I[j].sum()*np.cumsum(np.roll(self.samples,1-j,axis=1),axis=1)
        self.p=self.samples.mean(axis=1)
        self.center=np.array([np.mean(Q[:,2]) for Q in (X,T,A)])
        self.origin=self.cumulative(np.array([0.]))[0][:,0]
        p,v,mu=model.p(x);self.P=Jet(p,model.L*v,0,-model.L**2*mu)
    def cumulative(self,u):
        y=u/self.du-.5;k=np.floor(y).astype(int);t=y-k
        idx=k%self.n
        f=self.samples[:,(idx[:,None]+np.arange(-1,3))%self.n]
        val=self.prefix[:,idx]+(k//self.n)*self.prefix[:,-1,None]
        tpow=t[:,None]**np.arange(4)
        integ=(t[:,None]*tpow)@I.T;weight=tpow@B.T;dw=(tpow[:,:3]@D.T)/self.du
        return (val+self.du*np.einsum('snj,nj->sn',f,integ),
                np.einsum('snj,nj->sn',f,weight),np.einsum('nj,nj->n',f[0],dw))
    def angular(self,u,weight):
        v,h,hp=self.cumulative(u);v-=self.origin[:,None]
        A=Jet(v[0],v[1],h[0],v[2],h[1],hp)
        mean=Jet(self.p[0],self.p[1],0.,self.p[2])
        arg=Jet(u,0,1)
        return (1-weight)*arg+weight*(A/mean)

class Registered:
    def __init__(self,curve,model,window,count,amplitude):
        self.curve=curve;self.model=model;self.window=window;self.count=count;self.amplitude=amplitude
        self.cache={};self.setup=[]
        assert 0<=amplitude<=1 and len(window)==4 and np.all(np.diff(window)>0)
    def evaluate(self,x,target):
        W=np.empty((6,len(x),3))
        for xx in np.unique(x):
            ids=np.where(x==xx)[0];a=target[ids]%(2*np.pi)
            w=gate(xx,*self.window,self.amplitude)
            if w.a[0]==0:
                W[:,ids]=self.curve.evaluate(x[ids],a);continue
            if xx not in self.cache:self.cache[xx]=Polygon(self.curve,self.model,xx,self.count)
            p=self.cache[xx];src=a.copy();lo=np.zeros_like(a);hi=np.full_like(a,2*np.pi)
            for _ in range(18):
                ph=p.angular(src,w).a;err=ph[0]-a
                if abs(err).max()<3e-13:break
                if ph[2].min()<=0:raise ValueError('An angular derivative reversed')
                hi=np.where(err>0,src,hi);lo=np.where(err<0,src,lo)
                candidate=src-err/ph[2];good=(candidate>lo)&(candidate<hi)
                src=np.where(abs(err)<1e-14,src,np.where(good,candidate,(hi+lo)/2))
            ph=p.angular(src,w).a
            if abs(ph[0]-a).max()>2e-11:raise ValueError('The positive angular inverse has not converged')
            ux=-ph[1]/ph[2];ua=1/ph[2]
            inv=Jet(src,ux,ua,-(ph[3]+2*ph[4]*ux+ph[5]*ux*ux)/ph[2],
                    -(ph[4]+ph[5]*ux)*ua/ph[2],-ph[5]*ua**2/ph[2])
            X=self.curve.evaluate(x[ids],src)
            mean=Jet(p.p[0],p.p[1],0.,p.p[2]);scale=1+w*(p.P/mean-1)
            center=Jet(np.full(len(src),p.center[0]),p.center[1],0.,p.center[2])
            for j in range(3):
                z=Jet.array(X[:,:,j])
                if j==2:z=center+scale*(z-center)
                else:z=scale*z
                val,dx,du,xx0,xu,uu=z.a
                W[:,ids,j]=np.stack((val,dx+du*ux,du*ua,
                       xx0+2*xu*ux+uu*ux**2+du*inv.a[3],(xu+uu*ux)*ua+du*inv.a[4],uu*ua**2+du*inv.a[5]))
        return W
