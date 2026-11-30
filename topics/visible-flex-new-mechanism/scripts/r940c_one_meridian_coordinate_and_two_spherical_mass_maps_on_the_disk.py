"""A single radial coordinate and two material derivatives through all five C meridian charts."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference,target,L,UPPER
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,dotjets,times
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Meridian:
    @measured('C_complete_monotone_meridian_clock_on_all_five_actual_material_patches')
    def __init__(self,count=121):
        self.names=('lower-flat','lower','tube','upper','upper-flat')
        frames=[(0.,.32,1), (0.,1.,-1), (0.,L,-1), (0.,1.,1), (1.13,UPPER,-1)]
        self.curves={};self.ranges=[];self.ends=[];offset=0.
        for k,(lo,hi,sign) in zip(self.names,frames,strict=True):
            t=np.unique(np.r_[np.linspace(lo,hi,count),[.25,.75] if k in ('lower','upper') else []])
            if k in ('lower','upper'):
                Y=reference(k,t,0*t);v=Y[:,(0,1,3),2]+(1. if k=='lower' else -1.)*Y[:,(0,1,3),0]
            else:v=sign*np.stack((t,np.ones_like(t),np.zeros_like(t)),axis=1)
            v[:,0]+=offset-v[0 if sign==1 else -1,0]
            curve=BPoly.from_derivatives(t,v);derivative=curve.derivative()
            if np.min(sign*derivative.c)<=0:raise ValueError('nonpositive registered meridian derivative')
            self.curves[k]=(curve,sign)
            start=offset;offset=float(v[-1 if sign==1 else 0,0]);self.ranges.append((start,offset))
            self.ends.append(offset)
        self.total=offset;self.ends=np.asarray(self.ends)/offset

    def chart(self,k,t):
        curve,_=self.curves[k];return tuple(curve(t,nu=j,extrapolate=True)/self.total for j in range(3))

    def split(self,x):
        x=np.asarray(x);idx=np.searchsorted(self.ends[:-1],x)
        for j,k in enumerate(self.names):
            ids=np.flatnonzero(idx==j)
            if len(ids)==0:continue
            curve,sign=self.curves[k];y=x[ids]*self.total;kn=curve.x;v=curve(kn)
            i=np.searchsorted(sign*v,sign*y,side='right')-1;i=np.clip(i,0,len(kn)-2)
            lo,hi=kn[i].copy(),kn[i+1].copy();t=lo+(hi-lo)*(y-v[i])/(v[i+1]-v[i])
            for _ in range(7):
                val=curve(t,extrapolate=True)-y
                done=abs(val)<8.e-14*self.total
                low=sign*val<0;lo=np.where(low,t,lo);hi=np.where(low,hi,t)
                n=t-val/curve(t,nu=1,extrapolate=True)
                t=np.where(done,t,np.where((n>=lo)&(n<=hi),n,(lo+hi)/2))
            if np.max(abs(curve(t,extrapolate=True)-y))>3.e-11*self.total:raise ArithmeticError('meridian inverse residual')
            dx=curve(t,nu=1,extrapolate=True)/self.total;ddx=curve(t,nu=2,extrapolate=True)/self.total
            yield k,ids,t,1/dx,-ddx/dx**3

    def read(self,w,x,p):
        out=np.empty((len(x),6,3));metric=np.empty((len(x),2))
        for k,i,t,dt,dtt in self.split(x):
            Y=w.six(k,t,p[i]);out[i]=Y
            out[i,1]=Y[:,1]*dt[:,None];out[i,3]=Y[:,3]*dt[:,None]**2+Y[:,1]*dtt[:,None]
            out[i,4]=Y[:,4]*dt[:,None];metric[i]=target(k,t,p[i]);metric[i,0]*=dt**2
        return out,metric


def bump(x,p,label):
    a,b,m,sin=label;q=(x-a)/(b-a);f=np.clip(q,0.,1.);v=f*(1-f);vp=(1-2*f)/(b-a)
    inside=(q>0)&(q<1);B=(4*v)**4*inside
    Bd=1024*v**3*vp*inside;Bdd=1024*(3*v*v*vp*vp-2*v**3/(b-a)**2)*inside
    ang=np.sin(m*p) if sin else np.cos(m*p);ap=m*np.cos(m*p) if sin else -m*np.sin(m*p)
    return np.stack((B*ang,Bd*ang,B*ap,Bdd*ang,Bd*ap,-m*m*B*ang),axis=1)


def compose(Y,X,P):
    x,xx,xp,xxx,xxp,xpp=X.T;p,px,pp,pxx,pxp,ppp=P.T
    col=lambda v:v[:,None];T=Y[:,1];V=Y[:,2];tt=Y[:,3];tp=Y[:,4];vv=Y[:,5]
    def second(a,b,c,d,e,f):return col(a*c)*tt+col(a*d+b*c)*tp+col(b*d)*vv+col(e)*T+col(f)*V
    return np.stack((Y[:,0],col(xx)*T+col(px)*V,col(xp)*T+col(pp)*V,
                     second(xx,px,xx,px,xxx,pxx),second(xx,px,xp,pp,xxp,pxp),
                     second(xp,pp,xp,pp,xpp,ppp)),axis=1)


class PositiveMap:
    def __init__(self,cuts,co):
        self.cuts=np.asarray(cuts);self.co=np.asarray(co);kn=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3]
        if co.ndim!=3 or co.shape[1]!=2:raise ValueError('expected a full radius and angle displacement field')
        self.spline=BSpline(kn,co,3,extrapolate=False);self.K=(co.shape[2]-1)//2
        d=self.spline.derivative().c;K=self.K;j=np.arange(1,K+1)
        def osc(a):return np.hypot(a[:,1:1+K],a[:,1+K:])
        self.radial_lower=float(1+min(0.,np.min(d[:,0,0]-osc(d[:,0]).sum(axis=1))))
        self.angular_lower=float(1-np.max(osc(co[:,1])@j))
        rx=float(np.max(osc(co[:,0])@j));pa=float(np.max(abs(d[:,1,0])+osc(d[:,1]).sum(axis=1)))
        self.det_lower=self.radial_lower*self.angular_lower-rx*pa
        if min(self.radial_lower,self.angular_lower,self.det_lower)<=0:raise ValueError('uncertified positive finite disk chart')

    def jets(self,x,p):
        lo,hi=self.cuts[[0,-1]];xx=np.clip(x,lo,hi);interior=(x>lo)&(x<hi)
        U=[self.spline(xx,nu=i)*interior[:,None,None] for i in range(3)]
        K=self.K;j=np.arange(1,K+1);t=p[:,None]*j
        cos,sin=np.cos(t),np.sin(t);one=np.ones(len(p));zero=0*one
        z=np.column_stack((one,cos,sin));dz=np.column_stack((zero,-sin*j,cos*j))
        ddz=np.column_stack((zero,-cos*j*j,-sin*j*j))
        def dot(v,i,b):return np.sum(v[:,i]*b,axis=1)
        def block(i):return np.stack((dot(U[0],i,z),dot(U[1],i,z),dot(U[0],i,dz),dot(U[2],i,z),
                                      dot(U[1],i,dz),dot(U[0],i,ddz)),axis=1)
        X=block(0);P=block(1);X[:,0]+=x;X[:,1]+=1.;P[:,0]+=p;P[:,2]+=1.
        return X,P

    def inverse(self,target_x,target_p):
        x=target_x.copy();p=target_p.copy()
        for _ in range(14):
            X,P=self.jets(x,p);r=X[:,0]-target_x;s=P[:,0]-target_p
            scale=1+abs(target_p);error=np.maximum(abs(r),abs(s)/scale)
            if np.max(error)<8e-13:return x,p
            d=X[:,1]*P[:,2]-X[:,2]*P[:,1]
            if np.min(d)<=0:raise ArithmeticError('disk derivative changed orientation')
            dx=(P[:,2]*r-X[:,2]*s)/d;dp=(-P[:,1]*r+X[:,1]*s)/d
            nx=x.copy();np0=p.copy();best=error.copy()
            for gain in (1.,.5,.25,.125,.0625):
                xx=np.clip(x-gain*dx,0.,1.);pp=p-gain*dp
                Y,B=self.jets(xx,pp);now=np.maximum(abs(Y[:,0]-target_x),abs(B[:,0]-target_p)/scale)
                take=now<best;nx[take]=xx[take];np0[take]=pp[take];best[take]=now[take]
            x,p=nx,np0
        raise ArithmeticError('inverse disk clock missed a retained physical spherical direction')


class Physical:
    def __init__(self,world,mer,angular,center,label,amplitude):
        self.base=world;self.mer=mer;self.map=angular;self.c=np.asarray(center);self.label=label;self.a=amplitude

    def six(self,k,t,p):
        Y=self.base.six(k,t,p);x,dx,ddx=self.mer.chart(k,t);out=Y.copy()
        lo,hi=self.map.cuts[[0,-1]];active=((x>lo)&(x<hi))|((x>self.label[0])&(x<self.label[1]))
        if not np.any(active):return out
        i=np.flatnonzero(active);u=x[i];q=p[i];first=dx[i];second=ddx[i]
        A,B=self.map.jets(u,q)
        V,_=self.mer.read(self.base,A[:,0],B[:,0]);V=compose(V,A,B);V[:,0]-=self.c
        direction=times(power(dotjets(V,V),-.5),V)
        raw=Y[i].copy();raw[:,0]-=self.c
        amp=bump(u,q,self.label)*self.a
        r=power(dotjets(raw,raw),.5)
        # Convert both the new direction and prescribed radius correction back to the physical patch label.
        for jet in (direction,amp[:,:,None]):
            T=jet[:,1].copy();jet[:,3]=jet[:,3]*first[:,None]**2+T*second[:,None]
            jet[:,1]*=first[:,None];jet[:,4]*=first[:,None]
        out[i]=times(r+amp,direction);out[i,0]+=self.c
        return out
