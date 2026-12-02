"""Physical angular Jacobi shooting from the horizontal ring of the thick torus."""
from math import pi,sin,cos,sqrt
from scipy.integrate import quad,solve_ivp

p=.17
g=.1
c=-.4602768412075518
d=.7955497504675053
m=3

def coefficients(y,c,d):
    f,v=(c,2*pi*y) if y<=.5 else (d,pi*(2*y-1))
    ph=pi*y*y*(3-2*y)+f*sin(v)**3
    ph_y=6*pi*y*(1-y)+6*pi*f*sin(v)**2*cos(v)
    ell=1+g*(sqrt(ph_y**2+.25)-4)
    return ph,ell

def shoot(c,d,delta,tol):
    rstar=p+quad(lambda y: coefficients(y,c,d)[1]*sin(coefficients(y,c,d)[0]),0,.5,epsabs=2e-14)[0]
    ellstar=coefficients(.5,c,d)[1]
    def rhs(y,state):
        a,h,r=state
        ph,ell=coefficients(y,c,d)
        da=-ell*((m*m-1)*sin(ph)*a+m*m*cos(ph)*h)/r
        return da,-sin(ph)/cos(ph)*da,ell*sin(ph)
    result=[]
    for end in (0.,1.):
        e=delta if end else -delta
        start=(ellstar*m*m*1.5*pi*e**2/(2*rstar),1+ellstar*m*m*e/rstar,rstar+ellstar*e)
        t=solve_ivp(rhs,(.5+e,end),start,rtol=tol,atol=.001*tol,method='DOP853')
        if not t.success: raise ArithmeticError(t.message)
        result.append(tuple(t.y[:,-1]))
    return result

if __name__=='__main__':
    for delta,tol in ((1e-5,1e-10),(2e-6,1e-11),(2e-7,3e-12),(4e-8,6e-13)):
        print('delta',delta,'tolerance',tol,'endpoints',shoot(c,d,delta,tol))
