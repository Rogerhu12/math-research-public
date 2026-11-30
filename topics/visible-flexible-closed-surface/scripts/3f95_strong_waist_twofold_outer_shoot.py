"""Shoot the angular shape of a true D2 spherical inlet through both R395 outer charts.

Each latitude in the search changes a physical inlet curve and its full two-jet.
The first loss of a sampled curvature or Cauchy bound ranks the trial. The
shortlist is integrated again with independent Fourier cutoffs and actual
Fourier-Hermite positions. All fits use the same R395 metric without fiducials
on this outer interval; the remaining inner wall must still be constructed.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import importlib.util

import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    out=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


C=module('3f95_strong_waist_twofold_outer_cauchy')
M=C.M
SOURCE=module('3f95_r262_waist_twofold_shoulder')


class Arc:
    def __init__(self,panels):
        self.outer=M.Arc(panels)
        self.flat=SOURCE.continuation.WaistMetric()
        x=np.linspace(1.02,1.12,193)
        p,w=np.polynomial.legendre.leggauss(8)
        dx=np.diff(x); xx=x[:-1,None]+.5*dx[:,None]*(1+p)
        hs=self.flat.parts(xx)[0]
        grid=np.r_[0.,np.cumsum(.5*dx*(hs@w))]
        self.r=CubicHermiteSpline(grid,x,1/self.flat.parts(x)[0])
        self.width=float(grid[-1])
        self.half=self.width+self.outer.half

    def evaluate(self,s,original):
        y=np.atleast_1d(s)
        if np.min(y)<-2e-12 or np.max(y)>2*self.half+2e-12:
            raise ValueError('outside two complete outer shoulders')
        t=np.clip(np.minimum(y,2*self.half-y),0.,self.half)
        sign=np.where(y<=self.half,1.,-1.)
        result=np.empty((3,len(t)))
        inner=t<=self.width
        if np.any(inner):
            _,f,fs,K=self.flat.parts(self.r(t[inner]))
            result[:,inner]=[f,fs,K]
        if np.any(~inner):
            f,fs,K=(self.outer.original if original else self.outer.parts)(t[~inner]-self.width)
            result[:,~inner]=[f,fs,K]
        result[1]*=sign
        return result

    def parts(self,s):return self.evaluate(s,False)
    def original(self,s):return self.evaluate(s,True)


class Inlet:
    def __init__(self,coefficients):
        self.model=SOURCE
        self.co=tuple(map(Fraction,coefficients))
        self.a=np.array(list(map(float,self.co)))
        self.modes=np.array([2,6,10])
        self.amplitude=','.join(map(str,self.co))
        def w(x):
            v=np.sin(self.modes*x)@self.a
            d=np.cos(self.modes*x)@(self.a*self.modes)
            return np.hypot(np.cos(v),d)
        self.k=quad(w,0,np.pi/2,epsabs=2e-14,epsrel=2e-14)[0]/(np.pi/2)
        self.lam=np.sqrt((self.k-1)*(self.k+1))
        def spherical(x,v):
            ell=np.sin(self.modes*x)@self.a
            c=np.cos(ell);speed=w(x)/self.k
            return speed*np.array([1.,-1.02*c*np.sin(x),1.02*c*np.cos(x),1.02*np.sin(ell)])
        self.ode=solve_ivp(spherical,(0,2*np.pi),np.zeros(4),dense_output=True,method='DOP853',
                           rtol=4e-13,atol=1e-14,max_step=.035)
        if not self.ode.success:raise ArithmeticError(self.ode.message)
        self.center=np.r_[self.ode.sol(np.pi)[1:3]/2,self.ode.sol(np.pi/2)[3]/2]
        desc=dict(material_radius='51/50',metric='R395-original-angular-mean',
                  modes=self.modes.tolist(),amplitudes=list(map(str,self.co)),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.archive=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        self.tables={}

    def xi(self,u):
        t=float(u%(2*np.pi))
        if t<1e-14:return 0.
        if t>2*np.pi-1e-13:return 2*np.pi
        return brentq(lambda x:self.ode.sol(x)[0]-t,0,2*np.pi,xtol=1e-14)

    def table(self,u):
        key=u.tobytes()
        if key in self.tables:return self.tables[key]
        J=SOURCE.field.Jet
        x=J(np.array([self.xi(y) for y in u]),1.,0.)
        ell=sum(float(v)*(k*x).sin() for k,v in zip(self.modes,self.a))
        d=sum(float(k*v)*(k*x).cos() for k,v in zip(self.modes,self.a))
        dd=sum(float(-k*k*v)*(k*x).sin() for k,v in zip(self.modes,self.a))
        c,h=ell.cos(),ell.sin()
        w=(c*c+d*d).sqrt()
        T=[-c*x.sin(),c*x.cos(),h]
        N=[(-c*x.cos()+d*h*x.sin())/w,(-c*x.sin()-d*h*x.cos())/w,d*c/w]
        B=SOURCE.field.cross(T,N)
        e=[(-v+self.lam*b)/self.k for v,b in zip(N,B)]
        normal=SOURCE.field.cross(e,T)
        beta=(-self.k/self.lam)*((c*c+2*d*d)*h+c*dd)/(w*w*w)
        A=[self.lam/1.02*beta*beta*n for n in normal]
        rate=self.k/w.x
        def rows(v):
            return np.stack([np.stack([a.x for a in v],axis=-1),
                             np.stack([a.d*rate for a in v],axis=-1),
                             np.stack([(a.dd-a.d*w.d/w.x)*rate**2 for a in v],axis=-1)])
        tj=rows(T)
        pos=self.ode.sol(x.x)[1:].T-self.center
        tab=np.stack([np.stack([pos,1.02*tj[0],1.02*tj[1]]),rows(e),rows(A)])
        self.tables[key]=tab
        return tab


def traces(evo,Y,t):
    s,p,q,*_=evo.front.jets(t,evo.u)
    _,(f,fs,K),(l,m,n),_=evo.coefficients(t,Y)
    a=l/p**2;b=(m/p-q*a)/f;c=(n-2*q*m/p+q*q*a)/f**2
    ka=(abs(a+c)+np.hypot(a-c,2*b))/2
    k=int(np.argmax(ka))
    V=Y[:,5:8]/p[:,None]
    U=(Y[:,8:11]-q[:,None]*V)/f[:,None]
    P=Y[:,2:5]
    Pu=evo.project(P,True)
    e,g,F=C.dot(V,V)-1,C.dot(U,U)-1,C.dot(V,U)
    tail=np.fft.rfft(np.column_stack([a,b,c]),axis=0)/evo.n
    return dict(s=float(t),k=float(ka[k]),u=float(evo.u[k]),target_K=float(K[k]),
                gram_frame=float(max((abs(e+g)+np.hypot(e-g,2*F))/2)),
                physical_angle_compatibility=float(np.max(abs(Pu-Y[:,8:11]))),
                angular_II_min=float(min(c)),top_quarter_II_spectrum=float(np.linalg.norm(tail[3*evo.mode//4:evo.mode+1])),
                above_cutoff_II_spectrum=float(np.linalg.norm(tail[evo.mode+1:])))


def integrate(arc,inlet,mode,cap,end,step,nodes):
    n=4*(mode+2)
    front=M.Front(2*arc.half,0.,0.)
    evo=C.Evolution(arc,inlet,front,mode,n)
    first=traces(evo,evo.Y0,0)
    if first['k']>=cap:return evo,[(0.,evo.Y0)],first,'inlet-cap'
    def curvature(t,y): return cap-traces(evo,y.reshape(n,11),t)['k']
    def chart(t,y):return evo.min_curvature(t,y)-.006
    curvature.terminal=True;curvature.direction=-1
    chart.terminal=True;chart.direction=-1
    wanted=np.unique(np.r_[0.,end, np.linspace(0,end,nodes+1),
                           np.linspace(0,min(.4,end),max(25,nodes//2)+1),
                           arc.width if arc.width<end else end])
    sol=solve_ivp(evo.ode,(0,end),evo.Y0.ravel(),method='DOP853',max_step=step,t_eval=wanted,
                  rtol=1e-9,atol=4e-12,events=[curvature,chart])
    pairs=[(t,y.reshape(n,11)) for t,y in zip(sol.t,sol.y.T)]
    cause=sol.message
    for name,ts,ys in zip(('sample-curvature-cap','Cauchy-front-cap'),sol.t_events,sol.y_events):
        if len(ts):
            tv=float(ts[0]);last=ys[0].reshape(n,11);cause=name
            if tv>pairs[-1][0]+1e-13:pairs.append((tv,last))
    last=traces(evo,pairs[-1][1],pairs[-1][0])
    return evo,pairs,last,cause


def registered_check(o):
    parent=module('3f95_r262_waist_dual_harmonic_shoulder')
    if hashlib.sha256(Path(parent.__file__).read_bytes()).hexdigest()!='28d024b27841fc78208fb0222a4e35a8c177750ccd51b781fa569f0d40cbab4f':
        raise ValueError('unexpected dual-harmonic inlet producer')
    model=M.Inlet.__new__(M.Inlet)
    model.model=parent.base
    model.shoulder=parent.Shoulder(o.registered_shoulder)
    model.amplitude='3/10,3/400,0'
    model.archive=hashlib.sha256(o.registered_shoulder.read_bytes()).hexdigest()
    model.end=1.12
    model.h=model.shoulder.metric.parts(model.end)[0]
    model.hr=model.shoulder.metric.E.deriv()(1.)/model.shoulder.metric.length/(2*model.h)
    arc=M.Arc(o.panels)
    o.out.mkdir(exist_ok=True,parents=True)
    for mode in o.check_modes:
        evo,pairs,last,cause=integrate(arc,model,mode,o.cap,min(o.end,2*arc.half),o.step,160)
        if len(pairs)<2:
            C.emit('registered-shoulder-cap-at-inlet',amplitude=model.amplitude,archive=model.archive,**last)
            continue
        path=o.out/f'registered-outer-m{mode}.npz'
        times,states=zip(*pairs)
        mismatch=evo.archive(times,states,path)
        C.emit('existing-physical-shoulder-outer-shot',shoulder=model.archive,mode=mode,
               stop=cause,raw_seam_defect=mismatch,history=[traces(evo,y,t) for t,y in pairs[::max(1,len(pairs)//12)]],
               **last,**C.observe(path,model,arc,41,153))


def main(o):
    arc=Arc(o.panels)
    shapes=[tuple(v.split(',')) for v in o.shapes]
    if any(len(c)!=3 for c in shapes):raise ValueError('supply sin(2,6,10) amplitudes')
    end=min(2*arc.half,o.end)
    ranked=[]
    for co in shapes:
        inlet=Inlet(co)
        evo,pairs,last,cause=integrate(arc,inlet,o.rank_mode,o.cap,end,o.step,45)
        score=pairs[-1][0]
        ranked.append((score,co,cause))
        C.emit('actual-profile-shoot',shape=inlet.amplitude,identity=inlet.archive,mode=o.rank_mode,
               sampled_curvature_cap=o.cap,stop=cause,outer_distance=score-arc.width,**last)
    o.out.mkdir(exist_ok=True,parents=True)
    for rank,(_,co,_) in enumerate(sorted(ranked,reverse=True)[:o.keep]):
        inlet=Inlet(co)
        for mode in o.check_modes:
            evo,pairs,last,cause=integrate(arc,inlet,mode,o.cap,end,o.step,180)
            if len(pairs)<2:continue
            path=o.out/f'shot-{rank}-m{mode}.npz'
            times,states=zip(*pairs)
            seam=evo.archive(times,states,path)
            history=[traces(evo,y,t) for t,y in pairs[::max(1,len(pairs)//12)]]
            C.emit('independent-mode-physical-shot',shape=inlet.amplitude,mode=mode,stop=cause,
                   outer_distance=times[-1]-arc.width,profile_history=history,raw_seam=seam,
                   **last,**C.observe(path,inlet,arc,31,151))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--shapes',nargs='+')
    p.add_argument('--registered-shoulder',type=Path)
    p.add_argument('--rank-mode',type=int,default=14)
    p.add_argument('--check-modes',nargs='+',type=int,default=(20,36,56))
    p.add_argument('--cap',type=float,default=2.70)
    p.add_argument('--end',type=float,default=4.)
    p.add_argument('--panels',type=int,default=640)
    p.add_argument('--step',type=float,default=.003)
    p.add_argument('--keep',type=int,default=3)
    o=p.parse_args()
    if bool(o.registered_shoulder)==bool(o.shapes):p.error('select analytic profile shooting or the actual registered shoulder')
    if o.registered_shoulder:registered_check(o)
    else:main(o)
