"""Evaluate the entire registered area-density functional and its two periodic adjoints on a moving physical torus."""
import numpy as np
import geometry as E
import exact_periods as hp
from harmonic_world import grid,wrapcoef,pull
def transpose(a):return a.swapaxes(-1,-2)
def hloads(o):
    rows=[]
    for Q in (np.diag([1.,0.]),np.array([[0.,.5],[.5,0.]])):
        A=o.D@Q@transpose(o.D);sg=o.density[...,None,None]*(.5*np.sum(A*o.inverse,axis=(-1,-2))[...,None,None]*o.inverse-o.inverse@A@o.inverse)
        rows.append(2*sg@o.T/o.density.size)
    return np.array(rows)
class Reference:
    def __init__(self,o,n=97,m=107):
        sh=o.shape;raw=grid(*sh).reshape(-1,2)
        z=grid(n,m).reshape(-1,2);self.H=o.H;self.A=o.density.mean()
        dc=np.linalg.det(o.D)
        if dc.min()<=0:raise ArithmeticError('initial harmonic coframe reversed')
        ll=np.log(o.density/dc/self.A)
        U=wrapcoef(o.U.reshape(-1,2)-raw,*sh);x,_=pull(U,z)
        q=wrapcoef(ll,*sh);val=E.Basis(x,*sh,0).jets(q)[:,0]
        self.field=wrapcoef(val,n,m);self.shape=(n,m)
    def eval(self,z,degree):
        return E.Basis(z.reshape(-1,2),*self.shape,degree).jets(self.field)[...,0].reshape(*z.shape[:-1],-1)
    def curvature(self,z):
        v=self.eval(z,2);lap=self.H[0,0]*v[...,3]+2*self.H[0,1]*v[...,4]+self.H[1,1]*v[...,5]
        return -.5*np.exp(-v[...,0])*lap/self.A
def physical(o,reference,translation,loads=False):
    J=o.density;d=np.linalg.det(o.D);A=J.mean()
    if d.min()<=0:raise ArithmeticError('true harmonic chart needs refinement')
    z=o.U+translation;v=reference.eval(z,1)
    w=np.log(J/(d*A))-v[...,0]
    phi=.5*w*w+.15*w**4;dp=w+.6*w**3
    out=dict(energy=float(np.mean(d*phi)),max_abs_log_density=float(np.max(np.abs(w))),
             rms=float(np.sqrt(np.mean(d*w*w))),chartdet=float(d.min()),total_chart_degree=float(d.mean()),area=float(A))
    if not loads:return out
    # Material D has material coordinate in rows and harmonic coordinate in columns.
    # Cofactor contraction supplies the variation of the true pushforward coordinate volume.
    a=d*dp;vJ=a/J-a.mean()/A
    source=-a[...,None]*v[...,1:3]
    coff=(d*(phi-dp))[...,None,None]*transpose(np.linalg.inv(o.D))
    rhs=np.stack([source[:,:,i]+hp.minusdiv(coff[:,:,:,i],o.k,o.l) for i in range(2)],axis=-1)
    grad=np.stack([hp.gradient(o.solve(rhs[:,:,i]),o.k,o.l) for i in range(2)],axis=-1)
    mat=grad@transpose(o.D);mat=-.5*(mat+transpose(mat))
    sg=.5*(J*vJ+np.sum(mat*o.C,axis=(-1,-2)))[...,None,None]*o.inverse-J[...,None,None]*(o.inverse@mat@o.inverse)
    return out,2*sg@o.T/J.size,source.mean(axis=(0,1))
