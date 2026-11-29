"""Directed ordinary-to-deep attachment of the true Stiefel latitude.

Use exact dyadic representations of the saved pre-polar jets. All Fourier convolutions
of the attached curve are finite. The original nonlinear cap and ray estimates are inputs.
"""
from fractions import Fraction
from flint import acb,arb,fmpq,ctx
import numpy as np
from r734_true_dyadic_tail import I,ONE,ZERO,L0,B,monotone_trans
from r772_paid_true_ray import into_interval,RATIOS
from r785_continuous_cap_and_bridge_bounds import as_bound
from r785_saved_bridge_rows import LEFT
from r792_true_registered_deep_cap import registration_bound


def ar(x):
    a,b=float(x).as_integer_ratio()
    return arb(fmpq(a,b))


def cc(x):
    return acb(ar(np.real(x)),ar(np.imag(x)))


class Jet:
    def __init__(self,v,d=0,h=0):
        self.v=acb(v);self.d=acb(d);self.h=acb(h)

    @staticmethod
    def lift(x):
        return x if isinstance(x,Jet) else Jet(x)

    def __add__(self,other):
        b=self.lift(other);return Jet(self.v+b.v,self.d+b.d,self.h+b.h)

    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.h)
    def __sub__(self,x):return self+(-self.lift(x))
    def __rsub__(self,x):return self.lift(x)+(-self)
    def __mul__(self,other):
        b=self.lift(other);return Jet(self.v*b.v,self.d*b.v+self.v*b.d,self.h*b.v+2*self.d*b.d+self.v*b.h)
    __rmul__=__mul__
    def conj(self):return Jet(self.v.conjugate(),self.d.conjugate(),self.h.conjugate())
    def inv(self):
        v=1/self.v;return Jet(v,-self.d*v**2,2*self.d**2*v**3-self.h*v**2)
    def __truediv__(self,b):return self*self.lift(b).inv()
    def root(self):
        if not self.v.real>0 or not self.v.imag.contains(0):raise ArithmeticError('Uncertified positive Gram square-root.')
        v=acb(self.v.real.sqrt());d=self.d/(2*v)
        return Jet(v,d,(self.h-2*d*d)/(2*v))
    def three(self):return (self.v,self.d,self.h)


def invsqrt(z):
    a=sum((p.conj()*p for p,q in z),Jet(0));b=sum((p.conj()*q for p,q in z),Jet(0))
    d=sum((q.conj()*q for p,q in z),Jet(0));c=b.conj();s=(a*d-b*c).root()
    t=(a+d+2*s).root();det=(a+s)*(d+s)-b*c
    return [[t*(d+s)/det,-t*b/det],[-t*c/det,t*(a+s)/det]]


def up(v):
    x=abs(v).upper();f=float(x)
    if f==0 and x==0:return ZERO
    if not np.isfinite(f):raise ArithmeticError('Unbounded enclosures at a cap trace.')
    for _ in range(8):
        f=np.nextafter(f,np.inf)
        if ar(f)>x:return I(float(f))
    raise ArithmeticError('No directed Decimal majorant for the computed Acb norm.')


def coefficients(transfer,old,side):
    i=1 if side==-1 else -2
    zs=transfer['z'][:,i];z=[[Jet(*[cc(v) for v in zs[:,j,k]]) for k in range(2)] for j in range(zs.shape[1])]
    l=invsqrt(z);x=[[p*l[0][k]+q*l[1][k] for k in range(2)] for p,q in z];n=len(x);J={};V={}
    for j in range(-n+1,n):
        h=(Jet(0),Jet(0),Jet(0),Jet(0))
        for a,(p,q) in enumerate(x):
            b=a-j
            if not 0<=b<n:continue
            u,v=(y.conj() for y in x[b])
            h=tuple(q0+q1 for q0,q1 in zip(h,(p*u,p*v,q*u,q*v)))
        A,L,R,D=h
        J[j]=(A+D)/2;V[j]=[(L+R)/2,(L-R)/acb(0,2),(A-D)/2]
    prim={j:[a/acb(0,j) for a in vals] for j,vals in V.items() if j}
    mean=[sum((vals[k]*J[-j] for j,vals in prim.items()),Jet(0)) for k in range(3)]
    prim[0]=[-q for q in mean]
    # The positive dyadic seam is an exact rational material label; IEEE label error
    # is kept in the original old raw coefficients. Radius multiplies P in the new curve.
    rho=RATIOS[side];rad=rho*(Fraction(11,50)-side*LEFT);r=Jet(arb(fmpq(rad.numerator,rad.denominator)),1)
    cent=transfer['body_centroid'][:,i];oldc=old['raw'][:,i]
    result={}
    degree=max(n-1,(oldc.shape[1]-1)//2)
    for j in range(-degree,degree+1):
        row=[]
        for k in range(3):
            p=r*prim.get(j,[Jet(0)]*3)[k]
            if j==0:
                p+=Jet(*map(cc,cent[:,k]))+cc(old['origin'][k])
                q=Jet(*map(cc,oldc[:,0,k]))
            elif 2*abs(j)<oldc.shape[1]:
                co=Jet(*map(cc,oldc[:,2*abs(j)-1,k]));si=Jet(*map(cc,oldc[:,2*abs(j),k]))
                q=(co+si*acb(0,-1 if j>0 else 1))/2
            else:q=Jet(0)
            row.append(p-q)
        result[j]=row
    return result


def cap(transfer,old,prior,raw,side):
    ctx.prec=224
    old_attach=prior['ordinary_hermite_endpoint_correction'];d=coefficients(transfer,old,side)
    bounds=[[sum((up(a.three()[i])*abs(j)**k for j,row in d.items() for a in row),ZERO)
             for k in range(3)] for i in range(3)]
    h=into_interval(RATIOS[side]*LEFT/2);err=[[ZERO]*3 for i in range(3)]
    for k in range(3):
        a,b,c=[row[k] for row in bounds];y=a+h*b+h*h*c/2;v=b+h*c
        for i,term in enumerate((y,15*y/(8*h)+v,6*y/h**2+15*v/(4*h)+c)):
            err[i][k]=term+as_bound(old_attach['whole_correction'][i][k])
    rho=into_interval(RATIOS[side]);lo=rho*(B-L0);hi=rho*(B+L0);L=into_interval(LEFT)
    wm=8*L**3;wpm=wm*(10/L+15*B*monotone_trans(1024/L**2,'ln')/(4*L**2))/rho
    mdev=[as_bound(v) for v in raw['middle_to_first_measured_radius']['deviation']]
    corr=(err[0][0],err[1][0],err[0][1]/lo,err[2][0],err[1][1]/lo,err[0][2]/lo**2)
    origin=monotone_trans(sum((I(float(z))**2 for z in old['origin']),ZERO),'sqrt')
    middle=registration_bound(lo,hi,wm,wpm,rho*L*wm,[a+b for a,b in zip(mdev,corr)],3*mdev[3]+err[2][1],origin)
    return {**prior,'available':bool(prior['deep']['available'] and prior['cap_splice']['available'] and middle['available']),
            'whole_true_ray_collar':middle,'additional_spinor_trace_majorant':[[v.bounds() for v in row] for row in bounds],
            'total_C2_splice':[[v.bounds() for v in row] for row in err],
            'angular_tangent_half_space_in_exact_lift_on_rims':None,
            'reflection_on_only_two_attachments':True,'original_nonlinear_deep_replayed':0}
