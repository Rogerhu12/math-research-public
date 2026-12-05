"""Darboux model on a flat polar corner. Coordinates are meridian and tangent arclength."""
from math import copysign
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import beta

W = -.7
NORMALIZER = beta(.5, .3)
POWER = 1.25
FACTOR = .8 * 4**.25

def moment(P, order, index=0):
    """Average z^index (P+z)_+^order under the normalized EPD weight."""
    if P <= -1:
        return 0.
    if P == 1 and index == 0:
        return 2**(1+2*W+order)*beta(1+W+order,1+W)/NORMALIZER
    if P < 1:
        start = -P
        width = 1-start
        def smooth(u):
            return (start+width*u)**index*(1+start+width*u)**W
        integral = quad(smooth,0,1,weight='alg',wvar=(order,W),epsabs=1e-12)[0]
        return width**(1+order+W)*integral/NORMALIZER
    def smooth(z):
        return z**index*(P+z)**order
    return quad(smooth,-1,1,weight='alg',wvar=(W,W),epsabs=1e-12)[0]/NORMALIZER

def dual(s,P,k,right,left):
    """Return t, U, U_t, U_tt, U_st, U_ss. left=0 selects the positive half-branch."""
    speed = k**.5*s**1.5
    tau = .4*speed*s
    cr = FACTOR*right**(-.25)
    cl = FACTOR*left**(-.25) if left else 0.
    def both(order,sign=1,index=0):
        val = cr*moment(P,order,index)
        if cl:
            val += sign*cl*moment(-P,order,index)
        return val
    p = tau*P
    t = POWER*tau**.25*both(.25,-1)
    U = -tau**POWER*both(POWER)+p*t
    pre = -POWER*.25*tau**(-.75)
    if abs(P)==1:
        side = cr if P==1 else cl
        J = P*pre*side*moment(1,.25)
        return t,U,p,0.,P*speed,2*P*speed**2*J
    A = pre*both(-.75)
    B = pre*both(-.75,-1,1)
    return t,U,p,-1/A,-speed*B/A,speed**2*(A-B*B/A)

def height(s,t,k,cplus,cminus):
    """Height and physical Hessian of the exact model for arbitrary nonzero signed rim coefficients."""
    if min(k,abs(cplus),abs(cminus))<=0:
        raise ValueError('positive k and nonzero rim coefficients required')
    if s<=0:
        c = cplus if t>=0 else cminus
        return c*abs(t)**5/20,c*abs(t)**3,0.,0.
    sign = copysign(1.,cplus)
    right,left = sign*cplus,sign*cminus
    reflected = left<0 and t<0
    if left<0:
        right = abs(left) if reflected else right
        left = 0.
    target = abs(t) if reflected else t
    if not left and target==0:
        return 0.,0.,-sign*k**.5*s**1.5,0.
    def gap(P):
        return dual(s,P,k,right,left)[0]-target
    lo,hi = (-1. if not left else -2.),2.
    while gap(lo)>0:
        lo *= 2
    while gap(hi)<0:
        hi *= 2
    P = brentq(gap,lo,hi,xtol=5e-15)
    _,U,_,tt,st,ss = dual(s,P,k,right,left)
    flip = -1 if reflected else 1
    return sign*flip*U,sign*flip*tt,sign*st,sign*flip*ss

if __name__=='__main__':
    for left,points in [(1,[0,.75,1,1.5]),(0,[-.999,-.975,0,1])]:
        for P in points:
            t,U,p,tt,st,ss=dual(1,P,1,1,left)
            print(left,P,t,U-t**5/20,tt,st,ss,ss*tt-st**2)
