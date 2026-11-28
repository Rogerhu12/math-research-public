#!/usr/bin/env python3
"""Bour-compatible forced center controls, with two separate real closing poses and the full R787 material width."""
import numpy as np
from scipy.interpolate import BSpline,BPoly
import r792_full_width_rectifying_center_shooting as rib
import r792_rectifying_central_cylinder_and_complete_closed_shoulders as base
import r795_bour_complete_meridian_and_two_developed_nonflat_caps as bour
from r742_tilted_disk_two_jets import J,cap_s7
g=rib.g

class Controls(rib.Controls):
    def __init__(self,arc,n):
        super().__init__(arc.length,n);self.arc=arc;self.phase=0.;self.maximum=0.
        if arc.side==0:
            self.left=float(arc.rmap(bour.label(1.13,arc.o)));self.right=float(arc.rmap(bour.label(.29,arc.o)))
        else:self.left=self.right=0.
        self.ramp=.050
        # Remove free B-spline modes on the forced plateau. The derivative budget also covers both ramps.
        if arc.side==0:
            knots=self.b.t;k=self.b.k;mat=self.b.c.copy()
            for i in range(mat.shape[0]):
                if knots[i]<self.right and knots[i+k+1]>self.left:mat[i]=0.
            ids=np.flatnonzero(np.any(mat!=0.,axis=0));mat=mat[:,ids];self.n=len(ids)
            self.b=BSpline(knots,mat,k);self.db=self.b.derivative();self.db2=self.b.derivative(2)
            self.d=self.db.c[:len(self.db.t)-self.db.k-1]
    def set_phase(self,ph,maximum):self.phase=ph;self.maximum=maximum
    def fixed(self,r,der=0):
        if self.arc.side:return np.zeros_like(r)
        j=J(r,s=1.);f=cap_s7((j-self.left+self.ramp)/self.ramp)*cap_s7((self.right+self.ramp-j)/self.ramp)
        return (f.v,f.s,f.ss)[der]
    def mandatory(self):
        if self.arc.side:return 0.,0.
        c,a,p=bour.params(self.phase,self.maximum);cs=np.sqrt(1-p*p/bour.R**2);t=cs/c
        return .5*(t-1/t),-p/(bour.R*cs)
    def words(self,x):
        n=self.n;raw=x[n:];d=self.d@raw;e=self.mandatory()[1]
        spare=.98-g.B*abs(e)*2.1875/self.ramp
        B=g.B/spare;u=B*d;scale=(1+np.sum(u**8))**(-1/8)
        ds=-scale**9*B*(u**7@self.d)
        return x[:n],raw*scale,scale*np.eye(n)+np.outer(raw,ds)
    def evaluate(self,r,x):
        raw,e,b,je=super().evaluate(r,x);u0,e0=self.mandatory();f=self.fixed(r)
        return raw+u0*f,e+e0*f,b,je
    def bound(self,x):
        return super().bound(x)+abs(self.mandatory()[1])*2.1875/self.ramp

class Arc(rib.Arc):
    def __init__(self,side,o,n,words,maximum):
        super().__init__(side,o,n,words,True)
        self.maximum=maximum;self.ctrl=Controls(self,words)
    def set_phase(self,ph):self.ctrl.set_phase(ph,self.maximum)
    def shoot(self,ph,x,it,shape):
        # The right native shooting charges the actual forced curve plus both real end poses.
        # Its forced-slope derivatives enter the separate full physical shape refinement.
        self.set_phase(ph);return super().shoot(ph,x,it,False if self.side==0 else shape)

class Strip(base.Strip):
    def __init__(self,arc,x,ph):
        arc.set_phase(ph);super().__init__(arc,x,ph);c=arc.ctrl
        if arc.side:return
        ew=c.words(x)[1];R,d=arc.integrate(x);rr=arc.r
        k,e,_,_=arc.curvatures(rr,arc.k0,x);fixed=c.mandatory()[1]
        ep=c.db(rr)@ew+fixed*c.fixed(rr,1);epp=c.db2(rr)@ew+fixed*c.fixed(rr,2)
        t=np.einsum("ijk,ik->ij",R,arc.t0);n=np.einsum("ijk,ik->ij",R,arc.n0);b=R[:,:,1]
        only_free=self.eta
        self.eta=lambda r,nu=0:only_free(r,nu)+fixed*c.fixed(r,nu)
        self.ruler=base.physical(rr,[b+e[:,None]*t,ep[:,None]*t,epp[:,None]*t+(ep*k)[:,None]*n])
        # The finite nonrigid terminal compensation lives entirely after the selected active arc.
        # Ruler and angular derivatives at both actual ends still equal those used by the parent.
        cp=min(arc.length-.00001,float(arc.rmap(bour.label(.25,arc.o))))
        if cp<=.25*arc.length:raise ValueError("Bour arc not on its actual lower terminal piece")
        new=np.array([0.,.24*arc.length,cp,arc.length]);z=np.zeros((3,3))
        for key in ("fix0","fix1"):
            old=getattr(self,key);a=np.stack([old(0.,i) for i in range(3)]);b=np.stack([old(arc.length,i) for i in range(3)])
            setattr(self,key,BPoly.from_derivatives(new,[a,z,z,b]))
        self.prices.update(mandatory_kappa_control=c.mandatory()[0],mandatory_material_slope=fixed,
             active_true_developed_interval=[c.left,c.right],terminal_repair_start=cp)

class ClosedCenter(base.Sphere):
    def __init__(self,arcs,word,ph,order):
        self.ph=ph;self.o=order;self.arcs=arcs;self.strips=[Strip(a,x,ph) for a,x in zip(arcs,word)]
