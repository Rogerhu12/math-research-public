"""Outward arithmetic over the full developed matching width at each actually evaluated angle and phase."""
from math import comb
from fractions import Fraction
import numpy as np

def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def point(x):
    x=np.asarray(x)
    return x,x
def number(x):return down(x),up(x)
def plus(a,b):return down(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def minus(a,b):return plus(a,neg(b))
def times(a,b):
    v=np.stack(np.broadcast_arrays(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]))
    return down(np.min(v,axis=0)),up(np.max(v,axis=0))
def posdiv(a,b):
    if b<=0:raise ArithmeticError("nonpositive physical width")
    return times(a,number(1/b))
def at(a,i):return a[0][i],a[1][i]
def stack(a):return np.stack([x[0] for x in a]),np.stack([x[1] for x in a])
def product(a,b):
    n=len(a[0])-1;m=len(b[0])-1;out=[]
    for k in range(n+m+1):
        ids=np.arange(max(0,k-m),min(n,k)+1)
        weight=np.asarray([comb(n,int(i))*comb(m,int(k-i))/comb(n+m,k) for i in ids])
        w=number(weight[:,None])
        vals=times(times(at(a,ids),at(b,k-ids)),w)
        # The standard gamma bound also covers pairwise NumPy reduction.  All
        # input interval endpoints have already been rounded outward.
        K=2*len(ids)*np.finfo(float).eps
        top=up(np.sum(np.maximum(abs(vals[0]),abs(vals[1])),axis=0))
        err=up(top*K+len(ids)*np.nextafter(0.,1.))
        out.append((down(np.sum(vals[0],axis=0)-err),up(np.sum(vals[1],axis=0)+err)))
    return stack(out)
def dot(a,b):
    return plus(plus(product(a[0],b[0]),product(a[1],b[1])),product(a[2],b[2]))
def cross(a,b):
    return [minus(product(a[(k+1)%3],b[(k+2)%3]),product(a[(k+2)%3],b[(k+1)%3])) for k in range(3)]
def deriv(p,d):return posdiv(times(point(len(p[0])-1),minus(at(p,slice(1,None)),at(p,slice(None,-1)))),d)

def polynomials(shoulder,q):
    d=shoulder.d;base,U=shoulder.base(q,shoulder.w);inc=shoulder.incoming(q)
    fields=[[] for _ in range(5)]
    for c in range(3):
        for j,(y,v,a) in enumerate(inc):
            y=point(y[:,c]);v=times(point(v[:,c]),point(d));a=times(times(point(a[:,c]),point(d)),point(d))
            zero=point(np.zeros_like(y[0]))
            Z=stack([y,plus(y,times(v,number(.2))),plus(plus(y,times(v,number(.4))),times(a,number(.05))),zero,zero,zero])
            u=point(U[j][:,c]);b=point(base[j][:,c])
            if j<2:
                z=deriv(Z,d)
                fields[0 if j==0 else 3].append(plus(z,u))
                if j==0:fields[2].append(deriv(z,d))
            if j>0:
                base_poly=stack([plus(b,times(times(point(d),number(i/5)),u)) for i in range(6)])
                fields[1 if j==1 else 4].append(plus(Z,base_poly))
    Fs,Fq,Fss,Fsq,Fqq=fields
    N=cross(Fs,Fq)
    return dict(E=dot(Fs,Fs),F=dot(Fs,Fq),G=dot(Fq,Fq),W=dot(N,N),
                a=dot(N,Fss),b=dot(N,Fsq),c=dot(N,Fqq))

def hull(p,depth):
    a=(p[0][:,None,:],p[1][:,None,:])
    for _ in range(depth):
        level=a;n=len(a[0])-1
        left=[at(level,0)];right=[at(level,-1)]
        for _ in range(n):
            level=times(point(.5),plus(at(level,slice(None,-1)),at(level,slice(1,None))))
            left.append(at(level,0));right.append(at(level,-1))
        l=stack(left);r=stack(right[::-1])
        a=tuple(np.stack((u,v),axis=2).reshape(u.shape[0],2*u.shape[1],u.shape[-1]) for u,v in zip(l,r))
    return np.min(a[0],axis=0),np.max(a[1],axis=0)

def discriminant_upper(trace,wd):
    T=up(np.maximum(abs(trace[0]),abs(trace[1])))
    disc=up(up(T*T)-down(4*wd[0]))
    return up(T+up(np.sqrt(np.maximum(0.,disc))))

def trace_product(g,a,b,c):
    return minus(plus(times(g["G"],a),times(g["E"],c)),times(point(2.),times(g["F"],b)))

def point_floor(shoulder,ref,q,count):
    from ruled_closed_lip_system import quantities,rel
    x=np.linspace(0.,1.,2*count+1)
    material=shoulder.w+shoulder.p*x
    m=shoulder.sample_pairs(material[:,None],q[None,:])
    initial=ref.sample_pairs(material[:,None],q[None,:])
    g,_,_,k,_,_=quantities(m);g0=quantities(initial)[0]
    kr=abs(k);gr=rel(g,g0)
    def worst(v):
        i,j=np.unravel_index(np.argmax(v),v.shape)
        return dict(value=float(v[i,j]),material_l=float(material[i]),material_psi=float(q[j]))
    return dict(actual_same_initial_gram=worst(gr),actual_max_principal=worst(kr))

def whole(shoulder,ref,q,reference_polynomials,depth=3,reference_radius=.146):
    P=polynomials(shoulder,q);zero=reference_polynomials
    cur={k:hull(v,depth) for k,v in P.items()}
    old={k:hull(zero[k],depth) for k in ("E","F","G","W")}
    d=[hull(minus(P[k],zero[k]),depth) for k in ("E","F","G")]
    T=trace_product(old,*d)
    det=minus(times(d[0],d[2]),times(d[1],d[1]))
    Gnum=discriminant_upper(T,times(old["W"],det))
    a,b,c=(cur[k] for k in ("a","b","c"));tr=trace_product(cur,a,b,c)
    d2=minus(times(a,c),times(b,b));Knum=discriminant_upper(tr,times(cur["W"],d2))
    good=(cur["W"][0]>0)&(old["W"][0]>0)
    wl=np.where(good,cur["W"][0],1.);w0=np.where(good,old["W"][0],1.)
    G=up(Gnum/down(2*w0));K=up(Knum/down(down(2*wl)*down(np.sqrt(wl))))
    def address(values,kind):
        usable=good&np.isfinite(values)
        if not np.any(usable):return None
        i,j=np.unravel_index(np.argmax(np.where(usable,values,-np.inf)),values.shape)
        return dict(value=float(values[i,j]),material_psi=float(q[j]),quantity=kind,
                    developed_interval=[shoulder.w+shoulder.d*i/(2**depth),shoulder.w+shoulder.d*(i+1)/(2**depth)])
    good &= np.isfinite(G)&np.isfinite(K)
    fixed_radius=Fraction(str(reference_radius))
    if fixed_radius<=0:raise ValueError("Positive fixed comparison radius required")
    lower_curvature_limit=down(float(1/fixed_radius))
    result=dict(fixed_comparison_radius=float(fixed_radius),
         fixed_comparison_curvature_upper_limit_lower_float=float(lower_curvature_limit),
         radial_cells_per_angle=2**depth,angle_count=len(q),addressed_cell_count=good.size,
         unresolved_immersion_or_arithmetic_cells=int((~good).sum()),
         cells_certified_relative_gram_below_1e_minus6=int((good&(G<1.e-6)).sum()),
         cells_certified_both_curvatures_below_fixed_radius_threshold=int((good&(K<lower_curvature_limit)).sum()),
         maximum_complete_gram_bound=address(G,"full relative operator"),maximum_complete_curvature_bound=address(K,"both principal curvatures"),
         developed_width=shoulder.d,material_width=shoulder.p,native_Cauchy_width=shoulder.w,
         minimum_gram_determinant_lower=float(np.min(cur["W"][0])),minimum_initial_determinant_lower=float(np.min(old["W"][0])))
    result.update(point_floor(shoulder,ref,q,2**depth))
    return result
