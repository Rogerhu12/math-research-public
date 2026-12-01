"""Actual whole-body alternatives and a two-pole length comparison on the same pair of perpendicular ports."""
import numpy as np
from numpy.polynomial.legendre import leggauss

from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import (
    D, R, RHO, FREE, ROUND, RAMP, SMOOTH, PORT, designs, smooth,
)


def route_stations(order):
    # Explicit cap joins and spline intervals do not share the same knots.
    # The two independent quadratures are numerical, including the curved
    # shoulder and whole meridian. No interval upper bound is inferred here.
    extra=[FREE,ROUND,ROUND+RAMP,np.arccos(D+SMOOTH),np.arccos(D-SMOOTH)]
    bounds=np.unique(np.r_[0.,np.pi,np.linspace(0.,np.pi,83),extra,np.pi-np.array(extra)])
    x,w=leggauss(order);delta=np.diff(bounds)/2
    return ((bounds[:-1]+delta)[:,None]+delta[:,None]*x).ravel(),(delta[:,None]*w).ravel()


class PoleRoutes:
    def __init__(self,world,order):
        self.world=world;self.data=[];u,w=route_stations(order)
        for base,one,two in [(-.44,0.,0.),(-.22,.16,0.),(-.09,0.,0.),(0.,0.,0.),
                             (.09,0.,0.),(.22,-.16,0.),(.44,0.,0.),(0.,.25,.12),(0.,-.25,-.12)]:
            p=base+one*np.sin(u)+two*np.sin(2*u);dp=one*np.cos(u)+2*two*np.cos(2*u)
            Y,B=world.raw(u,p)
            self.data.append((Y[:,1]+dp[:,None]*Y[:,2],B[:,1]+dp[:,None]*B[:,2],w,[base,one,two]))
        a=np.linspace(.87,np.pi-.87,13);b=np.linspace(.45*np.pi,1.55*np.pi,21)
        U,P=np.meshgrid(a,b,indexing='ij');self.lab=np.c_[U.ravel(),P.ravel()]
        Y,B=world.raw(U,P);self.Y=Y[:,0];self.B=B[:,0]
        c=D+RHO;self.up=np.array([c,0.,0.]);self.low=np.array([0.,0.,-c])

    def read(self,q,need):
        Q=q.reshape(self.world.rank,3);Z=self.Y+self.B@Q
        a=Z-self.up;b=Z-self.low;na=np.linalg.norm(a,axis=1);nb=np.linalg.norm(b,axis=1);n=na+nb
        ii=np.argsort(n)[::-1];lengths=[];dL=[]
        for T,B,w,tag in self.data:
            V=T+B@Q;speed=np.linalg.norm(V,axis=1)
            if np.min(speed)<=1e-10:raise ArithmeticError('degenerate meridional route')
            lengths.append(float(w@speed))
            if need:dL.append(B.T@(V*(w/speed)[:,None]))
        jj=np.argsort(lengths);i,j=int(ii[0]),int(jj[0]);ratio=n[i]/lengths[j]
        tol=self.world.cfg['desired_relative_tolerance'];factor=np.sqrt((1+tol)/(1-tol))
        rec=dict(shortest_sampled_quadrature_path=lengths[j],path_parameters=self.data[j][3],
                 long_chord_sum=float(n[i]),third_point=self.lab[i].tolist(),
                 long_chord_sum_over_path=float(ratio),relative_metric_floor_estimate=float(max(0.,(ratio**2-1)/(ratio**2+1))),
                 ratio_violation=float(max(0.,ratio/factor-1.)),route_lengths=lengths,directed_path_integral=False)
        rows=[]
        if need:
            for i in ii[:5]:
                grad=self.B[i,:,None]*(a[i]/na[i]+b[i]/nb[i])
                for j in jj[:4]:
                    length=lengths[j];r=n[i]/length
                    rows.append(('pole',float(r/factor-1),(grad-r*dL[j]).ravel()/(factor*length)))
        return rec,rows


def proposals(world,cfg):
    # Fit a physically new oblique-axis body to the actual clamped Fourier
    # columns. It retains exactly the prescribed material disks. The first
    # group moves the remote side inward and bows the close meridian out;
    # the second constructs whole elliptical middle rings about the chord
    # of the two actual hard poles, with independent transverse bow.
    ys=np.linspace(FREE,np.pi-FREE,71);p=2*np.pi*np.arange(63)/63
    U,P=np.meshgrid(ys,p,indexing='ij');u=U.ravel();p=P.ravel()
    Y,B=world.raw(u,p);X=Y[:,0];Phi=B[:,0];w=np.sin(u)
    c=D+RHO;k=np.array([0.,1.,0.]);axis=np.array([1.,0.,1.])/np.sqrt(2)
    side=np.array([1.,0.,-1.])/np.sqrt(2);mid=np.array([c/2,0.,-c/2])
    # Preserve the 1st/2nd material traces on the clamped open collars.
    window=smooth((u-FREE)/.53)*smooth((np.pi-FREE-u)/.53)
    A=Phi.T@(w[:,None]*Phi)+cfg['fitting_ridge']*np.eye(world.rank)
    dual=np.linalg.solve(A,Phi.T*w)
    result=[]
    for r1,r2,bow,skew in cfg['wide_shapes']:
        centre=mid+(c/np.sqrt(2)*np.cos(u))[:,None]*axis
        target=centre+(r1*np.cos(p)*np.sin(u))[:,None]*side+(r2*np.sin(p)*np.sin(u))[:,None]*k
        target+=(bow*np.sin(u)**2*np.cos(u))[:,None]*k
        target+=(skew*np.sin(u)**2*np.cos(2*p))[:,None]*axis
        coeff=(dual@(window[:,None]*(target-X))).ravel()
        result.append((['elliptical middle rings',r1,r2,bow,skew],coeff))
    for pull,push,bow in cfg['wide_folds']:
        far=((1-np.cos(p))/2)**2;near=((1+np.cos(p))/2)**2
        vec=(pull*far+push*near)[:,None]*side+(bow*near*np.sin(2*u))[:,None]*k
        coeff=(dual@(window[:,None]*vec)).ravel()
        result.append((['move both sides of the genuine pole comparison',pull,push,bow],coeff))
    return result
