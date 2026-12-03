"""One true normal-angle oval shoulder and one closed Cartesian cap on a shared signed metric.

No prior PDE archive is used. The finite terminal is a closed C2 map defined by the integrated common-u
velocity jets, the genuine waist and regular polar coordinates; the comparison
to the independently developed true negative outlet is recorded separately. During the one fit, compact
meridian changes are shared by its reference and target. Every held validation
uses precisely the same controls; genuine immersion and reach require separate
verification. All calculations are made by the selected public Actions job.
"""
import argparse
import hashlib
import math
from fractions import Fraction as R
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.optimize import least_squares
from scipy.special import ellipe, ellipeinc
from scipy.spatial.distance import pdist
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss


T0, DELTA, TURN, B, RS, DSOFT, HALF = .08, 1.e-6, .96, .92, .6, .004, .005
ELLIPSE = .035
S5 = Polynomial([0, 0, 0, 10, -15, 6])
S105 = Polynomial([0, 0, 0, 0, 0, 21, -35, 15])
TA = Polynomial([T0, DELTA])
ACC = .06*TA**2*(1-S5)**2
VS = DELTA*ACC.integ()+.02*T0**3
PS = DELTA*VS.integ()+1+.005*T0**4
GAUSS_X,GAUSS_W = leggauss(20)
CENTERS = np.array([.28,.48,.72,1.045,1.245])
WIDTHS = np.array([.215,.3,.22,.24,.172])


def norm(x):
    return np.linalg.norm(x,axis=-1)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def integral(f,a,b):
    a,b=np.broadcast_arrays(a,b)
    h=(b-a)/2
    return h*(f((a+b)[...,None]/2+h[...,None]*GAUSS_X)@GAUSS_W)


def negative_profile(t):
    if t<=T0:
        return 1+.005*t**4, .02*t**3, .06*t**2
    x=np.clip((t-T0)/DELTA,0.,1.)
    return PS(x),VS(x),ACC(x)


def derivative(f,n=1):
    k=np.fft.fftfreq(len(f),1/len(f))
    if n%2==1 and len(k)%2==0:k[len(k)//2]=0.
    return np.fft.ifft((1j*k.reshape((-1,)+(1,)*(f.ndim-1)))**n*np.fft.fft(f,axis=0),axis=0).real


def potential(f):
    k=np.fft.fftfreq(len(f),1/len(f))
    inv=np.zeros_like(k,dtype=complex);inv[k!=0]=1/(1j*k[k!=0]);inv[len(k)//2]=0.
    return np.fft.ifft(inv.reshape((-1,)+(1,)*(f.ndim-1))*np.fft.fft(f,axis=0),axis=0).real


def waist(u):
    """True support-coordinate ellipse parallel, inverted at physical arclength."""
    x=np.asarray(u)%(2*np.pi);left=0*x;right=left+2*np.pi
    b=ELLIPSE;m=1-1/b**2;c=.76*np.pi/(2*ellipe(1-b*b))
    for _ in range(52):
        q=(left+right)/2
        base=np.sqrt(1-m*np.sin(q)**2)
        span=.24*q+c*b*(ellipeinc(q,m)-m*np.sin(q)*np.cos(q)/base)
        left=np.where(span<x,q,left);right=np.where(span<x,right,q)
    q=(left+right)/2
    eR=np.stack((np.cos(q),np.sin(q),0*q),axis=-1)
    eU=np.stack((-np.sin(q),np.cos(q),0*q),axis=-1)
    den=np.sqrt(np.sin(q)**2+b*b*np.cos(q)**2)
    rho=.24+c*b*b/den**3
    X=(.24+c*den)[:,None]*eR+(c*(1-b*b)*np.sin(q)*np.cos(q)/den)[:,None]*eU
    X[:,2]=HALF
    return X,eU,-eR/rho[:,None]


def boundary(size,steps):
    x=2*np.pi*np.arange(size)/size
    c=.76*np.pi/(2*ellipe(1-ELLIPSE**2))
    eR=np.stack((np.cos(x),np.sin(x),0*x),axis=1)
    eU=np.stack((-np.sin(x),np.cos(x),0*x),axis=1)
    ez=np.broadcast_to(np.array([0.,0.,1.]),eR.shape).copy()
    base=np.sqrt(np.sin(x)**2+ELLIPSE**2*np.cos(x)**2)
    H=.24+c*base
    hp=c*(1-ELLIPSE**2)*np.sin(x)*np.cos(x)/base
    rho=.24+c*ELLIPSE**2/base**3
    arc=potential(rho-rho.mean())
    u0=x+arc-arc[0]
    state=np.column_stack((rho,0*x,1+0*x,0*x,H[:,None]*eR+hp[:,None]*eU+HALF*ez,eU,ez,-eR))
    def rhs(t,S):
        p,v,pp=negative_profile(t)
        P,V,G=S[:,:3].T
        e,Y,N=S[:,7:10],S[:,10:13],S[:,13:16]
        q2=pp/p
        F=V*V-q2*P*P
        if min(G)<=.8 or min(P)<=.1:
            raise ArithmeticError("Negative outlet material chart degenerated")
        return np.column_stack((derivative(V)/G-p*v*F*P,
                                q2*derivative(P)/G-(2*v/p+p*v*F)*V,p*v*F*G,V,
                                Y+(p*V)[:,None]*e,-(v*V)[:,None]*Y,
                                (v*V)[:,None]*e-(p*q2*P)[:,None]*N,(p*q2*P)[:,None]*Y))
    snapshots=[];nodes=[0.];full=[state.copy()]
    for start,end,number in [(0.,T0,steps),(T0,T0+DELTA,12)]:
        h=(end-start)/number
        for j in range(number):
            t=start+j*h;k1=rhs(t,state);k2=rhs(t+h/2,state+h*k1/2)
            k3=rhs(t+h/2,state+h*k2/2);k4=rhs(t+h,state+h*k3)
            state+=h*(k1+2*k2+2*k3+k4)/6
            if (j+1) % max(1,number//12)==0 or j+1==number:
                nodes.append(start+(j+1)*h);full.append(state.copy())
            if j+1 in (number//2,number):
                snapshots.append(state.copy())
    p,v,pp=negative_profile(T0+DELTA)
    P,V,G,dy=state[:,:4].T
    L=1/P;m=-V/P;n=p*(m*m-pp/p)/L
    u=u0+dy;X=state[:,4:7];e,Y,N=state[:,7:10],state[:,10:13],state[:,13:16]
    jf=np.stack((X,Y,n[:,None]*N),axis=1)
    angle=np.r_[u,u[0]+2*np.pi]
    spl=CubicSpline(angle,np.concatenate((jf,jf[:1])),axis=0,bc_type="periodic")
    full0=spl((x-u[0])%(2*np.pi)+u[0])
    def read(f):
        return CubicSpline(angle,np.concatenate((f,f[:1])),axis=0,bc_type="periodic")((x-u[0])%(2*np.pi)+u[0])
    true=[read(p*e),read(v*e+p*m[:,None]*N),read(-p*v*Y+p*L[:,None]*N)]
    error=[np.max(norm(derivative(full0[:,0])-true[0])),np.max(norm(derivative(full0[:,1])-true[1])),
           np.max(norm(derivative(full0[:,0],2)-true[2]))]
    metric=G*P;fx=derivative(X);ft=rhs(T0+DELTA,state)[:,4:7]-V[:,None]*fx/metric[:,None]
    audit=dict(size=size,steps=steps,waist_perimeter=2*np.pi*rho.mean(),min_material_jacobian=min(metric),
               y_derivative_error=float(np.max(abs(1+derivative(u-x)-metric))),
               initial_spline_angular_Xu_Xtu_Xuu_errors=[float(k) for k in error],
               L_range=[min(L),max(L)],M_max=float(np.max(abs(p*p*m))),n_max=float(np.max(abs(n))),
               negative_position_EFG=[float(np.max(abs(dot(ft,ft)-1))),float(np.max(abs(dot(ft,fx)/(p*metric)))),
                                      float(np.max(abs(dot(fx,fx)/(p*metric)**2-1)))])
    # A single complete finite C2 map is defined by integrating the cubic
    # Hermite velocity with these angular Fourier traces. Positions are never
    # twice differenced across the prescribed one-microsecond physical taper.
    vel=[];acc=[];compare=[]
    for tt,raw in zip(nodes,full):
        pu,pv,pa=negative_profile(tt)
        rr=raw[:,:3];Lr=1/rr[:,0];mr=-rr[:,1]*Lr;nr=(pu*mr*mr-pa)/Lr
        oldang=u0+raw[:,3];ext=np.r_[oldang,oldang[0]+2*np.pi]
        def angular(f):
            return CubicSpline(ext,np.concatenate((f,f[:1])),axis=0,bc_type="periodic")((x-oldang[0])%(2*np.pi)+oldang[0])
        vel.append(angular(raw[:,10:13]));acc.append(angular(nr[:,None]*raw[:,13:16]))
        compare.append(angular(raw[:,4:7]))
    vel=np.asarray(vel);acc=np.asarray(acc);nodes=np.asarray(nodes)
    hh=np.diff(nodes)[:,None,None]
    disp=np.concatenate((np.zeros_like(vel[:1]),np.cumsum(hh*((vel[:-1]+vel[1:])/2+hh*(acc[:-1]-acc[1:])/12),axis=0)))
    gamma,_,_=waist(x)
    audit["integrated_Hermite_position_vs_original_GW"]=float(norm(disp+gamma[None,:,:]-np.asarray(compare)).max())
    finite=np.stack((gamma+disp[-1],vel[-1],acc[-1]),axis=1)
    field=dict(finite_outlet=finite,finite_displacement=disp,finite_velocity=vel,finite_acceleration=acc,
               times=nodes,x=x,u=u,u0=u0,gamma=H[:,None]*eR+hp[:,None]*eU+HALF*ez,
               xyz=full0,coordinate_true_outlet_traces=np.stack(true),state=state,history=np.stack(snapshots),
               ell_m_n=np.column_stack((L/p,m,n)),profile=np.asarray([p,v,pp]))
    return field,audit


class Meridian:
    def __init__(self):
        self.a=float(VS(1.));self.p0=float(PS(1.))
        self.z0=HALF+float(integral(lambda t:np.sqrt(1-(.02*t**3)**2),0.,T0))
        self.z0+=float(DELTA*integral(lambda x:np.sqrt(1-VS(x)**2),0.,1.))
        self.angle=np.arcsin(B)
        self.angles=lambda y:self.angle+DSOFT*S5.integ()(y/DSOFT)/RS
        self.end_angle=self.angles(DSOFT)
        self.pa=RS*np.cos(self.end_angle)+float(integral(lambda y:np.sin(self.angles(y)),0.,DSOFT))
        self.pe=self.turn(TURN)[0]
        self.cone=TURN+(self.pe-self.pa)/B
        self.ball=self.cone+DSOFT
        self.end=self.ball+RS*(np.pi/2-self.end_angle)
        self.cuts=np.unique(np.r_[0.,TURN,self.cone,self.ball,self.end,CENTERS-WIDTHS,CENTERS,CENTERS+WIDTHS])

    def turn(self,s):
        x=s/TURN
        return (self.p0+TURN*(self.a*x-(self.a+B)*S105.integ()(x)),
                self.a-(self.a+B)*S105(x),-(self.a+B)*S105.deriv()(x)/TURN)

    def base(self,s):
        s=np.asarray(s);p,v,pp=[np.empty_like(s,dtype=float) for i in range(3)]
        first=s<=TURN;p[first],v[first],pp[first]=self.turn(s[first])
        cone=(s>TURN)&(s<=self.cone);p[cone]=self.pe-B*(s[cone]-TURN);v[cone]=-B;pp[cone]=0.
        trans=(s>self.cone)&(s<self.ball);y=s[trans]-self.cone;theta=self.angles(y)
        p[trans]=self.pa-integral(lambda t:np.sin(self.angles(t)),0.,y);v[trans]=-np.sin(theta)
        pp[trans]=-np.cos(theta)*S5(y/DSOFT)/RS
        ball=s>=self.ball;w=(self.end-s[ball])/RS
        p[ball]=RS*np.sin(w);v[ball]=-np.cos(w);pp[ball]=-np.sin(w)/RS
        return p,v,pp

    @staticmethod
    def changes(s):
        w=(np.asarray(s)[...,None]-CENTERS)/WIDTHS
        a=np.maximum(0.,1-w*w)
        return .012*a**5,-.12*w*a**4/WIDTHS,.12*(8*w*w*a**3-a**4)/WIDTHS**2

    def grid(self,num,knots=None):
        grid=np.unique(np.r_[self.cuts,np.array([]) if knots is None else knots])
        return np.r_[np.concatenate([a+(b-a)*np.arange(max(2,int(np.ceil(num*(b-a)/self.end))))/max(2,int(np.ceil(num*(b-a)/self.end)))
                                    for a,b in zip(grid[:-1],grid[1:])]),self.end]


class MaterialRead:
    def __init__(self,material,s):
        self.m=material;self.s=np.asarray(s)
        self.p,self.v,self.dd=material.base(s)
        self.C,self.D,self.E=material.changes(s)
        ends=np.unique(np.r_[material.cuts,s])
        self.ids=np.searchsorted(ends,s)
        self.h=np.diff(ends)/2
        sites=(ends[:-1,None]+ends[1:,None])/2+self.h[:,None]*GAUSS_X
        self.vi=material.base(sites)[1];self.di=material.changes(sites)[1]
        self.ballquad=sites>=material.ball
        self.ball_zprime=np.sin((material.end-sites)/RS)

    def fields(self,g):
        v=self.vi+self.di@g
        zz=np.where(self.ballquad,self.ball_zprime,np.sqrt(np.maximum(1.e-12,1-v*v)))
        zd=np.where(abs(v)<1-1.e-12,-v/zz,0.)
        z=self.m.z0+np.r_[0.,np.cumsum(self.h*(zz@GAUSS_W))][self.ids]
        dz=np.vstack((np.zeros((1,len(g))),np.cumsum(self.h[:,None]*np.einsum("rc,rcj,c->rj",zd,self.di,GAUSS_W),axis=0)))[self.ids]
        return self.p+self.C@g,self.v+self.D@g,self.dd+self.E@g,z,dz


def spectral_sites(data,u,order):
    F=np.fft.rfft(data,axis=0)/len(data)
    k=np.arange(len(F))
    F[1:-1]*=2
    return np.real(np.exp(1j*np.outer(u,k))@((1j*k)**order*F.T).T)


def hermite(x,order,length):
    polys=([1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5])
    return np.asarray([np.where(x<1,Polynomial(p).deriv(order)(x)*length**(j-order),0.)
                       for j,p in enumerate(polys)]).T


class Cartesian:
    """One position as a function of the true outgoing material arclength and u."""
    def __init__(self,mat,field,radial=9,high=7):
        self.m=mat;self.a=.12;self.lift=.92;self.radial=radial
        self.spl=BSpline(np.r_[np.zeros(4),np.linspace(0,1,radial-2)[1:-1],np.ones(4)],
                         np.eye(radial)[:,:-3],3,extrapolate=False)
        self.blocks=[(j,m) for j in range(3) for m in (range(1,high+1,2) if j<2 else range(0,high+1,2))]
        self.block=radial-3;self.k=len(self.blocks)*self.block
        self.N=self.k+len(CENTERS)
        self.initial=field["finite_outlet"].copy()
        u=field["x"]
        c=np.cos(u);s=np.sin(u);v=mat.a;z1=np.sqrt(1-v*v)
        # The exact nontruncated gamma contribution is evaluated separately.
        self.initial[:,0]-=waist(u)[0]
        self.initial[:,0]-=np.column_stack((mat.p0*c,mat.p0*s,mat.z0+0*u))
        self.initial[:,1]-=np.column_stack((v*c,v*s,z1+0*u))
        # Both reference and real meridian have p''=0 at this exact join.
        self.qknots=mat.end-np.sqrt(np.maximum(0.,(self.a+(np.sqrt(self.a**2+mat.end**2)-self.a)*np.unique(self.spl.t))**2-self.a**2))
        self.qknots=np.clip(self.qknots,0.,mat.end)

    def radius(self,t,m):
        a=self.a;r=self.m.end-t;w=np.sqrt(a*a+r*r);den=np.hypot(a,self.m.end)-a
        q=np.clip((w-a)/den,0.,1.);dq=-r/(w*den);ddq=a*a/(w**3*den)
        y=r/w;dy=-a*a/w**3;ddy=-3*a*a*r/w**5
        h=y**m
        dh=(m*y**(m-1)*dy if m else 0*t)
        ddh=(m*y**(m-1)*ddy if m else 0*t)+(m*(m-1)*y**(m-2)*dy**2 if m>=2 else 0*t)
        V=self.spl(q);D=self.spl(q,1)*dq[:,None]
        E=self.spl(q,2)*dq[:,None]**2+self.spl(q,1)*ddq[:,None]
        return h[:,None]*V,dh[:,None]*V+h[:,None]*D,ddh[:,None]*V+2*dh[:,None]*D+h[:,None]*E

    def table(self,s,u):
        return PositionTables(self,s,u)


class PositionTables:
    def __init__(self,model,s,u):
        self.model=model;self.s=s;self.u=u;self.mat=MaterialRead(model.m,s)
        p,v,dd,z,dz=self.mat.fields(np.zeros(len(CENTERS)))
        self.p0=p
        theta=model.m.angles(DSOFT)
        zp=np.sqrt(np.maximum(0.,1-v*v))
        zpp=np.divide(-v*dd,zp,out=np.zeros_like(v),where=zp>1.e-9)
        polar=s>=model.m.ball
        zpp[polar]=-np.cos((model.m.end-s[polar])/RS)/RS
        zrad=(z,zp,zpp);prad=(p,v,dd)
        self.angular=[[(np.sin if j==1 else np.cos)(m*u+du*np.pi/2)*m**du
                        for du in range(3)] for j,m in model.blocks]
        self.rad=[model.radius(s,m) for _,m in model.blocks]
        self.keys=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        self.base=[];self.waist=waist(u)
        for dr,du in self.keys:
            circ=np.stack((np.cos(u+du*np.pi/2),np.sin(u+du*np.pi/2),np.zeros_like(u)),axis=1)
            Y=prad[dr][:,None,None]*circ[None,:,:]
            if du==0:Y[:,:,2]+=zrad[dr][:,None]
            W=hermite(s/model.lift,dr,model.lift)
            Y+=W[:,0,None,None]*self.waist[du][None,:,:]
            for j in range(3):Y+=W[:,j,None,None]*spectral_sites(model.initial[:,j],u,du)[None,:,:]
            self.base.append(Y)

    def values(self,c,jac=False):
        m=self.model;coeff=c[:m.k].reshape((len(m.blocks),m.block))
        Y=[v.copy() for v in self.base];J=[]
        for i,(dr,du) in enumerate(self.keys):
            if jac:Q=np.zeros((*Y[i].shape,m.N))
            for b,(j,k) in enumerate(m.blocks):
                r=self.rad[b][dr];f=self.angular[b][du]
                Y[i][:,:,j]+=(r@coeff[b])[:,None]*f[None,:]
                if jac:Q[:,:,j,b*m.block:(b+1)*m.block]=r[:,None,:]*f[None,:,None]
            if jac:J.append(Q)
        return Y,J


def embdiag(Y,p):
    X,Xs,Xu,Xss,Xsu,Xuu=Y
    regular=p>1e-7
    f=p[regular,None,None];T=Xs[regular];E=Xu[regular]/f
    W=np.cross(T,E);det=norm(W);N=W/np.maximum(det,1e-16)[:,:,None]
    I=(dot(T,T),dot(T,E),dot(E,E))
    II=(dot(N,Xss[regular]),dot(N,Xsu[regular]/f),dot(N,Xuu[regular]/f**2))
    a,b,d=I;l,m,n=II
    trace=(d*l+a*n-2*b*m)/np.maximum(det**2,1e-28);K=(l*n-m*m)/np.maximum(det**2,1e-28)
    peak=abs(trace)/2+np.sqrt(np.maximum(0.,trace**2/4-K))
    op=abs(a+d-2)/2+np.hypot((a-d)/2,b)
    io=np.unravel_index(np.argmax(op),op.shape)
    ik=np.unravel_index(np.argmax(peak),peak.shape)
    # These labels use outward horizontal +x at u=0 (the true short axis).
    ts=Xs[:,0];rss=Xss[:,0];theta=(ts[:,2]*rss[:,0]-ts[:,0]*rss[:,2])/np.maximum(dot(ts,ts),1e-25)
    return dict(true_relative_Gram=np.array([abs(a-1).max(),abs(b).max(),abs(d-1).max()]).tolist(),
                true_Gram_operator=float(op[io]),Gram_indices=list(map(int,io)),
                true_principal_peak=float(peak[ik]),curvature_indices=list(map(int,ik)),
                minimum_area=float(det.min()),signed_Gauss_range=[float(K.min()),float(K.max())]),theta,N


def ddot(J,V):
    return np.einsum("...cd,...c->...d",J,V)


def reset_budget(t,g):
    """Numerical full-angle sufficient bound from the proven true outlet traces.

    Signed p'' and total meridian variation of this *same* frozen material are
    evaluated at the supplied nodes. Refinement here is not interval arithmetic.
    """
    s=np.unique(np.r_[0.,t.s[t.s<=t.model.m.ball],t.model.m.ball])
    p,v,pp=t.model.m.base(s)
    C,D,E=t.model.m.changes(s)
    p=p+C@g;v=v+D@g;pp=pp+E@g
    def integ(f):
        return np.r_[0.,np.cumsum(np.diff(s)*(f[:-1]+f[1:])/2)]
    H=integ(1/p**2);J=integ(p);X=integ(J/p**2);TV=integ(abs(v))
    mu=.999;lam=.028
    # The exact mixed bound grants B ||phi''||_TV = 2B P_plus.
    A=8*X
    loss=np.divide(.021**2*H**2,.1*A,out=np.zeros_like(A),where=A>0)
    early=lam+(mu-lam)*np.minimum(1.,.9*A/(.95*mu))-loss
    late=lam+(mu-lam)*np.minimum(1.,(A-.034*H)/(.95*mu))
    floor=np.maximum(early,np.where(A>=.034*H,late,-1e10))
    return s,-pp/4-4*TV-floor


class Fit:
    def __init__(self,table):
        self.tab=table;self.last=None;self.cache=None;self.goals=[]
        self.J=table.values(np.zeros(table.model.N),True)[1]

    def both(self,c):
        if self.last is not None and np.array_equal(c,self.last):return self.cache
        t=self.tab;m=t.model
        X,T,U,SS,SU,UU=t.values(c)[0];_,jT,jU,jSS,jSU,jUU=self.J
        p,v,pp,z,dz=t.mat.fields(c[m.k:]);base=t.p0
        E=U/base[:,None,None];jE=jU/base[:,None,None,None]
        shape=(np.ones_like(p),1/base,1/base**2)
        g=(dot(T,T),dot(T,E),dot(E,E));jg=(2*ddot(jT,T),ddot(jT,E)+ddot(jE,T),2*ddot(jE,E))
        vals=[];jacs=[]
        def add(v,j,w=1.):
            vals.append(w*v.reshape(-1));jacs.append(w*j.reshape((-1,m.N)))
        def pos(v,j,w=1.):
            add(np.maximum(v,0.),j*(v>0)[...,None],w)
        def geo(j):
            d=np.zeros(j.shape[:-1]+(m.N,));d[...,m.k:]=j
            return d
        add(g[0]-1,jg[0]);add(g[1],jg[1],np.sqrt(2))
        add(g[2]-(p/base)[:,None]**2,jg[2]-geo(2*p[:,None]*t.mat.C/base[:,None]**2)[:,None,:])
        W=np.cross(T,E);ar=norm(W);N=W/np.maximum(ar,1e-10)[:,:,None]
        dW=np.moveaxis(np.cross(np.moveaxis(jT,-1,-2),E[:,:,None,:])+np.cross(T[:,:,None,:],np.moveaxis(jE,-1,-2)),-2,-1)
        dAr=ddot(dW,N)
        jN=(dW-(ar>1e-10)[:,:,None,None]*N[:,:,:,None]*dAr[:,:,None,:])/np.maximum(ar,1e-10)[:,:,None,None]
        pos(.55-ar,-dAr,.8)
        II=tuple(f[:,None]*dot(N,Q) for f,Q in zip(shape,(SS,SU,UU)))
        jII=tuple(f[:,None,None]*(ddot(jN,Q)+ddot(J,N)) for f,Q,J in zip(shape,(SS,SU,UU),(jSS,jSU,jUU)))
        for sign in (1,-1):
            a,b,d=[4.17*G+sign*Z for G,Z in zip(g,II)]
            ja,jb,jd=[4.17*G+sign*Z for G,Z in zip(jg,jII)]
            w=(a-d)/2;delta=np.hypot(w,b);safe=np.maximum(delta,1e-12)
            pos(delta-(a+d)/2,(w[:,:,None]*(ja-jd)/2+b[:,:,None]*jb)/safe[:,:,None]-(ja+jd)/2,.20)
        # One shared, physically reconstructed reference. The cone and true polar
        # disk are anchored; only active compact meridian controls enter here.
        live=np.any(abs(t.mat.C)+abs(t.mat.D)+abs(t.mat.E)>0,axis=1)
        js=geo(t.mat.D);ja=geo(t.mat.E);jp=geo(t.mat.C)
        for val,j in ((abs(v)-.986,np.sign(v)[:,None]*js),
                      (pp*pp+4.15**2*(v*v-1),2*pp[:,None]*ja+2*4.15**2*v[:,None]*js),
                      (1-v*v-(4.15*p)**2,-2*v[:,None]*js-2*4.15**2*p[:,None]*jp)):
            pos(val[live],j[live],.55)
        rad2=p*p+z*z;pos(rad2-1.19**2,2*p[:,None]*jp+2*z[:,None]*geo(dz),8.)
        # The actual signed curvature and turnover of the terminal short-axis
        # curve. This test can demand a physical return before the full fit.
        vel=T[:,0];acc=SS[:,0];jvel=jT[:,0];jacc=jSS[:,0]
        num=vel[:,2]*acc[:,0]-vel[:,0]*acc[:,2];den=np.maximum(dot(vel,vel),1e-9)
        dnum=jvel[:,2]*acc[:,0,None]+vel[:,2,None]*jacc[:,0]-jvel[:,0]*acc[:,2,None]-vel[:,0,None]*jacc[:,2]
        dangle=dnum/den[:,None]-num[:,None]*2*ddot(jvel,vel)/den[:,None]**2
        step=np.gradient(t.s)
        inc=np.sum(step*np.maximum(num/den,0.))
        pos(np.atleast_1d(.22-inc),(-np.sum((step*(num>0))[:,None]*dangle,axis=0))[None,:],6.)
        # This small material-only Jacobian re-evaluates no Cauchy field.
        _,window=reset_budget(t,c[m.k:])
        dwindow=np.column_stack([(reset_budget(t,c[m.k:]+2e-6*b)[1]
                                  -reset_budget(t,c[m.k:]-2e-6*b)[1])/(4e-6) for b in np.eye(len(CENTERS))])
        pos(window,geo(dwindow),4.)
        self.last=c.copy();self.cache=(np.concatenate(vals),np.vstack(jacs));return self.cache



def exact_reference(controls):
    """A posteriori rational bound for the one frozen rotational reference."""
    def add(a,b):
        return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
    def scale(a,t):return [x*t for x in a]
    def mul(a,b):
        z=[R(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):z[i+j]+=x*y
        return z
    def val(a,x):
        y=R(0)
        for i in reversed(a):y=y*x+i
        return y
    def power(l,h,n):return [math.comb(n,i)*l**(n-i)*h**i for i in range(n+1)]
    def compose(a,l,h):
        y=[R(0)]
        for i,x in enumerate(a):y=add(y,scale(power(l,h,i),x))
        return y
    def bounds(a):
        d=len(a)-1
        y=[sum(a[i]*R(math.comb(j,i),math.comb(d,i)) for i in range(j+1)) for j in range(d+1)]
        return min(y),max(y)
    def sqlo(x):
        if x<0:raise ValueError("Non-real square root in reference certificate")
        k=2**92
        return R(math.isqrt(x.numerator*k*k//x.denominator),k)
    def squp(x):return sqlo(x)+R(1,2**92)
    def outward(x):return [str(x.numerator),str(x.denominator)]
    t,d,T,b,r,e=R(2,25),R(1,10**6),R(24,25),R(23,25),R(3,5),R(1,250)
    X=mul(mul([t,d],[t,d]),mul([1,0,0,-10,15,-6],[1,0,0,-10,15,-6]))
    v0=t**3/50;vv=[v0]+[d*R(3,50)*x/(i+1) for i,x in enumerate(X)]
    a=sum(vv);p=1+t**4/200+d*sum(x/(i+1) for i,x in enumerate(vv))
    centres=list(map(R,[".28",".48",".72","1.045","1.245"]))
    widths=list(map(R,[".215",".3",".22",".24",".172"]))
    G=list(map(lambda q:R.from_float(float(q)),controls))
    cuts=sorted({R(0),T,*centres,*[c-w for c,w in zip(centres,widths)],*[c+w for c,w in zip(centres,widths)]})
    S=[0,0,0,0,0,21,-35,15]
    zlo=R(5,1000)+(t+d)*sqlo(1-a*a);zhi=R(5,1000)+t+d
    radiuslo=sqlo(p*p+zlo*zlo);radiushi=squp(p*p+zhi*zhi)
    kmax=R(1001,1000);peak=R(0);span=0
    for start,end in zip(cuts[:-1],cuts[1:]):
        for j in range(64):
            lo=start+(end-start)*j/64;hi=start+(end-start)*(j+1)/64;h=hi-lo;mid=(hi+lo)/2
            v=add([a],scale(compose(S,lo/T,h/T),-(a+b))) if mid<T else [-b]
            for xc,w,coef in zip(centres,widths,G):
                if abs(mid-xc)>=w:continue
                # d/ds [ .012 coeff (1-y^2)^5 ] = -.12 coeff y(1-y^2)^4/w.
                wl=(lo-xc)/w;wh=h/w;poly=[R(0)]
                for k in range(5):poly=add(poly,scale(power(wl,wh,2*k+1),(-1)**k*math.comb(4,k)))
                v=add(v,scale(poly,-R(3,25)*coef/w))
            vl,vh=bounds(v);vm=max(abs(vl),abs(vh));peak=max(peak,vm)
            vmin=R(0) if vl<=0<=vh else min(abs(vl),abs(vh))
            if vm>=1:
                bad=max(abs(val(v,x)) for x in (R(0),R(1,2),R(1)))>=1
                return dict(complete=False,reason="frozen slope witness reaches one" if bad else "Bernstein slope range reaches one",
                            certified_invalid_witness=bool(bad),interval=[str(lo),str(hi)],abs_slope_upper=outward(vm))
            pp=[(i+1)*x/h for i,x in enumerate(v[1:])] or [R(0)]
            k0,k1=bounds(pp);low=sqlo(1-vm*vm);up=squp(1-vmin*vmin)
            pc=[p]+[h*x/(i+1) for i,x in enumerate(v)]
            pl,ph=bounds(pc)
            if pl<=0:return dict(complete=False,reason="positive radius not certified",interval=[str(lo),str(hi)])
            kmax=max(kmax,up/pl,max(abs(k0),abs(k1))/low)
            zlo+=h*low;zhi+=h*up;p=sum(pc);span+=1
            radiuslo=max(radiuslo,sqlo(p*p+zlo*zlo));radiushi=max(radiushi,squp(ph*ph+zhi*zhi))
    cblo=sqlo(1-b*b);cbhi=squp(1-b*b)
    if p<=r*cbhi+e or zlo<=r:
        return dict(complete=False,reason="round tail orientation or remaining cone not certified")
    polehi=zhi+cbhi*p/b-(1-b)*r/b+e*(cbhi/(2*b)+cbhi)
    # The cone starts at this bounded endpoint; every transition point lies
    # within e of its spherical endpoint, whose norm is at most pole height.
    radiushi=max(radiushi,polehi+e)
    kmax=max(kmax,1/r,cbhi/(r*cblo-e/2))
    return dict(complete=True,defined_full_rotational_reference=True,nonpolar_slope_upper=outward(peak),
                reference_D_lower=outward(2*radiuslo),reference_D_upper=outward(2*radiushi),
                reference_kappa_upper=outward(kmax),reference_normal_tube_lower=outward(1/kmax),
                full_initial_point_one_D_proved=bool(2*radiushi*kmax<=10),panels=span,
                conservative_display=[float(2*radiuslo),float(2*radiushi),float(kmax),float(1/kmax)])


def collar_value(field,t,u):
    """The same frozen complete C2 trace used in the terminal Cartesian lift."""
    knots=field["times"];i=int(np.clip(np.searchsorted(knots,t,side="right")-1,0,len(knots)-2))
    h=knots[i+1]-knots[i];v=(t-knots[i])/h
    d=field["finite_displacement"][i];A,B=field["finite_velocity"][i:i+2]
    C,D=field["finite_acceleration"][i:i+2]
    V=A+(B-A)*(3*v*v-2*v**3)+h*((v**3-2*v*v+v)*C+(v**3-v*v)*D)
    E=(B-A)*(6*v-6*v*v)/h+(3*v*v-4*v+1)*C+(3*v*v-2*v)*D
    F=d+h*(v*A+(v**3-v**4/2)*(B-A)+h*((v**4/4-2*v**3/3+v*v/2)*C+(v**4/4-v**3/3)*D))
    G=waist(u)
    return np.stack((G[0]+spectral_sites(F,u,0),spectral_sites(V,u,0),
                     G[1]+spectral_sites(F,u,1),spectral_sites(E,u,0),
                     spectral_sites(V,u,1),G[2]+spectral_sites(F,u,2)))


def disk_pole(model,c):
    axes=np.array([0.,np.pi/4,np.pi/2])
    Y=model.table(np.array([model.m.end]),axes).values(c)[0]
    x,xt,_,xtt,_,_=(a[0] for a in Y)
    U=np.stack((-xt[0],-xt[2]));g=U@U.T;N=np.cross(*U);a=norm(N)
    if a<1e-12:return dict(area=float(a),regular=False)
    N/=-a;mixed=xtt[1]-(xtt[0]+xtt[2])/2
    II=np.array([[xtt[0]@N,mixed@N],[mixed@N,xtt[2]@N]])
    k=np.linalg.eigvals(np.linalg.solve(g,II))
    return dict(regular=True,position_spread=float(norm(x-x[0]).max()),area=float(a),
                Gram=g.tolist(),principal=np.real(k).tolist(),pole=x[0].tolist())


def fixed_independent(model,c,t,u,h,epsilon):
    def pos(s,a):
        return model.table(s,a).values(c)[0][0]
    center=pos(t,u)
    xt=(pos(t+h,u)-pos(t-h,u))/(2*h)
    xu=(pos(t,u+epsilon)-pos(t,u-epsilon))/(2*epsilon)
    xtt=(pos(t+h,u)-2*center+pos(t-h,u))/h**2
    xuu=(pos(t,u+epsilon)-2*center+pos(t,u-epsilon))/epsilon**2
    xtu=((pos(t+h,u+epsilon)-pos(t+h,u-epsilon))-(pos(t-h,u+epsilon)-pos(t-h,u-epsilon)))/(4*h*epsilon)
    p=MaterialRead(model.m,t).fields(c[model.k:])[0]
    Ya=[center,xt,xu,xtt,xtu,xuu]
    stats,_,_=embdiag(Ya,p)
    Y=model.table(t,u).values(c)[0]
    stats["six_jet_difference"]=[float(norm(a-b).max()) for a,b in zip(Ya,Y)]
    return stats


def full_comparison(model,Y,normal,p,z,s,u,field,diameter_sample):
    def take_upper(x,r,n,pick):
        nonlocal X,R,N
        X.append(x[pick].reshape((-1,3)));R.append(r[pick].reshape((-1,3)));N.append(n[pick].reshape((-1,3)))
    X=[];R=[];N=[]
    eR=np.stack((np.cos(u),np.sin(u),0*u),axis=-1);ez=np.array([0.,0.,1.])
    src=p[:,None,None]*eR[None,:,:]+z[:,None,None]*ez
    idx=(slice(None,-1,max(1,(len(s)-1)//28)),slice(None,None,max(1,len(u)//32)))
    take_upper(Y[0],src,normal,idx)
    uc=u[::max(1,len(u)//32)]
    for tt in (T0/4,T0/2,3*T0/4,T0,T0+DELTA/2,T0+DELTA):
        pp=negative_profile(tt)[0]
        zz=HALF+integral(lambda r:np.sqrt(1-(.02*r**3)**2),0.,min(tt,T0))
        if tt>T0:zz+=DELTA*integral(lambda r:np.sqrt(1-VS(r)**2),0.,(tt-T0)/DELTA)
        r=np.stack((pp*np.cos(uc),pp*np.sin(uc),zz+0*uc),axis=1)
        jets=collar_value(field,tt,uc);nn=np.cross(jets[1],jets[2])
        nn=nn/np.maximum(norm(nn),1e-18)[:,None]
        take_upper(jets[0],r,nn,slice(None))
    gam=field["gamma"];uu=field["u0"];xx=field["x"]
    for height in (0.,HALF):
        r=np.stack((np.cos(uu),np.sin(uu),height+0*uu),axis=1)
        curr=gam.copy();curr[:,2]=height
        nominal=np.stack((-np.cos(xx),-np.sin(xx),0*xx),axis=1)
        take_upper(curr,r,nominal,slice(None,None,max(1,len(uu)//32)))
    X.append(Y[0][-1,:1]);R.append(src[-1,:1])
    poleN=np.cross(-Y[1][-1,0],-Y[1][-1,len(u)//4]);N.append((-poleN/max(norm(poleN),1e-12))[None,:])
    def double(arr):
        q=np.concatenate(arr);return np.concatenate((q,q*np.array([1.,1.,-1.])))
    X=double(X);R=double(R);N=double(N)
    x=X-X.mean(axis=0);r=R-R.mean(axis=0)
    sig=np.linalg.svd(x.T@r/len(x),compute_uv=False)
    rms=np.sqrt(max(0.,np.mean(dot(x,x)+dot(r,r))-2*sig.sum()))
    ds=pdist(X);old=pdist(R);ratio=np.inf
    for i in range(0,len(X),64):
        a=X[None,:,:]-X[i:i+64,None,:];d2=dot(a,a)
        proj=abs(np.einsum("ijk,ik->ij",a,N[i:i+64]))
        d=np.divide(d2,2*proj,where=(proj>1.e-12)&(d2>1.e-13),out=np.full_like(d2,np.inf))
        ratio=min(ratio,float(d.min()))
    return dict(paired_full_labels=len(X),O3_RMS_lower=float(rms),half_pair_distortion=float(np.max(abs(ds-old))/2),
                reference_sampleD=diameter_sample,terminal_sampleD=float(ds.max()),
                O3_RMS_fraction_using_sampleD=float(rms/diameter_sample),
                sampled_normal_chord=float(ratio),sample_ratio_is_not_a_directed_D_upper_bound=True)


def finite_record(model,c,s,u,field,output,tag,certificate):
    tab=model.table(s,u);Y=tab.values(c)[0];p,v,pp,z,dz=tab.mat.fields(c[model.k:])
    if (p[:-1]<=0).any():raise ValueError("Chosen finite model has nonpositive angular scale")
    stats,theta,N=embdiag(Y,p)
    refz=np.sqrt(np.maximum(1-v**2,0.))
    kr=np.divide(abs(pp),refz,out=np.full_like(v,1/RS),where=refz>1e-9)
    kc=np.divide(refz,p,out=np.full_like(v,1/RS),where=p>1e-8)
    delta=np.max(np.diff(s));rad=np.hypot(p,z)
    stats["common_reference"]=dict(defined_full_reference_certified=certificate["complete"],
        readings_are_clamped_surrogate_if_no_valid_reference=not certificate["complete"],D_sample=float(2*rad.max()),mesh_arclength_padding=delta,
        kappa_sample=float(max(kr.max(),kc.max())),changed_max_abs_v=float(np.max(abs(v[np.any(tab.mat.C!=0,axis=1)]))),
        reference_terminal_pole_height=float(z[-1]),signed_profile_peak_pdd=float(pp.max()),
        radius_if_simple_meridian_verified=float(1/max(kr.max(),kc.max())),actual_meridian_controls=c[model.k:].tolist())
    sgate,wgate=reset_budget(tab,c[model.k:])
    jgate=int(np.argmax(wgate))
    stats["sampled_restarted_all_angle_sufficient_excess_at_B4"]=dict(maximum=float(wgate[jgate]),station=float(sgate[jgate]),
                   nonpositive_count=int(np.sum(wgate<=0)),station_count=len(wgate),interval_certificate=False)
    stats["conditional_negative_turn_integral"]=float(np.trapezoid(np.maximum(theta,0.),s))
    stats["common_polar_jet"]=disk_pole(model,c)
    # Normal indexing omits only the true pole. The preceding table uses its
    # regular Cartesian chart there instead of dividing an angular jet by zero.
    Ny=np.zeros_like(Y[0]);Ny[:-1]=N
    stats["full_labeled_comparison"]=full_comparison(model,Y,Ny,p,z,s,u,field,2*rad.max())
    if certificate["complete"]:
        upper=certificate["conservative_display"][1]
        cmp=stats["full_labeled_comparison"]
        cmp["finite_O3_RMS_over_enclosed_reference_D_upper"]=cmp["O3_RMS_lower"]/upper
        cmp["finite_terminal_sample_diameter_excess_over_reference_D_upper"]=cmp["terminal_sampleD"]-upper
    else:
        cmp=stats["full_labeled_comparison"]
        for k in ("O3_RMS_lower","half_pair_distortion","reference_sampleD","O3_RMS_fraction_using_sampleD"):
            cmp.pop(k,None)
        cmp["reference_comparison_valid"]=False
    # Both physical sides of every radial seam are already part of s; here the
    # cell-interior check is an independent centered difference of positions.
    interior=s[(s>.001)&(s<model.m.end-.001)][::max(1,len(s)//15)]
    ug=u[::max(1,len(u)//32)]
    stats["independent_from_positions"]=[fixed_independent(model,c,interior,ug,h,1.7*h) for h in (2e-4,1e-4)]
    left=collar_value(field,T0+DELTA,u)
    stats["C2_allocated_same_map_junction"]=[float(norm(y[0]-k).max()) for y,k in zip(Y,left)]
    # Comparison to the independently advanced physical frame and raw X, all
    # registered on the same u and distinguished from the exactly shared lift.
    orig=[spectral_sites(field["xyz"][:,j],u,0) for j in range(3)]
    tr=[spectral_sites(f,u,0) for f in field["coordinate_true_outlet_traces"]]
    stats["true_GW_outlet_six_trace_discrepancies"]=[float(norm(y[0]-k).max()) for y,k in zip(Y,(orig[0],orig[1],tr[0],orig[2],tr[1],tr[2]))]
    checks=[]
    ts=np.unique(np.r_[field["times"],(field["times"][1:]+field["times"][:-1])/2])
    yc=np.stack([collar_value(field,t,u) for t in ts],axis=1)
    cp=np.asarray([negative_profile(t)[0] for t in ts]);diag,_,_=embdiag(yc,cp)
    stats["true_entire_finite_negative_collar_samples"]=diag
    stats["checkpoint"]=saved(output/f"{tag}.npz",s=s,u=u,p=p,v=v,pp=pp,reference_z=z,
                                six=np.stack(Y),short_signed_angle_derivative=theta,controls=c)
    return stats


def identity(path):
    data=path.read_bytes()
    return dict(name=path.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def saved(path,**data):
    tmp=path.with_suffix(".tmp")
    with open(tmp,"wb") as f:np.savez_compressed(f,**data)
    tmp.replace(path);return identity(path)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out",type=Path,required=True);ap.add_argument("--config",type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    report=dict(status="started",source=identity(Path(__file__)),input=identity(a.config),negative=[],fits=[],fixed=[],
                is_single_static_material_comparison=True,whole_family_proved=False,normal_tube_certified=False)
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        f=out/"summary.tmp";f.write_text(json.dumps(report,allow_nan=False)+"\n");f.replace(out/"summary.json")
    save()
    try:
        mat=Meridian()
        if cfg["constants"]!=[T0,DELTA,TURN,B,RS,DSOFT,HALF,ELLIPSE]:raise ValueError("Wrong fixed outlet and sphere")
        bfields=[]
        for i,lev in enumerate(cfg["negative"]):
            field,diag=boundary(*lev);bfields.append(field)
            diag["checkpoint"]=saved(out/f"true-negative-{i}.npz",**field);report["negative"].append(diag);save()
        a0,a1=bfields
        report["fixed_negative_comparison"]=[float(norm(a1["xyz"][::2,j]-a0["xyz"][:,j]).max()) for j in range(3)]
        field=bfields[-1]
        if max(report["negative"][-1]["negative_position_EFG"])>1e-6 or max(report["fixed_negative_comparison"])>1.e-5:
            raise ArithmeticError("The genuine negative position/refinement did not pass the numerical inlet gate")
        model=Cartesian(mat,field,radial=cfg["radial_basis"],high=cfg["largest_harmonic"])
        c=np.zeros(model.N);c[model.k:]=np.asarray(cfg["initial_material_controls"])
        cmin=np.r_[np.full(model.k,-1.25),np.full(len(CENTERS),-1.5)]
        cmax=-cmin
        for i,lev in enumerate(cfg["fit_levels"]):
            ns,nu,evals=lev
            ss=mat.grid(ns,np.r_[model.qknots,model.lift]);ss=ss[(ss>1e-8)&(ss<mat.end-.002)]
            t=model.table(ss,2*np.pi*np.arange(nu)/nu);fit=Fit(t)
            orig=np.linalg.norm(fit.both(c)[0]);before=c.copy()
            sol=least_squares(lambda x:fit.both(x)[0],c,jac=lambda x:fit.both(x)[1],
                              bounds=(cmin,cmax),x_scale="jac",method="trf",max_nfev=evals)
            c=sol.x
            report["fits"].append(dict(level=i,settings=lev,initial_norm=float(orig),end_norm=float(np.linalg.norm(sol.fun)),
                 nfev=int(sol.nfev),status=int(sol.status),physical_change=float(norm(c-before)),
                 frozen_material=c[model.k:].tolist(),checkpoint=saved(out/f"fit-{i}.npz",controls=c)))
            save()
        report["frozen"]=saved(out/"one-signed-material-and-cap.npz",controls=c,centers=CENTERS,widths=WIDTHS,
                               spline_knots=model.spl.t,negative_sha=report["negative"][-1]["checkpoint"]["sha256"])
        save()
        cert=exact_reference(c[model.k:]);report["frozen_reference_certificate"]=cert;save()
        for i,(ns,nu) in enumerate(cfg["validation"]):
            s=mat.grid(ns,np.r_[model.qknots,model.lift]);u=2*np.pi*np.arange(nu)/nu
            rec=finite_record(model,c,s,u,field,out,f"complete-closed-map-{i}",cert)
            report["fixed"].append(rec);save()
            print("CLOSED_SIGNED",i,json.dumps({k:rec[k] for k in ("true_relative_Gram","true_principal_peak",
                   "conditional_negative_turn_integral","common_reference","full_labeled_comparison","common_polar_jet")}),flush=True)
        report["status"]="completed one frozen explicit closed Cartesian map and full actual sectional readings";save()
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
