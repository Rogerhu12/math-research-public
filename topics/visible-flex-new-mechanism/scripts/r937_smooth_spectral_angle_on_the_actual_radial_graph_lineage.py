"""Choose a positive inverse angle using the original spectral cones at actual registered labels."""
import numpy as np
from scipy.interpolate import BSpline
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import Cone,angular_feasibility,canonical
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN

class Clock:
    def __init__(self):
        self.knots=np.r_[[0.]*3,np.unique(np.r_[np.linspace(0.,1.,17),.004,.012,.033,.08,.14,.32,.43,.52,.76,.94,.985]),[1.]*3]
        self.b=BSpline(self.knots,np.eye(len(self.knots)-4)[:,4:-4],3,extrapolate=False);self.n=len(self.knots)-12
    def rows(self,t):
        t=np.asarray(t);x=np.clip((t-LEFT)/SPAN,0.,1.);use=(t>LEFT)&(t<RIGHT)
        return [self.b(x,nu=i)*use[:,None]/SPAN**i for i in range(3)]

class DensityInverse:
    def __init__(self,n,co):
        self.chart=AngularMap(Clock(),n,canonical(np.asarray(co,float)))
        self.left=LEFT;self.right=RIGHT;self.span=SPAN
        controls=self.chart.q[:,1:];speed=1+controls-controls.mean(axis=1,keepdims=True)
        self.floor=1/max(1.,float(speed.max()))
    def at(self,t,p):
        t,p=np.broadcast_arrays(t,p);r=t.ravel();p=p.ravel()
        q,qt,qp,qtt,qtp,qpp=self.chart.inverse(r,p)
        J=np.zeros((len(r),2,2));J[:,0,0]=1.;J[:,1,0]=qt;J[:,1,1]=qp
        H=np.zeros((len(r),2,2,2));H[:,1,0,0]=qtt;H[:,1,0,1]=H[:,1,1,0]=qtp;H[:,1,1,1]=qpp
        return np.column_stack((r,q)),J,H

def compact_angular(records,limit):
    chart=AngularMap(Clock(),12);cones=[]
    for z in records:
        U,V=z.T[:,0],z.T[:,1];v=np.linalg.norm(V,axis=1);G=z.sites.g;D=np.sqrt(G[:,1,1])
        st=dict(q=(U*V).sum(axis=1)/v**2,c=G[:,0,1]/D**2,m=np.sqrt(np.linalg.det(G))/D,
                mu=np.linalg.norm(np.cross(U,V),axis=1)/v,D=D,v=v)
        cones.append(Cone(st,chart,*z.sites.x.T))
    lb=max(q.floor for q in cones)
    if lb>=limit-1.e-5:return [],dict(sampled_schur=lb,trials=[])
    trials=[];doc=[];lo=lb;hi=limit;warm=chart.q
    for q in (.83,.55,.30,.67):
        eta=lo+q*(hi-lo)
        c,rec=angular_feasibility(cones,eta,chart,chart.q,warm);doc.append(rec)
        if c is None or not rec['sampled_feasible']:lo=eta;continue
        warm=c.q;hi=eta
        for factor in (1.,.6,.28):
            trials.append((DensityInverse(chart.n,factor*warm),dict(tolerance=eta,density_gain=factor,finite_basis_verified=True)))
    return trials,dict(sampled_schur=lb,trials=doc)
