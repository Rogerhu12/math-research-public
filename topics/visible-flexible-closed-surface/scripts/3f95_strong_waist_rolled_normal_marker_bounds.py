"""Rational budgets for normal marks on the analytic, developed R419 annulus."""
from fractions import Fraction as Q
import json

def budget():
    K=Q(2462,1000);r=Q(3,1000);amp=Q(1,10**7)
    # q^p <= q for 13/12 <= p <= 4/3, and the indicated extrema are exact.
    A=amp*Q(6**6,7**7)
    c=Q(5**5,6**6);d=Q(16,729)
    F=Q(4,3)+6*c
    H=Q(4,9)+16*c+30*d
    gradient=2*amp*F/r
    hessian=amp*(2*F+4*H)/(r*r)
    # |beta''|<100 via two exact chain differentiations. w=sqrt(cos^2(l)+l'^2).
    ell=Q(1,64);ell1=3*ell;ell2=9*ell;ell3=27*ell
    w0=1-ell**2/2;k=Q(1001,1000);lam0=Q(3119,100000);lam1=Q(313,10000)
    y1=2*ell*ell1+2*ell1*ell2
    y2=2*ell1**2+2*ell*ell2+2*ell2**2+2*ell1*ell3
    w1=y1/(2*w0);w2=y2/(2*w0)+y1**2/(4*w0**3)
    h0=1+2*ell1**2;h1=2*ell*ell1+4*ell1*ell2
    h2=2*ell1**2+2*ell*ell2+4*ell2**2+4*ell1*ell3
    U=h0*ell+9*ell
    U1=h1*ell+h0*ell1+9*(ell**2*ell1+ell1)
    U2=h2*ell+2*h1*ell1+h0*(ell2+ell*ell1**2)+9*((ell1**2+ell*ell2)*ell+2*ell*ell1**2+ell2)
    b1=k/lam0*(U1/w0**3+3*U*w1/w0**4)
    b2=k/lam0*(U2/w0**3+6*U1*w1/w0**4+3*U*w2/w0**4+12*U*w1**2/w0**5)
    beta2=(k/w0)**2*(b2+b1*w1/w0)
    assert beta2<100
    b=Q(404,100);bp=Q(123,10);J=Q(2202,10000);v=Q(27,1000)
    # For world material Cartesian derivatives the material target q has zero Hessian.
    ai=Q(417,100)/J
    assert Q(417,100)**2>1+b*b
    vi=1+v*b*ai
    qaa=Q(51,50)+v*(1+2*bp)+v*(b+beta2)
    qav=b+1+bp
    aii=ai*(qaa*ai**2+2*qav*ai*vi)
    n1=lam1*Q(417,100);n2=lam1*(bp+b*(1+lam1*b)+k)
    nH=n2*ai**2+n1*aii
    metric=2*A*K+(A*K)**2
    # In exact Cartesian material coordinates Y is an isometry and ||D²Y||<=K.
    lower=1-A*K
    shape=(K+hessian+2*gradient*K+A*nH)/lower**2
    assert 0<lower and metric<Q(28,10**9) and shape<Q(261,100)
    alpha=Q(1,64)
    wave=Q(51,50)*Q(2,3)*(alpha-alpha**3/6)*(1-alpha**2/2)/(1+2*alpha**2+alpha**4/12)
    chord=2*(wave-Q(1,100)*6*alpha)
    assert chord>Q(193,10000)
    return dict(marker_chord_change_lower=str(chord),mark_height_upper=float(A),mark_gradient_upper=float(gradient),mark_hessian_upper=float(hessian),
                beta_second_upper=float(beta2),normal_hessian_upper=float(nH),
                full_marked_relative_gram=str(metric),curvature_bound=str(shape),K_upper=float(shape))
if __name__=='__main__':print(json.dumps(budget()))
