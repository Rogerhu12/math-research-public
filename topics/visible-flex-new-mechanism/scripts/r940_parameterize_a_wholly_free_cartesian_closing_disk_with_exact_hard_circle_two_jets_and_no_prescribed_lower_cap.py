"""One smooth free Cartesian disk closes a hard material circle without a prescribed lower disk.

The clamped Chebyshev correction is a true polynomial in (x,y), including the
center. Its value, all first derivatives and all second derivatives vanish
on x*x+y*y=1. The Fourier/Hermite base matches the actual hard circle's complete
physical two-jet after the explicit coordinate change s=L*(1-r).
"""
import numpy as np
from numpy.polynomial import Chebyshev


JET=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def chebyshev_columns(x,degree):
    x=np.asarray(x,float)
    return [np.column_stack([Chebyshev.basis(j).deriv(k)(x) for j in range(degree+1)])
            for k in range(3)]


def window(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);w=1-x*x-y*y
    return np.stack([w**3,-6*x*w*w,-6*y*w*w,
                     -6*w*w+24*x*x*w,24*x*y*w,-6*w*w+24*y*y*w],axis=-1)


def multiply_two_jets(raw,h):
    Z,Zx,Zy,Zxx,Zxy,Zyy=np.moveaxis(raw,-2,0)
    f,fx,fy,fxx,fxy,fyy=[h[...,j,None] for j in range(6)]
    return np.stack([f*Z,f*Zx+fx*Z,f*Zy+fy*Z,
        f*Zxx+2*fx*Zx+fxx*Z,
        f*Zxy+fx*Zy+fy*Zx+fxy*Z,
        f*Zyy+2*fy*Zy+fyy*Z],axis=-2)


def multiply_two_jets_adjoint(loads,h):
    A,B,C,D,E,F=np.moveaxis(loads,-2,0)
    f,fx,fy,fxx,fxy,fyy=[h[...,j,None] for j in range(6)]
    return np.stack([f*A+fx*B+fy*C+fxx*D+fxy*E+fyy*F,
                     f*B+2*fx*D+fy*E,
                     f*C+fx*E+2*fy*F,
                     f*D,f*E,f*F],axis=-2)


class ClampedDiskPoints:
    def __init__(self,points,degree):
        self.points=np.asarray(points,float)
        if self.points.ndim!=2 or self.points.shape[1]!=2:raise ValueError("Need material Cartesian (x,y) points")
        if np.max(np.sum(self.points**2,axis=1))>1+2e-12:raise ValueError("Material point lies outside the closed disk")
        self.degree=int(degree)
        self.shape=(self.degree+1,self.degree+1,3);self.size=int(np.prod(self.shape))
        self.Bx=chebyshev_columns(self.points[:,0],self.degree)
        self.By=chebyshev_columns(self.points[:,1],self.degree)
        self.h=window(self.points[:,0],self.points[:,1])

    def eval(self,coeff):
        c=np.asarray(coeff,float).reshape(self.shape)
        raw=np.stack([np.einsum("pi,ijc,pj->pc",self.Bx[a],c,self.By[b],optimize=True)
                      for a,b in JET],axis=-2)
        return multiply_two_jets(raw,self.h)

    def transpose(self,loads):
        loads=np.asarray(loads,float)
        if loads.shape!=(len(self.points),6,3):raise ValueError(("Unexpected true cap load",loads.shape))
        raw=multiply_two_jets_adjoint(loads,self.h)
        return sum(np.einsum("pi,pc,pj->ijc",self.Bx[a],raw[:,k],self.By[b],optimize=True)
                   for k,(a,b) in enumerate(JET))


class ClampedDiskGrid:
    def __init__(self,x,y,degree):
        self.x=np.asarray(x,float);self.y=np.asarray(y,float);self.degree=int(degree)
        if self.x.ndim!=1 or self.y.ndim!=1:raise ValueError("Use one-dimensional Cartesian axes")
        xx,yy=np.meshgrid(self.x,self.y,indexing="ij")
        self.mask=xx*xx+yy*yy<=1+2e-13
        self.points=np.column_stack([xx[self.mask],yy[self.mask]])
        self.shape=(self.degree+1,self.degree+1,3);self.size=int(np.prod(self.shape))
        self.Bx=chebyshev_columns(self.x,self.degree)
        self.By=chebyshev_columns(self.y,self.degree)
        self.h=window(xx,yy)

    def eval(self,coeff,full=False):
        c=np.asarray(coeff,float).reshape(self.shape)
        raw=np.stack([np.einsum("xi,ijc,yj->xyc",self.Bx[a],c,self.By[b],optimize=True)
                      for a,b in JET],axis=-2)
        out=multiply_two_jets(raw,self.h)
        return out if full else out[self.mask]

    def transpose(self,loads):
        loads=np.asarray(loads,float)
        if loads.shape!=(len(self.points),6,3):raise ValueError(("Unexpected true disk load",loads.shape))
        full=np.zeros((len(self.x),len(self.y),6,3))
        full[self.mask]=loads
        raw=multiply_two_jets_adjoint(full,self.h)
        return sum(np.einsum("xi,xyc,yj->ijc",self.Bx[a],raw[:,:,k],self.By[b],optimize=True)
                   for k,(a,b) in enumerate(JET))

    def coefficient_scale(self,physical_length):
        i=np.arange(self.degree+1,dtype=float)
        d=(i[:,None]**2+i[None,:]**2)/max(float(physical_length),1.e-12)**2
        return np.repeat((1/np.sqrt(1+.1*d+.015*d*d))[:,:,None],3,axis=2)


class FourierHermiteDisk:
    def __init__(self,boundary_six,physical_length,maximum_mode=None):
        W=np.asarray(boundary_six,float)
        if W.ndim!=3 or W.shape[1:]!=(6,3):raise ValueError("Expected the actual periodic hard circle six-jet")
        self.samples=len(W);self.L=float(physical_length)
        if self.L<=0:raise ValueError("Positive material change-of-variable length required")
        limit=(self.samples-1)//2
        if maximum_mode is not None:limit=min(limit,int(maximum_mode))
        self.maximum_mode=limit
        trace=W[:,[0,1,3],:]
        hat=np.fft.rfft(trace,axis=0)/self.samples
        self.coeff=[]
        for m in range(limit+1):
            k=m+2*np.arange(3)
            V=np.stack([np.ones(3),k,k*(k-1)])
            target=hat[m].copy()
            target[1]*=-self.L;target[2]*=self.L*self.L
            self.coeff.append(np.linalg.solve(V,target))
        self.coeff=np.stack(self.coeff)
        self.original_boundary=W.copy()

    def eval(self,points):
        points=np.asarray(points,float)
        x=points[:,0];y=points[:,1];r2=x*x+y*y;z=x+1j*y
        output=np.zeros((len(points),6,3),complex)
        zpower=np.ones(len(points),complex)
        for m,(a,b,c) in enumerate(self.coeff):
            if m:
                first=m*z**(m-1)
            else:
                first=np.zeros(len(points),complex)
            if m>=2:
                second=m*(m-1)*z**(m-2)
            else:
                second=np.zeros(len(points),complex)
            h=a[None]+r2[:,None]*b[None]+r2[:,None]**2*c[None]
            h1=b[None]+2*r2[:,None]*c[None]
            hx=2*x[:,None]*h1;hy=2*y[:,None]*h1
            hxx=2*h1+8*x[:,None]**2*c[None]
            hxy=8*(x*y)[:,None]*c[None]
            hyy=2*h1+8*y[:,None]**2*c[None]
            Z=zpower[:,None];D=first[:,None];D2=second[:,None]
            value=np.stack([Z*h,D*h+Z*hx,1j*D*h+Z*hy,
                D2*h+2*D*hx+Z*hxx,
                1j*D2*h+D*hy+1j*D*hx+Z*hxy,
                -D2*h+2j*D*hy+Z*hyy],axis=-2)
            output+=value if m==0 else 2*value
            zpower*=z
        return output.real

    def boundary_error(self,theta=None):
        if theta is None:theta=2*np.pi*np.arange(self.samples)/self.samples
        elif len(theta)!=self.samples:raise ValueError("Use original angles to compare original hard data")
        C=np.cos(theta);S=np.sin(theta)
        W=self.eval(np.column_stack([C,S]))
        F,Fx,Fy,Fxx,Fxy,Fyy=np.moveaxis(W,1,0)
        Fr=C[:,None]*Fx+S[:,None]*Fy
        Fu=-S[:,None]*Fx+C[:,None]*Fy
        Frr=C[:,None]**2*Fxx+2*(C*S)[:,None]*Fxy+S[:,None]**2*Fyy
        Fru=Fu-(C*S)[:,None]*Fxx+(C*C-S*S)[:,None]*Fxy+(C*S)[:,None]*Fyy
        Fuu=-Fr+S[:,None]**2*Fxx-2*(C*S)[:,None]*Fxy+C[:,None]**2*Fyy
        actual=np.stack([F,-Fr/self.L,Fu,Frr/(self.L*self.L),-Fru/self.L,Fuu],axis=1)
        return dict(per_jet=np.max(abs(actual-self.original_boundary),axis=(0,2)).tolist(),
                    maximum=float(np.max(abs(actual-self.original_boundary))),
                    maximum_mode=self.maximum_mode,
                    scope="Actual Cartesian disk derivatives versus all original hard-circle traces; no frame derivative is silently substituted.")

    def export(self):
        return dict(L=self.L,maximum_mode=self.maximum_mode,coeff=self.coeff,
                    original_boundary=self.original_boundary)
