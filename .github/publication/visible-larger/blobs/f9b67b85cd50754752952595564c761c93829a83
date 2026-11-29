"""Five actual spherical geodesic arcs with four freely moving waypoint angles and exact allocated primitives."""
from itertools import combinations
import numpy as np
import positive_macro_lip_shape as parent
from density_lip_moment import Arc as LinearArc

L,H,R=parent.L,parent.H,parent.R
WIDTH,GAMMA,PAD,THETAS=parent.WIDTH,parent.GAMMA,parent.PAD,parent.THETAS
clock,radial,extra_local=parent.clock,parent.radial,parent.extra_local
KNOTS=np.array([0.,.19,.38,.62,.81,1.])
NC=5
YAW_SPREAD={"short-gc":.045,"middle-gc":.085,"long-gc":.14}

def size(sp):return (2,NC+sp["radial_modes"],1+2*sp["angular_modes"],sp["time_modes"],1)
def lift(z,sp):
    out=np.zeros(size(sp));_,r,a,t,_=z.shape;out[:,:r,:a,:t]=z
    return out

def sphere(phi,yaw):
    return np.stack((np.cos(phi),np.sin(phi)*np.cos(yaw),np.sin(phi)*np.sin(yaw)),axis=-1)

class Trace:
    def __init__(self,word):
        theta,xl,xr,yl,yr=word.T;zero=theta*0
        self.vertices=np.stack((sphere(zero,zero),sphere(np.pi/4+xl,theta+yl),
                 sphere(np.pi/2+zero,theta),sphere(np.pi/2+zero,-theta),
                 sphere(3*np.pi/4+xr,-theta+yr),sphere(np.pi+zero,zero)))
        self.origin=A=self.vertices[:-1];B=self.vertices[1:]
        cos=np.sum(A*B,axis=-1)
        self.angle=d=np.arccos(cos);self.dir=(B-cos[...,None]*A)/np.sin(d)[...,None]
        if np.any(d.real<.01) or np.any(d.real>2.1):raise ArithmeticError("actual spherical waypoint arc is degenerate")
        increments=R*np.tan(d/2)[...,None]*(A+B)
        self.l0=np.concatenate((np.zeros_like(d[:1]),np.cumsum(R*d,axis=0)))
        self.p0=np.concatenate((np.zeros_like(increments[:1]),np.cumsum(increments,axis=0)))
        self.full_mass=self.l0[-1];self.full_vector=self.p0[-1]
    def address(self,s):
        s=np.broadcast_to(s,(s.shape[0],self.angle.shape[1]))
        i=np.clip(np.searchsorted(KNOTS,s,side="right")-1,0,4)
        width=KNOTS[i+1]-KNOTS[i];z=np.clip((s-KNOTS[i])/width,0,1)
        interior,dp=parent.stop(z)
        w=np.where(i==4,1-z,z)
        g=1-(1-w)**8*(1+8*w);dg=72*w*(1-w)**7
        f=np.where(i==0,g,np.where(i==4,1-g,interior))
        fp=np.where((i==0)|(i==4),dg,dp)/width
        return i,np.arange(s.shape[1])[None,:],f,fp
    def mass(self,s):
        i,q,f,_=self.address(s)
        return self.l0[i,q]+R*f*self.angle[i,q]
    def eval(self,s):
        i,q,f,fp=self.address(s);a=self.angle[i,q];beta=f*a;db=fp*a
        A=self.origin[i,q];E=self.dir[i,q]
        co=np.cos(beta)[...,None];si=np.sin(beta)[...,None]
        T=co*A+si*E;ts=db[...,None]*(-si*A+co*E)
        mass=self.l0[i,q]+R*beta
        pos=self.p0[i,q]+R*(si*A+(1-co)*E)
        return T,ts,db,mass,pos

def hull_margin(vertices,target):
    # Complete six-vertex convex hull in scaled physical coordinates.
    # Every supporting plane contains a noncollinear triple. Rows are handled together.
    margin=np.full(len(target),np.inf)
    for i,j,k in combinations(range(len(vertices)),3):
        n=np.cross(vertices[j]-vertices[i],vertices[k]-vertices[i])
        norm=np.linalg.norm(n,axis=-1);valid=norm>1.e-11
        normal=n/np.maximum(norm,1.e-30)[:,None]
        vals=np.sum((vertices-vertices[i])*normal,axis=-1)
        dist=np.sum((target-vertices[i])*normal,axis=-1)
        lo=valid&(np.min(vals,axis=0)>=-2.e-12)
        hi=valid&(np.max(vals,axis=0)<=2.e-12)
        margin=np.minimum(margin,np.where(lo,dist,np.inf))
        margin=np.minimum(margin,np.where(hi,-dist,np.inf))
    if np.any(~np.isfinite(margin)):raise ArithmeticError("no real supporting face of the six-waypoint hull")
    return margin


class Arc(LinearArc):
    def __init__(self,s,p,l,curve):
        self.s=s;self.dx=np.diff(s)[:,None];self.q=q=np.arange(p.shape[1])[None,:]
        previous=curve.mass(s[:,None])
        seg=self.dx*(p[:-1]+p[1:])/2
        cum=np.vstack((np.zeros((1,p.shape[1])),np.cumsum(seg,axis=0)))+previous
        ix=np.stack([np.searchsorted(cum[:,k],l,side="right")-1 for k in range(p.shape[1])],axis=1)
        self.i=i=np.clip(ix,0,len(s)-2);step=self.dx[i,0];node=s[i]
        a=p[i,q];b=p[i+1,q];goal=l[:,None]-cum[i,q]
        t=np.clip(goal/np.maximum(cum[i+1,q]-cum[i,q],1e-300),0,1)
        lo=np.zeros_like(t);hi=np.ones_like(t)
        for _ in range(35):
            sq=node+step*t;iarc,ids,fr,df=curve.address(sq)
            aa=curve.angle[iarc,ids]
            pre=curve.l0[iarc,ids]+R*aa*fr-previous[i,q]
            v=pre+step*t*(a+(b-a)*t/2)-goal
            if np.max(abs(v))<3e-14:break
            speed=R*aa*df+a+(b-a)*t
            lo=np.where(v<0,t,lo);hi=np.where(v>0,t,hi)
            cand=t-v/np.maximum(step*speed,1e-300)
            t=np.where(abs(v)<1e-14,t,np.where((cand>lo)&(cand<hi),cand,(lo+hi)/2))
        self.t=t;self.sq=node+step*t
        self.true,self.ts,speed,P,self.pre_pos=curve.eval(self.sq)
        self.pre_speed=R*speed;self.pq=self.pre_speed+a+(b-a)*t
        self.inverse_error=float(np.max(abs(P-previous[i,q]+step*t*(a+(b-a)*t/2)-goal)))
        self.left=step*t*(1-t/2);self.right=step*t*t/2
