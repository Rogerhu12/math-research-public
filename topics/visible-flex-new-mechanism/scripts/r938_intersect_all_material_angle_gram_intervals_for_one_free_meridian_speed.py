"""Finite whole-angle Gram feasibility of every positive meridian speed on a frozen frame."""
import math
import numpy as np

def norm(v):return np.linalg.norm(v,axis=-1)

def primitive(v):
    """Zero-mean trigonometric primitive on the same uniformly shifted angular lattice."""
    n=v.shape[-2];coef=np.fft.rfft(v,axis=-2);k=np.arange(coef.shape[-2])
    out=np.zeros_like(coef);out[...,1:,:]=coef[...,1:,:]/(1j*k[1:,None])
    discarded=0.
    if n%2==0:
        discarded=float(np.max(abs(coef[...,-1,:]))/n)
        out[...,-1,:]=0.
    return np.fft.irfft(out,n=n,axis=-2),dict(nyquist_source_coefficient=discarded,
        removed_mean_norm=float(np.max(norm(np.mean(v,axis=-2)))))

def leq(a,b,c):
    """Closed real intervals for a*q*q+b*q+c <= 0, using binary64 arithmetic."""
    if a==0.:
        if b==0.:return [(-math.inf,math.inf)] if c<=0. else []
        z=-c/b
        return [(-math.inf,z)] if b>0 else [(z,math.inf)]
    disc=b*b-4*a*c
    if disc<0.:return [(-math.inf,math.inf)] if a<0. else []
    root=math.sqrt(disc);q=-.5*(b+math.copysign(root,b))
    if q==0.:lo=hi=-b/(2*a)
    else:lo,hi=sorted((q/a,c/q))
    return [(lo,hi)] if a>0. else [(-math.inf,lo),(hi,math.inf)]

def meet(left,right):
    out=[]
    for a,b in left:
        for c,d in right:
            lo,hi=max(a,c),min(b,d)
            if lo<=hi:out.append((lo,hi))
    if not out:return []
    out.sort();ans=[out[0]]
    for a,b in out[1:]:
        c,d=ans[-1]
        if a<=d:ans[-1]=(c,max(d,b))
        else:ans.append((a,b))
    return ans

def gram_error(V,C,e,q):
    radial=V-q*C;E=np.sum(radial*radial,axis=-1);F=np.sum(radial*e,axis=-1)
    return (abs(E-1)+np.sqrt((E-1)**2+4*F*F))/2

def feasible(data,eps):
    vv,vc,cc,fe,fc=data
    # The upper matrix inequality is convex in the one positive ratio.
    upper=np.stack((eps*cc+fc*fc,-2*(eps*vc+fe*fc),eps*(vv-1-eps)+fe*fe),axis=1)
    lower=np.stack((fc*fc-eps*cc,2*eps*vc-2*fe*fc,-eps*(vv-1+eps)+fe*fe),axis=1)
    allowed=[(0.,math.inf)]
    for rows in (upper,lower):
        for a,b,c in rows:
            allowed=meet(allowed,leq(float(a),float(b),float(c)))
            if not allowed:return []
    return allowed

def ratio_minimum(V,C,e,iterations):
    data=(np.sum(V*V,axis=-1),np.sum(V*C,axis=-1),np.sum(C*C,axis=-1),
          np.sum(e*V,axis=-1),np.sum(e*C,axis=-1))
    left=0.;right=float(np.max(gram_error(V,C,e,0.)))+1.
    end=feasible(data,right)
    if not end:raise ArithmeticError('The verified r=0 upper bracket was rejected')
    for _ in range(iterations):
        middle=(left+right)/2;hit=feasible(data,middle)
        if hit:right=middle;end=hit
        else:left=middle
    a,b=end[0];q=(a+b)/2 if math.isfinite(b) else a+1.
    error=gram_error(V,C,e,q);actual=float(np.max(error));j=int(np.argmax(error))
    if actual>right+2e-7*(1+right):raise ArithmeticError('Quadratic intervals failed the direct Gram check')
    test=feasible(data,1e-6)
    return dict(infimum_lower=left,infimum_upper=right,chosen_ratio=q,
        chosen_direct_maximum=actual,worst_angle_index=j,one_ppm_feasible=bool(test),
        feasible_intervals_at_upper=[[a,b if math.isfinite(b) else None] for a,b in end],
        original_ratio_one_maximum=float(np.max(gram_error(V,C,e,1.))),
        includes_ratio_zero_as_a_limit=True)

def whole_angle_read(data,iterations):
    N,e,T,Nu,Ny=(data[k] for k in ('N','e','T','N_u','N_y'))
    A,ar=primitive(np.sum(Nu*T,axis=-1)[...,None]*N)
    C,cr=primitive(np.sum(Ny*e,axis=-1)[...,None]*N)
    V=T+A;rows=[]
    for i in range(len(N)):
        row=ratio_minimum(V[i],C[i],e[i],iterations);row['radial_index']=i;rows.append(row)
    ortho=np.stack((np.sum(N*N,axis=-1)-1,np.sum(e*e,axis=-1)-1,
        np.sum(T*T,axis=-1)-1,np.sum(N*e,axis=-1),np.sum(N*T,axis=-1),np.sum(e*T,axis=-1)))
    return A,C,rows,dict(A_primitive=ar,C_primitive=cr,
        orthonormality_max=float(np.max(abs(ortho))),
        angular_unit_error=float(np.max(abs(np.sum(e*e,axis=-1)-1))),
        scope='Finite angular-node Gram inequalities in binary64, with r=P/lambda>=0. '
        'The one-dimensional infimum is a lower bound on any positive-speed choice at these nodes. '
        'There is no continuous-angular, interval-arithmetic, all-radius or actual-curvature certificate.')
