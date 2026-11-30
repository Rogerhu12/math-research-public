"""Directed full-space material-displacement bound for the represented physical B keyframes."""
from fractions import Fraction as F
from math import comb,isqrt
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


UNIT=1<<76
ZERO=F(0);ONE=F(1);I=np.eye(3,dtype=int).astype(object)


def exact(x):
    a=np.asarray(x)
    return np.array([F.from_float(float(v)) for v in a.ravel()],dtype=object).reshape(a.shape)


def down(x):return F((x*UNIT).__floor__(),UNIT)


def up(x):return -down(-x)


def sqrt_bounds(x):
    if x<0:raise ValueError('expected a nonnegative rational')
    z=isqrt((x.numerator*UNIT**2)//x.denominator);lo=F(z,UNIT)
    return lo,lo if lo*lo==x else F(z+1,UNIT)


def exp_neg(x):
    if x<0:raise ValueError('negative squared distance')
    if x>=80:return ZERO,F(1,1<<80)
    z=x;k=0
    while z>F(1,2):z/=2;k+=1
    # Alternating terms decrease. Quantize after range reduction to bound integer sizes.
    t=ONE;s=ONE
    for n in range(1,19):t=-t*z/n;s+=t
    lo=max(ZERO,down(s+t*(-z)/19));hi=min(ONE,up(s))
    for j in range(k):lo=down(lo*lo);hi=up(hi*hi)
    return lo,hi


def positive(A):
    a,b,c=A[0];_,d,e=A[1];_,_,f=A[2]
    return a>0 and a*d>b*b and a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d)>0


def largest(A):
    # All three leading principal minors of xI-A are positive exactly to the right of its spectrum.
    lo=min(A[i,i] for i in range(3));hi=max(A[i,i]+sum(abs(A[i,j]) for j in range(3) if i!=j) for i in range(3))
    if hi==lo:return F(hi)
    for _ in range(33):
        x=(lo+hi)/2
        if positive(x*I-A):hi=x
        else:lo=x
    return up(hi)


def norm(v):return sqrt_bounds(sum(a*a for a in v))[1]


def rational_circle(num,den):
    t=F(num,den);return (1-t*t)/(1+t*t),2*t/(1+t*t)


def material_radius(q,spaces,mesh):
    bank=[];k=0
    for _,count,m,_ in spaces:
        C=q[k:k+count*(2*m+1)].reshape(2*m+1,count,3);k+=count*(2*m+1)
        bank.extend(C[:,j] for j in range(count))
    if k!=len(q):raise ValueError('B scalar field partition changed')
    curves=[];lips=[];origin=np.array([ZERO]*3,dtype=object)
    for C in bank:
        m=(len(C)-1)//2;pts=[]
        # The two rational charts each cover one closed half of the true unit circle.
        for sign in (1,-1):
            for i in range(mesh+1):
                c,s=rational_circle(2*i-mesh,mesh);c*=sign;s*=sign;a=ONE;b=ZERO;v=C[0].copy()
                for h in range(1,m+1):
                    a,b=a*c-b*s,a*s+b*c;v+=a*C[2*h-1]+b*C[2*h]
                pts.append(v)
        curves.append(pts)
        lips.append(2*sum(h*(norm(C[2*h-1])+norm(C[2*h])) for h in range(1,m+1)))
    # Any rational centre works in the proof. It is a single centre for all radial controls and both caps.
    arr=[origin]+[v for pts in curves for v in pts]
    center=np.array([down((min(v[j] for v in arr)+max(v[j] for v in arr))/2) for j in range(3)],dtype=object)
    radius=norm(center)
    for pts,L in zip(curves,lips,strict=True):
        sq=max(sum(x*x for x in v-center) for v in pts)
        radius=max(radius,sqrt_bounds(sq)[1]+L/mesh)
    return up(radius),center


def kernel_table(c,w,sigma):
    n=len(w);mid=np.empty((n,n),dtype=object);err=np.empty_like(mid)
    for i in range(n):
        for j in range(i+1):
            den=w[i]**2+w[j]**2-sigma**2
            if den<=0:raise ValueError('spectral density pairing is not integrable')
            # This multiplies (w_i*w_j/sigma)^3 / den^(3/2) by a directed Gaussian exponential.
            a,b=sqrt_bounds(den);r0,r1=exp_neg(sum(v*v for v in c[i]-c[j])/(2*den))
            scale=(w[i]*w[j]/sigma)**3/den
            lo=down(scale*r0/b);hi=up(scale*r1/a)
            mid[i,j]=mid[j,i]=(hi+lo)/2;err[i,j]=err[j,i]=(hi-lo)/2
    return mid,max(sum(row) for row in err)


def gaussian_radius(A,tables):
    # Midpoint H plus a symmetric operator error. The latter contributes at most ||A||_F^2 ||error||_op.
    q=sum(x*x for x in A.flat);results=[]
    for H,err in tables:
        M=A.T@H@A;results.append(sqrt_bounds(max(ZERO,largest(M)+q*err))[1])
    return min(results)


def spatial_matrix(x):
    a,b,c,d,e,f=x
    return I+np.array([[a,d,e],[d,b,f],[e,f,c]],dtype=object)


@measured('B11_directed_mixed_Gaussian_Fourier_kernels_on_full_ambient_space_for_the_two_fixed_baseline_fields')
def prepare(d):
    c=exact(d['ambient_centres']);w=exact(d['ambient_widths'])
    parameters=(min(w),F(5,4)*min(w))
    return [kernel_table(c,w,v) for v in parameters]


@measured('B11_directed_every_material_and_time_alignment_upper_from_the_complete_cubic_and_Poisson_radius')
def bound(nodes,coeff,fields,d,tables,mesh=24):
    if np.any(nodes[0]) or np.any(coeff[0]):raise ValueError('the actual represented F0 is required')
    f=fields.count;d0=F.from_float(float(d['scale']))
    lower_d=F(9,4)
    # The two fixed upper-disk labels (t=1.13, phi=0 and pi) are farther apart than 9/4.
    P=[spatial_matrix(v) for v in exact(coeff)]
    L=[];radii=[];q0=exact(nodes)
    for q in q0:
        if len(q)!=f+4+len(d['ambient_widths']):raise ValueError('unrecognized affine/material/Gaussian basis order')
        L.append(I+q[f+1:f+4].T/d0)
        r,c=material_radius(q[:f],fields.spaces,mesh)
        z=gaussian_radius(q[f+4:],tables)
        radii.append((r,z,c))
    seg=[];rad=sqrt_bounds(F(3,8))[1]
    for i in range(len(q0)-1):
        alpha=ZERO;pmax=ZERO
        for j in range(4):
            t0,t1=F(j,4),F(j+1,4)
            la=[(1-t)*L[i]+t*L[i+1] for t in (t0,t1)];pp=[(1-t)*P[i]+t*P[i+1] for t in (t0,t1)]
            pmax=max(pmax,*(largest(h) for h in pp))
            for k in range(4):
                G=sum((la[a].T@pp[b]@la[c] for a in (0,1) for b in (0,1) for c in (0,1) if a+b+c==k),
                      np.full((3,3),ZERO,dtype=object))/comb(3,k)
                hi=largest(G);lo=-largest(-G)
                alpha=max(alpha,sqrt_bounds(max(ZERO,hi))[1]-1,1-sqrt_bounds(max(ZERO,lo))[0])
        u,v=radii[i:i+2];material=max(u[0],v[0]);gauss=max(u[1],v[1]);eps=sqrt_bounds(pmax)[1]*(material+gauss)
        ratio=up(rad*alpha+eps/lower_d)
        seg.append(dict(segment=i,affine_ratio_upper=str(up(rad*alpha)),nonaffine_length_upper=str(up(eps)),
                        material_radius_upper=str(material),Gaussian_radius_upper=str(gauss),absolute_ratio_upper=str(ratio)))
    result=max(F(v['absolute_ratio_upper']) for v in seg)
    return dict(input_interpretation='exact binary stored spatial coefficients/centres/widths and real stated spline/angle fields',
                true_initial_diameter_lower=str(lower_d),directed_material_ratio_upper=str(result),
                excludes_requested_displacement=bool(result<F(3,10)),segments=seg,
                centres=[[str(x) for x in z[2]] for z in radii],global_reach_and_metric_verified=False)
