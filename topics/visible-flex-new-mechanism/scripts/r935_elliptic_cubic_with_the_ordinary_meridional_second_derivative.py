"""Evaluate the complete registered elliptic stress with the ordinary second-derivative convention."""
import numpy as np
from numpy.polynomial.legendre import Legendre,leggauss
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import data,parts


def stress(model,fields,s0,q,u,check):
    z,w=leggauss(check);m=model['m'];ss,S,A,ap,R,Rp,T,B=data(model,z)
    rho=ss*R;rp=T/ss;b=model['b'];pot=-1/S**2+b*(1-b)/R**4-2*(1-b)*z*z/(S*R**2)
    C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*Rp*A))/m**2
    a=ss**(m+1)*A;az=ss**(m-1)*B;c=ss**m*C
    # Use the stored polynomial derivative instead of imposing c'=-rho'a' on the binary descriptor.
    app=Legendre(model['A']).deriv(2)(z);rpp=b*(1-b)/R**3
    ct=(m*(m+1)*(R*A+z*(Rp*A+R*ap))+2*z*(R*ap+(m*m-1)*Rp*A)-S*(R*app+m*m*Rp*ap+(m*m-1)*rpp*A))/m**2
    cz=ss**(m-2)*(-m*z*C+S*ct)
    p=np.arange(8*m+11)*2*np.pi/(8*m+11);cc=np.cos(m*p);sn=np.sin(m*p)
    times=lambda x,v:x[:,None]*v
    vz=np.stack((times(az,cc),times(-az/m,sn),times(cz,cc)),axis=-1)
    vp=np.stack((times(-(m-1/m)*a,sn),np.zeros_like(vz[:,:,0]),times(-m*c,sn)),axis=-1)
    wz,wp=parts(fields,z,p,m)
    def prod(v,w):
        return (s0+q*np.cos(2*p))*v[:,:,0]*w[:,:,0]+(s0-q*np.cos(2*p))*v[:,:,1]*w[:,:,1]+u*v[:,:,2]*w[:,:,2]-q*np.sin(2*p)*(v[:,:,0]*w[:,:,1]+v[:,:,1]*w[:,:,0])
    ee=2*prod(vz,wz);ff=prod(vz,wp)+prod(vp,wz);gg=2*prod(vp,wp)
    def val(co,si):
        return float(2/len(p)*np.sum(w*(-m*m*a/(2*rho)*(ee@co)+m*(az/rho-a*rp/rho**2)*(ff@si)-m*m*a*pot/(2*rho)*(gg@co))))
    return [val(cc,sn),val(sn,-cc)]
