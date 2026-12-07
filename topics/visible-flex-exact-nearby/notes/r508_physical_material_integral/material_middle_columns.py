"""Numerical material Jacobi columns, including repeated angular interactions."""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
from scipy.special import gammaln
from scipy.interpolate import CubicHermiteSpline
from r508_material_scalar import Scalar

PREFIX='2026-12-07-e68bc6c3-amplitude-midpoint-clock'
ALPHA=(-1114+3*np.sqrt(3.))/1693
S=-np.pi*ALPHA/3
OMEGA=np.pi/S

class PhysicalCoefficients:
    def __init__(self,folder,metric,N,c):
        identities = {'meta.json':'ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b',
                      'jets.bin':'55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'}
        for name, expected in identities.items():
            if hashlib.sha256((folder/name).read_bytes()).hexdigest() != expected:
                raise ValueError(f'wrong scalar input {name}')
        if hashlib.sha256(metric.read_bytes()).hexdigest() != 'a6292f8cf2d672bfa7e808b39af1051fb7bb45845143ce37d7ee753776fb047e':
            raise ValueError('wrong floating design clock')
        self.scalar=Scalar(folder/'meta.json',folder/'jets.bin')
        self.N=N;self.shift=c
        rows=np.asarray(json.loads(metric.read_text()))
        self.clock=rows[:,0]
        w,u,k,kp,kpp=rows[:,1:].T
        self.metric=CubicHermiteSpline(self.clock,rows[:,1:5],np.stack([w*u,-k,kp,kpp],axis=1))
        self.ends=[self.clock[0],self.clock[-1]]
        self.root_second=[kpp[0],kpp[-1]]
        self.x=2*np.pi*np.arange(N)/N
        self.y=np.arctan2((1-.43**2)*np.sin(self.x),(1+.43**2)*np.cos(self.x)-.86)
        self.y=np.unwrap(self.y)
        n=np.arange(self.scalar.jets.shape[1])[:,None]
        J=3*(1+.43**2+.86*np.cos(self.y))/(1-.43**2)
        JJ=-3*.86*np.sin(self.y)*J/(1-.43**2)
        co=np.cos(n*self.y);si=np.sin(n*self.y)
        self.basis=np.concatenate([co,-n*si*J,-n*n*co*J**2-n*si*JJ],axis=1)
        self.bubbles=self.project(np.stack([self.scalar.ca.c,self.scalar.cb.c]))
        self.bubble_poly=[np.array([0,0,0,1,-3,3,-1]),np.array([0,0,0,-1,5,-9,7,-2])]
        self.last=-1
    def project(self,v):
        return (v@self.basis).reshape((len(v),3,self.N))
    def field(self,t):
        Z=self.scalar
        i=min(len(Z.times)-2,np.searchsorted(Z.times,t,side='right')-1)
        if i!=self.last:
            v0,p0,h,C=Z.data(i)
            self.poly=self.project(np.stack([v0.c,p0.c]+[x.c for x in C]))
            self.last=i
        h=Z.times[i+1]-Z.times[i];x=(t-Z.times[i])/h
        pows=x**np.arange(6);d=np.arange(1,7);t0=h*x
        co=self.poly[2:]
        v=self.poly[0]+t0*self.poly[1]+np.einsum('i,ijk->jk',t0*t0*pows/(d*(d+1)),co)
        p=self.poly[1]+np.einsum('i,ijk->jk',t0*pows/d,co)
        q=np.einsum('i,ijk->jk',pows,co)
        if t>5.05:
            width=6.-5.05;xx=min(1.,(t-5.05)/width)
            for f,c in zip(self.bubble_poly,self.bubbles):
                a=np.arange(len(f));mom=f*xx**a
                z0=mom.sum()
                z1=width*xx*np.sum(mom/(a+1))
                z2=width**2*xx**2*np.sum(mom/((a+1)*(a+2)))+max(t-6.,0.)*z1
                v+=z2*c;p+=z1*c;q+=z0*c
        return v,p,q[0]
    def at(self,t,full=False):
        (v,va,vaa),(p,pa,_),q=self.field(t);w,u,k,kp=self.metric(t);w2=w*w
        W=2*(v+self.shift)-(p*p+va*va)/w2
        C=(vaa+u*p)/w2-1;M=(pa-u*va)/w2;B=(q-u*p)/w2-1
        K=k/w2;F=B*C-M*M-K*W
        A=-C/W**1.5;D=-1/(w2*C*np.sqrt(W))
        Q=-w*C/np.sqrt(W);V=(-2*(-k)+3*w2*F/W)/W**1.5
        drift=-M/C
        if full:return W,C,B,p,Q,A,w,u,k,kp,F,drift
        return drift,1/A,-k*D,V

def approximate_labels(physical,notes,sections=None):
    x,y=physical.x,physical.y
    receipt=json.loads((notes/'2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json').read_text())
    h=3*np.array(receipt['phase']['physicalOutputLabel'])
    def hn(p):
        modes=np.arange(1,len(h)+1)
        return p+h@np.sin(modes[:,None]*p)
    north=hn(x)
    rp=json.loads((notes/(PREFIX+'-receipt.json')).read_text());sc=(sections or notes)/rp['finite']['south']
    if hashlib.sha256(sc.read_bytes()).hexdigest()!=rp['prices']['south']['finiteFileSha256']:
        raise ValueError('wrong finite southern material clock')
    data=np.array(json.loads(sc.read_text()));co=2*data[::2];co[0]*=.5
    si=-2*data[1::2];si[0]=0
    def foot(y):
        mode=np.arange(len(co))[:,None]
        return y+co@np.cos(mode*y)+si@np.sin(mode*y)
    south=(hn(foot(y))-hn(foot(-y)))*.5
    # Each odd lift differs from x by a periodic function. Use actual physical angle.
    jj=np.fft.fftfreq(len(x))*len(x)
    prime=lambda f:1+np.fft.ifft(1j*jj*np.fft.fft(f-x)).real
    return [(south,prime(south)),(north,prime(north))]

def physical_start(P,labels,side,modes):
    t=P.ends[side];eps=1 if side==0 else -1
    W,C,B,p,Q,A,w,u,k,kp,F,_=P.at(t,True)
    # Use the actual simple root for the leading Frobenius coefficients.
    kap=-eps*kp;mu_ratio=P.root_second[side]/(2*eps*kp)
    H,Hp=labels[side];A0=(2/3)*np.sqrt(kap)*Hp/Q
    if np.min(A0)<=0:raise ValueError('orientation lost in endpoint clock')
    P0=kap**.25/np.sqrt(w*W)
    dlogW=-2*p*(k/w**2+F/W)/C
    flux=u*B/C+F*p/(C*W)
    slow_drift=eps*((u+dlogW)/2-flux/10)-mu_ratio/5
    j=np.array(modes)[:,None];mu=-j*ALPHA
    rs=3*2**(-2/3)*np.exp(gammaln(2/3)-gammaln(1/3)+gammaln(mu+5/6)-gammaln(mu+1/6))
    slow=OMEGA**(1/6)*np.sqrt(np.sqrt(3)/(4*OMEGA*rs))
    h=slow*A0**(1/6)/P0*np.sqrt(2)*np.cos(j*H)
    v=eps*A*h*(slow_drift+rs*OMEGA**(2/3)*A0**(2/3))
    return np.stack([h,v])

def integrate(P,state,begin,end,cap):
    N=P.N
    j=np.fft.fftfreq(N)*N
    # Angular projection and a separate nonconservative FFT differentiation check.
    keep=(np.abs(j)<=cap); dj=1j*3*j*keep
    def der(z):return np.fft.ifft(np.fft.fft(z,axis=-1)*dj,axis=-1).real
    def project(z):return np.fft.ifft(np.fft.fft(z,axis=-1)*keep,axis=-1).real
    def rhs(X,V):
        h,p=X;c,ai,d,v=V;g=der(h)
        return np.stack([project(-c*g+ai*p),der(d*g-c*p)-project(v*h)])
    direction=1 if end>begin else -1
    a,b=sorted([begin,end])
    points=np.r_[a,P.clock[(P.clock>a)&(P.clock<b)],b]
    if direction<0:points=points[::-1]
    K=P.at(points[0]);steps=0;maxdrop=float(np.max(abs(state-project(state))))
    state=project(state)
    for left,right in zip(points,points[1:]):
        dt0=right-left
        speed=np.max(abs(K[0])+np.sqrt(np.maximum(0,K[1]*K[2])))
        num=max(1,int(np.ceil(abs(dt0)*3*cap*max(1.,speed)/.64)))
        for step in range(num):
            t=left+step*dt0/num;dt=dt0/num
            mid=P.at(t+dt/2);nxt=P.at(t+dt)
            k1=rhs(state,K);k2=rhs(state+.5*dt*k1,mid)
            k3=rhs(state+.5*dt*k2,mid);k4=rhs(state+dt*k3,nxt)
            state+=dt*(k1+2*k2+2*k3+k4)/6;K=nxt;steps+=1
    return state,dict(steps=steps,initialProjectionMax=maxdrop,maxAbs=float(np.max(abs(state))))

def run(folder,notes,clock,orders,N,cap,c,sections=None):
    Z=PhysicalCoefficients(folder,clock,N,c);labels=approximate_labels(Z,notes,sections)
    mid=sum(Z.ends)/2
    A=[];stat=[]
    for side in [0,1]:
        start=physical_start(Z,labels,side,orders)
        v,info=integrate(Z,start,Z.ends[side],mid,cap)
        A.append(v);stat.append(info)
    h,p=A[0];b,q=A[1]
    mat=-(q@h.T-b@p.T)/N
    defects=[float(np.max(np.abs(h@p.T-p@h.T)))/N,float(np.max(np.abs(b@q.T-q@b.T)))/N]
    return dict(materialAngles=N,retainedMaterialModes=cap,physicalConstant=c,
        modes=orders,information=stat,sameSideSymplecticDefect=defects,minusMiddleWronskian=mat.tolist(),
        operator='actual finite material Jacobi IVP projected in angle, reference Frobenius data in finite R516 clocks',
        assertion='floating design; final residual and the nonlinear clock correction are not interval-priced')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);ap.add_argument('notes',type=Path)
    ap.add_argument('clock',type=Path);ap.add_argument('output',type=Path)
    ap.add_argument('--angles',type=int,default=384);ap.add_argument('--cut',type=int,default=120)
    ap.add_argument('--modes',type=int,nargs='+',default=list(range(1,17)));ap.add_argument('--c',type=float,default=-1.0058324694667465e-11)
    ap.add_argument('--sections',type=Path,help='Directory of the finite southern clock from artifact 16015705518')
    a=ap.parse_args()
    res=run(a.folder,a.notes,a.clock,a.modes,a.angles,a.cut,a.c,a.sections)
    a.output.write_text(json.dumps(res,indent=2)+'\n')
    print(json.dumps(dict(modes=a.modes,info=res['information'],diagonal=np.diag(res['minusMiddleWronskian']).tolist())),flush=True)
