"""Smooth signed meridian turns with exact two-dwell displacement and a common positive bend."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from r938_solve_one_complete_physical_mirror_and_its_quarter_reverse_with_a_shared_curvature_clock import Axes
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import tap


def ramp(z):return z**3*(10+z*(-15+6*z))
def dramp(z):return 30*z*z*(1-z)**2
def iramp(z):return z**4*(2.5+z*(-3+z))


def schedule(x,f):
    # A C2 unit-mass rate with narrow smooth endpoint ramps.
    x=np.clip(x,0.,1.)
    l=x<f;h=x>1-f
    a=x/f;b=(1-x)/f
    q=np.where(l,f*iramp(a),np.where(h,1-f-f*iramp(b),x-f/2))/(1-f)
    v=np.where(l,ramp(a),np.where(h,ramp(b),1.))/(1-f)
    return q,v


class Turns:
    def __init__(self,source):
        self.so=source;i=len(source['u'])//4
        X=source['X'];T=source['F'][:,:,0];N=source['F'][:,:,2]
        self.XL=X[0,[0,2]];self.XR=X[i,[1,2]]*[1,-1]
        self.th0=np.arctan2(T[0,0],-T[0,2]);self.th1=np.arctan2(-T[i,1],-T[i,2])
        self.rate0=-source['n'][0];self.rate1=-source['n'][i]
        self.p0=float(source['P']);self.v0=float(source['v']);self.K0=float(source['K'])
        self.b0=self.p0*self.K0/(self.rate0*self.rate1)
        self.rho=.29
        flip=lambda A:A[..., [1,0,2]]*np.array([1.,-1.,-1.])
        H=np.r_[source['cloud_X'],X[::8]];M=np.r_[source['cloud_N'],N[::8]]
        self.hard=np.r_[H,flip(H)];self.hardN=np.r_[M,flip(M)]
        z,w=np.polynomial.legendre.leggauss(16)
        f=.07
        self.quad=np.concatenate([a+(b-a)*(z+1)/2 for a,b in [(0,f),(f,1-f),(1-f,1)]])
        self.weight=np.concatenate([(b-a)*w/2 for a,b in [(0,f),(f,1-f),(1-f,1)]])
    joint=Axes.joint
    def section(self,x,q0,q1,rate0,rate1,length,skew):
        f=.07;w,d=schedule(x,f)
        # The central bow changes the rates at corresponding quarter
        # stations while preserving both exact endpoint angles and slopes.
        shape=w+skew*w*w*(1-w)**2
        ds=d*(1+2*skew*w*(1-w)*(1-2*w))
        # Prescribed nonzero hard acceleration, tapered to zero before
        # the first/last interior joins, without changing either angle.
        a=np.minimum(x/f,1.);b=np.minimum((1-x)/f,1.)
        l=x*(1-ramp(a));r=-(1-x)*(1-ramp(b))
        dl=1-ramp(a)-np.where(x<f,x*dramp(a)/f,0)
        dr=1-ramp(b)-np.where(1-x<f,(1-x)*dramp(b)/f,0)
        return q0+(q1-q0)*shape+length*(rate0*l+rate1*r), (q1-q0)*ds/length+rate0*dl+rate1*dr

    def read(self,par,count):
        hi,lo,speed1,speed2,speed3,asym,neg=par
        endpoints=[self.th0,hi,lo,self.th1]
        rates=[(self.rate0,0),(0.,0.),(0.,self.rate1)]
        lens=np.array([(hi-self.th0)/speed1,(hi-lo)/speed2,(lo-self.th1)/speed3])
        def curve(i,q):
            return self.section(q,endpoints[i],endpoints[i+1],*rates[i],lens[i],asym if i==1 else 0.)
        Tang=lambda q:np.stack([np.sin(q),-np.cos(q)],axis=-1)
        D=self.XR-self.XL
        for i in range(3):D=D-lens[i]*(self.weight@Tang(curve(i,self.quad)[0]))
        mat=np.stack([Tang(hi),Tang(lo)],axis=1)
        dwell=np.linalg.solve(mat,D)
        # During the finite search a negative dwell is measured as a
        # closure failure. No such extrapolation can be a full output.
        seq=np.array([lens[0],max(.00015,dwell[0]),lens[1],max(.00015,dwell[1]),lens[2]])
        cut=np.r_[0.,np.cumsum(seq)];L=cut[-1];s=np.linspace(0,L,count);t=s/L
        def at(s):
            a=np.empty_like(s);v=np.empty_like(s)
            for j,dt in enumerate(seq):
                ok=(s>=cut[j])&((s<=cut[j+1]) if j==4 else (s<cut[j+1]))
                if j%2==0:a[ok],v[ok]=curve(j//2,np.clip((s[ok]-cut[j])/dt,0,1))
                else:a[ok]=endpoints[(j+1)//2];v[ok]=0.
            return a,v
        th,rate=at(s);n=-rate;T=Tang(th);nn=np.stack([-T[:,1],T[:,0]],axis=1)
        # For each physical sample integrate all whole preceding pieces,
        # then the final piece split at each of its smooth rate ramps.
        offset=self.XL.copy();G=np.zeros_like(T)
        for j,dt in enumerate(seq):
            mask=(s>=cut[j])&((s<=cut[j+1]) if j==4 else (s<cut[j+1]))
            y=np.clip((s[mask]-cut[j])/dt,0,1)
            if j%2:
                velocity=Tang(endpoints[(j+1)//2]);G[mask]=offset+dt*y[:,None]*velocity
                offset=offset+dt*velocity
            else:
                idx=j//2;z,w=np.polynomial.legendre.leggauss(8)
                inc=np.zeros((len(y),2))
                for a,b in [(0,.07),(.07,.93),(.93,1.)]:
                    d=np.clip(y-a,0,b-a);node=a+d[:,None]*(z+1)/2
                    tmp=Tang(curve(idx,node)[0]);inc+=d[:,None]*np.einsum('j,ijk->ik',w/2,tmp)
                G[mask]=offset+dt*inc
                offset=offset+dt*(self.weight@Tang(curve(idx,self.quad)[0]))
        def w3(x):return np.maximum(x,0)**3
        pr=n*n[::-1]
        span=max(1e-7,min(seq[0],seq[-1])*.06)
        edge=np.minimum(s,L-s);cp=tap(edge,span)[0]
        bfix=cp*self.b0-(1-cp)*neg*pr/(.05+abs(pr))
        # Select only positive overlap. A zero or insufficient overlap is
        # penalized before normalizing; never switch to negative K signs.
        support=(1-cp)*w3(pr)/(pr*pr+.07**2)**1.5/(.3+np.maximum(abs(n),abs(n[::-1])))
        k=count//2
        cum=lambda y:cumulative_simpson(y,x=s,initial=0.)
        den=cum(support*pr)[k];need=self.v0-cum(bfix*pr)[k]
        multiplier=max(0.,need)/max(den,1e-5)
        b=bfix+multiplier*support;mu=b*pr
        v=self.v0-cum(mu);P=self.p0+cum(v);re=v[k]
        P[k+1:]=P[:k][::-1];v[k+1:]=-v[:k][::-1];v[k]=0.
        K=mu/np.maximum(P,.2);ell=b*n[::-1]/np.maximum(P,.2)
        world=lambda a:np.stack([a[:,0],a[:,0]*0,a[:,1]],axis=1)
        g=world(G);N=world(nn);T=world(T)
        y=lambda x:x[::-1,[1,0,2]]*np.array([-1.,1.,-1.])
        allg=np.stack([g,y(g),g*[-1,-1,1],y(g)*[-1,-1,1]])
        allN=np.stack([N,y(N),N*[-1,-1,1],y(N)*[-1,-1,1]])
        return dict(G=g,T=T,N=N,curves=allg,normals=allN,n=n,ell=ell,K=K,P=P,v=v,s=s,t=t,b=b,
          dwell=dwell,span=cut,L=L,raw_vmid=re,den=den,scale=multiplier,
          closure=np.max(abs(G[-1]-self.XR)),overlap=max(0.,min(cut[3],L-cut[2])-max(cut[2],L-cut[3])),
          x=t,initial_min_k=1.,theta=th)
    def residual(self,par,count,hard_step):
        d=self.read(par,count);n,l,P,K=d['n'],d['ell'],d['P'],d['K']
        D,Dc,ball,ch=self.joint(d,max(1,count//36),hard_step)
        a,b=d['curves'][:2];dd=np.linalg.norm(a-b,axis=1)
        Bl=1/.29
        # Early positive mass shortfall is measured BEFORE dividing by
        # its normalization. This opens the intended same-sign component.
        z=lambda f:np.maximum(0.,f)
        clamp=lambda f:np.clip(f,-30,30)
        return clamp(np.r_[8*z(abs(n)-3.39),8*z(abs(l)-3.39),5*z(.4-P),3*z(K*(-n*n[::-1]>0)),
           12*z(D-2.86),18*z(Dc-2.86),27*z(ball),20*z(ch),4*z(dd+.005-np.pi*P/2),
           90*z(.018-d['dwell']),24*z(.34-d['overlap']),4*z(.23-d['den']),40*d['closure'],
           .18*n,.08*l, .02*np.array(par)])
