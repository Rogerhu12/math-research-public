"""Area envelopes of an actual physical section edge on a fixed positive material quadrature."""
import numpy as np


def squared_limits(T):
    G=T@T.swapaxes(-1,-2)
    mid=.5*(G[:,0,0]+G[:,1,1])
    half=np.hypot(.5*(G[:,0,0]-G[:,1,1]),G[:,0,1])
    return float(np.min(mid-half)),float(np.max(mid+half))


class Area:
    def __init__(self,A,B):
        self.N=np.array([np.cross(A[:,0],A[:,1]),
            .5*(np.cross(A[:,0],B[:,1])+np.cross(B[:,0],A[:,1])),
            np.cross(B[:,0],B[:,1])])
        self.end=np.mean(np.linalg.norm(self.N[[0,2]],axis=2),axis=1)
        if min(self.end)<=0:raise ArithmeticError('nonpositive endpoint measure')

    def tangent_area(self,t):
        z=(1.-t)**2*self.N[0]+2*t*(1.-t)*self.N[1]+t*t*self.N[2]
        return z

    def value(self,t):
        return np.linalg.norm(self.tangent_area(t),axis=1).mean()/((1-t)*self.end[0]+t*self.end[1])

    def bounds(self,a,b):
        x=self.tangent_area(a);z=self.tangent_area(b)
        y=x+(b-a)*((1-a)*(self.N[1]-self.N[0])+a*(self.N[2]-self.N[1]))
        U=np.mean(np.linalg.norm(np.array([x,y,z]),axis=2),axis=1)
        normx=np.linalg.norm(x,axis=1);normz=np.linalg.norm(z,axis=1)
        if np.min(np.minimum(normx,normz))<=0:raise ArithmeticError('singular area quadrature station')
        nx=x/normx[:,None];nz=z/normz[:,None]
        xy=np.einsum('pb,pb->p',nx,y);zy=np.einsum('pb,pb->p',nz,y)
        L=np.array([U[0],(2*xy+np.einsum('pb,pb->p',nz,x)).mean()/3,
                    (2*zy+np.einsum('pb,pb->p',nx,z)).mean()/3,U[-1]])
        d=(1-np.array([a,b]))*self.end[0]+np.array([a,b])*self.end[1]
        return float(L.min()/d.max()),float(U.max()/d.min())


def prices(A,B,H0,H1,beta,sub=48):
    S=Area(H0,H1);dt=B-A
    _,speed=squared_limits(dt)
    times=np.linspace(0.,1.,sub+1)
    spectra=np.asarray([squared_limits(A+t*dt) for t in times])
    shape=np.asarray([S.value(t) for t in times])
    seen=np.array([1-np.min(spectra[:,0]/shape),np.max(spectra[:,1]/shape)-1])
    lower=np.inf;upper=-np.inf;factor=0.
    for j,(a,b) in enumerate(zip(times[:-1],times[1:])):
        qlo,qhi=S.bounds(a,b)
        if qlo<=0:raise ArithmeticError('area lower bound needs a shorter interval')
        lower=min(lower,(min(spectra[j:j+2,0])-speed*(b-a)**2/4)/qhi)
        upper=max(upper,max(spectra[j:j+2,1])/qlo)
        p=[1+beta*a*(1-a),1+beta*b*(1-b)]
        if a<=.5<=b:p.append(1+beta/4)
        factor=max(factor,qhi/min(p))
    return dict(sampled_sides=seen.tolist(),all_time_site_upper=float(max(1-lower,upper-1)),
               radius_factor=float(np.sqrt(factor)),sampled_scale_range=[float(shape.min()),float(shape.max())],
               endpoint_sample_areas=S.end.tolist(),subintervals=sub)
