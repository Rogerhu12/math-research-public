"""Bernstein boxes for a whole finite directly integrated original-label shoulder continuation."""
import numpy as np


def lower_box(rim,maximum):
    """Bernstein control hull of the complete finite radial quadratic and its original angular derivative."""
    from scipy.interpolate import BPoly
    pp=BPoly.from_power_basis(rim.poly)
    du=BPoly.from_power_basis(rim.poly.derivative())
    def ranges(t,order):
        X,V,A=np.moveaxis(t.c,2,0)
        if order:
            controls=np.stack((V,V+maximum*A))
        else:
            controls=np.stack((X,X+.5*maximum*V,X+maximum*V+.5*maximum**2*A))
        return np.min(controls,axis=(0,1)),np.max(controls,axis=(0,1)),np.max(np.linalg.norm(controls,axis=-1))
    def unit(t,c):return (t[0][:,c],t[1][:,c])
    def mul(a,b):
        z=np.stack((a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]))
        return z.min(axis=0),z.max(axis=0)
    def diff(a,b):return a[0]-b[1],a[1]-b[0]
    v=ranges(pp,False);t=ranges(pp,True);a=ranges(du,False)
    def cross(c,d):return diff(mul(unit(c,0),unit(d,1)),mul(unit(c,1),unit(d,0)))
    vxa=cross(v,a);vxt=cross(v,t)
    height=diff(mul(unit(t,2),vxa),mul(unit(a,2),vxt))
    return dict(maxnorm=float(v[2]),maxy=float(max(-v[0][:,1].min(),v[1][:,1].max())),
                azimuth_numerator=float(vxa[0].min()),height_numerator=float(height[0].min()),
                max_height=float(v[1][:,2].max()))
