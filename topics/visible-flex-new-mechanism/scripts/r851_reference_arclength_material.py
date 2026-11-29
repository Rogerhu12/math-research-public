"""The physical reference meridian length is independent of the short angular chart reparametrization."""
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from scipy.interpolate import BPoly
from r851_true_outer_material_and_full_depth_basis import T0,RB,RATE_END,CUT,SIM
from r851_physical_ray_fillets import T,INITIAL_RATE

LENGTH=1.52
P=Polynomial([0.,1.])
STEP=10*P**3-15*P**4+6*P**5
CENTRAL_WINDOW=64*(P*(1-P))**3*(1-STEP(Polynomial([0.,1/T0])))
def controls(value,first,second,end,slope,curvature,length):
    return np.array((value,value+length*first/5,value+2*length*first/5+length**2*second/20,
                     end-2*length*slope/5+length**2*curvature/20,end-length*slope/5,end))
def reference(t,tail):
    rcut=RB-SIM*CUT
    wi=CUT**4/2;w1=2*CUT**3;w2=6*CUT**2
    v=np.hypot(1.,wi);R1=1/v;R2=wi*w1/(SIM*v**4)
    m1=-RATE_END**2*wi*w1/(SIM*v)
    m2=RATE_END**3/SIM**2*(w1**2/v**3+wi*w2/v)
    b=controls(INITIAL_RATE*(1+T*T),2*T*INITIAL_RATE**2,2*INITIAL_RATE**3,
               RATE_END*v,m1,m2,T0)
    amp=140*(LENGTH/T0-b.mean())
    if min(b)<=0 or amp<=0:raise ValueError('reference traversal is not positive')
    g=BPoly(b[:,None],[0.,T0]);z=np.clip(t,0.,T0);u=z/T0
    bump=(P*(1-P))**3
    m=g(z)+amp*bump(u)
    mt=g.derivative()(z)+amp*bump.deriv()(u)/T0
    ell=g.antiderivative()(z)+amp*T0*bump.integ()(u)
    a=controls(T*(1+T*T),(1+3*T*T)/(1+T*T),4*T/(1+T*T)**3,rcut,R1,R2,LENGTH)
    R=BPoly(a[:,None],[0.,LENGTH]);rv=R(ell);rs=R.derivative()(ell);rss=R.derivative(2)(ell)
    theoretical_bound=20*np.max(np.abs(np.diff(a,2)))/(LENGTH**2*np.min(a))
    if min(a)<=.39 or theoretical_bound>=65:raise ValueError('reference intrinsic curvature controls')
    inner=t<T0;wb=tail[:,4];wd=tail[:,5];v=np.hypot(1.,wb)
    return np.stack((np.where(inner,m,RATE_END*v),
        np.where(inner,mt,-RATE_END**2*wb*wd/(SIM*v)),np.where(inner,rv,tail[:,0]),
        np.where(inner,rs*m,RATE_END),np.where(inner,rss*m*m+rs*mt,0.))),float(theoretical_bound)
def design_tables(t,degree):
    columns=[]
    for k in range(degree+1):
        C=Chebyshev.basis(k,domain=[0.,1.]).convert(kind=Polynomial)
        p=.30*CENTRAL_WINDOW*C
        columns.append([np.where(t<T0,p.deriv(j)(t),0.) for j in range(3)])
    return np.moveaxis(np.asarray(columns),0,2)
def check(reference_tables,d,q):
    m0,mt0,r0,rt0,rtt0=reference_tables;a,b=q.reshape(2,-1)
    am,ap,_=np.einsum('kti,i->kt',d,a);br,bp,bpp=np.einsum('kti,i->kt',d,b)
    m=m0*np.exp(am);mt=(mt0+m0*ap)*np.exp(am)
    R=r0*np.exp(br);Rt=(rt0+r0*bp)*np.exp(br)
    Rtt=(rtt0+2*rt0*bp+r0*(bpp+bp**2))*np.exp(br)
    K=-(Rtt-Rt*mt/m)/(m*m*R)
    return K
