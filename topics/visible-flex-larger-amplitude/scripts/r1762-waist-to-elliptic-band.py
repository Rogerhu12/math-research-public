"""Cauchy propagation from a continuum of dihedral waists on the fixed R1600 metric.
Run HIGHER_POWER 0..5 separately. Half-turn q period. N=T cross U is outward.
"""
import numpy as np, os, hashlib
from math import pi
from scipy.integrate import solve_ivp
case=int(os.environ['HIGHER_POWER'])
B=.5704;L=.2415;eps=.332
from numpy.polynomial import Polynomial
u=Polynomial([0.,1.])
poly=B*u**3*sum(p*m*(u*u)**i*(1-u*u)**(4-i) for i,(p,m) in enumerate(zip([1.4375,.546,.502,.565,1.],[1,4,6,4,1])))
def pq(x):
    s=np.tanh(x)
    p=poly(s)
    return p,.5*poly.deriv()(s)*(1-s*s)-p*p
def ode(x,y):
    U,lr,lh,z=y
    p,Q=pq(x);return [-Q-U*U,-U,-2*p,L*np.exp(2*lr)]
ref=solve_ivp(ode,[0.,19.],[0.]*4,method="DOP853",atol=7e-15,rtol=6e-14,max_step=.022,dense_output=True).sol
c=1.5*eps
def radial(x):
    u,lr,lh,z=ref(x)
    r=np.exp(lr);h=np.exp(lh);a=r*h
    p,Q=pq(x)
    ux=-Q-u*u;px=2*(Q+p*p)
    rx=-u*r;rxx=(Q+2*u*u)*r
    ax=-a*(u+2*p);axx=a*((u+2*p)**2-ux-2*px)
    b=h*(u+p*.5)/L;bx=-h*u*(u+2*p)/L
    bxx=-2*p*bx-h/L*(ux*(u+2*p)+u*(ux+2*px))
    return np.array([r,rx,rxx,a*eps,ax*eps,axx*eps,b*eps,bx*eps,bxx*eps,L*r*r,-2*L*r*r*u,z])
def mul(a,b):return (a*b).sum(0)
def conj(a):return np.roll(a,-1,axis=0)
def cross(a,b):return conj(a*conj(b)-conj(a)*b)
def data(z):
    r,rx,rxx,a,ax,axx,b,bx,bxx,zx,zxx,_=z
    q0=np.stack([-1.5*S*a,r+0*S,-2*b*S])
    q1=np.stack([rx+ax*C,-.5*ax*S,zx+bx*C])
    qq=np.stack([-r-3*a*C,-1.5*S*a,-4*b*C])
    xq=np.stack([-1.5*S*ax,rx+0*S,-2*bx*S])
    xx=np.stack([rxx+axx*C,-.5*axx*S,zxx+bxx*C])
    A=np.sqrt(mul(q0,q0));T=q0/A
    H=mul(q1,T);D=np.sqrt(mul(q1,q1)-H*H)
    U=(q1-H*T)/D
    N=cross(T,U)
    om=mul(qq,U)/A;al=mul(xq,U)/A
    n=mul(qq,N)/A;be=mul(xq,N)/A
    m=(mul(xq,N)-H*n)/D
    ga=(mul(xx,N)-H*be)/D
    k=(n*ga-m*be)/(A*D)
    return np.stack([A,H,D,om,al,n,m,be,ga,k])
def opening(case,phi):
    y=np.cos(phi);z=np.sin(phi)
    N=1+c*c*S*S
    if case<=2:
        d=[0.,.156,-.098][case]
        return 1+2*c*y*C/N+4*d*z*z*(C*C-S*S)
    if case<5:
        d=[.48,.91][case-3]
        return 1+2*c*(y*C/N+d*z*S/(1+c*c*C*C))
    return 1+2*c*np.cos(2*q-phi)/(1+(c*np.sin(2*q-phi))**2)
def band():
    x=np.arange(0.,4.001,.0025)
    result=[]
    for chunk in np.array_split(x,20):
        w=data(radial(chunk)[:,:,None])
        result.append(np.array([w[-1].min(1),w[-1].max(1),w[5].max(1),w[5].min(1),w[1].max(1)]))
    rows=np.concatenate(result,axis=1)
    z=radial(x);diam=2*np.hypot(z[0]+z[3],z[11]+z[6])
    print("DIAM",x[diam.argmax()],diam.max())
    for k in range(4):
        a=rows[k]
        print("SIGNS",k,x[1:][np.sign(a)[1:]!=np.sign(a)[:-1]].tolist())
    for X in [.01,.25,.5,.75,1.,1.25,1.5,1.75,2.,2.0675,2.1,2.1675,2.2325,2.25,2.5,3.,4.]:
        i=int(round(X*400))
        print("BAND",x[i],*rows[:,i])
    return np.vstack([x,rows,diam])
def take(y,g,stats=False):
    A,H,D,om,al,ns,ms,bs,gs,K=g
    n=y[:,0]+ns;m=y[:,1]+ms
    be=(H*n+D*m)/A
    ga=(K*A*D+m*be)/n
    if stats:
        tr=.5*(n/A+(ga-H*m/A)/D)
        pc=np.abs(tr)+np.sqrt(np.maximum(tr**2-K,0))
        j=pc.argmax(-1)
        return np.stack([pc.max(-1),q[j],n.max(-1),n.min(-1),np.abs(m).max(-1),K[j],np.max(abs(be-bs),axis=1),np.max(abs(ga-gs),axis=1)],1)
    db=be-bs;dg=ga-gs
    flux=np.stack([db,dg],1)
    src=np.stack([al*y[:,1]-om*dg,-al*y[:,0]+om*db],1)
    return np.fft.irfft((np.fft.rfft(flux)*freq+np.fft.rfft(src))*mask,n=M)
def project(y):
    return np.fft.irfft(np.fft.rfft(y)*mask,n=M)
def go():
    phi=(pi/2)*np.array([1/10,1/4,1/2,3/4,9/10,1.])
    rem=np.arange(len(phi))
    y=np.zeros((len(rem),2,M))
    y[:,0]=1+2*c*C/(1+c*c*S*S)-opening(case,phi[:,None])
    y=project(y)
    assert np.max(abs(data(radial(0.))[5]+1+2*c*C/(1+c*c*S*S)))<1.e-12
    step=1/(8*M);end=int(6/step)
    report=np.full((len(rem),10),np.nan)
    hist=[]
    for j in range(0,end+1,120):
        count=min(120,end+1-j)
        geo=data(radial((j+np.arange(-0.,count+.5,.5))*step)[:,:,None])
        for i in range(count):
            z=j+i;x=z*step
            a,b,d=geo[:,2*i],geo[:,2*i+1],geo[:,2*i+2]
            state=take(y,a,True)
            if z%(M//8)==0:
                s=np.full((len(phi),9),np.nan)
                s[rem]=np.column_stack([np.full(len(y),x),state])
                hist.append(s)
            stop=(state[:,0]>3.16)|(state[:,2]>-1.e-5)|(~np.isfinite(state).all(1))|(z==end)
            if stop.any():
                for k in np.nonzero(stop)[0]:
                    report[rem[k]]=[phi[rem[k]],x,*state[k]]
                    print("HIT",case,M,rem[k],*report[rem[k]],flush=True)
                y=y[~stop];rem=rem[~stop]
                if not len(y):return report,np.array(hist)
            k1=take(y,a);k2=take(y+.5*step*k1,b)
            k3=take(y+.5*step*k2,b);k4=take(y+step*k3,d)
            y=y+(step/6)*(k1+2*k2+2*k3+k4)
out={}
for M in (96,192,384):
    q=pi*np.arange(M)/M;C=np.cos(2*q);S=np.sin(2*q)
    freq=2j*np.arange(M//2+1);mask=np.arange(M//2+1)<M//3
    if M==384:out["region"]=band()
    out["events"+str(M)],out["history"+str(M)]=go()
name="cauchy-waist.npz"
np.savez_compressed(name,case=case,**out)
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest())
