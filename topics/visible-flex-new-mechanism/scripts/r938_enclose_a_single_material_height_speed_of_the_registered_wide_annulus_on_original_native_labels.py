"""Isolate the material height obstruction on the actual original angular labels and the frozen reference."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from flint import arb
import r938_transport_a_bounded_physical_wide_annulus_to_an_earlier_native_shoulder_section_and_its_original_metric as build

def a(x):
    f=x if isinstance(x,Q) else Q(x)
    return arb(f.numerator)/f.denominator

def value(c,t):
    c=list(c)
    while len(c)>1:c=[(1-t)*v+t*w for v,w in zip(c,c[1:])]
    return c[0]

def six(lo,hi,h):
    z,v,b=lo;Z,V,B=hi
    return [z,z+h*v/5,z+2*h*v/5+h*h*b/20,Z-2*h*V/5+h*h*B/20,Z-h*V/5,Z]

def angular_sum(data,j,period):
    # The real positive-frequency convention includes DC and the single Nyquist frequency as stored.
    angles=[arb.pi()*2*((j*i)%period)/period for i in range(period)]
    by=[]
    for comp in data:
        real=[sum((Q(float(v)) for v in comp[k::period].real),Q(0)) for k in range(period)]
        imag=[sum((Q(float(v)) for v in comp[k::period].imag),Q(0)) for k in range(period)]
        by.append(sum((a(r)*t.cos()-a(b)*t.sin() for r,b,t in zip(real,imag,angles)),arb(0)))
    return by

def cap_height(v,t,u):
    S,H,cut,h,axis,L=v
    S,H,cut,h,L=map(a,(S,H,cut,h,L))
    theta=cut+(1-t)*L/S;s=theta.sin();c=theta.cos()
    cs,sn=u.cos(),u.sin()
    if int(axis):cs,sn=sn,-cs
    b=(1-(s*sn)**2).sqrt();d=-s*c*sn**2/b
    dd=-(c*c-s*s)*sn**2/b-(s*c*sn**2)**2/b**3
    w=(s*cs/c).atan()/h;dw=cs/(h*b**2);ddw=2*cs*s*c*sn**2/(h*b**4)
    C=w.cos();N=w.sin()
    return [H-S*h+S*h*b*C,-L*h*(d*C-b*N*dw),
            L*L*h/S*((dd-b*dw*dw)*C-(2*d*dw+b*ddw)*N)]

def read(native,knots,state,cap,ring,period=16):
    K=[Q(float(x)) for x in knots];lo,hi=K[0],K[-1];h=hi-lo;L=Q(float(cap[-1]))
    raw=native['jets'];N=raw.shape[2]
    if N%period:raise ValueError('Requested angles must be original native material labels')
    lower,_=build.trace_table(native,float(L),ring,float(lo))
    tables=np.stack([v[0,:,2] for v in lower.coefficients(np.array([float(lo)]))])
    zero=arb(0);winner=None;records=[]
    tlist=[Q(k,64) for k in range(22,46) if lo<Q(k,64)<hi]
    alpha=[]
    for t in tlist:
        i=next(i for i in range(len(K)-1) if K[i]<=t<=K[i+1]);width=K[i+1]-K[i]
        d=[Q(float(v)) for v in state[0]]
        ctrl=six(d[3*i:3*i+3],d[3*i+3:3*i+6],width)
        alpha.append(a(value(ctrl,(t-K[i])/width)))
    for j in range(period//4+1):
        u=2*arb.pi()*j/period;right=cap_height(cap,a(hi),u)
        supplied=[a(float(raw[ring,index,j*N//period,2]))*a(L)**k for k,index in enumerate((0,1,3))]
        actual=angular_sum(tables,j,period)
        # Enclose both the exact Hermite nodal interpretation and this program's reconstructed binary Fourier coefficients.
        lc=[[min(a0.lower(),b0.lower()),max(a0.upper(),b0.upper())] for a0,b0 in zip(supplied,actual)]
        left=[arb(v).union(arb(w)) for v,w in lc]
        ctrl=six(left,right,a(h))
        dz=[5*(w-v)/a(h) for v,w in zip(ctrl,ctrl[1:])]
        for t,al in zip(tlist,alpha):
            zt=value(dz,a((t-lo)/h));v=al*zt**2
            k=next((k for k in range(220,0,-1) if v>a(Q(k,100))),0)
            if winner is None or k>winner[0]:
                winner=(k,dict(material_t=str(t),angle_fraction_of_turn=[j,period],native_index=j*N//period,
                    alpha=str(al),height_t=str(zt),squared_radial_height_speed=str(v),
                    lower_jet=[str(y) for y in left],upper_jet=[str(y) for y in right],
                    lower_hundredths=k))
        records.append(dict(angular_index=j,largest_left_jet_discrepancy=str(max(abs(v-w).upper() for v,w in zip(actual,supplied)))))
    return dict(witness=winner[1],angles=len(records),stations=len(tlist),original_labels=N,lower_donor_crosscheck=records,
                rules='An interval lower of alpha Z_t^2 at one station lower-bounds the largest true relative metric eigenvalue for every horizontal position with this fixed material height. Both original native samples and reconstructed binary Fourier coefficients were enclosed.')
