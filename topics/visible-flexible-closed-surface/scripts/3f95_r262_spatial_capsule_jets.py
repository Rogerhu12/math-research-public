"""Evaluate all six registered position jets of the closed two-sleeve family."""
import hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
p=Path(__file__).with_name('3f95_r262_closed_nonplanar_capsule.py')
if hashlib.sha256(p.read_bytes()).hexdigest()!='752a51edb6ad23e3147ef6ba8ced49a73e7d926b134c2c2e657a086c5d9e0150':
    raise ValueError('Different complete normal tube and material problem')
spec=importlib.util.spec_from_file_location('spatial_capsule_definition',p)
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)

class SpatialCapsule:
    def __init__(self,n=40):
        self.body=C.S.Capsule();self.lo=np.pi/2;self.end=self.lo+2*np.pi
        self.knots=self.body.planar.knots
        self.g,self.w=np.polynomial.legendre.leggauss(n)
        def moment(x):
            f=C.S.spine.curve_functions(x)[2];q=self.cut(x)
            lam=float(C.EPS)*np.sin(2*x)
            return np.stack((f*np.cos(x)*(-2*np.sin(lam/2)**2),q*np.cos(x)*np.cos(lam)),axis=-1)
        sums=sum(self.integral(moment,l,r) for l,r in zip(self.knots,self.knots[1:]))
        self.xi=sums[0]/sums[1]
        self.prefix=[np.zeros(9)]
        for l,r in zip(self.knots,self.knots[1:]):
            self.prefix.append(self.prefix[-1]+self.integral(self.integrand,l,r))
        self.kbar=self.prefix[-1][0]/(2*np.pi)
        self.anchor=np.array([0.,1.,0.])

    def integral(self,f,l,r):
        if l==r:return f(np.array([l]))[0]*0.
        return np.einsum('i,ij->j',self.w,f((l+r)/2+(r-l)*self.g/2))*(r-l)/2

    @staticmethod
    def cut(x):
        c=np.cos(x)
        return np.sign(c)*np.maximum(np.abs(c)-1/32,0.)**4

    @staticmethod
    def frame(x):
        # Components inside t0, n0 and ez are evaluated analytically, including h'.
        c0,s0=np.cos(x),np.sin(x)
        er=np.stack((c0,s0,c0*0),axis=-1)
        et=np.stack((-s0,c0,c0*0),axis=-1)
        ez=np.array([0.,0.,1.])
        def v(q):return np.asarray(q)[...,None]
        alpha=float(C.EPS)
        lam=alpha*np.sin(2*x);ld=2*alpha*np.cos(2*x);ldd=-4*lam;lddd=-4*ld
        c,s=np.cos(lam),np.sin(lam)
        T=v(c)*et+v(s)*ez
        dT=-v(c)*er-v(s*ld)*et+v(c*ld)*ez
        dd=v(2*s*ld)*er-v(c*(1+ld**2)+s*ldd)*et+v(-s*ld**2+c*ldd)*ez
        ddd=v(c*(1+3*ld**2)+3*s*ldd)*er+v(s*ld*(3+ld**2)-3*c*ld*ldd-s*lddd)*et+v(-c*ld**3-3*s*ld*ldd+c*lddd)*ez
        K=np.linalg.norm(dT,axis=-1)
        N=dT/v(K);B=np.cross(T,N)
        dot=lambda x,y:np.sum(x*y,axis=-1)
        h=dot(B,dd)/K**2
        hp=dot(B,ddd)/K**2-3*h*dot(dT,dd)/K**2
        return T,N,B,K,h,hp

    def integrand(self,x):
        T,N,B,K,h,hp=self.frame(x)
        P=C.S.spine.curve_functions(x)[2]-self.xi*self.cut(x)
        return np.column_stack((K,h*K,P,T,P[:,None]*T))

    def primitive(self,x):
        j=np.clip(np.searchsorted(self.knots,x,side='right')-1,0,len(self.knots)-2)
        return self.prefix[j]+self.integral(self.integrand,self.knots[j],x)

    def evaluate(self,t,s,u):
        q,eta,qs,etas=self.body.meridian(s);r=-q;rs=-qs
        size=self.body.period;s=s%size
        c=float(C.S.C)
        if 2*c<s<2*c+1:
            so=s-2*c;angle=C.S.angle(so)
            k=np.pi/(1-float(C.S.E))*self.smooth(min(so,1-so)/float(C.S.E))
            rss=k*np.cos(angle);etass=-k*np.sin(angle)
        elif 4*c+1<s<size:
            so=s-4*c-1;angle=C.S.angle(so)
            k=np.pi/(1-float(C.S.E))*self.smooth(min(so,1-so)/float(C.S.E))
            rss=-k*np.cos(angle);etass=k*np.sin(angle)
        else:rss=etass=0.
        u=u%(2*np.pi);d=3/20;f=1-r*self.kbar
        def implicit(x):
            I,J,P,*_=self.primitive(x)
            h=self.frame(x)[4]
            return x-self.lo+d*t*P+(eta-r*J)*h-r*I-f*u
        x=brentq(implicit,self.lo,self.end,xtol=2e-15,rtol=9e-16) if u>5e-16 else self.lo
        o=self.primitive(x);I,J=o[:2];T,N,B,K,h,hp=self.frame(x)
        center=self.anchor+o[3:6]+d*t*o[6:9]
        R=C.S.spine.curve_functions(x)[2]-self.xi*self.cut(x)
        z=eta-r*J;den=1+d*t*R+z*hp-r*K*(1+h*h)
        A=rs*(I-self.kbar*u);cc=etas-rs*J;ts=(A-h*cc)/den
        return dict(P=center+r*N+z*(B+h*T),U=f*T,V=rs*N+cc*B+A*T,
            D=f*f*K/den*N,B=-rs*self.kbar*T+f*K*ts*N,
            A=(rss+K*den*ts**2)*N+(etass-rss*J)*B+rss*(I-self.kbar*u)*T,
            phase=d*(o[6:9]-o[2]*T),h=h,den=den)

    @staticmethod
    def smooth(v):
        v=np.clip(v,0,1)
        return v**3*(10-15*v+6*v*v)

def fixture():
    a=SpatialCapsule();b=SpatialCapsule(64);step=3e-6
    worst=quad=flat=fixed=0.
    for t,s,u in ((.52,.16,.17),(.23,.821,2.2),(.81,1.311,4.11),(.43,1.87,5.13),(.62,2.63,1.38),(.77,3.11,5.6)):
        x=a.evaluate(t,s,u);y=b.evaluate(t,s,u)
        quad=max(quad,max(float(np.max(np.abs(x[k]-y[k]))) for k in ('P','V','U','A','B','D','phase')))
        for dim,first,second in ((0,'P','phase'),(1,'P','V'),(1,'V','A'),(1,'U','B'),(2,'P','U'),(2,'U','D'),(2,'V','B')):
            pos=[t,s,u];neg=pos.copy();pos[dim]+=step;neg[dim]-=step
            fd=(a.evaluate(*pos)[first]-a.evaluate(*neg)[first])/(2*step)
            worst=max(worst,float(np.max(np.abs(fd-x[second]))))
        if s<.6 or 1.6<s<2.2:
            f=1+a.body.meridian(s)[0]*a.kbar
            flat=max(flat,abs(x['V']@x['V']-1),abs(x['U']@x['V']),abs(x['U']@x['U']-f*f))
        fixed=max(fixed,np.linalg.norm(a.evaluate(0.,s,.002)['P']-a.evaluate(1.,s,.002)['P']))
    end=a.prefix[-1]
    closure=max(np.linalg.norm(end[3:6]),np.linalg.norm(end[6:9]),abs(end[1]),abs(end[2]))
    assert max(quad,fixed,flat,closure)<3e-13 and worst<2e-8
    return dict(closure=closure,constant_moment=a.xi,Kbar=a.kbar,gauss40_vs64=quad,physical_six_jet_and_phase_fd=worst,
                exact_sleeve_metric_float=flat,closed_held_float=fixed)
if __name__=='__main__':print(json.dumps(fixture(),sort_keys=True))
