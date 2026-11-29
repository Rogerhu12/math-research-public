"""Same continuous R912 target on every mesh, with analytic angular quadrature debt independent of the trial."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from r859_material_two_jets_with_variations import variable
from r912_displaced_circular_meridian_and_folded_sheet import A,C,T,R,TRIM,END,DRIFT,connector

NAME='R912-original-unbent-translating-parallel-cap-true-angular-mean-v1'
N=1024

def true_uniform_angular_debit():
    # In |Im phi|<=1/25, |Im v|<.056, |v|<1.63, |v_z|<4.21,
    # |v_phi|<1.38; v=H_z. Hence |L^{-1}|<1.003. The two complex
    # vector lengths are <4.0 and <1.4, and every bilinear Gram component
    # has complex magnitude <16. The nonzero multiples of N give this debt.
    x=Q(N,25);s=sum(x**j/factorial(j) for j in range(96))
    return 32/(s-1)

def orbit(t):
    t=np.asarray(t,float)
    if t.ndim!=1 or np.any((t<0)|(t>END)):raise ValueError('invalid target coordinate')
    h=np.empty((len(t),2,2));overlap=np.empty(len(t))
    a=np.arange(N)*((2*np.pi)/N);c=np.cos(a);sn=np.sin(a)
    ref=np.zeros((len(t),3))
    def power(p,x):return np.polynomial.polynomial.polyval(x,np.array(p,dtype=float))
    for i,z in enumerate(t):
        if z<T:
            u=z/T
            j=min(np.searchsorted([v[1] for v in DRIFT],u,side='right'),len(DRIFT)-1)
            lo,hi,fp,vp,ap=DRIFT[j];x=(u-lo)/(hi-lo)
            f=power(fp,x);df=power(vp,x)/T;ddf=power(ap,x)/T**2
            v=(.10-C*c)*df;vz=(.10-C*c)*ddf;va=C*sn*df
            L=np.sqrt(1+v*v);inv=1/(L*L*L)
            # Rows are the material radial and angular world derivatives
            # evaluated before any shape or material control of the search.
            rad=(.10*df-R*v*vz*inv);xx=-C*df+rad*c
            yy=rad*sn;zz=1-R*vz*inv
            rad0=A+.10*f+R/L;extra=-R*v*va*inv
            xa=-rad0*sn+extra*c;ya=rad0*c+extra*sn;za=-R*va*inv
            ref[i]=[np.mean(xx*xx+yy*yy+zz*zz),np.mean(xx*xa+yy*ya+zz*za),
                    np.mean(xa*xa+ya*ya+za*za)]
        else:
            # The trimmed circular section has an exact elementary radial and
            # angular metric; averaging coincident samples adds no information.
            y=variable(np.asarray(z),(1,0,0));p=variable(np.asarray(0.),(0,1,0))
            out=connector(y,p,0.);du=np.array([k.at(1,0) for k in out]);dv=np.array([k.at(0,1) for k in out])
            ref[i]=[du@du,du@dv,dv@dv]
        h[i]=np.array([[ref[i,0],0.],[0.,ref[i,2]]])
        overlap[i]=ref[i,1]
    if np.any(np.linalg.det(h)<=0):raise ArithmeticError('target matrix is not positive definite')
    return dict(metric=h,raw_mixed_mean=overlap,normal_angle_count=N,identity=NAME,
                integration_debt=str(true_uniform_angular_debit()),binary_roundoff_certified=False)

def material_box(book,t):
    vals,back=np.unique(np.asarray(t,float),return_inverse=True)
    from r885_complete_named_scientific_operands import aid
    obj=book.unit('R912_original_frozen_metric_on_true_raw_rows',[NAME,aid(vals),N],lambda:orbit(vals))
    return obj['metric'][back].reshape(np.shape(t)+(2,2))

def all_gram(six,target):
    d=np.moveaxis(six[...,1:3,:],-2,-1)
    g=np.swapaxes(d,-1,-2)@d
    l=np.linalg.cholesky(target)
    s=np.linalg.solve(l,g-target)
    s=np.swapaxes(np.linalg.solve(l,np.swapaxes(s,-1,-2)),-1,-2)
    val=np.linalg.eigvalsh(s);rows=np.stack((s[...,0,0],2**.5*s[...,0,1],s[...,1,1]),axis=-1)
    return dict(rows=rows,eta=float(np.max(abs(val))),rms=float(np.sqrt(np.mean(rows**2))),
                eigen=val,observed=g,target=target)
