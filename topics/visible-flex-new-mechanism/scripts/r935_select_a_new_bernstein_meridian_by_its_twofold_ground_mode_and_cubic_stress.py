"""Select one positive even meridian against its twofold eigenvalue and its intrinsic cubic solvability coefficient."""
from math import factorial
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import eigh,solve,solve_triangular


def us(b,c,d):
    """Bernstein controls of positive U as a cubic in z^2, including its two fixed ends."""
    v=Polynomial([0.,1.]);w=1-v
    U=b*w**3+3*(b+(1-b)*c)*w**2*v+3*(b+(1-b)*d)*w*v**2+v**3
    powers=np.zeros(2*len(U.coef)-1);powers[::2]=U.coef
    return Polynomial(powers)


def jets(f,z,n):
    return np.stack([f.deriv(i)(z)/factorial(i) for i in range(n+1)])


def mul(a,b):
    return np.stack([sum(a[k]*b[j-k] for k in range(j+1)) for j in range(min(len(a),len(b)))])


def root(a):
    y=[np.sqrt(a[0])]
    for i in range(1,len(a)):
        y.append((a[i]-sum(y[k]*y[i-k] for k in range(1,i)))/(2*y[0]))
    return np.stack(y)


def quo(a,b):
    y=[a[0]/b[0]]
    for i in range(1,min(len(a),len(b))):
        y.append((a[i]-sum(b[k]*y[i-k] for k in range(1,i+1)))/b[0])
    return np.stack(y)


def deriv(a):
    return np.stack([(j+1)*a[j+1] for j in range(len(a)-1)])


def pieces(U,z,n):
    ss=jets(Polynomial([1,0,-1]),z,n)
    return root(mul(ss,jets(U,z,n))),root(ss)


def spectral(U,m,z,w,d,spectrum=1):
    r,s=pieces(U,z,2);z0=1-z*z
    Fs=[Legendre.basis(2*i) for i in range(d)]
    h=np.column_stack([f(z) for f in Fs]);hp=np.column_stack([f.deriv()(z) for f in Fs])
    k=m+1;B=s[0,:,None]**k*h
    D=s[0,:,None]**(k-2)*(-k*z[:,None]*h+z0[:,None]*hp)
    pot=2*r[2]/r[0]
    mass=np.sqrt(w)[:,None]*B
    _,R=np.linalg.qr(mass,mode='reduced');inverse=solve_triangular(R,np.eye(d),lower=False)
    K=(D.T*w)@D-(m*m-1)*(B.T*(w*pot))@B
    t=inverse.T@K@inverse;t=(t+t.T)/2
    ev,eig=eigh(t,subset_by_index=[0,min(spectrum,d)-1]);ev=np.asarray(ev)
    return ev,inverse@eig,B,D,K


def ground(c,d,order,quad):
    z,w=leggauss(quad);a,b=1/16,1.
    def f(t):return spectral(us(t,c,d),2,z,w,order)[0][0]
    f0=f(a);f1=f(b)
    if not f0<0<f1:return None
    for _ in range(44):
        h=(a+b)/2
        if f(h)<0:a=h
        else:b=h
    b=(a+b)/2;U=us(b,c,d);ev,v,_,_,_=spectral(U,2,z,w,order)
    ac=np.zeros(2*order-1);ac[::2]=v[:,0];ac/=Legendre(ac)(0.)
    return dict(b=float(b),b_hex=float(b).hex(),control_fractions=[c,d],U_power=U.coef.tolist(),
                U_bernstein=[b,b+(1-b)*c,b+(1-b)*d,1.],A=ac.tolist(),lambda2=float(ev[0]),
                endpoint_eigenvalues=[float(f0),float(f1)],calibration_order=order,calibration_quad=quad)


def initial_sources(mod,z):
    U=Polynomial(mod['U_power']);A=Legendre(mod['A'])
    r,s=pieces(U,z,4);aj=mul(mul(mul(s,s),s),jets(A,z,4));ra=deriv(r);a1=deriv(aj)
    c=-(mul(r[:4],a1)+3*mul(ra,aj[:4]))/4
    c1=deriv(c)
    Eplus=mul(a1[:3],a1[:3])+mul(c1,c1)
    Eminus=mul(a1[:3],a1[:3])/4
    H=2.25*mul(aj[:3],aj[:3])+4*mul(c[:3],c[:3])
    A4=quo(H,r[:3])/4
    D4=(1.5*mul(aj[:3],a1[:3])+2*mul(c[:3],c1))/2
    B4=-(Eplus-Eminus)/4
    E0=(Eplus+Eminus)/2
    return r,s,aj,c,A4,D4,B4,E0


def particular(mod,order,quad,check):
    U=Polynomial(mod['U_power']);z,w=leggauss(quad)
    r,s,a,c,A,D,B,E0=initial_sources(mod,z)
    ev,evec,P,P1,K=spectral(U,4,z,w,order,min(5,order))
    rhs=(4/3)*(P1.T*w)@A[1]-4*(P.T*(w*2*r[2]/r[0]))@A[0]
    rhs-=4*((P1/r[0,:,None]-P*r[1,:,None]/r[0,:,None]**2).T*w)@D[0]
    rhs+=16*(P.T*(w/r[0]))@B[0]
    # Solve the same signed inhomogeneous radial operator; a small spectral gap is always retained.
    _,R=np.linalg.qr(np.sqrt(w)[:,None]*P,mode='reduced')
    inv=solve_triangular(R,np.eye(order),lower=False);H=inv.T@K@inv
    zc=inv@solve((H+H.T)/2,inv.T@rhs,assume_a='sym')
    coeff=np.zeros(2*order-1);coeff[::2]=zc
    z,w=leggauss(check);r,s,a,c,A,D,B,E0=initial_sources(mod,z)
    P0=Legendre(coeff);s5=mul(mul(s,s),mul(mul(s,s),s))
    v=mul(s5[:3],jets(P0,z,2));f=v-A/3;q=(A-f)/4
    h=(mul(r[:2],deriv(A))-mul(deriv(r)[:2],A[:2])-4*D[:2]
       -mul(r[:2],deriv(f))-15*mul(deriv(r)[:2],f[:2]))/16
    h0p=-E0[0]/2+r[1]*A[1]
    f0=-A
    # W0's vertical derivative is determined; only dW0 enters the cubic forcing.
    p=np.arange(24)*2*np.pi/24
    Z=z[:,None];cc=np.cos(2*p);ss=np.sin(2*p);C4=np.cos(4*p);S4=np.sin(4*p)
    vvz=np.stack((a[1,:,None]*cc,-.5*a[1,:,None]*ss,c[1,:,None]*cc),axis=-1)
    vvp=np.stack((-1.5*a[0,:,None]*ss,np.zeros_like(Z*cc),-2*c[0,:,None]*ss),axis=-1)
    wwz=np.stack((f0[1,:,None]+f[1,:,None]*C4,q[1,:,None]*S4,h0p[:,None]+h[1,:,None]*C4),axis=-1)
    wwp=np.stack(((-4*f[0,:,None]-q[0,:,None])*S4,f0[0,:,None]+(f[0,:,None]+4*q[0,:,None])*C4,
                  -4*h[0,:,None]*S4),axis=-1)
    dot=lambda l,t:np.sum(l*t,axis=-1)
    ee=2*dot(vvz,wwz);ff=dot(vvz,wwp)+dot(vvp,wwz);gg=2*dot(vvp,wwp)
    u=-2*a[0]/r[0];v=2*(a[1]/r[0]-a[0]*r[1]/r[0]**2);d=-4*a[0]*r[2]/r[0]**2
    def functional(co,si):
        return np.sum(w*(u*(ee@co)+v*(ff@si)+d*(gg@co)))*(2/len(p))
    cubic=float(functional(cc,ss));companion=float(functional(ss,-cc))
    resid=2*(r[1]*f[1]+h[1]-B[0])/(1+r[1]**2)
    scale=float(max(np.max(abs(dot(vvz,vvz)/(1+r[1,:,None]**2))),np.max(abs(dot(vvp,vvp)/r[0,:,None]**2))))
    return dict(cubic=cubic,cubic_sine=companion,mode4_eigenvalues=ev.tolist(),
                normalized_zz_second_residual=float(np.max(abs(resid))),velocity_derivative_squared_scale=scale,
                fourth_angular_particular=coeff.tolist(),order=order,fit_quad=quad,check_quad=check)
