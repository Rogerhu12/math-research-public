#!/usr/bin/env python3
"""Transverse Gauss--Codazzi integration from the actual cylindrical cap in each marked shoulder."""
import numpy as np
from scipy.interpolate import CubicSpline
from r838_moving_clock_and_material_axis import marks
import r813_signed_band_metric_and_material_frames as geo
from r808_balanced_two_caps_and_whole_graph import material

def cov(F):
    U=geo.frame(F)[3];return F[...,3:,:]@U[...,2,None]
def coefficients(F):
    t=F[...,1:3,:];g=t@t.swapaxes(-1,-2)
    return F[...,3:,:]@t.swapaxes(-1,-2)@np.linalg.inv(g)
def prescribed(F0,have):
    I=cov(F0)[...,0];L0,M0,N0=np.moveaxis(I,-1,0);L,M=np.moveaxis(have,-1,0)
    # Difference of the two Gauss equations avoids subtracting their nearly equal tiny determinants.
    N=N0+((M-M0)*(M+M0)-(L-L0)*N0)/L
    return np.stack((L,M,N),axis=-1),I
def codazzi(delta,F):
    C=coefficients(F);ss,sw,ww=np.moveaxis(C,-2,0);L,M,N=np.moveaxis(delta,-1,0)
    return np.stack((sw[...,0]*L+(sw[...,1]-ss[...,0])*M-ss[...,1]*N,
        ww[...,0]*L+(ww[...,1]-sw[...,0])*M-sw[...,1]*N),axis=-1)

class Collar:
    def __init__(self,g,side,sg,na,nv):
        self.sg=sg;self.o=g.order;self.s=np.linspace(marks(self.o)[side]-.026,marks(self.o)[side]+.026,na)
        self.depth=.08*material.E;self.v=np.linspace(0.,self.depth,nv+1);self.w=sg*(geo.R-self.v)
        # Curvatures, all nine Christoffel expressions used by the relative Codazzi equations and actual cap jets.
        def ref(w):return geo.full_jets(self.s,np.full_like(self.s,w),self.o,True)
        f=ref(self.w[0]);G=geo.full_jets(self.s,np.full_like(self.s,self.w[0]),self.o,True,g)
        init=cov(f)[...,0];actual=cov(G)[...,0];state=actual[:,:2]-init[:,:2]
        self.values=[];self.min_abs_L=np.inf;self.failure=None;self.last_index=-1
        def value(w,x):
            F=ref(w);I=cov(F)[...,0];have=I[:,:2]+x
            if not np.all(np.isfinite(have)) or np.min(abs(have[:,0]))<=1e-22:
                raise ArithmeticError('actual cap angular normal curvature lost transverse chart')
            self.min_abs_L=min(self.min_abs_L,float(np.min(abs(have[:,0]))))
            h,I=prescribed(F,have)
            if not np.all(np.isfinite(h)) or np.max(abs(h))>1.e10:
                raise ArithmeticError('nonfinite or divergent transverse curvature before requested depth')
            return F,h,h-I
        def rhs(w,x):
            F,h,d=value(w,x)
            return CubicSpline(self.s,d[:,1:],axis=0)(self.s,1)+codazzi(d,F)
        for i,w in enumerate(self.w):
            try:
                F,h,d=value(w,state);self.values.append(h);self.last_index=i
                if i+1<len(self.w):
                    step=self.w[i+1]-w;mid=w+step/2;k1=rhs(w,state);k2=rhs(mid,state+step*k1/2)
                    k3=rhs(mid,state+step*k2/2);k4=rhs(w+step,state+step*k3)
                    state=state+step*(k1+2*k2+2*k3+k4)/6
            except ArithmeticError as e:
                self.failure=str(e);break
        self.values=np.asarray(self.values);self.outside_initial_cap_jet=float(np.max(abs(actual-init)))
    def report(self):
        return {'sign':self.sg,'angular_nodes':len(self.s),'radial_nodes_requested':len(self.v),
            'completed_radial_nodes':self.last_index+1,'requested_depth':self.depth,
            'completed_depth':float(self.v[self.last_index]) if self.last_index>=0 else 0.,
            'minimum_absolute_angular_form':float(self.min_abs_L) if np.isfinite(self.min_abs_L) else None,
            'actual_cap_form_change':self.outside_initial_cap_jet,'failure':self.failure}
    def comparisons(self,t,h):
        # Use the actual nodes of the space-time solve; the completed collar retains both cut edges.
        i=np.array([np.argmin(abs(t.s-a)) for a in self.s])
        j=np.array([np.argmin(abs(t.w-a)) for a in self.w[:len(self.values)]],int)
        if np.max(abs(self.s-t.s[i]))>3e-9 or (len(j) and np.max(abs(self.w[:len(j)]-t.w[j]))>3e-13):
            raise ValueError('actual collar nodes missing from physical radial transfer')
        if not len(j):return np.array([1e3])
        calc=h[i[:,None],j[None,:]];ref=self.values.transpose(1,0,2)
        return np.r_[(calc-ref).ravel(),float(len(self.v)-len(self.values))]
