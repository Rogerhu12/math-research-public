"""Independent finite two-endpoint secants of the complete R862 height/clock construction.

Each input Pair holds native-coordinate endpoint samples and the finite affine divided
difference. No column, differential of the root, or infinitesimal normal equation is read.
"""
import numpy as np
from scipy.fft import rfft
from r862_finite_secant_of_every_physical_row import Pair, pair, stack, length
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0

LD=np.longdouble
CD=np.clongdouble


def angular(radial,phi,order=0):
    c=np.asarray(radial,dtype=CD)
    k=np.arange(c.shape[2],dtype=LD);phi=np.asarray(phi,dtype=LD)
    p=np.exp(1j*phi[:,None]*k[None,:])*(1j*k[None,:])**order
    value=2*np.einsum('rnkc,pk->rnpc',c,p,optimize=False).real
    if order==0:value-=c[:,:,0,None,:].real
    return value


def frequency(sample):
    return rfft(np.asarray(sample,dtype=LD),axis=2)/sample.shape[2]


def poly(t,radial):
    # Power coefficients for each positive cell, in unit-cell coordinates.
    # The two values enter the three higher coefficients solely through their difference.
    y,dy,ddy=radial
    h=np.diff(t)[:,None,None]
    a=y[:-1];b=h*dy[:-1];c=h*h*ddy[:-1]/2
    end=y[1:]-a-b-c;grad=h*dy[1:]-b-2*c;accel=h*h*ddy[1:]-2*c
    return np.stack((a,b,c,10*end-4*grad+accel/2,-15*end+7*grad-accel,6*end-3*grad+accel/2))


def evaluate(t,polys,u,order,side='right'):
    u=np.asarray(u,dtype=LD)
    idx=np.clip(np.searchsorted(t,u,side=side)-1,0,len(t)-2)
    j=np.broadcast_to(np.arange(polys.shape[2]),idx.shape)
    h=t[idx+1]-t[idx];v=(u-t[idx])/h
    z=np.zeros(u.shape+(polys.shape[3],),dtype=LD)
    for k in range(len(polys)-1,order-1,-1):
        fac=1
        for t1 in range(order):fac*=k-t1
        z=z*v[...,None]+fac*polys[k,idx,j]
    return z/(h**order)[...,None]


def gauss_mean(f,t,left,right):
    # All integrands are polynomials of degree <= 5 on every open subcell.
    # Split any genuine crossing, including more than one interior seam.
    a=np.minimum(left,right);b=np.maximum(left,right)
    mid=(a+b)/2;half=(b-a)/2;node=np.sqrt(LD(3)/5)
    out=(5*f(mid-node*half)+8*f(mid)+5*f(mid+node*half))/18
    first=np.searchsorted(t,a,side='right');end=np.searchsorted(t,b,side='left')
    crossing=np.argwhere(first<end)
    for row,col in crossing:
        i,j=int(row),int(col)
        x=np.r_[a[i,j],t[first[i,j]:end[i,j]],b[i,j]]
        # f takes a matrix with the input's angular columns. Independent point evaluations
        # preserve that label while narrowing to this one row.
        pts=np.broadcast_to(mid[i:i+1],(3*(len(x)-1),mid.shape[1])).copy()
        spans=np.diff(x);cen=(x[1:]+x[:-1])/2
        pts[:,j]=np.stack((cen-spans*node/2,cen,cen+spans*node/2),axis=1).reshape(-1)
        values=f(pts)[:,j].reshape((len(spans),3,-1))
        out[i,j]=np.sum(spans[:,None]*(5*values[:,0]+8*values[:,1]+5*values[:,2])/18,axis=0)/(b[i,j]-a[i,j])
    return out,len(crossing)


def bump(t,order):
    xx=(np.asarray(t,dtype=LD)-LD(T0)/8)/(LD(T0)*LD(.75))
    coef=np.asarray([0,0,0,64,-192,192,-64],dtype=LD)
    for i in range(order):coef=coef[1:]*np.arange(1,len(coef),dtype=LD)
    scale=LD(.75)*LD(T0)
    ans=np.polynomial.polynomial.polyval(xx,coef)/scale**order
    return np.where((xx>0)&(xx<1),ans,0)


def speed(al,vel,b):
    w=vel.copy();w[:,:,2]+=al[None,:]*b
    return np.sqrt(np.sum(w*w,axis=-1)),w


def primitive(t,v):
    return np.concatenate((np.zeros_like(v[:1]),np.cumsum(np.diff(t)[:,None]*(v[:-1]+v[1:])/2,axis=0)))


def root(t,vel,b,target,paid):
    # A new evaluation and a reported absolute change from the original positive root.
    # The original root is only an initial upper bound proposal.
    z=np.zeros(vel.shape[1],dtype=LD);right=np.maximum(1,2*np.asarray(paid,dtype=LD));left=z.copy()
    def at(a):return primitive(t,speed(a,vel,b)[0])[-1]-target
    if np.any(at(z)>=0):raise ValueError('no full-circle positive root on this endpoint')
    for _ in range(40):
        low=at(right)<=0
        if not low.any():break
        right[low]*=2
    else:raise ValueError('unbounded positive root')
    for _ in range(100):
        mid=(left+right)/2
        if np.array_equal(left,mid) or np.array_equal(right,mid):break
        low=at(mid)<0;left=np.where(low,mid,left);right=np.where(low,right,mid)
    a=(left+right)/2
    return a,np.max(right-left),np.max(abs(at(a)))


def invert(t,v,cum,ell):
    n=v.shape[1];ii=np.stack([np.clip(np.searchsorted(cum[:,j],ell,side='right')-1,0,len(t)-2) for j in range(n)],axis=1)
    j=np.broadcast_to(np.arange(n),ii.shape)
    h=t[ii+1]-t[ii];g=(v[ii+1,j]-v[ii,j])/h
    d=np.maximum(ell[:,None]-cum[ii,j],0)
    w=v[ii,j]
    disc=w*w+2*g*d
    if np.any(disc<=0):raise ValueError('nonpositive represented speed inverse')
    u=np.minimum(h,2*d/(w+np.sqrt(disc)));T=t[ii]+u
    T[0]=t[0];T[-1]=t[-1]
    return T,ii,g,w+g*u


def synchronize(t,phi,s,source,m,md,ell,paid,step,tail):
    """Return correction Fourier endpoints and their stable real finite secant, plus switch evidence.

    source is the 3 (0,1,2) x len(t) x angular x Cartesian raw affine Pair.
    ell is the untruncated target primitive on t. m and md are target values on t.
    """
    t=np.asarray(t,dtype=LD);s=np.asarray(s,dtype=LD);phi=np.asarray(phi,dtype=LD);dh=2*LD(step)
    if np.finfo(LD).nmant<=np.finfo(float).nmant:raise RuntimeError('extended scalar format required')
    ph=np.broadcast_to(phi,(len(s),len(phi)));xx=np.broadcast_to(s[:,None],ph.shape)
    x0=np.broadcast_to(t[:,None],(len(t),len(phi)))
    b=bump(s,1)[:,None]
    pol=[poly(t,angular(frequency(x),phi)) for x in (source.lo,source.hi,source.d)]
    vel=[evaluate(t,p,xx,1) for p in pol]
    roots=[root(s,vel[i],b,(ell.lo,ell.hi)[i][-1],paid[i]['height_nodes']) for i in range(2)]
    al,ar=[v[0] for v in roots]
    (vl,wl),(vr,wr)=(speed(al,vel[0],b),speed(ar,vel[1],b))
    summed=(wl+wr)/(vl+vr)[...,None]
    slope=primitive(s,summed[:,:,2]*b)[-1]
    if np.any(slope<=0):raise ValueError('unverified finite secant of the positive simple roots')
    da=(ell.d[-1]-primitive(s,np.sum(summed*vel[2],axis=2))[-1])/slope
    V=Pair(vl,vr,np.sum(summed*vel[2],axis=2)+summed[:,:,2]*b*da)
    C=Pair(*(primitive(s,z) for z in (V.lo,V.hi,V.d)))
    scal=ell[-1]/C[-1];V=V*scal;C=C*scal
    Tl,il,gl,vtl=invert(s,V.lo,C.lo,ell.lo);Tr,ir,gr,vtr=invert(s,V.hi,C.hi,ell.hi)
    k=np.broadcast_to(np.arange(len(phi)),il.shape)
    dz=Tl-s[il];hs=np.diff(s);dg=(V.d[il+1,k]-V.d[il,k])/hs[il]
    fixed=C.d[il,k]+dz*(V.d[il,k]+dg*dz/2)
    def right_speed(z):
        i=np.clip(np.searchsorted(s,z,side='right')-1,0,len(s)-2);j=np.broadcast_to(np.arange(len(phi)),i.shape)
        g=(V.hi[i+1,j]-V.hi[i,j])/hs[i]
        return (V.hi[i,j]+g*(z-s[i]))[...,None]
    av,ncross=gauss_mean(right_speed,s,Tl,Tr)
    dT=(ell.d[:,None]-fixed)/av[...,0];dT[[0,-1]]=0
    # Continuous speed: integrate its piecewise-constant derivative with the same cuts.
    def right_grad(z):
        i=np.clip(np.searchsorted(s,z,side='right')-1,0,len(s)-2);j=np.broadcast_to(np.arange(len(phi)),i.shape)
        return ((V.hi[i+1,j]-V.hi[i,j])/hs[i])[...,None]
    ag,_=gauss_mean(right_grad,s,Tl,Tr)
    vpair=Pair(vtl,vtr,V.d[il,k]+dg*dz+ag[...,0]*dT)
    jump=np.where(il==ir,0,gr-(V.hi[il+1,k]-V.hi[il,k])/hs[il])
    gp=Pair(gl,gr,dg+jump/dh)
    rr=m[:,None]/vpair;rrr=(md[:,None]-gp*rr*rr)/vpair
    bd=np.unique(np.r_[t,LD(T0)/8,7*LD(T0)/8])
    a=Pair(al,ar,da);pre=[];angular_cross=0
    for order in range(3):
        def full(z,n):
            val=evaluate(t,pol[1],z,n)
            val[:,:,2]+=bump(z,n)*ar
            return val
        # Quintic world polys and the order-6 compact bump: order=0 needs integration
        # of the quintic bump derivative, hence the symmetric three-point exact rule.
        mean,count=gauss_mean(lambda z:full(z,order+1),bd,Tl,Tr);angular_cross+=count
        l=evaluate(t,pol[0],Tl,order);l[:,:,2]+=bump(Tl,order)*al
        r=full(Tr,order);d=evaluate(t,pol[2],Tl,order);d[:,:,2]+=bump(Tl,order)*da
        pre.append(Pair(l,r,d+mean*dT[...,None]))
    vals=(pre[0],pre[1]*rr[...,None],pre[2]*rr[...,None]*rr[...,None]+pre[1]*rrr[...,None])
    output=[]
    for ii,k1 in enumerate(('lo','hi','d')):
        data=np.stack([getattr(v,k1)-evaluate(t,pol[ii],x0,j) for j,v in enumerate(vals)])
        data[:,t>=tail]=0;data[:,0]=0
        output.append(frequency(data))
    masks=(il!=ir)&(t[:,None]<tail);masks[0]=False
    return tuple(output),dict(crossing_count=int(masks.sum()),interior_primitive_seam_points=ncross,
        world_piece_crossings=angular_cross,pl_slope_jump_abs=float(np.max(np.where(masks,np.abs(jump),0))),
        side_index_left=il,side_index_right=ir,sectional_slope_jump=jump.astype(float),
        endpoint_root_residual=[float(v[2]) for v in roots],endpoint_root_bracket=[float(v[1]) for v in roots],
        paid_root_absolute_change=[float(np.max(abs(x-y['height_nodes']))) for x,y in zip((al,ar),paid,strict=True)],
        positive_root_secant_slope_lower=float(slope.min()),root_divided_difference=da.astype(float))
