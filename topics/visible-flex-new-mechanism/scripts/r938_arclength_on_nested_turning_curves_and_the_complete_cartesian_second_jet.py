"""Horizontal arclength on a height-graded U. All six Cartesian entries come from the same position."""
from functools import lru_cache
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,compose,prod
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import smooth_jet
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S
from r938_one_weakly_bent_reference_and_its_polynomial_planar_velocity_fields import (
    LEFT,RIGHT,KNOTS,WEAK,PSI,angle_polynomial,clock_jet,quadrature)

def shifted_argument(U,H,A,right_material):
    clock=angle_polynomial();x,raw_dx=clock_jet(U);ha=prod(H,A)
    rhs=right_material+np.pi*ha/2
    a=ha[:,0]*np.pi
    lo=rhs[:,0]-np.maximum(a,0.);hi=rhs[:,0]-np.minimum(a,0.)
    for _ in range(52):
        v=(lo+hi)/2;xv=clock(np.clip(v,LEFT,RIGHT))
        under=v+a*xv<rhs[:,0]
        lo=np.where(under,v,lo);hi=np.where(under,hi,v)
    V=constant((lo+hi)/2)
    xv,dxv=clock_jet(V)
    den=1+a*dxv
    if np.min(den)<=.92:raise ValueError('the actual graded inverse lost its positive slope')
    def difference():return V+np.pi*prod(ha,clock_jet(V)[0])-rhs
    err=difference()
    if abs(err[:,0]).max()>2.e-13:raise ArithmeticError('the actual horizontal arclength inverse is unresolved')
    V[:,1:3]-=err[:,1:3]/den[:,None]
    V[:,3:]-=difference()[:,3:]/den[:,None]
    return V,float(np.max(abs(difference())))

def moments(v,n=42):
    """All full/partial integrals of x(s)^j. x is degree six and the 128-point rule is exact through j=42."""
    nodes,weights=quadrature();clock=angle_polynomial()
    I=np.zeros((len(v),n+1));I[:,0]=np.minimum(v-LEFT,0.)
    I+=np.maximum(v-RIGHT,0.)[:,None]
    def evaluate(lo,h):
        z=clock(lo+h[:,None]*nodes)
        p=np.ones_like(z);out=np.empty((len(h),n+1))
        for j in range(n+1):
            out[:,j]=h*(p@weights);p*=z
        return out
    for l,r in zip(KNOTS[:-1],KNOTS[1:]):
        whole=v>=r
        if whole.any():I[whole]+=evaluate(l,np.array([r-l]))[0]
        ids=np.flatnonzero((v>l)&(v<r))
        for i in range(0,len(ids),256):
            j=ids[i:i+256];I[j]+=evaluate(l,v[j]-l)
    return I

def coefficients(a):
    k=-1j*np.pi
    c=np.ones((len(a),39),dtype=complex)
    for j in range(1,39):c[:,j]=c[:,j-1]*(k*a/j)
    d=np.zeros_like(c);dd=np.zeros_like(c);d[:,1:]=k*c[:,:-1];dd[:,2:]=k*k*c[:,:-2]
    end=np.exp(k*a);end=np.where(a==1,-1.+0j,end)
    for poly,target in ((c,end),(d,k*end),(dd,k*k*end)):
        poly[:,1]+=target-poly.sum(axis=1)
    return c,d,dd

def partials(V,A,X,dx,I,C,offset=0j):
    c,d,dd=C;xx=X[:,0];degrees=np.arange(c.shape[1]);powers=xx[:,None]**degrees
    def row(a,b):return np.einsum('ij,ij->i',a,b)
    Iv=I[:,:len(degrees)]
    p=offset+row(c,Iv);pu=row(c,powers);pa=row(d,Iv)
    puu=row(c[:,1:]*degrees[None,1:],powers[:,:-1])*dx
    pua=row(d,powers);paa=row(dd,Iv)
    G=compose(V,p,pu,puu)+compose(A,np.zeros(len(V),complex),pa,paa)
    for m,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        G[:,m]+=pua*(V[:,i]*A[:,j]+V[:,j]*A[:,i])
    return G

def mode_coefficients(C,psi):
    result=[]
    for c in C:
        a=np.zeros((len(c),c.shape[1]+len(psi)-1),complex)
        for j,mass in enumerate(psi):a[:,j:j+c.shape[1]]+=(-1j*mass)*c
        result.append(a)
    return result

def field(F,t,mode):
    U,Y,Z=np.moveaxis(F,-1,0);H=Z+constant(1.);one=constant(np.ones(len(F)))
    strength=(1.-WEAK)*S(t)
    A=constant(WEAK)+strength*(one-smooth_jet((H-constant(.05))/.80) if mode=='nested' else one)
    beta=(.08*S(t) if mode=='yaw' else 0.)*smooth_jet((H-constant(.08))/.72)
    cb=compose(beta,np.cos(beta[:,0]),-np.sin(beta[:,0]),-np.cos(beta[:,0]))
    sb=compose(beta,np.sin(beta[:,0]),np.cos(beta[:,0]),-np.sin(beta[:,0]))
    raw_x=U+np.pi*WEAK*prod(H,clock_jet(U)[0]-constant(.5))
    right_material=prod(cb,raw_x)-prod(sb,Y)
    plane_y=prod(sb,raw_x)+prod(cb,Y)
    V,err=shifted_argument(U,H,A,right_material)
    X,dx=clock_jet(V);I=moments(V[:,0]);C=coefficients(A[:,0])
    center=partials(V,A,X,dx,I,C,LEFT-1j)
    angle=np.pi*prod(A,X)
    e=np.exp(-1j*angle[:,0])
    tangent=compose(angle,e,-1j*e,-e);normal=1j*tangent
    z=center+prod(H,normal)
    actual=np.stack((z.real,plane_y,z.imag),axis=-1)
    curves=[]
    for psi in PSI:
        p=np.polynomial.polynomial
        psi_jet=compose(X,p.polyval(X[:,0],psi),p.polyval(X[:,0],p.polyder(psi)),p.polyval(X[:,0],p.polyder(psi,2)))
        g=partials(V,A,X,dx,I,mode_coefficients(C,psi))+prod(H,prod(psi_jet,tangent))
        curves.extend((g.real,g.imag))
    return actual,curves,err
