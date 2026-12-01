"""Second-order Cartesian fields from the horizontal traceless threefold source and its true signed work."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import solve,solve_triangular
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import spectral
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import regular
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary


def data(model,z):
    b=model['b'];m=model['m'];s=np.sqrt(1-z*z);S=1-z*z;poly=Legendre(model['A'])
    A=poly(z);ap=poly.deriv()(z);R=np.sqrt(b+(1-b)*z*z);Rp=(1-b)*z/R;T=-z*R+S*Rp
    B=-(m+1)*z*A+S*ap
    return s,S,A,ap,R,Rp,T,B


def forcing(model,z,k):
    m=model['m'];v=m-1/m
    s,S,A,ap,R,Rp,T,B=data(model,z)
    if k==2:a=.5;b=(1-1/m**2)/2;d=1/(2*m)
    elif k==2*m-2:a=-.25;b=(1+1/m**2)/4+1/(2*m);d=(1+1/m)/4
    elif k==2*m+2:a=-.25;b=(1+1/m**2)/4-1/(2*m);d=(1-1/m)/4
    else:raise ValueError('unexpected traceless frequency')
    alpha=-v**2*a/2;F=alpha*A*A/R;Fp=alpha*2*A*ap/R-F*Rp/R
    G=-(2*m+1)*z*F+S*Fp;J=d*v*A*B;B2=-b*B*B/2
    return F,Fp,G,J,B2,d


def anisotropic(model,cfg):
    m=model['m'];b=model['b'];z,w=leggauss(cfg['quadrature']);s,S,A,ap,R,Rp,T,B=data(model,z)
    rho=s*R;rhop=T/s;raw=Polynomial([b,0,1-b]);order=cfg['order'];v=m-1/m;out={};report=[]
    pot=-1/S**2+b*(1-b)/R**4-2*(1-b)*z*z/(S*R**2)
    for k in (2,2*m-2,2*m+2):
        F,Fp,G,J,B2,dd=forcing(model,z,k);Ak=s**(2*m+1)*F;aa=s**(2*m-1)*G;D=s**(2*m)*J;bk=s**(2*m-2)*B2
        ev,_,V,Vp,K=spectral(raw,k,z,w,order,5)
        rhs=k/(k-1)*(Vp.T*w)@aa-k*(V.T*(w*pot))@Ak
        rhs-=k*((Vp/rho[:,None]-V*(rhop/rho**2)[:,None]).T*w)@D
        rhs+=k*k*(V.T*(w/rho))@bk
        _,R0=np.linalg.qr(np.sqrt(w)[:,None]*V,mode='reduced');U=solve_triangular(R0,np.eye(order),lower=False)
        L=U.T@K@U;L=(L+L.T)/2
        co=np.zeros(2*order-1);co[::2]=U@solve(L,U.T@rhs,assume_a='sym');W=Legendre(co)
        def unknown(zz):
            s,S,A,ap,R,Rp,T,B=data(model,zz);F,Fp,G,J,B2,dd=forcing(model,zz,k)
            ww=W(zz);wwp=W.deriv()(zz);Jw=-(k+1)*zz*ww+S*wwp
            if k==2*m+2:
                first=k*(R*Fp/(k-1)+Rp*F-dd*v*A*ap)
            else:first=s**(2*m-k)*k*(R*G/(k-1)+T*F-J)
            h=(first-R*Jw-(k*k-1)*T*ww)/k**2
            return np.stack(((k-1)/(2*k)*ww,-s**(2*m+2-k)*F/(k-1)+(k+1)/(2*k)*S*ww,h))
        degree=cfg['polar_degree'];p=(np.arange(degree+1)+.5)*np.pi/(degree+1);t=unknown(np.cos(p))
        cc=2*np.cos(np.arange(degree+1)[:,None]*p)@t.T/(degree+1);cc[0]*=.5
        ps=[Chebyshev(j.copy()) for j in cc.T]
        for j in range(3):ps[j].coef[(0 if j==2 else 1)::2]=0.
        out[k]=ps;zz,_=leggauss(cfg['check']);xx=unknown(zz)
        report.append(dict(k=k,signed_eigenvalues=ev.tolist(),weak_coefficients=co.tolist(),
                      cartesian_coefficients=[f.coef.tolist() for f in ps],polar_table_debit=[float(np.max(abs(f(zz)-row))) for f,row in zip(ps,xx)]))
    return out,report


def source_fields(old,cfg):
    model=old['calibration'];st=old['aspect_stress'];mi=np.asarray(st['split_minus']);pl=np.asarray(st['split_plus'])
    # The five measured field functions at the selected width need no new solve.
    ell=model['aspect'];current=[Chebyshev(c) for c in old['radial_field']['coefficients']]
    one,_=regular({**model,'aspect':1.},{'W':mi+pl},cfg['polar_degree'])
    transformed=[p/(ell if j<3 else ell*ell) for j,p in enumerate(current)]
    hh=[(p-q)/(1-1/ell**2) for p,q in zip(one,transformed)];vv=[p-q for p,q in zip(one,hh)]
    return hh,vv


def parts(fields,z,p,m):
    # Derivatives of the complete retained W(P), including angular derivative of the cylindrical frame.
    s=np.sqrt(1-z*z);N=len(z);M=len(p);f=np.zeros((N,M));q=f.copy();h=f.copy();fp=f.copy();qp=f.copy();hp=f.copy();fz=f.copy();qz=f.copy();hz=f.copy()
    for k,fs in fields.items():
        if k==0:
            u,v=fs;f+=s[:,None]*u(z)[:,None];fz+=(s*u.deriv()(z)-z*u(z)/s)[:,None]
            h+=v(z)[:,None];hz+=v.deriv()(z)[:,None];continue
        a,b,c=fs;x=a(z)*s**(k+1);y=b(z)*s**(k-1)
        dx=a.deriv()(z)*s**(k+1)-(k+1)*z*a(z)*s**(k-1)
        dy=b.deriv()(z)*s**(k-1)-(k-1)*z*b(z)*s**(k-3)
        zz=c(z)*s**k;zzp=c.deriv()(z)*s**k-k*z*c(z)*s**(k-2)
        cc=np.cos(k*p);ss=np.sin(k*p);add=lambda u,v:u[:,None]*v
        f+=add(x+y,cc);q+=add(x-y,ss);h+=add(zz,cc)
        fp-=k*add(x+y,ss);qp+=k*add(x-y,cc);hp-=k*add(zz,ss)
        fz+=add(dx+dy,cc);qz+=add(dx-dy,ss);hz+=add(zzp,cc)
    return np.stack((fz,qz,hz),axis=-1),np.stack((fp-q,qp+f,hp),axis=-1)


def pack(hh,vv,diff,s,q,u,m):
    y=[s*a+u*b for a,b in zip(hh,vv)]
    out={0:[y[0],y[3]],2*m:[y[1],y[2],y[4]]}
    for k,ps in diff.items():out[k]=[q*f for f in ps]
    return out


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
        return float(2/len(p)*np.sum(w*(-m*m*a/(2*rho)*(ee@co)+m*(az/rho-a*rp/rho**2)*(ff@si)-m*m*a*pot/rho*(gg@co))))
    return [val(cc,sn),val(sn,-cc)]
