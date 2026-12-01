"""The native angular order of the complete quartic, its forced double harmonic and both polar Cartesian charts."""
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import solve,solve_triangular
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import spectral,pieces,jets,mul,quo,deriv
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary


def calibration(m,order,quad,steps):
    z,w=leggauss(quad)
    def data(b):
        return spectral(Polynomial([b,0,1-b]),m,z,w,order)
    left,right=1/8,1/2
    signs=[float(data(b)[0][0]) for b in (left,right)]
    if not signs[0]<0<signs[1]:raise ValueError(f'no numerical sign bracket for order {m}: {signs}')
    for _ in range(steps):
        mid=(left+right)/2
        if data(mid)[0][0]<0:left=mid
        else:right=mid
    b=(left+right)/2;e,v,*_=data(b)
    A=np.zeros(2*order-1);A[::2]=v[:,0];A/=Legendre(A)(0.)
    return dict(m=m,b=b,b_hex=b.hex(),A=A.tolist(),finite_root_bracket=[left,right],
                endpoint_signs=signs,eigenvalue=float(e[0]),order=order,quad=quad)


def sources(model,z):
    m=model['m'];k=2*m;b=model['b'];r,s=pieces(Polynomial([b,0,1-b]),z,4)
    a=jets(Legendre(model['A']),z,4)
    for _ in range(m+1):a=mul(a,s)
    ca=-(mul(r[:4],deriv(a))+(m*m-1)*mul(deriv(r),a[:4]))/m**2
    ap=deriv(a)[:3];cp=deriv(ca);ar=a[:3];c=ca[:3]
    E1=mul(ap,ap)+mul(cp,cp);E2=mul(ap,ap)/m**2
    H=(m-1/m)**2*mul(ar,ar)+m*m*mul(c,c)
    Am=quo(H,r[:3])/4
    D=((m-1/m)*mul(ar,ap)+m*mul(c,cp))/2
    return r,s,Am,D,-(E1-E2)/4,a,ca


def second(model,order,quad,check):
    m=model['m'];k=2*m;b=model['b'];z,w=leggauss(quad)
    r,s,A,D,B,*_=sources(model,z)
    ev,_,P,P1,K=spectral(Polynomial([b,0,1-b]),k,z,w,order,min(6,order))
    rhs=k/(k-1)*(P1.T*w)@A[1]-k*(P.T*(w*2*r[2]/r[0]))@A[0]
    rhs-=k*((P1/r[0,:,None]-P*r[1,:,None]/r[0,:,None]**2).T*w)@D[0]
    rhs+=k*k*(P.T*(w/r[0]))@B[0]
    _,R=np.linalg.qr(np.sqrt(w)[:,None]*P,mode='reduced')
    J=solve_triangular(R,np.eye(order),lower=False);G=J.T@K@J
    coeff=np.zeros(2*order-1);coeff[::2]=J@solve((G+G.T)/2,J.T@rhs,assume_a='sym')
    z,w=leggauss(check);r,s,A,D,B,aj,cj=sources(model,z)
    p=jets(Legendre(coeff),z,2)
    for _ in range(k+1):p=mul(p,s[:3])
    f=p-A/(k-1);q=(A-f)/k;h=(mul(r[:2],deriv(A))-mul(deriv(r)[:2],A[:2])-k*D[:2]-mul(r[:2],deriv(f))-(k*k-1)*mul(deriv(r)[:2],f[:2]))/k**2
    residual=2*(r[1]*f[1]+h[1]-B[0])/(1+r[1]**2)
    c=np.arange(4*k+3)*2*np.pi/(4*k+3);cm=np.cos(m*c);sm=np.sin(m*c);ck=np.cos(k*c);sk=np.sin(k*c)
    def times(x,y):return x[:,None]*y
    h0p=-((1+1/m**2)*aj[1]**2+cj[1]**2)/4+r[1]*A[1]
    vz=np.stack([times(aj[1],cm),times(-aj[1]/m,sm),times(cj[1],cm)],axis=-1)
    vp=np.stack([times(-(m-1/m)*aj[0],sm),np.zeros_like(vz[:,:,0]),times(-m*cj[0],sm)],axis=-1)
    wz=np.stack([-A[1,:,None]+times(f[1],ck),times(q[1],sk),h0p[:,None]+times(h[1],ck)],axis=-1)
    wp=np.stack([times(-k*f[0]-q[0],sk),-A[0,:,None]+times(f[0]+k*q[0],ck),times(-k*h[0],sk)],axis=-1)
    dot=lambda x,y:np.sum(x*y,axis=-1)
    ee=2*dot(vz,wz);ff=dot(vz,wp)+dot(vp,wz);gg=2*dot(vp,wp)
    def stress(cos,sin):
        return float(2/len(c)*np.sum(w*(-m*m*aj[0]/(2*r[0])*(ee@cos)+m*(aj[1]/r[0]-aj[0]*r[1]/r[0]**2)*(ff@sin)
                                       -m*m*aj[0]*r[2]/r[0]**2*(gg@cos))))
    return dict(W=coeff.tolist(),even_double_mode_eigenvalues=ev.tolist(),second_meridian_residual=float(np.max(abs(residual))),
                cubic_stresses=[stress(cm,sm),stress(sm,-cm)],order=order,quad=quad,check=check)


def regular(model,part,degree):
    b=model['b'];m=model['m'];k=2*m;A=Legendre(model['A']);W=Legendre(part['W'])
    def exact(z):
        S=1-z*z;R=np.sqrt(b+(1-b)*z*z);Rp=(1-b)*z/R;Rpp=b*(1-b)/R**3
        a=A(z);ap=A.deriv()(z);app=A.deriv(2)(z)
        l=R*ap+(m*m-1)*Rp*a
        C=(m*(m+1)*z*R*a-S*l)/m**2
        Cp=(m*(m+1)*(R*a+z*(Rp*a+R*ap))+2*z*l-S*(R*app+m*m*Rp*ap+(m*m-1)*Rpp*a))/m**2
        v=m-1/m
        F=(v*v*S*a*a+m*m*C*C)/(4*R)
        Fp=((v*v*(-2*z*a*a+2*S*a*ap)+2*m*m*C*Cp)/4-Rp*F)/R
        T=-z*R+S*Rp;B=-(m+1)*z*a+S*ap;E=-m*z*C+S*Cp
        G=-(k-1)*z*F+S*Fp;w=W(z);J=-(k+1)*z*w+S*W.deriv()(z)
        H0p=S**(m-2)*(-((1+1/m**2)*S*B*B+E*E)/4+T*G)
        Hk=(k/2*v*(1+1/m)*z*a*a-k/2*v*S*a*ap-k*m*C*Cp/2+k/(k-1)*R*Fp+k*Rp*F-R*J-(k*k-1)*T*w)/k**2
        return np.array([-S**(m-1)*F,(k-1)/(2*k)*w,-F/(k-1)+(k+1)/(2*k)*S*w,H0p,Hk])
    n=degree+1;p=(np.arange(n)+.5)*np.pi/n
    co=(2*np.cos(np.arange(n)[:,None]*p)@exact(np.cos(p)).T)/n;co[0]*=.5
    fs=[Chebyshev(t.copy()) for t in co.T];fs[3]=fs[3].integ(lbnd=0)
    for j,f in enumerate(fs):f.coef[(0 if j>=3 else 1)::2]=0.
    z=np.linspace(-1,1,3*n+1);v=exact(z)
    return fs,dict(coefficients=[f.coef.tolist() for f in fs],radial_degree=degree,
                    independent_fit_debit=[float(np.max(abs((f.deriv()(z) if j==3 else f(z))-v[j]))) for j,f in enumerate(fs)])


def install(model,pos,weights,modes,fs):
    C=Chart(model,pos,weights,modes);m=model['m'];k=2*m;b=model['b']
    ix=np.argmin(abs(pos),axis=1);u=np.eye(3)[ix];u-=pos*(pos*u).sum(axis=1)[:,None]
    u/=np.linalg.norm(u,axis=1)[:,None];v=np.cross(pos,u)
    x,y,z=np.stack((pos,u,v,-pos,np.zeros_like(pos),-pos),axis=1).transpose(2,0,1)
    one=np.zeros_like(z);one[:,0]=1;Z=[one+0j];S=one-jd(z,z)
    for _ in range(k+1):Z.append(jd(Z[-1],x+1j*y))
    U=one-(1-b)*S;R=np.sqrt(U[:,0]);root=unary(U,R,.5/R,-.25/R**3);inv=unary(U,1/R,-.5/R**3,.75/R**5)
    zz=z[:,0];at=lambda f:unary(z,f(zz),f.deriv()(zz),f.deriv(2)(zz))
    poly=Legendre(model['A']);A=at(poly)
    Vz=(m*(m+1)*jd(jd(z,root),A)-jd(S,jd(root,at(poly.deriv()))+(m*m-1)*(1-b)*jd(jd(z,inv),A)))/m**2
    Vxy=(m-1)/(2*m)*jd(A,Z[m+1])+(m+1)/(2*m)*jd(jd(S,A),Z[m-1].conj())
    C.V=np.stack((Vxy.real,Vxy.imag,jd(Vz,Z[m].real)),axis=-1)
    a,b0,c,d,e=[at(f) for f in fs]
    xy=jd(a,Z[1])+jd(b0,Z[k+1])+jd(c,Z[k-1].conj())
    field=np.stack((xy.real,xy.imag,d+jd(e,Z[k].real)),axis=-1)
    C.P=np.concatenate((C.P,field),axis=2);C.dim+=9
    return C
