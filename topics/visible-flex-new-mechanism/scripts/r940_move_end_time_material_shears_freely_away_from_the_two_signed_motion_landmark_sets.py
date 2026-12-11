"""End-time circle masks for periodic area-preserving material shear coordinates."""
from fractions import Fraction
import numpy as np

def circle_mask(z,marked,radius):
    if not 0<radius<.5:
        raise ValueError('periodic bump radius must lie between zero and one half')
    z=np.asarray(z,float);v=np.ones_like(z);d=np.zeros_like(z)
    for a in np.unique(np.asarray(marked,float)%1):
        x=(z-a+.5)%1-.5
        u=x/radius
        h=np.maximum(1-u*u,0.)
        factor=1-h**3
        der=6*u*h*h/radius
        d=d*factor+v*der
        v=v*factor
    return v,d

def traces(z,knots,t,radius=.035,order=4):
    k=2*np.pi*np.arange(1,order+1)
    u=z[:,None]*k
    base=np.column_stack((np.ones(len(z)),np.cos(u),np.sin(u)))
    deriv=np.column_stack((np.zeros(len(z)),-np.sin(u)*k,np.cos(u)*k))
    mask,dm=circle_mask(z,knots,radius)
    w=t**4
    weight=1-w+w*mask
    return weight[:,None]*base,weight[:,None]*deriv+(w*dm)[:,None]*base

def warp(q,c,t,marks,radius=.035):
    h,hp=traces(q[:,1],marks[:,1],t,radius);x=q[:,0]+h@c[0];hx=hp@c[0]
    v,vp=traces(x,marks[:,0],t,radius);y=q[:,1]+v@c[1];vy=vp@c[1]
    J=np.empty((len(q),2,2))
    J[:,0,0]=1;J[:,0,1]=vy;J[:,1,0]=hx;J[:,1,1]=1+hx*vy
    return np.stack((x%1,y%1),axis=-1),J

class CurvedCircles:
    """Separate every pair of marked x/y coordinate projections in a third circle coordinate."""
    def __init__(self,marks):
        pairs=[tuple(Fraction(float(v))%1 for v in row) for row in marks]
        xs=sorted({x for x,y in pairs});ys=sorted({y for x,y in pairs})
        def gap(v):
            return min((b-a)%1 for a,b in zip(v,v[1:]+v[:1])) if len(v)>1 else Fraction(1)
        h=Fraction(1,8)
        while 2*h>=gap(xs):h/=2
        step=Fraction(1,16)
        while len(xs)*step>=min(gap(ys)/3,h/4):step/=2
        self.x=np.array(list(map(float,xs)))
        self.h=float(h);self.step=float(step)
        levels={(x,y):(y+xs.index(x)*step)%1 for x in xs for y in ys}
        if len(set(levels.values()))!=len(levels):raise ArithmeticError('repeated curved circle')
        self.fixed=np.array([float(levels[t]) for t in pairs])
    def curve(self,z):
        val=np.zeros_like(z);first=val.copy();second=val.copy()
        for j,x in enumerate(self.x):
            u=((z-x+.5)%1-.5)/self.h;a=np.maximum(1-u*u,0.)
            w=j*self.step
            val+=w*a**4
            first-=w*8*u*a**3/self.h
            second+=w*(48*u*u*a*a-8*a**3)/self.h**2
        return val,first,second
    def warp(self,q,c,t,marks):
        xy,J=warp(q,c[:2],t,marks)
        f,fp,_=self.curve(xy[:,0]);z=xy[:,1]+f
        B,dB=traces(z,self.fixed,t)
        X=xy[:,0]+B@c[2];v=dB@c[2]
        f2,fp2,_=self.curve(X)
        K=np.empty_like(J)
        K[:,0,0]=1+v*fp;K[:,1,0]=v
        K[:,0,1]=fp-fp2*K[:,0,0];K[:,1,1]=1-fp2*v
        return np.stack((X%1,(z-f2)%1),axis=-1),J@K
