"""Enclose the control values of the canonical double primitive of each saved, finite angular acceleration."""
from fractions import Fraction as Q
import numpy as np
import r938_enclose_every_horizontal_curvature_of_the_two_stored_wide_support_control_nets as certificate

def primitive(P,N):
    n,m=P.acc.shape;out=np.zeros((4*(n-1),m),complex);err=[Q(0) for _ in range(4*(n-1))]
    Z=[Q(float(t)) for t in P.z];H=np.diff(P.z)
    for k in range(m):
        for imag in (False,True):
            a=[Q(float(v.imag if imag else v.real)) for v in P.acc[:,k]]
            h=Q(float(P.pos[0,k].imag if imag else P.pos[0,k].real));p=Q(float(P.vel[0,k].imag if imag else P.vel[0,k].real))
            for i in range(n-1):
                d=Z[i+1]-Z[i];b1=h+d*p/3;b2=h+2*d*p/3+d*d*a[i]/6
                nxt=h+d*p+d*d*(2*a[i]+a[i+1])/6
                for j,B in enumerate((h,b1,b2,nxt)):
                    ix=4*i+j;v=float(B);out[ix,k]+=1j*v if imag else v
                    err[ix]+=abs(B-Q(v))*abs(1-k*k)
                h=nxt;p+=d*(a[i]+a[i+1])/2
    r=certificate.verify(out,N);loss=max(err);floor=Q(r['minimum_lower'])-loss
    return dict(lower=str(floor),upper=str(Q(r['maximum_upper'])+loss),positive=floor>0,radial_intervals=n-1,angular_degree=m-1,
                trig_grid=N,rounded_control_error=float(loss))
