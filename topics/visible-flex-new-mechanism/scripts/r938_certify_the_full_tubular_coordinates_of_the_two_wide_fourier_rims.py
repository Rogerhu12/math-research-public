"""Certify the full normal neighborhood of each finite Fourier centerline in its own physical space."""
from fractions import Fraction as F
import numpy as np
from flint import arb,fmpq,ctx

def fl(q):
    return F.from_float(float(q))

def ar(q):
    q=F(q);return arb(fmpq(q.numerator,q.denominator))

def outward(q,side):
    x=float(q.lower() if side<0 else q.upper())
    for eps in (1e-12,1e-10,1e-8):
        t=fl(x+side*eps*(1+abs(x)))
        if (ar(t)<q if side<0 else ar(t)>q):return t
    raise ValueError('Failed to convert an interval to an outward rational endpoint')

def certificate(co,count,requested):
    ctx.prec=112
    size=2**36;pi=arb.pi();modes=np.arange(len(co))
    u=2*np.pi*np.arange(count)/count
    C=np.rint(size*np.cos(u)).astype(np.int64);S=np.rint(size*np.sin(u)).astype(np.int64)
    for j,(cc,ss) in enumerate(zip(C,S)):
        angle=2*j*pi/count
        if not (abs(angle.cos()-ar(F(int(cc),size)))<ar(F(2,size)) and abs(angle.sin()-ar(F(int(ss),size)))<ar(F(2,size))):
            raise ValueError('Invalid trigonometric integer')
    ids=np.arange(count)[:,None]*modes%count;c=C[ids].astype(object);s=S[ids].astype(object)
    X=[];E=[];caps=[]
    for order in range(4):
        # Multiplication by i^order and the integer frequency is exact here.
        src=co*(1j**order)
        A=np.empty(co.shape,dtype=object);B=np.empty(co.shape,dtype=object);l1=[]
        for j in range(3):
            rr=[fl(x)*int(i)**order for i,x in zip(modes,src[:,j].real)]
            ii=[fl(x)*int(i)**order for i,x in zip(modes,src[:,j].imag)]
            A[:,j]=[int((q*size)//1) for q in rr];B[:,j]=[int((q*size)//1) for q in ii]
            l1.append(sum(abs(a)+abs(b) for a,b in zip(rr,ii)))
        caps.append(l1)
        if order<3:
            z=c@A-s@B
            er=[F(2*sum(abs(int(w)) for w in np.r_[A[:,j],B[:,j]])+2*len(co)*(size+2),size**2) for j in range(3)]
            X.append(z);E.append(er)
    low=[];upper=[[],[]]
    for i in range(count):
        for j in (1,2):
            far=[];near=[]
            for l in range(3):
                mid=ar(F(int(X[j][i,l]),size**2));err=ar(E[j][l])+pi*ar(caps[j+1][l])/count
                far.append(abs(mid)+err)
                near.append((abs(mid)-err) if abs(mid)>err else arb(0))
            upper[j-1].append(outward(sum(v*v for v in far).sqrt(),1))
            if j==1:low.append(outward(sum(v*v for v in near).sqrt(),-1))
    v=min(low);M=max(upper[0]);G=max(upper[1])
    if v<=0:raise ValueError('The speed lower bound did not separate from zero')
    # All vertices are represented by exact integer triples divided by size^2.
    # Each distance error has Euclidean upper <= sum of component errors.
    mid=X[0];gap2=[]
    for j in range(1,count//2+1):
        delta=mid-np.roll(mid,j,axis=0);sq=np.sum(delta*delta,axis=1)
        gap2.append(min(int(k) for k in sq))
    minimum=[0]*len(gap2);run=None
    for j in reversed(range(len(gap2))):
        run=gap2[j] if run is None else min(run,gap2[j]);minimum[j]=run
    results=[]
    for radius in requested:
        rr=F(str(radius));win=None
        for m in range(1,count//4):
            # The nearer end of a parameter interval is at most half the interval away.
            local=ar(v*v)-ar(G)*(ar(rr)+ar(M)*pi*(m+1)/count)
            if not local>0:break
            chord=ar(F(minimum[m],size**4)).sqrt()-2*ar(sum(E[0]))-2*ar(M)*pi/count
            if chord>ar(2*rr):
                win=dict(maximum_near_index_separation=m,local_second_derivative_floor=float(outward(local,-1)),
                    nonlocal_chord_floor=float(outward(chord,-1)))
                break
        results.append(dict(tube_radius=str(rr),certified=win is not None,witness=win))
    return dict(nodes=count,angular_speed_min=str(v),angular_speed_max=str(M),angular_acceleration_max=str(G),radii=results)
