"""Resolve planar clamped meridian pose/length constraints with freely timed true unit-speed arcs."""
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss

GA, GW = leggauss(12)
EPS = .06


def clock(u):
    u=np.asarray(u)
    C=np.where(u<EPS,u*u/(2*EPS),
       np.where(u>1-EPS,(1-EPS)-(1-u)**2/(2*EPS),u-EPS/2))/(1-EPS)
    Cp=np.minimum(1,np.minimum(u,1-u)/EPS)/(1-EPS)
    return C,Cp


def tangents(alpha):
    return np.stack((-np.sin(alpha),np.cos(alpha)),axis=-1)


def partial(turn,a,b,t):
    """Integrate the position exactly up to Gauss quadrature on each of the three clock pieces."""
    t=np.asarray(t)
    if not turn:return t[...,None]*tangents(np.asarray(a))
    out=np.zeros(t.shape+(2,))
    for lo,hi in ((0.,EPS),(EPS,1-EPS),(1-EPS,1.)):
        w=np.clip(t-lo,0.,hi-lo)
        q=lo+w[...,None]*(1+GA)/2
        z=a+(b-a)*clock(q)[0]
        out+=w[...,None]*np.einsum("...kc,k->...c",tangents(z),GW)/2
    return out


class Axis:
    def __init__(self,data,program,kmax=.966,rpole=.15,limit=5.047):
        self.data=np.asarray(data);self.rpole=rpole;self.kmax=kmax
        T=self.data[1];a0=np.arctan2(-T[0],T[1])
        self.a0=a0
        self.k0=self.data[2]@np.array([-np.cos(a0),-np.sin(a0)])/(T@T)
        self.first=.048
        v=(1+GA)/2
        z=a0+self.first*self.k0*(v-v*v/2)
        self.P0=self.data[0]+self.first*(GW@tangents(z))/2
        start=a0+self.first*self.k0/2
        angles=[start]
        for a in program:
            if abs(a-angles[-1])>.015:angles.append(a)
        if abs(angles[-1]-np.pi/2)>1e-10:angles.append(np.pi/2)
        self.phi=angles;self.arcs=[]
        for i,a in enumerate(angles):
            self.arcs.append((False,a,a))
            if i+1<len(angles):self.arcs.append((True,a,angles[i+1]))
        self.lo=np.array([max(.003,abs(b-a)/(kmax*(1-EPS))) if turn else .004 for turn,a,b in self.arcs])
        self.n=len(self.arcs)
        # Map all locations linearly from durations for the chosen angle program.
        self.delta=np.stack([partial(turn,a,b,1.) for turn,a,b in self.arcs],axis=1)
        cos_theta=np.arange(13)*np.pi/24
        dirs=np.stack((np.cos(cos_theta),np.sin(cos_theta)),axis=1)
        A=[];rhs=[]
        col=np.zeros((2,self.n))
        for j,(turn,a,b) in enumerate(self.arcs):
            for f in np.linspace(.125,1.,8):
                z=col.copy();z[:,j]=partial(turn,a,b,f)
                A.extend(dirs@z)
                # Inscribed circumdisk: the polygon support is on a radius smaller by cos(pi/48).
                rhs.extend(limit*np.cos(np.pi/48)-dirs@self.P0)
                A.extend([-z[0],-z[1]])
                rhs.extend([self.P0[0]-.975*rpole,self.P0[1]-.07])
            col[:,j]=self.delta[:,j]
        self.A=np.array(A);self.b=np.array(rhs)

    def evaluate(self,rad,ds):
        """Return XY, true unit tangent and true arclength acceleration."""
        rad=np.asarray(rad)
        shape=rad.shape
        z=rad.ravel();P=np.zeros((len(z),2));T=np.zeros_like(P);DD=np.zeros_like(P)
        def put(mask,alpha,k,anchor,X):
            N=np.stack((-np.cos(alpha),-np.sin(alpha)),axis=-1)
            P[mask]=anchor+X;T[mask]=tangents(alpha);DD[mask]=N*k[:,None]
        mask=z<=self.first
        v=z[mask]/self.first
        ph=self.a0+self.first*self.k0*(v-v*v/2)
        q=v[:,None]*(1+GA)/2;ang=self.a0+self.first*self.k0*(q-q*q/2)
        pos=z[mask,None]*np.einsum("nqc,q->nc",tangents(ang),GW)/2
        put(mask,ph,self.k0*(1-v),self.data[0],pos)
        cur=self.first;anchor=self.P0.copy()
        for dur,(turn,a,b) in zip(ds,self.arcs,strict=True):
            mask=(z>cur)&(z<=cur+dur+1e-14)
            v=np.clip((z[mask]-cur)/dur,0,1)
            c,cp=clock(v);ph=a+(b-a)*c
            put(mask,ph,(b-a)*cp/dur,anchor,dur*partial(turn,a,b,v))
            anchor+=dur*partial(turn,a,b,1.)
            cur+=dur
        mask=z>cur
        P[mask]=anchor+np.stack((-(z[mask]-cur),np.zeros(mask.sum())),axis=1)
        T[mask]=[-1,0]
        return np.stack((P,T,DD),axis=1).reshape(shape+(3,2))


def joint(A,B,target=5.6):
    # Variables are all positive durations plus common whole-axis length, pole height and absolute length bias.
    n=A.n+B.n+4;jL=n-4;jH=n-3;jR=n-2
    con=[];rhs=[];eq=[];ev=[];bounds=[];cost=np.zeros(n)
    for obj,offset in ((A,0),(B,A.n)):
        take=slice(offset,offset+obj.n)
        C=np.zeros((len(obj.b),n));C[:,take]=obj.A;con.extend(C);rhs.extend(obj.b)
        E=np.zeros((3,n));E[:2,take]=obj.delta;E[1,jH]=-1;E[2,take]=1;E[2,jL]=-1
        eq.extend(E);ev.extend([obj.rpole-obj.P0[0],-obj.P0[1],-obj.first-obj.rpole])
        for j,(turn,alpha,beta) in enumerate(obj.arcs):
            if turn:
                c=np.zeros(n);c[jR]=abs(beta-alpha)/(1-EPS);c[offset+j]=-1;con.append(c);rhs.append(0.)
        bounds+=list(zip(np.full(obj.n,.004),np.full(obj.n,7.)))
        cost[take]=np.full(obj.n,1e-7)
    c=np.zeros(n);c[jL]=1;c[-1]=-1;con.append(c);rhs.append(target)
    c=c.copy();c[jL]=-1;con.append(c);rhs.append(-target)
    bounds += [(4.25,9.),(1.6,4.96),(0.,min(3.,1/max(1e-9,abs(A.k0)),1/max(1e-9,abs(B.k0)))),(0,8)]
    cost[jL]=1e-6;cost[jR]=-1.;cost[-1]=1e-6
    res=linprog(cost,A_ub=np.asarray(con),b_ub=rhs,A_eq=np.asarray(eq),b_eq=ev,bounds=bounds,method="highs")
    if not res.success:return None
    e=abs(np.asarray(eq)@res.x-ev).max()
    gap=float(max((np.asarray(con)@res.x-rhs).max(),-np.inf))
    if e>2e-7 or gap>3e-7:raise ArithmeticError(("pose/time constraint replay",e,gap))
    return dict(length=float(res.x[jL]),height=float(res.x[jH]),linear_inscribed_radius=float(res.x[jR]),endpoint_error=float(e),duration_ineq=float(gap),
            durations=[res.x[:A.n].copy(),res.x[A.n:A.n+B.n].copy()])


class EqualCurves:
    def __init__(self,ax,sol,rpole):
        self.ax=ax;self.sol=sol;self.flat=rpole

    def concrete(self,x,i,s,S,stop,flat_speed):
        s=np.asarray(s);z=np.clip(s/stop,0,1);ell=self.sol["length"];v=flat_speed
        sm=6*z**5-15*z**4+10*z**3;prim=z**6-3*z**5+2.5*z**4
        extra=(ell-v*(S-stop))/stop-(1+v)/2
        l=stop*(z+(v-1)*prim+extra*sm)+v*np.maximum(s-stop,0)
        speed=1+(v-1)*sm+extra*30*z*z*(1-z)**2
        accel=((v-1)*30*z*z*(1-z)**2+extra*60*z*(1-z)*(1-2*z))/stop
        flat=s>=stop-1e-13;l[flat]=ell-v*(S-s[flat]);speed[flat]=v;accel[flat]=0
        W=self.ax[i].evaluate(l,self.sol["durations"][i])
        W[:,2]=W[:,2]*speed[:,None]**2+W[:,1]*accel[:,None]
        W[:,1]*=speed[:,None]
        W[flat,0]=np.column_stack((v*(S-s[flat]),np.full(flat.sum(),self.sol["height"])))
        W[flat,1]=[-v,0];W[flat,2]=0
        return W


def programs():
    strong=[[np.pi/2],[.55,1.25],[.45,1.72],[.28,1.95],[.5,2.22],
            [1.0,1.85],[-.30,.5,1.88],[-.55,.6,1.96],
            [.82,2.50,1.9],[.66,2.7],[.85,2.35,1.2]]
    weak=[[m,.35,z] for m in (-.4,-.75,-1.05,-1.35,-1.65,-1.95) for z in (1.6,1.95,2.30,2.65,3.)]
    weak+= [[m,2.7,1.85] for m in (-.85,-1.25,-1.65)]+[[.7,z,1.12] for z in (2.15,2.6,3.05,3.45)]
    return strong,weak
