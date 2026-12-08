"""Complete smooth sliding U sphere, its physical Cartesian two-jets and a closed material shear clock."""
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
B=1.10;DEL=.04;RC=.55;DC=.04;LMAX=3.10;LEG=.55
LB=np.pi*B/2+DEL;LC=np.pi*RC/2+DC/2;L=2*LB+2*LEG+LMAX
def smooth(x):
    u=np.clip(x,0,1);return u**3*(10+u*(-15+6*u))
def dsmooth(x):
    u=np.clip(x,0,1);return 30*u*u*(1-u)**2
def jsmooth(x):
    u=np.clip(x,0,1);return u**4*(2.5+u*(-3+u))+np.maximum(0,x-1)
def quadturn(x):
    x=np.asarray(x);v=np.clip(x,0,LB);mid=DEL*jsmooth(v/DEL)/B
    return np.where(v<=LB/2,mid,np.pi/2-DEL*jsmooth((LB-v)/DEL)/B)
def capturn(q):return DC*jsmooth(np.asarray(q)/DC)/RC
def table(fun,length):
    u=np.linspace(0,length,2049);x=fun(u);return CubicSpline(u,np.stack([np.cos(x),np.sin(x),x],-1)).antiderivative()
BQ=table(quadturn,LB);CQ=table(capturn,LC);D=BQ(LB)[0];b=CQ(LC)[1];H=CQ(LC)[0]
def init(t):return LEG+.5*(1-t)*LMAX,t*LMAX
def trn(s,t):
    a,h=init(t);x=s-a;y=x-LB-h
    A=quadturn(x)+quadturn(y)
    ka=(smooth(x/DEL)*smooth((LB-x)/DEL)+smooth(y/DEL)*smooth((LB-y)/DEL))/B
    def kp(v):return (dsmooth(v/DEL)*smooth((LB-v)/DEL)-smooth(v/DEL)*dsmooth((LB-v)/DEL))/(B*DEL)
    ap=(BQ(np.clip(x,0,LB))[...,2]+np.maximum(0,x-LB)*np.pi/2+BQ(np.clip(y,0,LB))[...,2]+np.maximum(0,y-LB)*np.pi/2)
    return A,ka,kp(x)+kp(y),ap
def center(s,t):
    a,h=init(t);x=s-a;y=x-LB-h
    v=BQ(np.clip(x,0,LB));w=BQ(np.clip(y,0,LB));z=np.zeros_like(s)
    cx=-D-h/2+v[...,1]+np.clip(x-LB,0,h)+w[...,0]
    cz=D+a-np.clip(s,0,a)-v[...,0]+w[...,1]+np.maximum(0,y-LB)
    return np.stack([cx,z,cz],-1)
def rim(t,side):
    a,h=init(t);return np.array([side*(D+h/2),0.,D+a])
def mul(a,v):return a[...,None]*v
def jet(s,u,t,alpha=0.):
    s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float));sh=s.shape
    ss=s.ravel();uu=u.ravel();S=np.clip(ss,0,L);a0,k0,p0,i0=trn(S,0);at,kt,pt,it=trn(S,t)
    # This orientation-preserving circle map integrates a periodic sin(u) material field.
    dd=-alpha/b*(i0-it);dp=-alpha/b*(a0-at);dpp=-alpha/b*(k0-kt)
    z=np.exp(dd);su=np.sin(uu/2);cu=np.cos(uu/2);den=cu*cu+z*z*su*su
    U=2*np.arctan2(z*su,cu);si=np.sin(U);co=np.cos(U);us=si*dp;ua=z/den
    uss=si*(dpp+co*dp*dp);usa=co*dp*ua;uaa=-(z*z-1)*su*cu/den*ua
    A0,k0,p0,_=trn(S,0.);target=S-b*co*A0;v=S.copy()
    # Monotone bracketed Newton: s-b*cos(U)*turn has derivative at least 1-b/B.
    lo=np.zeros_like(S);hi=np.full_like(S,L)
    for _ in range(12):
        ar,kr,_,_=trn(v,t);res=v-b*co*ar-target
        lo=np.where(res<0,v,lo);hi=np.where(res>0,v,hi)
        vn=v-res/(1-b*co*kr);v=np.where((vn>=lo)&(vn<=hi),vn,(lo+hi)/2)
    ar,kr,pr,_=trn(v,t);ang=ar-np.pi/2;ca=np.cos(ang);sa=np.sin(ang);zz=np.zeros_like(v)
    T=np.stack([ca,zz,sa],-1);N=np.stack([-sa,zz,ca],-1);E=np.array([0.,1.,0.])
    nu=mul(co,N)+mul(si,E);eu=-mul(si,N)+mul(co,E);X=center(v,t)+b*nu
    m=1-b*co*kr;m0=1-b*co*k0;e=si*(A0-ar);vs=m0/m;vu=b*e/m
    vss=b*co*(pr*vs**2-p0)/m;vsu=b*(co*pr*vs*vu-si*kr*vs+si*k0)/m
    vuu=b*(co*pr*vu**2-2*si*kr*vu+co*(A0-ar))/m
    V=mul(m,T);U0=b*eu;VV=-mul(b*co*pr,T)+mul(m*kr,N);VU=mul(b*kr*si,T);U2=-b*nu
    PS=mul(vs,V);PU=mul(vu,V)+U0;PSS=mul(vss,V)+mul(vs*vs,VV)
    PSU=mul(vsu,V)+mul(vs*vu,VV)+mul(vs,VU);PUU=mul(vuu,V)+mul(vu*vu,VV)+2*mul(vu,VU)+U2
    W=np.stack([X,PS+mul(us,PU),mul(ua,PU),PSS+2*mul(us,PSU)+mul(us*us,PUU)+mul(uss,PU),mul(ua,PSU)+mul(us*ua,PUU)+mul(usa,PU),mul(ua*ua,PUU)+mul(uaa,PU)],1)
    for side,ix in ((-1,ss<0),(1,ss>L)):
        if not np.any(ix):continue
        q=-ss[ix] if side<0 else ss[ix]-L;ph=capturn(q);ph1=smooth(q/DC)/RC;zw=CQ(q);f=b-zw[:,1];ac=np.cos(ph);sn=np.sin(ph)
        A=np.array([0.,0.,1.]);nn=np.array([-side,0.,0.])
        n=mul(np.cos(uu[ix]),nn)+mul(np.sin(uu[ix]),E);ee=-mul(np.sin(uu[ix]),nn)+mul(np.cos(uu[ix]),E)
        W[ix]=np.stack([rim(t,side)+mul(zw[:,0],A)+mul(f,n),side*(mul(ac,A)-mul(sn,n)),mul(f,ee),-mul(ph1,mul(sn,A)+mul(ac,n)),-side*mul(sn,ee),-mul(f,n)],1)
    return W.reshape(sh+(6,3))
def marks(t):return np.stack([rim(t,side)+[0,0,H] for side in (-1,1)])
