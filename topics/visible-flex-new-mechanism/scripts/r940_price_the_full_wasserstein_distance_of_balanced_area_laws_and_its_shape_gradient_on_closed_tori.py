"""All bounded-density Kantorovich tests on any choice of actual periodic torus tangents."""
import numpy as np
from exact_periods import gradient,minusdiv


def atoms(d):
    a=d.u.ravel()**2;b=d.v.ravel()**2
    return a/(a+b),.5*(a+b)/len(a)


class Transport:
    def __init__(self,source,target,band=2**-12):
        x,a=atoms(source);y,b=atoms(target)
        self.band=float(band)
        if not 0<self.band<.5:raise ValueError('positive smoothing width')
        knots,j=np.unique(np.r_[0.,x,y,1.],return_inverse=True)
        weight=np.bincount(j,weights=np.r_[0.,a,-b,0.],minlength=len(knots))
        cdf=np.cumsum(weight)[:-1];dx=np.diff(knots);sg=-np.sign(cdf)
        self.value=float(abs(cdf)@dx);self.knots=knots;self.slope=sg
        f=np.r_[0.,np.cumsum(sg*dx)]
        offset=np.interp(.5,knots,f);self.f=f-offset
        self.integrals=np.r_[0.,np.cumsum((self.f[:-1]+.5*sg*dx)*dx)]
        self.dual=float(self.expectation(source)-self.expectation(target))
        if self.dual>self.value+1e-11 or self.value-self.dual>2*self.band+1e-11:
            raise ArithmeticError('inconsistent balanced-law dual')

    def primitive(self,x):
        k=np.searchsorted(self.knots,x,side='right')-1
        i=np.clip(k,0,len(self.slope)-1);h=x-self.knots[i]
        v=self.integrals[i]+h*(self.f[i]+.5*h*self.slope[i])
        return np.where(x<0,self.f[0]*x,np.where(x>1,self.integrals[-1]+self.f[-1]*(x-1),v))

    def tests(self,x):
        a=x-self.band;b=x+self.band
        v=(self.primitive(b)-self.primitive(a))/(2*self.band)
        d=(np.interp(b,self.knots,self.f)-np.interp(a,self.knots,self.f))/(2*self.band)
        return v,d

    def expectation(self,p):
        x,w=atoms(p)
        return float(self.tests(x)[0]@w)

    def gradient(self,d):
        m=d.u**2;e=d.v**2;z=m/(m+e);p=d.p;w=d.w
        f,df=self.tests(z)
        h=.5*m*(f+(1-z)*df);k=.5*e*(f-z*df)
        angle=h-h.mean()*m;gamma=k/d.e-k.mean()/d.E
        cw=np.einsum('...ij,...j->...i',p.C,w)
        adj=gradient(p.solve(minusdiv(2*gamma[...,None]*cw,p.k,p.l)),p.k,p.l)
        S=gamma[...,None,None]*(w[...,None]*w[...,None,:])-.5*(adj[...,None]*w[...,None,:]+w[...,None]*adj[...,None,:])
        vol=angle+np.einsum('...ij,...ij->...',S,p.C)
        DG=.5*vol[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        return 2*(DG@d.T)
