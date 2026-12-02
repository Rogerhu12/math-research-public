"""Independent multiprecision pieces of the stated analytic meridian and GL64 derivatives."""
import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from finite_twojet import meridian

def integrand(x,left):
    c=mp.mpf('-.5014824793677607') if left else mp.mpf('.7931279734076653')
    k=mp.mpf('.06410821791077513') if left else mp.mpf(0)
    v=2*mp.pi*x if left else mp.pi*(2*x-1);s,t=mp.sin(v),mp.cos(v)
    phi=mp.pi*x*x*(3-2*x)+c*s**3+k*s**3*t
    phi1=6*mp.pi*x*(1-x)+6*mp.pi*c*s*s*t+2*mp.pi*k*(3*s*s*t*t-s**4)
    ell=1+(mp.sqrt(phi1**2+mp.mpf('.25'))-4)/10
    return ell*mp.exp(1j*(mp.pi/2-phi))  # real=dr, imaginary=dz

def check(ystr,precision,div):
    mp.mp.dps=precision;y=mp.mpf(ystr);ans=mp.mpc('.17','.061')
    for a,b,left in [(mp.mpf(0),min(y,mp.mpf('.5')),True),(mp.mpf('.5'),y,False)]:
        if b<=a:continue
        x=[a+(b-a)*j/div for j in range(div+1)]
        ans+=mp.quad(lambda v:integrand(v,left),x)
    x,w=leggauss(64);xa=mp.mpf('.5') if y>mp.mpf('.5') else mp.mpf(0);h=y-xa
    dg=mp.mpc(0)
    for n,wt in zip(x,w):
        t=(1+mp.mpf(float(n)))/2;v=xa+h*t
        dg+=mp.mpf(float(wt))*(integrand(v,xa==0)+h*t*mp.diff(lambda z:integrand(z,xa==0),v))/2
    rv,zv,_,_=meridian(np.array([float(y)]));legacy=mp.mpc(float(rv[0]),float(zv[0]))
    print(ystr,precision,div,'integral',mp.nstr(ans,30),'GL64-minus-truth',mp.nstr(legacy-ans,17),
          'GL64-position-derivative-minus-declared-analytic',mp.nstr(dg-integrand(y,xa==0),17),flush=True)
if __name__=='__main__':
    for d,n in [(35,8),(50,17)]:
        for y in ['.821','1']:check(y,d,n)
