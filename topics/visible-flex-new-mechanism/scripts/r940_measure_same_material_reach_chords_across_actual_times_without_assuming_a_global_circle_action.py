"""The same-material temporal reach-chord necessary condition, with actual XYZ loads.

Unlike an angular orbit surrogate, this class uses the actual given material
positions at their actual times. It assumes no circle isometry of the final metric.
It is a necessary screen for a candidate common metric, not a reach certificate.
"""
import numpy as np
from scipy.spatial.distance import cdist

class TemporalChordScreen:
    def __init__(self,radius,metric_tolerance=1.e-6):
        self.r=float(radius);self.eps=float(metric_tolerance)
        if self.r<=0 or not 0<=self.eps<1:raise ValueError("Invalid common-metric reach screen")
        self.rho=np.sqrt((1-self.eps)/(1+self.eps))

    def value_and_loads(self,X,weight=1.,diagnostics=False):
        X=np.asarray(X,float)
        if X.ndim!=3 or X.shape[-1]!=3:raise ValueError("Expected (actual time, material point, XYZ)")
        nt,n,_=X.shape
        if nt<2 or n<2:raise ValueError("Need two actual times and material points")
        lo=np.full((n,n),np.inf);hi=np.full((n,n),-np.inf)
        tlo=np.zeros((n,n),int);thi=np.zeros((n,n),int)
        for t in range(nt):
            d=cdist(X[t],X[t])
            low=d<lo;high=d>hi
            lo[low]=d[low];tlo[low]=t
            hi[high]=d[high];thi[high]=t
        phase=np.minimum(self.rho*hi,np.pi*self.r)/(2*self.r)
        req=2*self.r*np.sin(phase)
        gap=np.maximum(0.,req-lo)
        np.fill_diagonal(gap,0.)
        ii=np.arange(n);jj=np.argmax(gap,axis=1)
        val=gap[ii,jj]
        # One actual worst counterpart per material point. The normalization is
        # fixed even when active partners, earliest minima or latest maxima change.
        cost=.5*float(weight)*float(np.mean(val*val))
        loads=np.zeros_like(X)
        active=val>0
        a=ii[active];b=jj[active];v=val[active]
        lm=float(weight)*v/n
        lowt=tlo[a,b];hit=thi[a,b]
        d0=X[lowt,a]-X[lowt,b];d1=X[hit,a]-X[hit,b]
        g0=-lm[:,None]*d0/np.maximum(lo[a,b,None],1.e-15)
        slope=np.where(self.rho*hi[a,b]<np.pi*self.r,
                       self.rho*np.cos(phase[a,b]),0.)
        g1=(lm*slope)[:,None]*d1/np.maximum(hi[a,b,None],1.e-15)
        np.add.at(loads,(lowt,a),g0);np.add.at(loads,(lowt,b),-g0)
        np.add.at(loads,(hit,a),g1);np.add.at(loads,(hit,b),-g1)
        if not diagnostics:return cost,loads
        k=int(np.argmax(val));a0=int(ii[k]);b0=int(jj[k])
        stats=dict(loss=cost,maximum_deficit=float(val[k]),active_rows=int(np.sum(active)),
                   registered_material_points=n,actual_times=nt,
                   worst_pair=[a0,b0],short_time=int(tlo[a0,b0]),long_time=int(thi[a0,b0]),
                   short_chord=float(lo[a0,b0]),long_chord=float(hi[a0,b0]),
                   required_short_chord=float(req[a0,b0]),radius=self.r,
                   metric_tolerance=self.eps,normalization=n,
                   scope="Finite same-material necessary screen only. No angular circle-action assumption.")
        return cost,loads,stats
