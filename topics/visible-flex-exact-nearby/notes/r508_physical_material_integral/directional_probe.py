"""Floating observation on the physical scalar, using its analytic radial jets."""
import sys
import json
import numpy as np
from pathlib import Path
folder=Path(sys.argv[1])
from r508_material_scalar import Scalar
Z=Scalar(folder/'meta.json',folder/'jets.bin')
rows=np.array(json.load(open(folder/sys.argv[3])))
tau,w,u,k,k1,k2=rows.T
a0=.43; N=int(sys.argv[2]); thperiod=2*np.pi/3
theta=thperiod*np.arange(N)/N
x=3*theta
y=np.arctan2((1-a0*a0)*np.sin(x),(1+a0*a0)*np.cos(x)-2*a0)
n=np.arange(Z.jets.shape[1]); co=np.cos(n[:,None]*y); si=np.sin(n[:,None]*y)
J=3*(1+a0*a0+2*a0*np.cos(y))/(1-a0*a0)
JJ=-6*a0*np.sin(y)*J/(1-a0*a0)
JJJ=-6*a0*(np.cos(y)*J**2+np.sin(y)*JJ)/(1-a0*a0)
b1=-n[:,None]*si;b2=-(n*n)[:,None]*co;b3=(n**3)[:,None]*si
angular=np.stack((co,b1*J,b2*J**2+b1*JJ,b3*J**3+3*b2*J*JJ+b1*JJJ))
Ntime=len(tau)
speeds=np.zeros((Ntime,N)); densities=np.zeros_like(speeds);rootData={}
# v'' correction in the material clock, along with its two primitives.
width=6-5.05
bub=[np.r_[0,0,0,1,-3,3,-1],np.r_[0,0,0,-1,5,-9,7,-2]]
coef=np.stack((Z.ca.c,Z.cb.c))
def vfields(i,t):
    h=Z.times[i+1]-Z.times[i]; xx=(t-Z.times[i])/h
    if i!=vfields.last:
        vfields.powers=np.stack([q.c for q in Z.data(i)[3]]);vfields.last=i
    C=vfields.powers; j=np.arange(6)
    pow=xx**j;V=Z.v.c[i]+h*xx*Z.p.c[i]+(h*xx)**2*((pow/((j+1)*(j+2)))@C)
    P=Z.p.c[i]+h*xx*((pow/(j+1))@C);Q=pow@C
    if t>5.05:
        s=min(1.,(t-5.05)/width)
        for c,d in zip(coef,bub):
            m=np.arange(len(d));f=np.sum(d*s**m)
            integ=width*np.sum(d*s**(m+1)/(m+1))
            second=width**2*np.sum(d*s**(m+2)/((m+1)*(m+2)))
            V+=c*(second+max(t-6.,0.)*integ);P+=c*integ;Q+=c*f
    return V,P,Q
vfields.last=-1
for it,t in enumerate(tau):
    i=np.searchsorted(Z.times,t,side='right')-1
    vhat,phat,qhat=vfields(i,t)
    v,a,aa,aaa= np.einsum('den,e->dn',angular,vhat,optimize=True)
    p,b,bb=np.einsum('den,e->dn',angular[:3],phat,optimize=True)
    q=qhat@co
    W0=w[it]; U=u[it]; K=k[it]; K1=k1[it]; K2=k2[it]; iw=1/W0**2
    E=p*p+a*a;Et=2*(p*q+a*b);Ea=2*(p*b+a*aa)
    W=2*v-iw*E
    Wt=2*p-iw*(Et-2*U*E);Wa=2*a-iw*Ea
    C=iw*(aa+U*p)-1;M=iw*(b-U*a);A=iw*(q-U*p)-1
    Ct=iw*(bb-K*p+U*q)-2*U*(C+1)
    Ca=iw*(aaa+U*b);Ma=iw*(bb-U*aa)
    c=-M/C;ca=-(Ma+c*Ca)/C
    Q=-W0*C/np.sqrt(W);z=np.sqrt(max(0.,-K))
    Qla=Ca/C-.5*Wa/W;Qlt=U+Ct/C-.5*Wt/W
    speeds[it]=c-z/Q
    if it in (0,len(tau)-1):
        ep=1 if it==0 else -1
        kap=-ep*K1; kapT=-K2/2
        ga=-U-(Wt+c*Wa)/W
        d0=Q/(32*np.sqrt(kap))
        d1=d0*(ep*(Qlt+4*ga)+1.5*kapT/kap+ep*(c*Qla+ca))
        rootData[ep]=(d0,d1,Q,W)
        continue
    r=Q/z
    ba=-.5*Wa/W;bt=.25*K1/K-.5*U-.5*Wt/W
    bc=bt+c*ba
    F=A*C-M*M-K*iw*W
    V=2*K*iw/W**1.5+3*F/W**2.5
    # Physical clock potential does not enter the density evolution.
    densities[it]=.5*(r*bc**2-((Wa/W)**2)/(4*r)-W0**3*W*V/z)
# Fast periodic cubic interpolation. The equally spaced arguments are material theta.
def ip(arr,pos):
    step=thperiod/N; u=pos/step; i=np.floor(u).astype(int);r=u-i
    a=arr[(i-1)%N];b=arr[i%N];c=arr[(i+1)%N];d=arr[(i+2)%N]
    return b+.5*r*(c-a+r*(2*a-5*b+4*c-d+r*(3*(b-c)+d-a)))

K=3*np.fft.fftfreq(N)*N
def der(a):
    return np.fft.ifft(1j*K*np.fft.fft(a,axis=-1),axis=-1).real
mid=np.searchsorted(tau,(tau[-1]+tau[0])/2)
amode=N//3
def trim(v):
    vec=np.fft.fft(v);vec[np.abs(K)>3*amode]=0
    return np.fft.ifft(vec).real
def middle(ep):
    inds=(np.arange(0,mid+1) if ep==1 else np.arange(len(tau)-1,mid-1,-1))
    start=inds[0];ts=abs(tau[inds]-tau[start]); sy=np.sqrt(ts)
    V=ep*speeds[inds]
    d0,d1move,Q,W=rootData[ep]
    d0v=der(d0*V[0]);d1=d1move-d0v
    f0=-2*d0/3; f1=2*(der(V[0]*f0)-d1)
    B=np.zeros(N); src=np.empty((len(inds),N))
    for j in range(1,len(inds)):
        t=ts[j]
        src[j]=2*((t**2.5*densities[inds[j]]-d0-t*d1)/t**2-der((V[j]-V[0])*f0)/t-der(V[j]*f1))
    keep=np.flatnonzero((ts>.00025)&(ts<.0008))
    if len(keep)<4:keep=np.flatnonzero(ts>.00025)[:5]
    small=np.flatnonzero(ts<=.00025)
    poly=np.polynomial.polynomial.polyfit(sy[keep]/sy[keep[0]],src[keep],3)
    src[small]=np.polynomial.polynomial.polyval(sy[small]/sy[keep[0]],poly).T
    # Angular Fourier trial uses ordinary advective flux with de-aliasing.
    def rhs(B,A,v):
        return trim(A-der(v*B))
    for i in range(len(inds)-1):
        dy=sy[i+1]-sy[i]
        l=2*sy[i]*V[i];r=2*sy[i+1]*V[i+1];v=.5*(l+r)
        z=.5*(src[i]+src[i+1]);a=rhs(B,src[i],l)
        b=rhs(B+.5*dy*a,z,v);c=rhs(B+.5*dy*b,z,v)
        e=rhs(B+dy*c,src[i+1],r)
        B+=dy/6*(a+2*b+2*c+e)
    h=sy[-1]
    return B+f0/h**3+f1/h
A=middle(1)+middle(-1)
# For Fourier projection, the Jacobian disappeared. Propagate only the one
# joining circle to the H_N endpoint, with no Jacobian equation here.
def plusfeet(left,right):
    width=tau[-1]-tau[0]
    y=np.arccos(np.clip(1-2*(tau-tau[0])/width,-1,1))
    weights=.5*width*np.sin(y)
    f=theta.copy()
    for i in range(left,right):
        dt=y[i+1]-y[i];l=speeds[i]*weights[i];r=speeds[i+1]*weights[i+1];c=(l+r)/2
        a=ip(l,f);b=ip(c,f+.5*dt*a);d=ip(c,f+.5*dt*b);e=ip(r,f+dt*d)
        f+=dt*(a+2*b+2*d+e)/6
    return f
hcoeff=np.array(json.load(open(sys.argv[4]))['phase']['physicalOutputLabel'])
modes=3*np.arange(1,len(hcoeff)+1)
def H(y):return y+hcoeff@np.sin(modes[:,None]*y)
def Hp(y):return 1+(modes*hcoeff)@np.cos(modes[:,None]*y)
S=(1114-3*np.sqrt(3))/1693*np.pi/3
xi=H(plusfeet(mid,len(tau)-1))+S
hsraw=H(plusfeet(0,len(tau)-1))+S
rv=(-np.arange(N))%N;hs=theta+((hsraw-theta)-(hsraw-theta)[rv])/2;hps=1+der(hs-theta)
def face(ep,hp):
    _,_,Q,W=rootData[ep]
    # C_e d xi as a density in material theta.
    return der(-.5*np.log(W)-5/36*np.log(hp/Q))
Kj=3*np.arange(N//3)
b=np.exp(-1j*Kj[:,None]*xi)@A/N
cn=np.exp(-1j*Kj[:,None]*H(theta))@face(-1,Hp(theta))/N
cs=np.exp(-1j*Kj[:,None]*hs)@face(1,hps)/N
z=b+.5*(cn*np.exp(-1j*Kj*S)-cs)
a=(z+np.exp(-2j*Kj*S)*z.conj())/3
g=np.zeros_like(a);g[1:]=a[1:]/(1-np.exp(-2j*Kj[1:]*S))
price={'angles':N,'radialNodes':len(tau),'materialMean':float(A.mean()),'materialRange':[float(A.min()),float(A.max())],'physicalFootDefect':float(np.max(abs(hsraw-hs))),'initialSignedB':float(a[0].real/(2*np.pi))}
for name,col in [('b',b),('z',z),('a',a),('g',g)]:
    price[name]=[[float(value.real),float(value.imag)] for value in col[:33]]
print(json.dumps(price,indent=2))
