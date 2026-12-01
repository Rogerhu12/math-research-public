"""Nonaxisymmetric rolled Cauchy data for a literal fitted waist reference.

The top and bottom angular means are computed independently from the supplied
physical spline. Their values and two required derivatives use finite Fourier
Parseval products in the original cylindrical-material radial coordinate.
"""
import argparse
import functools
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def mod(name):
    path=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


W=mod('3f95_short_waist_complete_metric_jets')
ODE=mod('3f95_r262_waist_rolled_continuation')
F=mod('3f95_r262_waist_rolled_field')
S=mod('3f95_r262_waist_rolled_seam_jets')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class MeanMetric:
    def __init__(self,reference,chart):
        self.waist=W.Waist(reference=reference)
        self.space,self.coeff,self.metric_id=self.waist.reference
        self.raw=sha(reference)
        self.chart=chart
        self.r0=1.02
        self.length=.1
        self.E=self
        self.modes=len(self.space.ks)
        self.weights=np.ones(1+2*self.modes,dtype=np.longdouble)*.5
        self.weights[0]=1

    def deriv(self):
        # Original DOP853 field producer requests dE/dt for t=(r-r0)/length.
        return lambda t:self.values(self.r0+t*self.length)[2]*self.length

    def spectrum(self, r, tensor=None):
        """World Cartesian Fourier coefficients of (P, Pr, Prr) at phase zero."""
        space, coeff, _ = self.waist.reference if tensor is None else tensor
        m=self.waist.m
        sg=1 if self.chart==1 else -1
        dr=(r-self.r0)/space.L
        q=1-dr if self.chart==1 else dr
        scale=(-1 if self.chart==1 else 1)/space.L
        a=np.stack([np.tensordot(space.bs(q,i)*scale**i,coeff,axes=(0,0)) for i in range(3)]).astype(np.longdouble)
        k=len(space.ks)
        a[0,0,2]+=sg*m.h
        a[0,1,0]+=r
        a[0,k+1,1]+=r
        a[1,1,0]+=1
        a[1,k+1,1]+=1
        for i in range(3):
            a[i,3,2]+=sg*m.eps*m.sheet(np.array([r]),i)[0]
        return a

    @functools.lru_cache(maxsize=2048)
    def values(self,r):
        if not 1.02-2e-14<=r<=1.12+2e-14:
            raise ValueError('outside real fitted shoulder')
        a=self.spectrum(r)
        k=self.modes
        da=np.zeros_like(a)
        freq=np.arange(1,k+1)[:,None]
        da[:,1:k+1]=a[:,k+1:]*freq
        da[:,k+1:]=-a[:,1:k+1]*freq
        def dot(v,w):
            return np.sum(self.weights[:,None]*v*w)
        E=dot(a[1],a[1])
        G=dot(da[0],da[0])
        Ep=2*dot(a[1],a[2])
        Gp=2*dot(da[0],da[1])
        Gpp=2*(dot(da[1],da[1])+dot(da[0],da[2]))
        f=np.sqrt(G)
        h=np.sqrt(E)
        fs=Gp/(2*h*f)
        K=(G*Ep*Gp+E*(Gp**2-2*G*Gpp))/(4*E**2*G**2)
        return tuple(float(v) for v in (E,G,Ep,Gp,Gpp,h,f,fs,K))

    def parts(self,r):
        return self.values(float(r))[5:]

    def check(self):
        m=self.waist.m
        r=np.linspace(1.020314,1.11937,51)
        x=(m.rf-r)/m.flat if self.chart==1 else (r-1)/m.flat
        g,_,kg=self.waist.geometry(self.chart,x,np.array([.137]))
        obs=np.array([self.values(float(v)) for v in r])
        err=[float(np.max(abs(obs[:,0]-g[:,0,0,0]/m.flat**2))),
             float(np.max(abs(obs[:,1]-g[:,0,1,1]))),float(np.max(abs(obs[:,8]-kg[:,0])))]
        if max(err)>3e-10:raise ArithmeticError(('independent complete metric mismatch',err))
        near=np.linspace(self.r0,1.12,2001)
        v=np.array([self.values(float(r)) for r in near])
        d=v[:,0]*(1-v[:,7]**2)
        positive=v[:,8]>1e-7
        return dict(chart=self.chart,independent_metric_disagreement=err,
                    K_range=[float(v[:,8].min()),float(v[:,8].max())],
                    positive_K_radial_sample=[float(near[positive].min()),float(near[positive].max())] if positive.any() else [],
                    min_revolution_discriminant=float(d.min()),rim=self.values(self.r0))


class Shoulder(F.Shoulder):
    def __init__(self,path,reference,chart):
        self.metric=MeanMetric(reference,chart)
        self.roll=S.Rolled()
        with np.load(path,allow_pickle=False) as z:
            if str(z['metric'])!=self.metric.metric_id or str(z['reference_archive'])!=self.metric.raw or int(z['chart'])!=chart:
                raise ValueError('foreign fitted radial metric or side')
            self.radii,self.co,self.tag=[z[k] for k in ('radii','coeff','source')]
        if (self.radii[0]!=self.metric.r0 or np.min(np.diff(self.radii))<=0 or np.any(self.co[0]) or
            np.max(abs(self.tag[:2]-[self.roll.k,self.roll.lam]))>1e-14):
            raise ValueError('different signed cuff')


def run(reference,chart,mode,samples,step,end,cells,out):
    metric=MeanMetric(reference,chart)
    print(json.dumps(dict(stage='actual-fitted-radial-metric',metric=metric.metric_id,
                          reference_archive=metric.raw,**metric.check())),flush=True)
    ODE.WaistMetric=lambda:metric
    out.mkdir(parents=True,exist_ok=True)
    result=ODE.run(mode,samples,step,.006,end,out,cells)
    source=out/f'rolled-m{mode}.npz'
    target=out/f'fixed-m{mode}-side{chart}.npz'
    with np.load(source,allow_pickle=False) as z:
        np.savez_compressed(target,**{k:z[k] for k in z.files},metric=metric.metric_id,
                            reference_archive=metric.raw,chart=chart)
    source.unlink()
    s=Shoulder(target,reference,chart)
    u=(np.arange(329)+.462)*2*np.pi/329
    angles=s.angles(u)
    top=kap=0.
    at=None
    for r in np.linspace(metric.r0,end,171):
        _,v,w,a,b,c=s.jets(float(r),angles)
        E,G=metric.values(float(r))[:2]
        X=v/np.sqrt(E);Y=w/np.sqrt(G)
        dot=lambda q,p:np.einsum('ui,ui->u',q,p)
        e,f,d=dot(X,X)-1,dot(X,Y),dot(Y,Y)-1
        peaks=(abs(e+d)+np.hypot(e-d,2*f))/2
        if peaks.max()>top:top=float(peaks.max());at=[float(r),float(u[peaks.argmax()])]
        n=np.cross(v,w);sz=np.linalg.norm(n,axis=-1);n/=sz[:,None]
        e,f,d=dot(v,v),dot(v,w),dot(w,w)
        h,b,k=dot(n,a),dot(n,b),dot(n,c)
        tr=(h*d-2*b*f+k*e)/(2*sz**2);det=(h*k-b**2)/sz**2
        kap=max(kap,float(np.max(abs(tr)+np.sqrt(np.maximum(0,tr**2-det)))))
    print(json.dumps(dict(stage='actual-fitted-metric-rolled-shoulder',chart=chart,archive=sha(target),
                          metric=metric.metric_id,end=end,grid=[171,329],peak=top,peak_at=at,K=kap,
                          function_evaluations=result['function_evaluations'],continuous=False)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--charts',nargs='+',type=int,choices=(1,4),default=[1,4])
    p.add_argument('--modes',type=int,default=36)
    p.add_argument('--samples',type=int,default=180)
    p.add_argument('--max-step',type=float,default=.0004)
    p.add_argument('--end',type=float,default=1.068)
    p.add_argument('--cells',type=int,default=80)
    o=p.parse_args()
    for j in o.charts:run(o.reference,j,o.modes,o.samples,o.max_step,o.end,o.cells,o.out)
