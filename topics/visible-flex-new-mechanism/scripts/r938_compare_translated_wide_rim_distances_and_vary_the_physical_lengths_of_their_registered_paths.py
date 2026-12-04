"""Generate registered paths on a complete annulus and differentiate their physical lengths."""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline, PchipInterpolator
from scipy.optimize import minimize

def dots(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)

class Paths:
    def __init__(self,field,stations,order,modes):
        xs=field['fraction'];old_u=field['u'];T,U=field['six'][1:3]
        e=dots(T,T);f=dots(T,U);g=dots(U,U)
        if np.any(e*g<=f*f):raise ValueError('Base material metric is singular')
        t,w=np.polynomial.legendre.leggauss(order)
        cuts=np.unique(np.r_[xs,stations])
        self.s=(cuts[:-1,None]+np.diff(cuts)[:,None]*(1+t)/2).ravel()
        self.w=(np.diff(cuts)[:,None]*w/2).ravel()
        self.n=len(old_u);self.start=old_u[0];self.step=2*np.pi/self.n
        sample=np.stack((.5*np.log(e),np.arctanh(np.clip(f/np.sqrt(e*g),-1+1e-14,1-1e-14)),.5*np.log(g)),axis=2)
        val=PchipInterpolator(xs,sample,axis=0)(self.s).transpose(1,0,2)
        self.angular=CubicSpline(np.r_[old_u,old_u[0]+2*np.pi],np.concatenate((val,val[:1])),bc_type='periodic',axis=0).c
        self.j=np.arange(len(self.s));K=np.pi*np.arange(1,modes+1)
        self.B=np.sin(self.s[:,None]*K);self.D=np.cos(self.s[:,None]*K)*K
    def locations(self,u,offset,c):
        return u+offset*self.s+self.B@c,offset+self.D@c
    def predicted(self,c,u,offset):
        a,up=self.locations(u,offset,c);z=(a-self.start)%(2*np.pi)
        i=np.minimum((z/self.step).astype(int),self.n-1);h=(z-i*self.step)[:,None]
        rows=self.angular[:,i,self.j]
        vals=((rows[0]*h+rows[1])*h+rows[2])*h+rows[3];dv=(3*rows[0]*h+2*rows[1])*h+rows[2]
        E=np.exp(2*vals[:,0]);G=np.exp(2*vals[:,2]);theta=np.tanh(vals[:,1]);F=theta*np.sqrt(E*G)
        Eu=2*dv[:,0]*E;Gu=2*dv[:,2]*G;Fu=np.sqrt(E*G)*((1-theta**2)*dv[:,1]+theta*(dv[:,0]+dv[:,2]))
        length=np.sqrt(E+2*F*up+G*up*up)
        grad=(self.w*(Eu+2*Fu*up+Gu*up*up)/(2*length))@self.B+(self.w*(F+G*up)/length)@self.D
        return float(self.w@length),grad
    def solve(self,u,offset):
        n=self.B.shape[1];res=minimize(self.predicted,np.zeros(n),args=(u,offset),jac=True,method='L-BFGS-B',
            bounds=[(-.85/i,.85/i) for i in range(1,n+1)],options=dict(maxiter=50,ftol=4e-11))
        return dict(u=float(u),offset=float(offset),c=res.x.tolist(),length=float(res.fun),iterations=int(res.nit),success=bool(res.success))
    def actual(self,read,basis,path):
        u,up=self.locations(path['u'],path['offset'],path['c'])
        field=read(self.s,u);B=basis(self.s,u);X,T,U=field[:3];V=T+up[:,None]*U
        W=B[1]+up[:,None]*B[2]
        return V,X,B[0],W,self.w
def length(data,a,derivative=False):
    V,X,B,W,weights=data
    F=B@a;df=W@a;v=V*(1+F[:,None])+df[:,None]*X
    speed=norm(v)
    if min(speed)<=1e-12:raise ValueError('A physical path lost its speed')
    ell=float(weights@speed)
    if not derivative:return ell
    direction=v/speed[:,None]
    return ell,(weights*dots(V,direction))@B+(weights*dots(X,direction))@W

class Space:
    def __init__(self,breaks,modes):
        knot=np.r_[[breaks[0]]*6,breaks[1:-1],[breaks[-1]]*6];n=len(knot)-6
        self.radial=BSpline(knot,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.lo,self.hi=breaks[0],breaks[-1];self.modes=np.asarray(modes);self.n=(n-6)*len(modes)
    def __call__(self,x,u):
        inside=(x>self.lo)&(x<self.hi);out=np.zeros((6,len(x),self.n))
        if inside.any():
            t=x[inside];a=u[inside]
            B=[self.radial(t,nu=i) for i in range(3)]
            trig=[self.modes**i*np.cos(a[:,None]*self.modes+i*np.pi/2) for i in range(3)]
            for l,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[l,inside]=(B[i][:,:,None]*trig[j][:,None,:]).reshape(len(t),-1)
        return out
    def amplitude_bound(self,c):
        return float(np.max(np.sum(abs(c.reshape(-1,len(self.modes))),axis=1)))
def shape(f,B,c):
    g=np.einsum('rnd,d->rn',B,c);a=1+g[0]
    if np.min(a)<=0:raise ValueError('Invalid physical radial scale')
    h=f*a[None,:,None]
    h[1]+=g[1,:,None]*f[0];h[2]+=g[2,:,None]*f[0]
    h[3]+=2*g[1,:,None]*f[1]+g[3,:,None]*f[0]
    h[4]+=g[1,:,None]*f[2]+g[2,:,None]*f[1]+g[4,:,None]*f[0]
    h[5]+=2*g[2,:,None]*f[2]+g[5,:,None]*f[0]
    relative=B.copy();relative[0]/=a[:,None]
    for i in (1,2):relative[i]=(B[i]-relative[0]*g[i,:,None])/a[:,None]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        relative[k]=(B[k]-relative[i]*g[j,:,None]-relative[j]*g[i,:,None]-relative[0]*g[k,:,None])/a[:,None]
    return h,relative
def turns(X0,X1,N0,N1,B):
    D=X1-X0;d=norm(D);axis=D/d[:,None]
    def loss(N):
        th=np.arcsin(np.minimum(1.,abs(dots(N,axis))));a=np.minimum(d/2,th/B)
        return a-(np.sin(th)-np.sin(th-B*a))/B
    return d,d+loss(N0)+loss(N1)
