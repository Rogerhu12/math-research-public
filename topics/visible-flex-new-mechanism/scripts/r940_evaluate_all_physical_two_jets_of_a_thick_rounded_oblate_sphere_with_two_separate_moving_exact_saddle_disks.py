"""Complete material sphere of a rounded oblate ellipsoid and two moving exact saddle disks."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from star import mul,inv,exp,log,compose1,direct,const
H=np.diag([1.6**2,1.6**2,.08**2]);R=.70;S=.92;LAMBDA=.4;D=.01;LOG=20.;BETA=1e-12;EPS=BETA/4
XG,WG=leggauss(12);XG=(XG+1)/2;WG=WG/2
def dotv(x,y):return np.sum(x*y,axis=-1)
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def val(a):return a[0]
def jsqrt(a):return exp(.5*log(a))
def jsquare(a):return mul(a,a)
def smooth(z):
    c=np.clip(z,0,1);return c**3*(10+c*(-15+6*c))
def jstep(x):
    def df(z):
        c=np.clip(z,0,1);return 30*c*c*(1-c)**2
    def ddf(z):
        c=np.clip(z,0,1);return 60*c*(1-c)*(1-2*c)
    return compose1(x,smooth,df,ddf)
def rotation(t):
    v=np.pi*t/2;c=np.cos(v);s=np.sin(v)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def support(v):
    # v has jet and point axes preceding its three world components.
    Hv=v@H
    h=jsqrt(sum(mul(v[...,k],Hv[...,k]) for k in range(3)))
    c=jsqrt(sum(jsquare(v[...,k]) for k in range(3)))
    return np.stack([mul(Hv[...,k],inv(h))+R*mul(v[...,k],inv(c)) for k in range(3)],-1)
def identity(v):
    z=np.zeros((6,len(v),2));z[0]=v;z[1,:,0]=1;z[2,:,1]=1;return z
def composed(jets,arg):
    return np.stack([direct(jets[...,i],arg[...,0],arg[...,1]) for i in range(jets.shape[-1])],-1)
def primitives(x,k):
    a=x[...,None]*XG;w=np.sqrt(1-k*k*np.sin(2*a)**2)
    I=x*(w@WG);J=x*x*((w*(1-XG))@WG)
    return I,J
class Local:
    def __init__(self,t):
        self.t=t;self.rot=rotation(t);self.T=self.rot[:,:2];self.n=self.rot[:,2]
        self.hh=self.T.T@H@self.T;self.hn=self.T.T@H@self.n;self.h0=np.sqrt(self.n@H@self.n)
        self.P=H@self.n/self.h0+R*self.n;self.mu=2**(2*t-1);self.k=np.array([.075*self.mu,-.075/self.mu])
    def projected(self,v):
        z=identity(v);one=const(1.,v[:,0]);A=z@self.hh
        vv=sum(jsquare(z[...,k]) for k in range(2));p=z@self.hn;q=sum(mul(z[...,k],A[...,k]) for k in range(2))
        h=jsqrt(self.h0**2*one+2*p+q);n=jsqrt(one+vv);dh=mul(2*p+q,inv(h+self.h0*one))
        u=np.stack([mul(A[...,k],inv(h))-self.hn[k]/self.h0*mul(dh,inv(h))+R*mul(z[...,k],inv(n)) for k in range(2)],-1)
        potential=(q[0]-p[0]**2/self.h0**2)/(h[0]+self.h0+p[0]/self.h0)+R*vv[0]/(1+n[0])
        return u,potential
    def target(self,v):
        z=identity(v);uv=[];potential=np.zeros(len(v))
        for i,k in enumerate(self.k):
            x=LAMBDA*v[:,i];I,J=primitives(x,k);potential+=S/LAMBDA*J
            s=np.sin(2*x);c=np.cos(2*x);a=np.sqrt(1-k*k*s*s)
            result=np.zeros((6,len(v)));result[0]=S*I;result[1+i]=S*LAMBDA*a
            result[[3,5][i]]=-2*S*LAMBDA**2*k*k*s*c/a;uv.append(result)
        return np.stack(uv,-1),potential
    def corrected_material(self,v):
        ub,B=self.projected(v);uh,J=self.target(v);D0=ub-uh;g=D0[0];A=D0[1:3]
        e=np.array([B-J-BETA,g[:,0],g[:,1],A[0,:,0],A[0,:,1],A[1,:,1]])
        chi=jstep((e+EPS*const(1.,e[0]))/(2*EPS))
        return uh+np.stack([mul(chi,D0[...,i]) for i in range(2)],-1)
    def base_height(self,w):
        zero=np.zeros_like(w);DV=self.projected(zero)[0][1:3].transpose(1,2,0)
        v=np.linalg.solve(DV,w[...,None])[...,0]
        for _ in range(4):
            u,_=self.projected(v);A=u[1:3].transpose(1,2,0);v-=np.linalg.solve(A,(u[0]-w)[...,None])[...,0]
        u,B=self.projected(v);A=u[1:3].transpose(1,2,0);D2=-np.linalg.inv(A)
        return np.array([B-dotv(v,w),-v[:,0],-v[:,1],D2[:,0,0],D2[:,0,1],D2[:,1,1]])
    def hard_height(self,w):
        data=[]
        for i,k in enumerate(self.k):
            x=w[:,i]/S
            for _ in range(3):
                I,_=primitives(x,k);a=np.sqrt(1-k*k*np.sin(2*x)**2);x-=(I-w[:,i]/S)/a
            si=np.sin(2*x);a=np.sqrt(1-k*k*si**2)
            data.append((S*k*np.sin(x)**2,k*si/a,2*k*np.cos(2*x)/(S*a**4)))
        p,q=data;return np.array([p[0]+q[0],p[1],q[1],p[2],np.zeros_like(p[0]),q[2]])
    def height(self,w):
        h=self.hard_height(w);b=self.base_height(w);z=identity(w);s=np.linalg.norm(w,axis=-1)
        chi=np.zeros((6,len(w)));chi[0,s<=D*np.exp(-LOG)]=1
        i=(s>D*np.exp(-LOG))&(s<D)
        if np.any(i):
            v=z[:,i];r=jsqrt(jsquare(v[...,0])+jsquare(v[...,1]));chi[:,i]=jstep((np.log(D)*const(1.,s[i])-log(r))/LOG)
        return b+mul(chi,h-b)
    def jets(self,m):
        m=unit(np.asarray(m));helper=np.broadcast_to([0.,0.,1.],m.shape).copy();helper[abs(m[:,2])>.85]=[0.,1.,0.]
        e=unit(np.cross(helper,m));f=np.cross(m,e);z=np.stack([m,e,f,-m,np.zeros_like(m),-m]);k=np.where(m[:,2]>=0,1.,-1.)
        zp=z*k[None,:,None];raw=support(zp@self.rot.T)
        ii=(zp[0,:,2]>.99)&(np.linalg.norm(zp[0,:,:2],axis=-1)<.02)
        if np.any(ii):
            v=zp[:,ii];p=np.stack([mul(v[...,j],inv(v[...,2])) for j in range(2)],axis=-1)
            w=composed(self.corrected_material(p[0]),p)
            sel=np.linalg.norm(w[0],axis=-1)<D
            if np.any(sel):
                ww=w[:,sel];h=direct(self.height(ww[0]),ww[...,0],ww[...,1]);j=ww@self.T.T+h[...,None]*self.n
                j[0]+=self.P;raw[:,np.flatnonzero(ii)[sel]]=j
        return np.moveaxis(raw*k[None,:,None],0,1)
def stations(n,angular,extra):
    i=np.arange(n)+.5;z=1-2*i/n;u=2*np.pi*i/((1+np.sqrt(5))/2);r=np.sqrt(1-z*z)
    result=[np.c_[r*np.cos(u),r*np.sin(u),z]];a=np.arange(angular)*2*np.pi/angular
    for q in extra:
        e=np.c_[q*np.cos(a),q*np.sin(a),np.ones(angular)];result.extend((unit(e),-unit(e)))
    return np.vstack([*result,[[0.,0.,1.],[0.,0.,-1.]]])
def mesh(t,nr=36,nu=72):
    p=np.arange(1,nr)*np.pi/nr;u=np.arange(nu)*2*np.pi/nu;pr,ur=np.meshgrid(p,u,indexing='ij')
    m=np.vstack([[[0,0,1]],np.stack([np.sin(pr)*np.cos(ur),np.sin(pr)*np.sin(ur),np.cos(pr)],-1).reshape(-1,3),[[0,0,-1]]])
    end=len(m)-1;tri=[]
    for j in range(nu):
        k=(j+1)%nu;tri.extend([[0,1+j,1+k],[end,1+(nr-2)*nu+k,1+(nr-2)*nu+j]])
    for i in range(nr-2):
        for j in range(nu):
            k=(j+1)%nu;start=1+i*nu;tri.extend([[start+j,start+nu+j,start+nu+k],[start+j,start+nu+k,start+k]])
    return Local(t).jets(m),m,np.asarray(tri,np.int32)
