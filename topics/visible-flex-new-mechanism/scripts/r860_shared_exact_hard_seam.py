"""Exact shared hard Fourier traces and directed size of the R860 Cartesian seam repair."""
from fractions import Fraction as Q
from math import comb, factorial
import numpy as np
from r860_all_angle_plane_meridians import T,RB,ZTOP
from r860_actual_cap_clocks_and_full_Cartesian_tensor import RATE,T0
from r860_whole_positive_outer_collar import SIM,CUT,pack

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))
RIM=Q.from_float(RB)
OUT=SIM*CUT/(1-Q.from_float(T0))
ZERO=Q(0)

def real_targets(mother):
    r=Q.from_float(T);velocity=Q.from_float(RATE)
    v,v1,M=map(Q.from_float,map(float,mother[-3:]))
    source={}
    def horizontal(side,k,A,B):
        for j,(x,y) in enumerate(zip(A,B,strict=True)):
            source[side,j,k,0]=(x/2,ZERO);source[side,j,k,1]=(ZERO,y/2)
    # An angular sine of amplitude s has positive-frequency coefficient -is/2.
    a=(r,velocity,ZERO);b=(-r**3/3,-r*r*velocity,-2*r*velocity**2)
    horizontal(0,1,a,tuple(-s for s in a));horizontal(0,3,b,b)
    for i,w in enumerate((r*r,2*r*velocity,2*velocity**2)):source[0,i,2,2]=(w/2,ZERO)
    a=(RIM-SIM*CUT,OUT,ZERO)
    horizontal(1,1,a,tuple(-s for s in a))
    for i,w in enumerate((Q.from_float(ZTOP)-SIM*M,OUT*v,-OUT**2*v1/SIM)):
        source[1,i,0,2]=(w,ZERO)
    return source

def controls(trace,h,side):
    a,b,c=trace
    if not side:return [a,a+h*b/5,a+2*h*b/5+h*h*c/20,ZERO,ZERO,ZERO]
    return [ZERO,ZERO,ZERO,a-2*h*b/5+h*h*c/20,a-h*b/5,a]

def difference(a):
    return [y-x for x,y in zip(a,a[1:])]

def correction(table):
    t=table['t'];base=table['coeff'];wanted=real_targets(table['mother'])
    mode_count=base.shape[2];target_items=[];debit=[]
    numerical=np.zeros((2,6,mode_count,3),complex)
    hull=np.full((2,len(ORD),3),ZERO,dtype=object)
    for side,index in enumerate((0,-1)):
        h=(Q.from_float(float(t[1]))-Q.from_float(float(t[0])) if not side else
           Q.from_float(float(t[-1]))-Q.from_float(float(t[-2])))
        if h<=0:raise ValueError('nonpositive hard cell')
        for k in range(mode_count):
            for coordinate in range(3):
                for component in range(2):
                    trace=[]
                    for i in range(3):
                        w=wanted.get((side,i,k,coordinate),(ZERO,ZERO))[component]
                        f=base[i,index,k,coordinate]
                        before=Q.from_float(float(f.real if component==0 else f.imag))
                        trace.append(w-before)
                        if w:target_items.append([side,i,k,coordinate,component,pack(w)])
                        if before!=w:debit.append([side,i,k,coordinate,component,pack(before),pack(w-before)])
                    if not any(trace):continue
                    C=controls(trace,h,side)
                    coeff=np.asarray([float(c) for c in C])
                    numerical[side,:,k,coordinate]+=coeff if component==0 else 1j*coeff
                    for ii,(j,a) in enumerate(ORD):
                        dv=C
                        for _ in range(j):dv=difference(dv)
                        gain=Q(factorial(5),factorial(5-j))/h**j
                        hull[side,ii,coordinate]+=(1 if k==0 else 2)*k**a*gain*max(map(abs,dv))
    return dict(target_coefficients=target_items,original_differences=debit,beta=numerical,
                t_boundaries=np.array([t[0],t[1],t[-2],t[-1]]),
                correction_absolute_bounds=[[[pack(y) for y in x] for x in side] for side in hull],
                rounded_for_observation=np.asarray(hull,dtype=float),
                shared_outer_clock=pack(OUT),exact_core_cubic_coefficient=pack(Q(1,3)))

def casteljau(coeff,u):
    beta=np.broadcast_to(coeff[:,None,:,:],(len(coeff),len(u),*coeff.shape[1:])).copy()
    u=u[None,:,None,None]
    while len(beta)>1:beta=(1-u)*beta[:-1]+u*beta[1:]
    return beta[0]

def increment(table,t,phi):
    t=np.asarray(t);phi=np.asarray(phi)
    if phi.ndim==1:phi=np.broadcast_to(phi,(len(t),len(phi)))
    out=np.zeros((len(ORD),len(t),phi.shape[1],3))
    t0,t1,ta,tb=table['t_boundaries']
    for side,lo,hi in ((0,t0,t1),(1,ta,tb)):
        which=np.flatnonzero((t>=lo)&(t<=hi))
        if not len(which):continue
        h=hi-lo;x=(t[which]-lo)/h
        coeff=table['beta'][side];m=np.arange(coeff.shape[1])
        e=np.exp(1j*phi[which,:,None]*m)
        deriv=[]
        for j in range(3):
            deriv.append(casteljau(coeff,x))
            if j<2:coeff=(5-j)*np.diff(coeff,axis=0)/h
        for i,(j,a) in enumerate(ORD):
            v=deriv[j]
            f=2*np.einsum('rpk,rkc,k->rpc',e,v,(1j*m)**a,optimize=True).real
            out[i,which]+=f-v[:,None,0,:].real if a==0 else f
    return out

def disk_six(radii,phi):
    r=np.asarray(radii,float).reshape(-1)
    phi=np.asarray(phi,float).reshape(-1)
    A=[];B=[];H=[]
    for q in r:
        v=Q.from_float(float(q))
        A.append([v,Q(1),ZERO])
        B.append([-v**3/3,-v*v,-2*v])
        H.append([v*v,2*v,Q(2)])
    a=np.asarray(A,float).T;b=np.asarray(B,float).T;h=np.asarray(H,float).T
    rows=[]
    for j,k in ORD[:6]:
        z=a[j,:,None]*1j**k*np.exp(1j*phi)+b[j,:,None]*(-3j)**k*np.exp(-3j*phi)
        height=h[j,:,None]*((2j)**k*np.exp(2j*phi)).real
        rows.append(np.stack((z.real,z.imag,height),axis=-1))
    return np.stack(rows)
