"""Marked scalar pair on the physical R859 annulus, including the independent integer lift."""
import numpy as np
from scipy.interpolate import BSpline
from r859_material_two_jets_with_variations import Jet,variable
from r859_two_ended_periodic_angular_transport import outer_angle


def azimuth(s,order):
    x=variable(np.asarray(s,float),(0,1,0))
    if order<=2:return np.asarray(outer_angle(x).at(0,order))
    if order==3:return np.asarray(outer_angle(x,1).at(0,2))
    raise ValueError('outer hard phase derivative beyond this physical order')


def bezier(c,v,order):
    from scipy.special import comb as binomial
    a=np.asarray(c,float)
    for _ in range(order):
        a=(len(a)-1)*np.diff(a,axis=0)
    k=len(a)-1
    return sum(binomial(k,i)*v**i*(1-v)**(k-i)*z for i,z in enumerate(a))


class Space:
    def __init__(self,breaks,band,reference):
        self.breaks=np.asarray(breaks,float);self.band=int(band)
        if len(self.breaks)<2 or self.breaks[0]!=0. or self.breaks[-1]!=1. or np.min(np.diff(self.breaks))<=0:
            raise ValueError('invalid increasing full clamped radial partition')
        self.knots=np.r_[[0.]*6,self.breaks[1:-1],[1.]*6]
        n=len(self.knots)-6
        self.basis=BSpline(self.knots,np.eye(n)[:,3:-3],5,axis=0,extrapolate=False)
        self.count=(n-6)*(2*self.band+1)
        self.B=float(reference['B'])
        self.reference=reference
        self.smooth=np.array([0.,0.,0.,1.,1.,1.])
        if self.count<=0:raise ValueError('empty clamped harmonic space')

    def row(self,v,s,dr=0,ds=0,side='right'):
        v,s=np.broadcast_arrays(np.asarray(v,float),np.asarray(s,float))
        rad=self.basis(v,nu=dr)
        if side=='left' and dr>=3:
            original=v.reshape(-1);flat=rad.reshape(len(original),-1)
            for i in np.flatnonzero(np.isin(original,self.breaks[1:-1])):
                k=np.searchsorted(self.breaks,original[i]);mid=(self.breaks[k-1]+original[i])/2
                delta=original[i]-mid
                from math import factorial
                flat[i]=sum(delta**d/factorial(d)*self.basis(mid,nu=dr+d) for d in range(6-dr))
        angles=[np.ones(s.shape) if ds==0 else np.zeros(s.shape)]
        for j in range(1,self.band+1):
            x=j*s+ds*np.pi/2
            angles.extend([j**ds*np.cos(x),j**ds*np.sin(x)])
        wave=np.stack(angles,axis=-1)
        return (rad[...,None]*wave[...,None,:]).reshape(v.shape+(self.count,))

    def lifts(self,v,s,dr=0,ds=0,side='right'):
        v,s=np.broadcast_arrays(np.asarray(v,float),np.asarray(s,float));shape=v.shape
        linear=(s if ds==0 else np.ones(shape) if ds==1 else np.zeros(shape))
        outer=azimuth(s,ds)
        gate=bezier(self.smooth,v,dr)
        from r864_fixed_conformal_clock_and_radius import eval_piece
        rad=(eval_piece(self.reference['t'],self.reference['theta_clocks'],v,dr,side) if ds==0 else np.zeros(shape))
        turn=(gate if ds==0 else np.zeros(shape))
        y=(linear if dr==0 else 0.)+gate*(outer-linear)
        return np.stack([rad,y,turn],axis=-1)

    def fields(self,v,s,c,dr=0,ds=0):
        return self.lifts(v,s,dr,ds)+self.row(v,s,dr,ds)@c

    def gradients(self,v,s):
        return (np.stack([self.row(v,s,1,0),self.row(v,s,0,1)],axis=-2),
                np.stack([self.lifts(v,s,1,0),self.lifts(v,s,0,1)],axis=-2))


def quadrature(breaks,nrad,nphi):
    if nrad<2 or nphi<3 or nphi%2==0:raise ValueError('invalid complete Galerkin quadrature')
    nodes,weights=np.polynomial.legendre.leggauss(nrad)
    a=breaks[:-1,None];b=breaks[1:,None]
    r=((a+b)/2+(b-a)*nodes/2).reshape(-1)
    w=((b-a)*weights/2).reshape(-1)
    s=2*np.pi*np.arange(nphi)/nphi
    return r,s,np.repeat(w*2*np.pi/nphi,nphi)
