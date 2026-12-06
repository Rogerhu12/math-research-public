"""Fixed nonplanar Frenet waist and north Gauss--Codazzi Cauchy development."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

# These binary64 values define the fixed shoulder design at every resolution.
DESIGN = (1.5945742888651968, .2777564574261573, -.008691031916538156,
          .18023353921560714, .12279465815911783, .017365791426299862,
          .21372053546990233, .025038096238052122, 2.4058305109463003,
          .008075603986304004, -3.410146114045695, .08695732714995863)
END = .54
WIDTH = DESIGN[7]

def waist_rates(u,k):
    f,g,j,c,d,b,e=DESIGN[:7]
    h=f*np.cos(2*u)+g*np.cos(6*u)+j*np.cos(10*u)
    hp=-2*f*np.sin(2*u)-6*g*np.sin(6*u)-10*j*np.sin(10*u)
    kap=k*np.exp(c*np.cos(4*u)+d*np.cos(8*u))*(1-b*np.hypot(e,hp))/(1+h*h)
    return kap,h,hp

def make_waist():
    start=np.array([[0.,1.,0.],[-1.,0.,0.],[0.,0.,1.],[0.,0.,0.]]).ravel()
    def integrate(k,end,dense=False):
        def rhs(u,v):
            t,n,b,_=v.reshape(4,3);c,h,_=waist_rates(u,k)
            return np.array([c*n,-c*t+c*h*b,-c*h*n,t]).ravel()
        return solve_ivp(rhs,(0,end),start,method="DOP853",rtol=2e-13,atol=3e-15,
                         max_step=.022,dense_output=dense)
    def scalar(k): return integrate(k,np.pi/2).y[3,-1]
    lo,hi=2.36813,2.36815
    if scalar(lo)*scalar(hi)>=0: raise ArithmeticError("Frenet root bracket")
    k=brentq(scalar,lo,hi,xtol=2e-15)
    curve=integrate(k,2*np.pi,True)
    if not curve.success: raise ArithmeticError(curve.message)
    _,ne,_,end=curve.sol(np.pi/2).reshape(4,3)
    ex=np.array([1.,0.,0.]);ey=np.array([0.,-ne[1],-ne[2]])
    ey/=np.linalg.norm(ey);rot=np.array([ex,ey,np.cross(ex,ey)])
    origin=np.array([end[0],0.,0.])
    def belt(s,q):
        u=np.copy(q)
        for _ in range(12):
            c,h,hp=waist_rates(u,k)
            u-=(u+s*h-q)/(1+s*hp)
        c,h,hp=waist_rates(u,k);J=1+s*hp
        if min(J)<=0 or max(abs(u+s*h-q))>1e-13:raise ArithmeticError('material inverse')
        T,n,B,X=rot@curve.sol(u%(2*np.pi)).reshape(4,3,-1)
        X-= (rot@origin)[:,None]
        return np.vstack([c*h/J,-c/J,X+s*(B+h*T),B,T,-n])
    return belt,k,float(np.max(np.abs(start-curve.y[:,-1])))

def metric(s):
    amp,rate,late,turn=DESIGN[8:];x=max(0.,s-WIDTH);t=max(0.,x-turn)
    z=-np.expm1(-x/rate);d=(END-WIDTH)**2
    return (1+amp*(x*x/2-rate*x+rate**2*z)+late*t**4/(12*d),
            amp*(x-rate*z)+late*t**3/(3*d),amp*z+late*t*t/d)

def run(n,nt,destination):
    if n<32 or n&(n-1) or nt<1: raise ValueError('frequency and radial grid')
    q=np.arange(n)*2*np.pi/n;m=np.arange(n//2+1);keep=m<=n//3
    half=np.exp(1j*m*np.pi/n)
    def derivative(u):
        spectrum=np.fft.rfft(u,axis=-1)*(1j*m*keep)
        return np.fft.irfft(spectrum,n=n,axis=-1)
    def rhs(s,y):
        r,v,a=metric(s);M,N=y[:2]
        if max(N)>=-.025:raise ArithmeticError('negative N Cauchy chart')
        L=(M*M-r*a)/N;F=np.empty_like(y)
        F[0]=derivative(L)-v*M/r;F[1]=derivative(M)+r*v*L+v*N/r
        F[2:5]=y[5:8];F[5:8]=L*y[11:14];F[8:11]=M*y[11:14]/r
        F[11:14]=-L*y[5:8]-M*y[8:11]/r
        return F
    dot=lambda a,b:np.sum(a*b,axis=0)
    totals={}
    def record(channel,s,X,S,A,shift):
        data=np.fft.rfft(np.stack([X,S,A]),axis=-1)
        angular=half if shift else 1
        def val(v,p):
            coeff=v*angular*(1j*m)**p
            if p%2:
                coeff[...,-1]=(-1)**((p+1)//2)*m[-1]**p*v[...,-1].real if shift else 0
            return np.fft.irfft(coeff,n=n,axis=-1)
        x,ss,aa=(val(v,0) for v in data)
        r=metric(s)[0]
        xq=val(data[0],1)/r;xqq=val(data[0],2)/r**2;sm=val(data[1],1)/r
        nu=np.cross(xq.T,ss.T).T;nu/=np.sqrt(dot(nu,nu))
        E,F,G=dot(ss,ss),dot(ss,xq),dot(xq,xq);det=E*G-F*F
        l,u,b=dot(nu,aa),dot(nu,sm),dot(nu,xqq)
        tr=(G*l-2*F*u+E*b)/(2*det);K=(l*b-u*u)/det
        curvature=np.abs(tr)+np.sqrt(np.maximum(0.,tr*tr-K))
        gram=np.abs((E+G)/2-1)+np.hypot((E-G)/2,F)
        rec=totals.setdefault(channel,[0.,0.,float('inf'),0.])
        rec[0]=max(rec[0],float(max(gram)));rec[1]=max(rec[1],float(max(curvature)))
        rec[2]=min(rec[2],float(min(dot(x,nu))));rec[3]=max(rec[3],float(max(np.sqrt(dot(x,x)))))
    def accel(s,y):
        r,_,a=metric(s);M,N=y[:2]
        return (M*M-r*a)/N*y[11:14]
    def knot(s,y):
        x,v,a=y[2:5],y[5:8],accel(s,y)
        if s==0.:
            # Exact finite Hermite weld to the reflected southern shoulder.
            reflection=np.array([1.,-1.,-1.])[:,None]
            reverse=(-np.arange(n))%n
            x=(x+reflection*x[:,reverse])/2
            v=(v-reflection*v[:,reverse])/2
            a=(a+reflection*a[:,reverse])/2
        return x,v,a
    def interval(s,t,y,z):
        h=t-s;x0,v0,a0=knot(s,y);x1,v1,a1=knot(t,z)
        X=(x0+x1)/2+5*h*(v0-v1)/32+h*h*(a0+a1)/64
        S=15*(x1-x0)/(8*h)-7*(v0+v1)/16+h*(a1-a0)/32
        A=1.5*(v1-v0)/h-(a0+a1)/4
        record('nodes',t,x1,v1,a1,False)
        record('midpoints',(s+t)/2,X,S,A,True)
    belt,k,closed=make_waist();y=belt(0.,q)
    record('nodes',0.,*knot(0.,y),False)
    nb=max(4,int(np.ceil(nt*WIDTH/(END-WIDTH))))
    for i in range(nb):
        left=WIDTH*i/nb;right=WIDTH*(i+1)/nb
        z=belt(right,q);interval(left,right,y,z);y=z
    h=(END-WIDTH)/nt
    for i in range(nt):
        s=WIDTH+i*h;right=WIDTH+(i+1)*h
        a=rhs(s,y);b=rhs(s+h/2,y+h*a/2);c=rhs(s+h/2,y+h*b/2);d=rhs(right,y+h*c)
        z=y+h*(a+2*b+2*c+d)/6
        z[:2]=np.fft.irfft(np.fft.rfft(z[:2],axis=-1)*keep,n=n,axis=-1)
        interval(s,right,y,z);y=z
    i=n//8;X=y[2:5].T
    v=X[(i+np.arange(4)*n//4)%n];south=v[[0,3,2,1]]*np.array([1.,-1.,-1.])
    source=np.stack([v,south]);target=np.roll(source,-1,axis=1)
    pa=source.reshape(8,3)-source.reshape(8,3).mean(0)
    pb=target.reshape(8,3)-target.reshape(8,3).mean(0)
    singular=np.linalg.svd(pa.T@pb/8,compute_uv=False)
    lower=np.sqrt(max(0.,np.mean(np.sum(pa*pa+pb*pb,axis=1))-2*sum(singular)))
    chord=abs(np.linalg.norm(v[0]-v[2])-np.linalg.norm(v[1]-v[3]))/2
    descriptor={'law':'unit-Frenet-exp-rr-v1','parameters':[float.hex(v) for v in DESIGN],
                'end':END.hex(),'root_bracket':[float.hex(z) for z in (2.36813,2.36815)]}
    digest=hashlib.sha256((json.dumps(descriptor,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()
    destination.mkdir(parents=True,exist_ok=True)
    rim=destination/f'rim-{n}.npz';np.savez_compressed(rim,field=y,design=np.array(DESIGN))
    report={'n':n,'radial':nt,'belt_cells':nb,'design':digest,'k':k,'frame_closure':closed,
            'sampled_gram_kappa_support_radius':totals,'diametric_pair_lower':float(chord),
            'eight_procrustes_lower':float(lower),'physical_rim_points':v.tolist(),
            'rim_sha256':hashlib.sha256(rim.read_bytes()).hexdigest()}
    summary=json.dumps(report,separators=(',',':'))+'\n'
    (destination/f'receipt-{n}.json').write_text(summary)
    print(summary,end='')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('n',type=int);parser.add_argument('radial',type=int)
    parser.add_argument('output',type=Path);o=parser.parse_args();run(o.n,o.radial,o.output)
