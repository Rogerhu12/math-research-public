"""Independent bounded rational Cartesian time fields and the three movable tails of the received time numerator."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import W
from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import product
import time
_template_start=time.perf_counter_ns()


def rational_tails():
    # Each row of an input control table determines numerator W_i B_i^7(s).
    # Return a true quotient extractor and three rank-one control-table corrections.
    L=np.full((3,8),Q(0),dtype=object)
    for i in range(8):
        n=[Q(0)]*8
        for j in range(i,8):
            n[j]=W[i]*comb(7,i)*comb(7-i,j-i)*(-1)**(j-i)
        for k in (7,6,5):
            d=k-4;L[d-1,i]=n[k];coef=n[k]
            n[k]-=coef;n[d+2]-=2*coef;n[d]-=coef
    modes=np.full((3,8),Q(0),dtype=object)
    for k in (1,2,3):
        power=[Q(0)]*8;power[k]=Q(3);power[k+2]=Q(-2);power[k+4]=Q(-1)
        for i in range(8):
            modes[k-1,i]=sum((power[j]*Q(comb(i,j),comb(7,j)) for j in range(i+1)),Q(0))/W[i]
    return L,modes


QUOTIENT,TAILS=rational_tails()
QF=QUOTIENT.astype(float)
MF=TAILS.astype(float)
TAIL_TEMPLATE_NS=time.perf_counter_ns()-_template_start


def adjusted(control,tail):
    if not np.any(tail):return control
    correction=(MF.T*tail)@QF
    return control+np.tensordot(correction,control,axes=(1,0))


def independent_rate(material,axis):
    # Both the full mesh and the GL4/8 raw tables already supply the six Cartesian
    # jets on the same radial material surface. Normalize that position to S^2.
    M=np.asarray(material)
    if M.ndim!=3 or M.shape[1:]!=(6,3):raise ValueError('one material surface position with both spatial derivatives required')
    x=M[:,0];r=np.linalg.norm(x,axis=1)
    if np.any(r<=0.):raise ValueError('the physical reference radius must be positive')
    m=x/r[:,None];ri=np.einsum('nd,nid->ni',m,M[:,1:3])
    dm=(M[:,1:3]-ri[:,:,None]*m[:,None])/r[:,None,None]
    c=np.empty((len(M),6));c[:,0]=.5+m[:,axis]/8.;c[:,1:3]=dm[:,:,axis]/8.
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
        proj=M[:,k]-np.einsum('nd,nd->n',m,M[:,k])[:,None]*m
        d2=(proj-ri[:,i,None]*dm[:,j]-ri[:,j,None]*dm[:,i])/r[:,None]
        d2-=m*np.einsum('nd,nd->n',dm[:,i],dm[:,j])[:,None]
        c[:,k]=d2[:,axis]/8.
    return c


def envelope(c,t,derivative=False):
    u=t*(1.-t)*c.copy();u[:,0]+=t;x=u[:,0];g=1.+x*x
    fac=1.
    f=fac/g**2;fp=-4.*fac*x/g**3;fpp=fac*(-4./g**3+24.*x*x/g**4)
    if derivative:
        f,fp,fpp=fp,fpp,fac*(72.*x/g**4-192.*x**3/g**5)
    z=np.empty_like(c);z[:,0]=f;z[:,1:3]=fp[:,None]*u[:,1:3]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        z[:,k]=fp*u[:,k]+fpp*u[:,i]*u[:,j]
    return z


def xyz_weights(t):
    w=np.array([comb(7,k)*t**k*(1.-t)**(7-k) for k in range(1,8)])
    w[-1]*=4.
    return w


def pole_numerator(t,rate,dc,axis):
    # The full analytic numerator and its delta derivative, including two material jets.
    h=t*(1.-t)
    v=h*rate.copy();v[:,0]+=t;dv=h*dc
    square=product(v,v[:,:,None])[:,:,0];square[:,0]-=1.
    N=np.zeros((len(rate),6,3));dN=np.zeros_like(N)
    N[:,:,axis]=h*square;N[:,:,(axis+1)%3]=-2*h*v
    dN[:,:,axis]=2*h*product(v,dv[:,:,None])[:,:,0];dN[:,:,(axis+1)%3]=-2*h*dv
    return N,dN


def actual_rate(c,delta):
    dc=c.copy()/2.;dc[:,0]-=.25
    return c+delta*dc,dc


def position(control,t,B,q,c,V,space,cart,axis,columns=False):
    from r938_a_material_dependent_clock_and_the_spatial_two_jets_of_the_complete_rational_history import spatial_at
    a=q[:-5];tail=q[-3:];effective=adjusted(control,tail)
    rate,dc=actual_rate(c,q[-4]);E=envelope(rate,t);scale=t*(1.-t)
    shift=scale*(B@a)
    special,delta_special=pole_numerator(t,rate,dc,axis)
    numerator=space@cart+shift[:,:,None]*V[None,None,:]+q[-5]*special
    if not columns:
        return spatial_at(effective,t,B,a)+product(E,numerator)
    _,J=spatial_at(effective,t,B,a,True)
    # For each clock column the numerator includes the material derivative of the bounded translating direction.
    J+=scale*product(E,B)[:,:,:,None]*V[None,None,None,:]
    ed=product(envelope(rate,t,True),scale*dc[:,:,None])[:,:,0]
    out=[product(E,special),product(ed,numerator)+q[-5]*product(E,delta_special)]
    coeff=np.tensordot(QF,control,axes=(1,0))
    for k in range(3):
        mode=MF[k,:,None,None,None]*coeff[k][None]
        out.append(spatial_at(mode,t,B,a))
    return np.concatenate((J,np.stack(out,axis=2)),axis=2),product(E,space)
