"""Continuous support and height kernel adapted from e898c3820b1d7b3e67728205f062965718d265c2; actual curve inputs, dense-seeded bracketed support maxima and Newton-corrected height inversion."""
import numpy as np
from scipy.interpolate import make_interp_spline
import r938_scalar_support_jets_and_periodic_curve_tools as S
import r938_scalar_support_jets_and_periodic_curve_tools as H

TAU=S.tau
def norm(a):return np.linalg.norm(a,axis=-1)
def select(flag,a,b):
    if not isinstance(a,S.Jet):a=S.Jet.scalar(a)
    if not isinstance(b,S.Jet):b=S.Jet.scalar(b)
    return S.Jet({ij:np.where(flag,a.c.get(ij,0),b.c.get(ij,0)) for ij in a.c.keys()|b.c.keys()})
def jfun(v,f,d1,d2,d3):
    q=v.val();w=v-q
    return S.Jet.scalar(f(q))+w*d1(q)+(w*w)*(d2(q)/2)+(w*w*w)*(d3(q)/6)
def atan(v):
    return jfun(v,np.arctan,lambda x:1/(1+x*x),lambda x:-2*x/(1+x*x)**2,lambda x:(6*x*x-2)/(1+x*x)**3)
def trig(v,sine=False):
    return jfun(v,np.sin if sine else np.cos,np.cos if sine else lambda x:-np.sin(x),
                (lambda x:-np.sin(x)) if sine else lambda x:-np.cos(x),
                (lambda x:-np.cos(x)) if sine else np.sin)
def dotj(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def vals(v,i=0,j=0):return S.vec([p.val(i,j) for p in v])

class Circle:
    def __init__(self,parameter,centers,coarse):
        self.field=S.interp(parameter,centers)
        self.points=self.field(TAU*np.arange(coarse)/coarse);self.nu=coarse

    def peaks(self,n):
        a=n@self.points.T;mask=(a>=np.roll(a,1,axis=1))&(a>np.roll(a,-1,axis=1))
        local=np.where(mask,a,-np.inf);ii=np.arange(len(n));j=np.argmax(local,axis=1);first=local[ii,j]
        local[ii,j]=-np.inf;k=np.argmax(local,axis=1);second=local[ii,k]
        return j,k,np.minimum(1e12,first-second)
    def maximize(self,n,idx):
        mid=TAU*idx/self.nu;half=np.zeros(len(n))+TAU/self.nu
        for _ in range(8):
            lo=mid-half;hi=mid+half
            fa=S.dot(n,self.field(lo,nu=1));fb=S.dot(n,self.field(hi,nu=1))
            good=(fa>0)&(fb<0)
            if good.all():break
            half=np.where(good,half,2*half)
        if not good.all():raise ArithmeticError('The support maximum has no derivative bracket')
        for _ in range(45):
            q=(lo+hi)/2;v=S.dot(n,self.field(q,nu=1))
            lo=np.where(v>0,q,lo);hi=np.where(v<=0,q,hi)
        q=(lo+hi)/2;den=S.dot(n,self.field(q,nu=2))
        if np.max(den)>=-1e-12:raise ArithmeticError('A selected support branch is not a strict local maximum')
        return q
    def branch(self,n,idx):
        ids=((1,0),(0,1));nv=vals(n);q=self.maximize(nv,idx)
        P,U,A,B=[self.field(q,nu=i) for i in range(4)]
        den=S.dot(nv,A);p1=[vals(n,*ij) for ij in ids];s=[-S.dot(nj,U)/np.minimum(den,-1e-13) for nj in p1]
        w=S.Jet({(1,0):s[0],(0,1):s[1]})
        for a,b,ij in [(0,0,(2,0)),(0,1,(1,1)),(1,1,(0,2))]:
            z=-(S.dot(vals(n,*ij),U)+S.dot(p1[a],A)*s[b]+S.dot(p1[b],A)*s[a]+S.dot(nv,B)*s[a]*s[b])/np.minimum(den,-1e-13)
            w.c[ij]=z/(2 if a==b else 1)
        V=[S.Jet.scalar(P[:,j])+w*U[:,j]+w*w*(A[:,j]/2) for j in range(3)]
        return V,dict(negative_second=-den,derivative=abs(S.dot(nv,U)))
    def fast(self,n,idx):
        q=self.maximize(n,idx)
        return self.field(q)

def weights(s,width):
    # Integral of the beta(4,4) density on [-width,width], and the isotropic remainder gamma-s*gamma'.
    hi=s.val()>=width;lo=s.val()<=-width
    t=select(hi,1.,select(lo,0.,(s+width)*(1/(2*width))))
    p=35*t**4-84*t**5+70*t**6-20*t**7
    gamma=2*width*(7*t**5-14*t**6+10*t**7-2.5*t**8)
    return select(hi,1.,select(lo,0.,p)),select(hi|lo,0.,gamma-s*p)
def mix(A,B,n,w):
    s=dotj([b-a for a,b in zip(A,B)],n);p,e=weights(s,w)
    return [(1-p)*v+p*b+e*a for v,b,a in zip(A,B,n,strict=True)],p.val()
def fastmix(A,B,n,w):
    d=S.dot(B-A,n);t=np.clip((d+w)/(2*w),0,1)
    p=35*t**4-84*t**5+70*t**6-20*t**7
    e=np.where(abs(d)<w,2*w*(7*t**5-14*t**6+10*t**7-2.5*t**8)-d*p,0.)
    return (1-p)[:,None]*A+p[:,None]*B+e[:,None]*n

class Model:
    def __init__(self,base,circles,opt):
        self.rims=base.rims;self.r=base.r;self.circles=circles;self.width=opt['cross_width'];self.within=opt['same_width']
        self.info=dict(cross_width=self.width,same_circle_width=self.within,circle_grid=circles[0].nu)
        self.stats={}
    def normal(self,x,a):
        y0=self.rims[0].values(a)[0];y1=self.rims[1].values(a)[0];t0,t1=atan(y0),atan(y1)
        xx=S.Jet({(0,0):x,(1,0):np.ones_like(x)})
        theta=t0+xx*(t1-t0);ct=trig(theta);st=trig(theta,True)
        return (ct*S.trig_jet(a,1),ct*S.trig_jet(a,1,True),st),theta
    def block(self,x,a):
        N,th=self.normal(x,a);n=vals(N);v=[];records=[]
        for curve in self.circles:
            q,k,gap=curve.peaks(n);A,st=curve.branch(N,q)
            possible=(gap<self.within*1.15+5e-4) if self.within>0 else np.zeros(len(n),bool)
            if possible.any():
                B,st1=curve.branch(N,np.where(possible,k,q))
                c,p=mix(A,B,N,self.within);A=[select(possible,z,w) for z,w in zip(c,A)]
                st['negative_second']=np.where(possible&(p>1e-10),np.minimum(st['negative_second'],st1['negative_second']),st['negative_second'])
            v.append(A);records.append((st,gap))
        C,ratio=mix(v[0],v[1],N,self.width)
        for i,act in enumerate((ratio<1-1e-10,ratio>1e-10)):
            if act.any():
                st,gap=records[i];key='active_circle_'+str(i)
                value=[float(st['negative_second'][act].min()),float(gap[act].min()),float(st['derivative'][act].max())]
                prev=self.stats.get(key)
                self.stats[key]=value if prev is None else [min(value[0],prev[0]),min(value[1],prev[1]),max(value[2],prev[2])]
        P=[c+self.r*n for c,n in zip(C,N)]
        six=np.stack([vals(P,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        ty,ta=H.spatial_basis(np.tan(th.val()),a)
        # The derivative of the same center field along an orthonormal spherical basis.
        xy=vals(C,1,0)/th.val(1,0)[:,None]
        xp=(vals(C,0,1)-xy*th.val(0,1)[:,None])/np.cos(th.val())[:,None]
        Q=np.empty((len(x),2,2));Q[:,0,0]=S.dot(xy,ty);Q[:,1,1]=S.dot(xp,ta)
        Q[:,0,1]=Q[:,1,0]=(S.dot(xy,ta)+S.dot(xp,ty))/2
        return Q,vals(C),six
    def geometry(self,x,a,c=None,full=True):
        x,a=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(a))
        blocks=[self.block(x[j:j+192],a[j:j+192]) for j in range(0,len(x),192)]
        return tuple(np.concatenate(z,axis=1 if i==2 else 0) for i,z in enumerate(zip(*blocks)))
    def fast_height(self,x,a,t0,dt):
        th=t0+x*dt;ct=np.cos(th);n=np.stack((ct*np.cos(a),ct*np.sin(a),np.sin(th)),axis=1);v=[]
        for curve in self.circles:
            q,k,gap=curve.peaks(n);p=curve.fast(n,q)
            close=(gap<1.15*self.within+5e-4) if self.within>0 else np.zeros(len(x),bool)
            if close.any():
                a2=curve.fast(n[close],k[close]);p[close]=fastmix(p[close],a2,n[close],self.within)
            v.append(p)
        C=fastmix(v[0],v[1],n,self.width)
        return C[:,2]+self.r*n[:,2]
class LevelChart:
    """A single map in physical world height, with both true mapped height traces retained at the ends."""
    def __init__(self,world):
        self.r=world.r;self.world=world;self.rims=world.rims;self.info=world.info;self.error=0.
    def block(self,v,a):
        M=self.world;A,B=[M.geometry(np.full(len(a),i),a)[2] for i in (0,1)]
        za,zb=A[0,:,2],B[0,:,2];d=zb-za;z=za+v*d
        if np.min(d)<=0:raise ValueError('End world heights crossed')
        y0,y1=[np.arctan(R.data(a)[:,0]) for R in M.rims];dt=y1-y0
        lo=np.zeros(len(a));hi=np.ones(len(a))
        for _ in range(29):
            x=(lo+hi)/2;value=M.fast_height(x,a,y0,dt)
            lo=np.where(value<z,x,lo);hi=np.where(value>=z,x,hi)
        x=np.where(v==0,0,np.where(v==1,1,(lo+hi)/2))
        for _ in range(3):
            _,_,W=M.geometry(x,a);err=W[0,:,2]-z;den=W[1,:,2]
            if np.min(den)<=0:raise ArithmeticError('The actual support height is not monotone')
            if np.max(abs(err))<3e-13:break
            x=np.where(v==0,0,np.where(v==1,1,np.clip(x-err/den,0,1)))
        Q,C,(p,t,u,tt,tu,uu)=M.geometry(x,a)
        self.error=max(self.error,float(np.max(abs(p[:,2]-z))))
        den=t[:,2]
        if np.min(den)<=1e-14:raise ArithmeticError('A spatial height derivative vanishes')
        vx=d/den
        z1=(1-v)*A[2,:,2]+v*B[2,:,2];ax=(z1-u[:,2])/den
        vvx=-tt[:,2]*vx*vx/den
        vax=(B[2,:,2]-A[2,:,2]-tu[:,2]*vx-tt[:,2]*vx*ax)/den
        zz=(1-v)*A[5,:,2]+v*B[5,:,2];aax=(zz-uu[:,2]-2*tu[:,2]*ax-tt[:,2]*ax*ax)/den
        vx=vx[:,None];ax=ax[:,None]
        six=np.stack((p,t*vx,u+t*ax,tt*vx**2+t*vvx[:,None],
            vx*(tu+tt*ax)+t*vax[:,None],uu+2*tu*ax+tt*ax**2+t*aax[:,None]))
        return Q,C,six
    def geometry(self,x,a,c=None,full=True):
        blocks=[self.block(x[j:j+192],a[j:j+192]) for j in range(0,len(x),192)]
        return tuple(np.concatenate(z,axis=1 if i==2 else 0) for i,z in enumerate(zip(*blocks)))
