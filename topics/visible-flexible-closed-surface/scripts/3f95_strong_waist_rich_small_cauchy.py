"""Fit the azimuthal phase of a same-sign Cauchy ring to a frozen physical parent."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
p=importlib.util.spec_from_file_location('join',Path(__file__).with_name('3f95_strong_waist_rich_curved_join_cauchy.py'))
J=importlib.util.module_from_spec(p);p.loader.exec_module(J)

class SmallTransverseFront(J.F.Front):
    """Start at any sufficiently resolved non-characteristic latitude. The propagated denominator guard remains .003."""
    def __init__(self,metric,curve,transverse,count,modes,end):
        self.metric=metric;self.count=count;self.modes=modes
        self.k=np.fft.fftfreq(count)*count;self.mask=abs(self.k)<=modes
        self.u=2*np.pi*np.arange(count)/count
        t=np.linspace(0,end,max(513,int(end*4096)+1))
        data=np.concatenate([metric.jets(v) for v in np.array_split(t,16)])
        self.approx=CubicSpline(t,data,axis=0)
        _,_,f,fs,_=data[0]
        X=self.proj(curve);U=self.proj(X,1)
        T=U/np.linalg.norm(U,axis=-1)[:,None]
        Tu=self.proj(T,1)
        Tu-=J.F.dot(Tu,T)[:,None]*T
        k2=J.F.dot(Tu,Tu)
        if min(k2)<=fs**2:raise ValueError('insufficient spherical speed')
        B=np.cross(T,Tu)/np.sqrt(k2)[:,None]
        orient=np.sign(J.F.dot(transverse,B).mean())
        if orient==0:raise ValueError('undetermined orientation')
        e=-fs*Tu/k2[:,None]+orient*np.sqrt(1-fs**2/k2)[:,None]*B
        n=np.cross(e,T);b=J.F.dot(self.proj(e,1),n)/f;c=J.F.dot(Tu,n)/f
        self.sign=np.sign(c.mean())
        if min(self.sign*c)<=.003:raise ValueError('initial latitude denominator below .003')
        self.initial=self.pack(b,c,X,e,T,n)
        self.equal_speed_error=float(max(abs(np.linalg.norm(U,axis=1)/f-1)))

def main():
    J.F.Front=SmallTransverseFront
    p=argparse.ArgumentParser()
    for k in ('position','reference','out'):p.add_argument(k,type=Path)
    p.add_argument('--alpha',type=float,default=.011)
    p.add_argument('--frequency',type=int,default=3)
    p.add_argument('--modes',type=int,default=36)
    p.add_argument('--angles',type=int,default=168)
    p.add_argument('--inward',type=float,default=.03)
    p.add_argument('--outward',type=float,nargs='+',default=[.025])
    p.add_argument('--spacing',type=float,default=.00045)
    p.add_argument('--step',type=float,default=.0002)
    o=p.parse_args()
    if o.angles<3*o.modes+5 or o.alpha<=0:raise ValueError('angular fit parameters')
    w=J.F.W.Waist(o.position,o.reference)
    a=o.alpha;o.out.mkdir(exist_ok=True,parents=True)
    for side,j,x in (('upper',0,1.),('lower',5,0.)):
        u=np.arange(131)*2*np.pi/131
        height=w.jets(j,[x],u)[0,:,0,2]
        # The centered primitive of z_u = f sin(alpha sin(m u)) has negative cosine coefficient.
        o.alpha=float(-np.sign(np.mean(height*np.cos(o.frequency*u)))*a)
        J.solve(w,side,o,o.out)

if __name__=='__main__':main()
