"""A single static reflected cap. All varying columns satisfy the two linear Codazzi equations.

The fixed metric, non-polynomial waist source and real spherical disk are defined below.
Every fit state consists of coefficients in the same nested spatial family. No time jet
or rotational-reference bending is an input. Numerical quadrature is diagnostic.
"""
from pathlib import Path
from functools import lru_cache
import argparse
import hashlib
import json
import time
import traceback
import numpy as np
from scipy.optimize import least_squares
from numpy.polynomial import legendre as leg
from numpy.polynomial.polynomial import Polynomial

PI=np.pi
R=.36
EPS=1.e-5
KSMALL=1.e-4
SPLITS=np.array([0.,.5,.66,1.4])
SEAM=SPLITS[-1]
THETA=181/400
END=SEAM+PI/2-THETA
RS=np.tan((PI/2-THETA)/2)
DARC=PI*R/2
HALF=.01


@lru_cache(None)
def rule(order):
    return leg.leggauss(order)


def smooth(x):
    return x**3*(10+x*(-15+6*x))


def primitive(x):
    return x**4*(2.5+x*(-3+x))


def profile(t):
    t=np.asarray(t,float)
    a,b,c=[np.clip((t-l)/(h-l),0,1) for l,h in zip(SPLITS[:-1],SPLITS[1:])]
    v=.25*smooth(a)+.25*(-smooth(b))+smooth(c)
    dv=.25*30*a*a*(1-a)**2/.5-.25*30*b*b*(1-b)**2/.16+30*c*c*(1-c)**2/.74
    theta=.125*primitive(a)+.04*(b-primitive(b))+.74*primitive(c)+np.maximum(t-SEAM,0.)
    p=np.cos(theta); dp=-np.sin(theta)*v
    K=v*v+np.tan(theta)*dv
    disk=t>=SEAM
    p=np.where(disk,np.sin(END-t),p);dp=np.where(disk,-np.cos(END-t),dp)
    K=np.where(disk,1.,K)
    hoop=np.divide(np.sqrt(np.maximum(0.,1-dp**2)),p,out=np.ones_like(p),where=~disk)
    hoop=np.where(disk,1.,hoop)
    return p,dp,K,hoop,K/hoop


def waist(phi,order=40,width=EPS):
    # The source is a genuine C-infinity periodic convolution in material arclength.
    # Split every convolution at its two exact plateau ends. An entire constant
    # kernel window receives that exact plateau value even in floating arithmetic.
    phi=np.array(phi,float);shape=phi.shape
    nodes,weights=rule(order)
    norm=weights@np.exp(-1/(1-nodes**2))
    out=[]
    for u in phi.ravel():
        cut=[-1.,1.]
        for n in range(int(np.floor(u/PI))-2,int(np.ceil(u/PI))+3):
            for k in (-DARC,DARC):
                v=(u-n*PI-k)/width
                if -1<v<1:cut.append(v)
        collect=np.zeros(4)
        plat=[]
        for l,h in zip(sorted(cut)[:-1],sorted(cut)[1:]):
            y=(l+h)/2+(h-l)/2*nodes;xx=u-width*y
            n=np.floor(xx/PI+.5);s=xx-n*PI
            aa=np.abs(s);inside=aa<DARC;plat.extend(inside.tolist())
            f=np.where(inside,1/R,0.)
            beta=np.where(inside,1/R-1-np.cos(DARC)*np.cos(s)/R,-1+np.sin(DARC)*np.sin(aa)/R)
            bp=np.where(inside,np.cos(DARC)*np.sin(s)/R,np.sin(DARC)*np.cos(aa)*np.sign(s)/R)
            ang=n*PI+np.clip(s,-DARC,DARC)/R
            collect+=((h-l)/2*weights*np.exp(-1/(1-y*y)))@np.stack([f,beta,bp,ang],axis=1)
        collect/=norm
        if all(plat):collect[0]=1/R
        if not any(plat):collect[0]=0.
        collect*=1-KSMALL
        collect[0]+=KSMALL;collect[3]+=KSMALL*u
        out.append(collect)
    return np.array(out).reshape(shape+(4,))


def angles(n,shift):
    # Refine the actual compact smoothing layers in addition to the full material circle.
    h=2*PI/n
    grid=list(np.arange(n)*h+h*shift)
    for c in (DARC,PI-DARC,PI+DARC,2*PI-DARC):
        shoulders=[.75,.84,.90,.95,.98,.996] if shift<.5 else [.73,.80,.85,.88,.925,.94,.965,.975,.99,.998,.9995]
        offsets=np.r_[-2.,-np.array(shoulders),0.,shoulders,2.]
        grid.extend(c+EPS*offsets)
    return np.unique(np.mod(grid,2*PI))


def radial_grid(n,shift):
    # Each physical piece has true interior knots; independent shifts are validation nodes.
    out=[0.,SEAM,END]
    for l,h in zip([0.,.5,.66,SEAM],[.5,.66,SEAM,END]):
        m=max(4,round(n*(h-l)/END))
        out.extend(l+(h-l)*(np.arange(m)+shift)/m)
    return np.unique(out)


def radial_control(t,j):
    if j in (-1,-2):
        l,h=(.02,.06) if j==-1 else (1.32,1.38)
        x=np.clip((np.asarray(t)-l)/(h-l),0.,1.)
        value=140*x**3*(1-x)**3/(h-l)
        deriv=420*x**2*(1-x)**2*(1-2*x)/(h-l)**2
        return value,deriv
    x=np.asarray(t)/SEAM
    poly=leg.Legendre.basis(j)
    z=poly(2*x-1);zd=poly.deriv()(2*x-1)
    scale=(j+1)**2
    return x*x*z/scale,(2*x*z+2*x*x*zd)/(SEAM*scale)


def annulus(t,k,j,order):
    # F(0)=F'(0)=0. The exact definitions use the displayed one-dimensional
    # integrals; quadrature is split at all p knots. This preserves the genuine inlet.
    t=np.asarray(t,float);J=np.zeros_like(t)
    nodes,weights=rule(order)
    for l,h in zip(SPLITS[:-1],SPLITS[1:]):
        end=np.minimum(h,np.maximum(l,t))
        pts=(l+end[:,None])/2+(end[:,None]-l)*nodes[None,:]/2
        p,dp,_,_,_=profile(pts);F,Ft=radial_control(pts,j)
        J+=(end-l)/2*((k*k*F/p**2-dp*Ft/p)@weights)
    p,dp,_,_,_=profile(t);F,Ft=radial_control(t,j)
    return np.stack([J/p,k*F/p**2,-Ft/p],axis=-1)


def regular_monomial(r,k,j):
    # Cartesian pole limits are built in. Terms with zero coefficient do not form
    # negative powers at r=0. r=tan(theta_physical/2), increasing away from the pole.
    rows=np.array([[j-k*k,4-2*k*k,-j-k*k],
                   [k*(j-1),2*k*j,k*(j+1)],
                   [j*(j-1),2*j*j+4,j*(j+1)]],float)
    result=np.zeros((len(r),3))
    for i,power in enumerate((j-2,j,j+2)):
        if np.any(rows[:,i]):
            if power<0:raise ArithmeticError('singular angular monomial')
            result+=r[:,None]**power*rows[:,i]/(4*RS**j)
    return result


def disk_column(t,k,trace,free):
    r=np.tan((END-t)/2);p,dp,_,_,_=profile(np.array([SEAM]))
    if free is None:
        L,M,N=trace
        if k:
            value=p[0]**2*(L+dp[0]*M/k)/(1-k*k)
            first=dp[0]*value/p[0]-p[0]*M/k
        else:
            value=L;first=0.
        second=N-value
        rt=-(1+RS**2)/2;rtt=RS*(1+RS**2)/2
        yt=2*rt/RS;ytt=2*(rt**2+RS*rtt)/RS**2
        fy=first/yt;fyy=(second-fy*ytt)/yt**2
        b=fy-k*value/2
        c=(fyy-(k/2)*(k/2-1)*value-k*b)/2
        d=Polynomial([-1.,1.]);co=Polynomial([value])+b*d+c*d*d
    else:
        d=Polynomial([-1.,1.]);co=d**3*Polynomial([0.]*free+[1.])
    return sum((a*regular_monomial(r,k,k+2*i) for i,a in enumerate(co.coef) if a!=0),
               np.zeros((len(r),3)))


def lift(t,w):
    p,dp,K,l,n=profile(t)
    s=np.zeros((len(t),len(w),3))
    s[:,:,0]=l[:,None];s[:,:,2]=n[:,None]
    outer=t<=SEAM
    s[outer,:,0]+=(w[:,0]-1)[None,:]/p[outer,None]
    ix=np.flatnonzero(~outer)
    if len(ix):
        r=np.tan((END-t[ix])/2);y=(r/RS)**2
        z=np.clip((y-.18)/.57,0,1)
        eta=smooth(z);ey=30*z**2*(1-z)**2/.57;eyy=60*z*(1-z)*(1-2*z)/.57**2
        rt=-(1+r*r)/2;rtt=r*(1+r*r)/2
        yt=2*r*rt/RS**2;ytt=2*(rt**2+r*rtt)/RS**2
        et=ey*yt;ett=eyy*yt**2+ey*ytt
        eop=np.divide(eta,p[ix],where=p[ix]!=0,out=np.zeros_like(eta))
        # beta''+beta=kappa-1. Phi=p*eta*beta has L,M,N below, with
        # no Fourier truncation of any waist frequency in either chart.
        s[ix,:,0]+=eop[:,None]*(w[:,0]-1)+((dp[ix]*et)[:,None]*w[:,1])
        s[ix,:,1]+=et[:,None]*w[:,2]
        s[ix,:,2]+=(2*dp[ix]*et+p[ix]*ett)[:,None]*w[:,1]
    return s,K


def fast_waist(xx,order,width=EPS):
    x=np.asarray(xx,float);n=np.floor(x/PI+.5);s=x-n*PI
    nodes,weights=rule(order);sw=weights*np.exp(-1/(1-nodes*nodes))
    cm=(sw@np.cos(width*nodes))/sum(sw)
    inside=abs(s)<DARC;near=abs(abs(s)-DARC)<=1.001*width
    kd=np.where(inside,1/R,0.)
    be=np.where(inside,1/R-1-np.cos(DARC)*np.cos(s)*cm/R,-1+np.sin(DARC)*np.sin(abs(s))*cm/R)
    bp=np.where(inside,np.cos(DARC)*np.sin(s)*cm/R,np.sin(DARC)*np.cos(s)*np.sign(s)*cm/R)
    angle=n*PI+np.clip(s,-DARC,DARC)/R
    out=(1-KSMALL)*np.stack([kd,be,bp,angle],axis=-1)
    out[...,0]+=KSMALL;out[...,3]+=KSMALL*x
    if np.any(near):out[near]=waist(x[near],order,width)
    return out


def feature_values(phi,order):
    # Three genuinely nontrigonometric source profiles. Narrow plateau transitions
    # propagate into n, m and l and never become a finite Fourier boundary trace.
    v=fast_waist(phi,order);w=fast_waist(phi,order,.08)
    s=phi-PI*np.floor(phi/PI+.5)
    xg,wg=rule(order);norm=wg@np.exp(-1/(1-xg**2))
    def kernel(t):
        y=t/EPS
        k=np.zeros_like(y);kd=np.zeros_like(y)
        win=abs(y)<1;z=y[win];den=1-z*z
        k[win]=np.exp(-1/den)/(EPS*norm)
        kd[win]=-2*z/den**2*k[win]/EPS
        return k,kd
    aa,ap=kernel(s+DARC);bb,bp=kernel(s-DARC)
    kp=(1-KSMALL)/R*(aa-bb);kpp=(1-KSMALL)/R*(ap-bp)
    k=v[:,0];inv=KSMALL/k
    return np.stack([np.stack([v[:,1],v[:,2],k-1-v[:,1]],axis=-1),
        np.stack([v[:,1]-w[:,1],v[:,2]-w[:,2],k-w[:,0]-v[:,1]+w[:,1]],axis=-1),
        np.stack([inv,-inv*kp/k,inv*(2*(kp/k)**2-kpp/k)],axis=-1)],axis=0)


def all_features(phi,order):
    s=phi-PI*np.floor(phi/PI+.5);x=abs(s)
    keys=np.unique(np.r_[0.,PI/2,x,DARC-EPS,DARC+EPS,DARC-.08,DARC+.08])
    nodes,weights=rule(order);half=np.diff(keys)/2
    args=((keys[:-1]+keys[1:])[:,None]/2+half[:,None]*nodes).ravel()
    value=feature_values(args,order)[:,:,0]
    integrals=[]
    for trig in (np.cos,np.sin):
        pieces=(value*trig(args)[None,:]).reshape(3,len(half),len(nodes))@weights*half[None,:]
        integrals.append(np.c_[np.zeros(3),np.cumsum(pieces,axis=1)])
    k=np.searchsorted(keys,x);I=integrals[0][:,k];J=integrals[1][:,k]-integrals[1][:,-1,None]
    # Even pi-periodic h: D h=(1+partial_u^2)^-1 h has these two primitives.
    H=np.sin(x)*I-np.cos(x)*J
    Hp=np.sign(s)*(np.cos(x)*I+np.sin(x)*J)
    return np.concatenate([feature_values(phi,order),H[:,:,None],Hp[:,:,None]],axis=2)


def radial_integrals(t,j,order):
    J=np.zeros_like(t);I=np.zeros_like(t);nodes,weights=rule(order)
    cut=np.unique(np.r_[SPLITS,.02,.06,1.32,1.38]) if j<0 else SPLITS
    for l,h in zip(cut[:-1],cut[1:]):
        end=np.clip(t,l,h);pts=(l+end[:,None])/2+(end[:,None]-l)*nodes/2
        p,dp,_,_,_=profile(pts);f,df=radial_control(pts,j)
        J+=(end-l)/2*((f/p**2)@weights);I+=(end-l)/2*((dp*df/p)@weights)
    f,df=radial_control(t,j)
    return J,I,f,df


def shoulder_cut(t):
    r=np.tan((END-t)/2);y=(r/RS)**2
    z=np.clip((y-.18)/.57,0,1)
    eta=smooth(z);ey=30*z**2*(1-z)**2/.57;eyy=60*z*(1-z)*(1-2*z)/.57**2
    rt=-(1+r*r)/2;rtt=r*(1+r*r)/2
    yt=2*r*rt/RS**2;ytt=2*(rt**2+r*rtt)/RS**2
    return eta,ey*yt,eyy*yt**2+ey*ytt


def cutoff_extension(t,traces):
    a,b,c=traces;s=t-SEAM
    # Preserve exact spherical radial solutions, including the true p(t).
    phi=a*np.cos(s)+b*np.sin(s)+(c+a)*s*s/2
    dphi=-a*np.sin(s)+b*np.cos(s)+(c+a)*s
    ddphi=-a*np.cos(s)-b*np.sin(s)+(c+a)
    v,vt,vtt=shoulder_cut(t)
    return v*phi,vt*phi+v*dphi,vtt*phi+2*vt*dphi+v*ddphi


def extra_column(t,feature,j,order):
    # If L=-(J h''+I h)/p, M=-f h'/p^2, N=-f' h/p, all
    # incoming disk traces are matched before the free regular disk is added.
    # The disk potential is U(t) h(u)+V(t) D h(u).  D h and its
    # derivative come from the complete periodic Green integral.
    p,dp,_,_,_=profile(t);outer=t<=SEAM
    rs=np.zeros((5,len(t),3));ang=np.zeros((5,len(feature),3))
    h,hp,hpp,H,Hp=feature.T
    for r,vec in enumerate((h,hp,hpp,H,Hp)):ang[r,:,:]=vec[:,None]
    js,ii,f,ft=radial_integrals(t[outer],j,order)
    rs[0,outer,0]=-ii/p[outer];rs[2,outer,0]=-js/p[outer]
    rs[1,outer,1]=-f/p[outer]**2;rs[0,outer,2]=-ft/p[outer]
    pp,dd,_,_,_=profile(np.array([SEAM]));ps=pp[0];hs=dd[0]
    js,ii,f,ft=(q[0] for q in radial_integrals(np.array([SEAM]),j,order))
    h0=-ps*js;d0=ps*(js-ii)+hs*f
    htr=(h0,hs*h0/ps-f/ps,-ft/ps-h0)
    dtr=(d0,hs*d0/ps,-d0)
    # All five scalar lifts vanish identically near the pole. Independently
    # variable y^(k/2)(y-1)^3 P_k(y) disk tensors still reach the genuine pole.
    ids=np.flatnonzero((~outer)&(p>0)&(np.tan((END-t)/2)**2/RS**2>.18))
    u,ut,utt=cutoff_extension(t[ids],htr);v,vt,vtt=cutoff_extension(t[ids],dtr)
    pi=p[ids];di=dp[ids]
    rs[0,ids,0]=u+di*ut/pi+v/pi**2
    rs[2,ids,0]=u/pi**2
    rs[3,ids,0]=v+di*vt/pi-v/pi**2
    rs[1,ids,1]=(ut-di*u/pi)/pi
    rs[4,ids,1]=(vt-di*v/pi)/pi
    rs[0,ids,2]=utt+u;rs[3,ids,2]=vtt+v
    return rs,ang


def identities(level):
    kk,nr,ns=map(int,level)
    ids=[(k,kind,j) for k in range(0,kk+1,2) for kind,num in (('a',nr),('s',ns)) for j in range(num)]
    return ids+[(family,'g',j) for family in range(3) for j in range(nr)]+[(0,'g',-1),(0,'g',-2)]


class Model:
    def __init__(self,t,u,ids,order):
        self.t=np.array(t);self.u=np.array(u);self.ids=ids
        self.base,self.K=lift(self.t,fast_waist(self.u,order))
        feat=all_features(self.u,order)
        self.rows=[];self.phase=[];self.start=[];self.owner=[];outer=self.t<=SEAM
        for q,(k,kind,j) in enumerate(ids):
            self.start.append(len(self.owner))
            if kind=='g':
                rr,aa=extra_column(self.t,feat[k],j,order)
                self.rows.extend(rr);self.phase.extend(aa);self.owner.extend([q]*len(rr))
                continue
            a=np.zeros((len(t),3))
            if kind=='a':
                a[outer]=annulus(self.t[outer],k,j,order)
                end=annulus(np.array([SEAM]),k,j,order)[0]
                a[~outer]=disk_column(self.t[~outer],k,end,None)
            else:
                a[~outer]=disk_column(self.t[~outer],k,None,j)
            self.rows.append(a)
            self.phase.append(np.stack([np.cos(k*self.u),np.sin(k*self.u),np.cos(k*self.u)],axis=1))
            self.owner.append(q)
        self.rows=np.array(self.rows);self.phase=np.array(self.phase)

    def field(self,c):
        return self.base+np.einsum('j,jta,jua->tua',c[self.owner],self.rows,self.phase,optimize=True)

    def gram_jac(self,c):
        b=self.field(c);l,m,n=b.transpose(2,0,1)
        return l*n-m*m-self.K[:,None],b,np.stack((n,-2*m,l),axis=-1)

    def dense_jac(self,cof):
        return np.add.reduceat(np.einsum('tua,jta,jua->tuj',cof,self.rows,self.phase,optimize=True),self.start,axis=2)


def solve(M,x,steps,budget):
    # Piecewise active curvature residual uses the spectral radius of the actual
    # symmetric 2x2 second form. It leaves the fixed material unchanged.
    def vals(x,jac):
        ga,b,co=M.gram_jac(x)
        l,m,n=b.transpose(2,0,1)
        h=(l+n)/2;v=(l-n)/2;d=np.sqrt(v*v+m*m+1.e-24)
        worst=abs(h)+d
        active=worst>budget
        cf=np.stack((.5*(np.sign(h)+v/d),m/d,.5*(np.sign(h)-v/d)),axis=-1)
        if jac:
            return np.concatenate([M.dense_jac(co).reshape(-1,len(x)),(.28*M.dense_jac(cf)*active[...,None]).reshape(-1,len(x))])
        return np.r_[ga.ravel(),(.28*np.maximum(worst-budget,0)).ravel()]
    q=least_squares(lambda y:vals(y,False),x,jac=lambda y:vals(y,True),x_scale='jac',
                    max_nfev=steps,ftol=2.e-10,xtol=2.e-10,gtol=2.e-10)
    return q.x,dict(nfev=q.nfev,njev=q.njev,optimality=float(q.optimality),cost=float(q.cost))


def diagnostics(M,c):
    ga,b,_=M.gram_jac(c);l,m,n=b.transpose(2,0,1)
    peak=abs((l+n)/2)+np.sqrt(((l-n)/2)**2+m*m)
    zones={'early':M.t<=.5,'negative_turn':(M.t>.5)&(M.t<.66),'outer':(M.t>=.66)&(M.t<SEAM),
           'sphere':M.t>=SEAM}
    return dict(Gauss_max=float(abs(ga).max()),Gauss_RMS=float(np.sqrt(np.mean(ga**2))),
                prescribed_form_principal_peak=float(peak.max()),zones={k:float(abs(ga[v]).max()) for k,v in zones.items() if np.any(v)})


def positions(ids,c,nlat,nphi,quad):
    # Three nearby independent angular developments give a physical angular derivative.
    # Meridian positions, their frames and the signed cap-to-pole closure are retained.
    from scipy.interpolate import CubicSpline
    from scipy.spatial.distance import pdist,cdist
    
    if nphi%4:raise ValueError('a marked quarter-turn must be exactly indexed')
    marked=nphi
    regular=np.arange(marked)*2*PI/marked
    outer_edge=[.75,.80,.85,.90,.925,.95,.975,.99,.998]
    extras=[c+a*EPS for c in (DARC,PI-DARC,PI+DARC,2*PI-DARC)
            for a in np.r_[-2.,-np.array(outer_edge),0.,outer_edge,2.]]
    base=np.r_[regular,extras]
    nphi=len(base)
    du=np.r_[np.full(marked,1.e-4),np.full(len(extras),1.e-7)]
    phi=np.r_[base,base+du,base-du,base+2*du,base-2*du]
    xg,wg=rule(12)
    def integral(a,b):
        sign=1 if b>=a else -1
        l,h=sorted([a,b]);cut=[l,h]
        for k in range(-2,4):
            for d in (DARC,-DARC):
                for off in (-EPS,0.,EPS):
                    x=k*PI+d+off
                    if l<x<h:cut.append(x)
        ans=np.zeros(2)
        for v,w in zip(sorted(cut)[:-1],sorted(cut)[1:]):
            u=(v+w)/2+(w-v)*xg/2
            turn=waist(u,quad)[:,3]
            ans+=(w-v)/2*wg@np.stack([-np.sin(turn),np.cos(turn)],axis=1)
        return sign*ans
    # Build positions in angular order; using the true arclength source rather
    # than Fourier reconstructing it preserves the smoothed arc lengths.
    target=np.unique(np.r_[0.,PI,phi])
    path=np.zeros((len(target),2))
    for i in range(1,len(target)):
        path[i]=path[i-1]+integral(target[i-1],target[i])
    at0=path[np.searchsorted(target,0.)];ath=path[np.searchsorted(target,PI)]
    coordinates=path[np.searchsorted(target,phi)]-(at0+ath)/2
    w=waist(phi,quad);ang=w[:,3]
    T=np.stack([-np.sin(ang),np.cos(ang),0*ang],axis=1)
    E=np.stack([0*ang,0*ang,1+0*ang],axis=1)
    N=np.stack([-np.cos(ang),-np.sin(ang),0*ang],axis=1)
    Y=np.column_stack([coordinates,0*ang+HALF])
    frame=np.stack([T,E,N,Y],axis=2)
    t=np.unique(np.r_[np.linspace(0,END,nlat+1),SPLITS])
    inter=np.empty(len(t)*2-1);inter[::2]=t;inter[1::2]=(t[:-1]+t[1:])/2
    fields=Model(inter,phi,ids,quad).field(c)
    def deriv(fr,j):
        m,n=fields[j,:,1,None],fields[j,:,2,None]
        return np.stack([m*fr[:,:,2],n*fr[:,:,2],-m*fr[:,:,0]-n*fr[:,:,1],fr[:,:,1]],axis=2)
    y=[frame[:,:,3].copy()];normal=[frame[:nphi,:,2].copy()]
    for j,h in enumerate(np.diff(t)):
        i=2*j;k1=deriv(frame,i);k2=deriv(frame+h*k1/2,i+1)
        k3=deriv(frame+h*k2/2,i+1);k4=deriv(frame+h*k3,i+2)
        frame=frame+h*(k1+2*k2+2*k3+k4)/6
        y.append(frame[:,:,3].copy());normal.append(frame[:nphi,:,2].copy())
    y=np.array(y);normal=np.array(normal);xyz=y[:,:nphi]
    cs=CubicSpline(t,xyz,axis=0);ds=cs(t,1);dss=cs(t,2)
    p=profile(t)[0];keep=p>1.e-5
    A,B,C,D=[y[:,j*nphi:(j+1)*nphi] for j in (1,2,3,4)]
    step=du[None,:,None]
    dq=(8*(A-B)-C+D)/(12*step)
    dqq=(-C+16*A-30*xyz+16*B-D)/(12*step**2)
    dsq=CubicSpline(t,dq,axis=0)(t,1)
    P=p[keep,None,None];da=dq[keep]/P
    tang=np.cross(ds[keep],da);length=np.linalg.norm(tang,axis=2)
    good=length>1.e-8
    actual_normal=np.divide(tang,length[:,:,None],out=np.zeros_like(tang),where=good[:,:,None])
    d0=(ds[keep]**2).sum(axis=2);d1=(ds[keep]*da).sum(axis=2);d2=(da**2).sum(axis=2)
    err=[abs(d0-1),abs(d1),abs(d2-1)]
    nrow=np.linalg.norm(normal[keep],axis=2)
    agree=np.divide((actual_normal*normal[keep]).sum(axis=2),nrow,out=np.zeros_like(length),where=nrow>1.e-12)
    H0=(dss[keep]*actual_normal).sum(axis=2);H1=(dsq[keep]*actual_normal/P).sum(axis=2)
    H2=(dqq[keep]*actual_normal/P**2).sum(axis=2);den=length**2
    mean=(H0*d2-2*H1*d1+H2*d0)[good]/(2*den[good])
    kg=(H0*H2-H1**2)[good]/den[good]
    curvature=abs(mean)+np.sqrt(np.maximum(0,mean**2-kg))
    # Registered labels for the quarter-phase test are on the uniform subset.
    short=np.arange(0,len(t),max(1,len(t)//20));photo=xyz[short,:marked]
    flip=np.array([1,1,-1])
    cloud0=np.vstack((photo.reshape(-1,3),(photo*flip).reshape(-1,3)))
    moved=np.roll(photo,-marked//4,axis=1)
    cloud1=np.vstack((moved.reshape(-1,3),(moved*flip).reshape(-1,3)))
    diameter=0.;change=0.
    for start in range(0,len(cloud0),80):
        sl=slice(start,min(start+80,len(cloud0)))
        d=cdist(cloud0[sl],cloud0)
        diameter=max(diameter,float(d.max()))
        change=max(change,float(np.max(abs(d-cdist(cloud1[sl],cloud1)))))
    # True numerical position normals. Do not borrow the transported frame
    # normal where the prescribed second form has not solved Gauss.
    ranks=np.flatnonzero(keep[short]);olds=short[ranks]
    rid=np.searchsorted(np.flatnonzero(keep),olds);mg=good[rid]
    positive=xyz[olds][mg];norm1=actual_normal[rid][mg]
    points=np.vstack((positive,positive*flip));normals=np.vstack((norm1,norm1*flip))
    radius=np.inf
    for start in range(0,len(points),80):
        sl=slice(start,min(start+80,len(points)))
        dr=points[None,:,:]-points[sl,None,:];d2flat=np.einsum('ijk,ijk->ij',dr,dr)
        dots=abs(np.einsum('bji,bi->bj',dr,normals[sl]))
        mask=(d2flat>1.e-14)&(dots>1.e-13)
        if np.any(mask):radius=min(radius,float(np.min(d2flat[mask]/(2*dots[mask]))))
    gram=[float(v.max()) for v in err]
    physical=dict(relative_Gram_max=gram,pole_position_spread=float(pdist(xyz[-1]).max()),
        pole_transported_normal_spread=float(pdist(normal[-1]).max()),sampled_diameter=diameter,
        sampled_position_normal_tangent_ball_radius=radius if np.isfinite(radius) else None,
        independent_position_principal_peak=float(curvature.max()) if len(curvature) else None,
        transported_vs_position_normal_min_signed_dot=float(agree[good].min()) if np.any(good) else None,
        sampled_normal_excluded_polar_latitudes=int(np.count_nonzero(~keep)),
        sampled_normal_excluded_degenerate_nodes=int(np.count_nonzero(~good)),
        audited_extra_true_shoulder_longitudes=len(extras),
        sampled_marked_pair_distance_lower=change/2,
        sampled_marked_lower_over_sampled_diameter=change/(2*diameter),
        frame_orthogonality_error=float(np.max(abs(frame[:,:,:3].transpose(0,2,1)@frame[:,:,:3]-np.eye(3)))),
        waist_quarter_arclength=PI/2,base_sliding_image_equal=True,marked_graft_installed=False)
    return physical,dict(material_t=t,material_phi=base,developed_positions=xyz,transported_normals=normal,regular_radial_rows=np.flatnonzero(keep),position_normals=actual_normal,position_normal_valid=good)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--config',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    cfg=json.loads(o.config.read_text());o.out.mkdir(exist_ok=True,parents=True)
    clock=time.perf_counter_ns();excluded=0
    source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    doc=dict(source_sha256=source,configuration_sha256=hashlib.sha256(o.config.read_bytes()).hexdigest(),
       material=dict(waist_radius=R,small_kappa=KSMALL,kernel_epsilon=EPS,belt_halfwidth=HALF,
                     cap_breaks=SPLITS.tolist(),theta_seam=THETA,actual_pole_arclength=END),
       scope='Single state on one frozen metric; full analytic Codazzi lift, numerical Gauss, sampled positions, open marks and global tube.',
       levels=[],status='started')
    def save():
        nonlocal excluded
        a=time.perf_counter_ns();doc['exclusive_science_ns']=a-clock-excluded
        path=o.out/'summary.tmp';path.write_text(json.dumps(doc,allow_nan=False,separators=(',',':'))+'\n')
        path.replace(o.out/'summary.json');excluded+=time.perf_counter_ns()-a
    coeff={}
    try:
        a=np.array([radial_integrals(np.array([SEAM]),j,56)[:2] for j in (-1,-2)],float)[:,:,0].T
        v=np.linalg.solve(a,np.ones(2))
        doc['actual_nonfourier_seam_transfer']=dict(J_I_matrix=a.tolist(),coefficients_for_both_one=v.tolist(),
                  zero_J_I_residual=float(np.max(abs(a@v-1))),
                  description='The two compact beta variations can cancel the original nonspectral lift on the full true disk. This is not an all-shoulder solution.')
        save()
        for i,ac in enumerate(cfg['levels']):
            ids=identities(ac['basis']);c=np.array([coeff.get(j,0.) for j in ids])
            row=dict(basis=ac['basis'],unknowns=len(ids),status='started');doc['levels'].append(row);save()
            u=angles(ac['nphi'],.23);t=radial_grid(ac['nt'],.39);q=ac['quad']
            train=Model(t,u,ids,q);row['incoming']=diagnostics(train,c)
            if ac['iterations']:
                c,row['fit']=solve(train,c,ac['iterations'],cfg['curvature_budget'])
            coeff=dict(zip(ids,map(float,c)));row['coefficients']=c.tolist()
            row['train']=diagnostics(train,c)
            off=Model(radial_grid(2*ac['nt'],.68),angles(2*ac['nphi'],.73),ids,q+8)
            row['independent']=diagnostics(off,c);save()
            row['position'],fields=positions(ids,c,ac['develop_nt'],ac['develop_nphi'],q+6)
            dest=o.out/('static-state-'+str(i)+'.npz');a=time.perf_counter_ns()
            np.savez_compressed(dest,source_sha256=np.array(source),coefficients=c,
                   identities=np.array([str(v) for v in ids]),**fields)
            row['state']=dict(name=dest.name,bytes=dest.stat().st_size,sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
            excluded+=time.perf_counter_ns()-a;row['status']='complete';save()
            print('ACTUAL_STATIC_STADIUM',json.dumps({k:row[k] for k in ('basis','independent','position','state')}),flush=True)
        doc['status']='complete'
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc())
        print('ACTUAL_STATIC_STADIUM_ERROR',doc['traceback'],flush=True)
    finally:
        save();print('STATIC_STADIUM_RECEIPT',doc['status'],doc['exclusive_science_ns'],flush=True)
    if doc['status']!='complete':raise SystemExit(1)

if __name__=='__main__':
    main()
