"""Physical Gauss--Codazzi continuation of the noncharacteristic rolled cusp for a literal fitted waist metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev, Polynomial


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


C=load('3f95_r262_waist_rolled_continuation')
F=load('3f95_r262_waist_rolled_field')
M=load('3f95_strong_waist_rich_stationary_rolled_family')


class Metric:
    """Relative first-form angular means of the actual coefficient tensor, separately on each sheet."""
    r0=1.02
    length=.1
    def __init__(self,waist,upper):
        self.waist=waist;self.upper=upper
        # Both derivative/moment polynomials live on a single quintic radial span.
        if waist.reference is not None:
            sp=waist.reference[0]
            if sp.spans*self.length/sp.L>=1:raise ValueError('flat shoulder crossed a literal knot')
        x=(1-np.cos((np.arange(40)+.5)*np.pi/40))/2
        e,g,K=self.values(x)
        def fit(y,degree):
            return Chebyshev.fit(x,y,degree,domain=[0,1])
        self.E=fit(e,8).convert(kind=Polynomial);self.G=fit(g,10).convert(kind=Polynomial)
        self.E.coef[:2]=[1.,0.];self.G.coef[:3]=[self.r0**2,2*self.r0*self.length,self.length**2]
        self.Gp=self.G.deriv()/self.length
        # This is a polynomial of degree at most (10+7+9)=26.
        self.N=fit(4*e*e*g*g*K,26)
        check=(np.arange(51)+.317)/51
        ev,gv,kv=self.values(check)
        es,fs,_,ks=self.parts(self.r0+self.length*check)
        self.interp=float(max(np.max(abs(ev-es*es)),np.max(abs(gv-fs*fs)),np.max(abs(kv-ks))))
        if self.interp>1e-9:raise ArithmeticError(('literal metric polynomial sampling',self.interp))
    def values(self,t):
        r=self.r0+self.length*t;m=self.waist.m
        j=1 if self.upper else 4
        x=(m.rf-r)/m.flat if self.upper else (r-1)/m.flat
        g,_,K=self.waist.geometry(j,np.clip(x,0.,1.),np.array([.127]))
        if np.max(abs(g[:,0,0,1]))>2e-13:raise ValueError('target not diagonal on fitted unmarked shoulder')
        return g[:,0,0,0]/m.flat**2,g[:,0,1,1],K[:,0]
    def parts(self,r):
        x=(r-self.r0)/self.length
        e=self.E(x);g=self.G(x)
        return np.sqrt(e),np.sqrt(g),self.Gp(x)/(2*np.sqrt(e*g)),np.where(x==0,0.,self.N(x)/(4*e*e*g*g))


def solve(reference,out,mode,angles,step,cells,end,observe):
    waist=M.M.J.Waist(reference=reference)
    pair=[]
    for upper in (True,False):
        metric=Metric(waist,upper)
        old=C.WaistMetric;C.WaistMetric=lambda:metric
        child=out/('upper' if upper else 'lower');child.mkdir(parents=True,exist_ok=True)
        try:r=C.run(mode,angles,step,.003,end,child,cells)
        finally:C.WaistMetric=old
        archive=child/f'rolled-m{mode}.npz';field=F.Shoulder(archive)
        # Verify every Hermite-cell endpoint and both interior Gauss nodes against
        # the actual world Fourier target, independently of its ODE interpolant.
        knots=field.radii;delta=np.diff(knots)
        points=np.sort(np.r_[knots,knots[:-1]+delta*.2113248654,knots[:-1]+delta*.7886751346])
        ee,gg,kk=metric.values((points-metric.r0)/metric.length)
        lookup={float(r):(float(np.sqrt(e)),float(np.sqrt(g)),0.,float(k)) for r,e,g,k in zip(points,ee,gg,kk)}
        class DirectObservation:
            def parts(self,r):return lookup[float(r)]
        field.metric=DirectObservation()
        report=F.verify(field,observe)
        result=dict(upper=upper,archive=M.sha(archive),target=waist.metric_id,
            actual_reference=M.sha(reference) if reference else 'original-R395',radii=[float(field.radii[0]),float(field.radii[-1])],
            actual_modes=field.co.shape[2]-1,numeric_metric_crosscheck=metric.interp,evaluations=r['function_evaluations'],independent=report)
        print(json.dumps(result),flush=True);pair.append(result)
    return pair


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('output',type=Path);p.add_argument('--reference',type=Path)
    p.add_argument('--end',type=float,default=1.068);p.add_argument('--modes',type=int,default=72)
    p.add_argument('--angles',type=int,default=304);p.add_argument('--step',type=float,default=.0004)
    p.add_argument('--cells',type=int,default=96);p.add_argument('--observe',type=int,default=331)
    o=p.parse_args()
    print(json.dumps(dict(sources={m.__name__:M.sha(m.__file__) for m in (C,F,M)},producer=M.sha(__file__))),flush=True)
    pair=solve(o.reference,o.output,o.modes,o.angles,o.step,o.cells,o.end,o.observe)
    (o.output/'geometry.json').write_text(json.dumps(pair))
