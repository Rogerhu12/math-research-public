"""Read the actual 6955/bf5e frame equations at fixed physical angles, including the corrected equatorial curvature."""
import json,hashlib
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from bbc97128_hopf_development import angular,hat

FIELD='6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac'
FIXED='8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b'
JOINT='d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28'
CURVE='bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9'
CUT=7182982917234425/4503599627370496
def read(path,digest=None):
    b=Path(path).read_bytes()
    if digest and hashlib.sha256(b).hexdigest()!=digest:raise ValueError('incorrect original source '+str(path))
    return json.loads(b)
class Meridian:
    def __init__(self,fixed):
        self.x,self.w=leggauss(24);self.rows=[];s=0.;r=1.;ang=0.;p=0.
        peak=fixed['frozen_peak'];W=.06395095586840946;beat=.1
        if fixed['physical_cut']['backgroundSlope']!=W:raise ValueError('wrong bound meridian')
        for stop,cap in zip((peak,-np.arctan2(1.,W)),fixed['turn_caps']):
            sign=np.sign(stop-ang);dur=abs(stop-ang)/(cap*(1-beat))
            for h,q in [(beat*dur,sign*cap/(beat*dur)),((1-2*beat)*dur,0.),(beat*dur,-sign*cap/(beat*dur))]:
                self.rows.append((s,r,ang,p,q));v=h*(1+self.x)/2
                r+=h/2*(self.w@np.sin(ang+p*v+q*v*v/2));ang+=p*h+q*h*h/2;p+=q*h;s+=h
        self.rows.append((s,r,ang,0.,0.));self.kn=np.array([v[0] for v in self.rows])
    def at(self,s):
        j=np.searchsorted(self.kn,s,side='right')-1;a,r,t,p,q=self.rows[j]
        h=s-a;u=h*(1+self.x)/2;v=t+p*h+q*h*h/2
        return r+h/2*(self.w@np.sin(t+p*u+q*u*u/2)),np.sin(v),(p+q*h)*np.cos(v)
class Original:
    def __init__(self,field,joint,support,fixed):
        d=read(field,FIELD);ctrl=read(joint,JOINT);F=d['field'];ref=d['binding']['inputs']
        if d['binding']['raw']!=CURVE or ctrl['canonical_sha256']!=CURVE or any(ctrl['inputs'][k]!=ref[k] for k in ('support','raw','fixed','physical')):raise ValueError('mismatched original binding')
        self.g=Meridian(read(fixed,FIXED));eq=read(support,ref['support'])
        self.Y=np.array(F['y']);self.dy=np.array(F['node_derivatives']);self.dense=np.array(F['dense'])
        self.kn=np.array(F['grid']);self.n=F['K'];self.fc=np.arange(1,self.n+1)*2
        self.fin=np.array(eq['core_frequencies']);self.cc=np.array([float.fromhex(w) for w in eq['core_coefficients_hex']])
        J=[Q(1)]+[Q.from_float(x)*(1-int(k)**2) for k,x in zip(self.fin,self.cc)]
        n=list(map(Q.from_float,self.Y[0,self.n:]));delta=-1-n[0]-sum(a*b for a,b in zip(n[1:],J[1:]))/2
        self.delta=float(delta);self.J=np.array(list(map(float,J)));self.n0=np.array(list(map(float,n)));self.n0[0]+=self.delta
        b=np.zeros(len(n)+len(J)-1)
        for i,aa in enumerate(self.n0):
            for j,bb in enumerate(self.J):b[i+j]+=aa*bb/2;b[abs(i-j)]+=aa*bb/2
        self.theta=np.linspace(0.,2*np.pi,16385);k=2*np.arange(1,len(b))
        self.phi=self.theta-(b[1:]/k)@np.sin(k[:,None]*self.theta)
        self.psi=(self.J[1:]/self.fin)@np.sin(self.fin[:,None]*self.theta)
        self.phico=-b[1:]/k;self.phik=k
        self.strongk=2*np.arange(1,9)
        self.strongco=np.array([comb(16,8-j)/12870 for j in range(1,9)])/self.strongk
        self.strongphi=self.theta+self.strongco@np.sin(self.strongk[:,None]*self.theta)
    def at_chart(self,s,u):
        if s>=.8:return u
        x=max(0.,s/.8);wt=1-x**3*(10-15*x+6*x*x)
        t=np.interp(u,(self.theta+wt*self.psi)[::8],self.theta[::8])
        for _ in range(2):
            a=self.fin[:,None]*t
            t-=(t+wt*(self.J[1:]/self.fin)@np.sin(a)-u)/(1.+wt*self.J[1:]@np.cos(a))
        return t
    def strong_parameter(self,phi):
        t=np.interp(phi,self.strongphi,self.theta)
        for _ in range(2):
            arg=self.strongk[:,None]*t
            t-=(t+self.strongco@np.sin(arg)-phi)/(.5+32768/12870*np.cos(t)**16)
        return t
    def conn(self,s,u):
        j=max(0,min(len(self.kn)-2,np.searchsorted(self.kn,s,side='right')-1));h=self.kn[j+1]-self.kn[j];t=(s-self.kn[j])/h
        z=(1-t)**2*((1+2*t)*self.Y[j]+t*h*self.dy[j])+t*t*((3-2*t)*self.Y[j+1]+(t-1)*h*self.dy[j+1])
        z+=t*t*(1-t)**2*(self.dense[j,0]+t*self.dense[j,1]);th=self.at_chart(s,u) if s<.8 else u
        trig=self.fc[:,None]*th;M=z[:self.n]@np.sin(trig);N=z[self.n]+self.delta+z[self.n+1:]@np.cos(trig)
        r,rp,rpp=self.g.at(s);a=-(M*M-r*rpp)/N;b=-M/r;c=-N/r**2
        return a,b,c
    def waist(self,N,stroke=0.):
        u=2*np.pi*np.arange(N)/N
        if stroke:
            us=self.strong_parameter(self.phi)
            umat=(1-stroke)*(self.theta+self.psi)+stroke*us
            t=np.interp(u,umat,self.theta)
            for _ in range(2):
                q=self.fin[:,None]*t;v=self.phik[:,None]*t
                w=t+(self.J[1:]/self.fin)@np.sin(q);J=1+self.J[1:]@np.cos(q)
                phi=t+self.phico@np.sin(v);kap=-(self.n0[0]+self.n0[1:]@np.cos(self.fc[:,None]*t))
                us=self.strong_parameter(phi);ks=.5+32768/12870*np.cos(us)**16
                t-=((1-stroke)*w+stroke*us-u)/(J*((1-stroke)+stroke*kap/ks))
        else:t=self.at_chart(0.,u)
        phi=t+self.phico@np.sin(self.phik[:,None]*t)
        kap=-(self.n0[0]+self.n0[1:]@np.cos(self.fc[:,None]*t))
        ks=.5+32768/12870*np.cos(self.strong_parameter(phi))**16
        rho=(1-stroke)/kap+stroke/ks
        T=np.stack((0*u,-np.cos(phi),-np.sin(phi)),axis=1);E=T*0;E[:,0]=1.
        m=np.arange(N//2+1);f=np.fft.rfft(T,axis=0);f[0]=0.;f[-1]=0.;f[1:]/=(1j*m[1:,None])
        X=np.fft.irfft(f,n=N,axis=0);frame=np.stack((E,T,np.cross(E,T)),axis=2)
        return X,frame,1/rho
    def develop(self,S,N,step,stroke=0.,correction=None):
        u=2*np.pi*np.arange(N)/N;X,F,k=self.waist(N,stroke);state=np.concatenate((X[:,:,None],F),axis=2)
        rng=[];shape=[];connshape=[];Xhistory=[];fhistory=[];grams=[];aerr=[];minarea=[];pcurv=[];supp=[];radius=[];terminal=None
        def coeff(s):
            a,b,c=self.conn(s,u)
            if correction is None:return a,b,c
            j=max(0,min(len(S)-2,np.searchsorted(S,s,side="right")-1));q=(s-S[j])/(S[j+1]-S[j])
            return np.asarray((a,b,c))+(1-q)*correction[j]+q*correction[j+1]
        def omega(s):
            a,b,c=coeff(s);return hat(np.stack((b,-a,0*a),axis=1))
        def der(A,w):return np.concatenate((A[:,:,1:2],A[:,:,1:]@w),axis=2)
        w0=omega(0.);s=0.;Kref=[]
        for j,target in enumerate(S):
            m=max(1,int(np.ceil((target-s)/step)));h=(target-s)/m
            for i in range(m):
                wm=omega(s+h/2);w1=omega(s+h);x1=der(state,w0);x2=der(state+h*x1/2,wm);x3=der(state+h*x2/2,wm);x4=der(state+h*x3,w1)
                state+=h*(x1+2*x2+2*x3+x4)/6;s+=h;w0=w1
            s=target;X=state[:,:,0];F=state[:,:,1:];E=F[:,:,0];r,rp,rpp=self.g.at(s);p=angular(X)
            Nraw=np.cross(E,p);area=np.linalg.norm(Nraw,axis=1);Nraw/=np.maximum(area,1.e-30)[:,None];a,b,c=coeff(s)
            aa=a*(Nraw*F[:,:,2]).sum(1);bb=(Nraw*angular(E)).sum(1)/r;cc=(Nraw*angular(X,2)).sum(1)/r**2
            A=(E*E).sum(1)-1;B=(E*p).sum(1)/r;C=(p*p).sum(1)/r**2-1
            grams.append(float(max(abs((A+C)/2)+np.hypot((A-C)/2,B))))
            g11=1+A;g12=r*B;g22=r*r*(1+C);bm=bb*r;cn=cc*r*r;det=np.maximum(area**2,1.e-30)
            H=(aa*g22-2*bm*g12+cn*g11)/(2*det);Kg=(aa*cn-bm*bm)/det
            aerr.append(float(max(abs(Kg+rpp/r))))
            minarea.append(float(min(area/r)));pcurv.append(float(max(abs(H)+np.sqrt(np.maximum(0,H*H-Kg)))))
            supp.append(float(min(-(X*Nraw).sum(1))));radius.append(float(max(np.linalg.norm(X,axis=1))))
            if j==len(S)-1:terminal=np.stack((X,E,p,a[:,None]*F[:,:,2],angular(E),angular(X,2)))
            connshape.append((a,b,c));rng.append((r,rp,-rpp/r));shape.append((aa,bb,cc));Xhistory.append(X.copy());fhistory.append(F.copy())
        return np.array(rng),np.array(connshape),np.array(Xhistory),np.array(fhistory),terminal,dict(actual_Gram=max(grams),actual_Gauss=max(aerr),
            waist_gap=float(abs(Xhistory[0][0,2])-abs(Xhistory[0][N//4,1])),max_actual_kappa=max(pcurv),min_area=min(minarea),min_outward_support=min(supp),sampled_shoulder_radius=max(radius),physical_II_error=float(np.max(abs(np.array(shape)-np.array(connshape)))),old_real_meridian_end=float(rng[-1][0]),maximum_step=step,angles=N)
