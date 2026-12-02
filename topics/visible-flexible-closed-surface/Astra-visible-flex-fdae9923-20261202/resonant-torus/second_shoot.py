import numpy as np
from math import pi,sin,cos,sqrt
from scipy.integrate import quad,solve_ivp
from scipy.optimize import root

def profile(y,c,d,k,g,p):
    v=2*pi*y if y<.5 else pi*(2*y-1)
    h=c if y<.5 else d
    # the extra matching control is supported on the inner half, vanishing to order 3 at its ends
    sv,cv=sin(v),cos(v)
    t=pi*y*y*(3-2*y)+h*sv**3
    tp=6*pi*y*(1-y)+6*pi*h*sv**2*cv
    if y<.5:
        t+=k*sv**3*cv
        tp+=2*pi*k*(3*sv**2*cv**2-sv**4)
    ell=1+g*(sqrt(tp*tp+.25)-4)
    return t,ell

def shoot(m,p,g,c,d,k=0,rad=2e-6,tol=7e-10,points=None):
    n=2*m
    co=lambda y:profile(y,c,d,k,g,p)
    r=p+quad(lambda y: co(y)[1]*sin(co(y)[0]),0,.5,epsabs=1e-12)[0]
    L=co(.5)[1]; b=1.5*pi
    A2=L*m*m*b/r
    H1=L*m*m/r
    H2=L*L*m*m*(m*m-1)/(2*r*r)
    C0=-m*m/(4*r); C1=-m*m*H1/(2*r)-C0*L/r
    C2=-m*m*(H1*H1+H2)/(2*r)+m*m*H1*L/r**2+2*C0*L**2/r**2
    M0=-m*H1/2;M1=-m*(H2+H1*H1)/2
    N0=H1*H1/4; N1=H1*H2/2
    S0=(L*C0+n*M0)/r-C1
    S1=(L*C1+n*M1)/r-(L*C0+n*M0)*L/r**2-C2
    Q=L*(n*n-1)/r
    a0=(S0+N0/L)/Q
    a1=-N0/L
    a2= -Q*a1 + Q*L/r*a0+S1
    h1=(a2+N1/L)/b
    def fun(y,Y):
        A,H,r,a,h,D,Z=Y
        ph,L=co(y); ss,cc=sin(ph),cos(ph)
        Ap=-L*((m*m-1)*ss*A+m*m*cc*H)/r;Hp=-ss/cc*Ap
        U=-(m-1/m)*A; W=-m*H
        Up=-(m-1/m)*Ap; Wp=-m*Hp
        C=-(U*U+W*W)/(4*r)
        Cp=-(U*Up+W*Wp)/(2*r)-C*L*ss/r
        M=(Ap*U+Hp*W)/2;N=((1-1/m**2)*Ap*Ap+Hp*Hp)/4
        ap=-L*((n*n-1)*ss*a+n*n*cc*h)/r+(L*ss*C+n*M)/r-Cp
        hp=-(ss*ap+N/L)/cc
        Dp=-L*((n*n-1)*ss*D+n*n*cc*Z)/r
        Zp=-ss/cc*Dp
        return Ap,Hp,L*ss,ap,hp,Dp,Zp
    ends=[]
    values=None if points is None else np.zeros((len(points),7))
    for sg in [-1,1]:
        e=sg*rad
        Y0=(A2*e**2/2,1+H1*e+H2*e**2/2,r+L*e,a0+a1*e+a2*e**2/2,h1*e,L*n*n*b*e**2/(2*r),1+L*n*n/r*e)
        sol=solve_ivp(fun,(.5+e,.5+.5*sg),Y0,rtol=tol,atol=tol*.001,method='DOP853',dense_output=points is not None)
        if not sol.success:raise ValueError(sol.message)
        ends.append(sol.y[:,-1])
        if points is not None:
            use=points<.5 if sg<0 else points>.5
            assert np.all(np.abs(points[use]-.5)>=rad)
            if np.any(use): values[use]=sol.sol(points[use]).T
    ends=np.array(ends)
    t=-ends[1,4]/ends[1,6]
    defect=ends[0,4]+t*ends[0,6]
    # scaled by neutral initial units only; all quantities are still second-order height coefficients
    if points is not None:
        values[points==.5]=[0,1,r,a0,0,0,1]
        return values[:,0],values[:,1],values[:,2],values[:,3]+t*values[:,5],values[:,4]+t*values[:,6]
    return np.array([ends[0,1],ends[1,1],defect]),ends,t

if __name__=='__main__':
    m,p,g=3,.17,.1
    c,d=-.4602768412075518,.7955497504675053
    for rad,tol in ((1e-5,5e-9),(2e-6,7e-10),(3e-7,1e-11)):
        z,ends,t=shoot(m,p,g,c,d,rad=rad,tol=tol)
        print("start",rad,"three residuals",z,"outer-cancel h6",t,flush=True)
    for k in np.arange(-.25,.251,.05):
        def first(v):
            try: return shoot(m,p,g,*v,k,tol=3e-8)[0][:2]
            except ArithmeticError: return (1e2,1e2)
        s=root(first,(c,d),tol=1e-7)
        if s.success:
            z,_,t=shoot(m,p,g,*s.x,k)
            print("k,c,d,inner",k,*s.x,z[2],"h6",t,flush=True)
