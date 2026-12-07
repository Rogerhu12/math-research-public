"""A two-boundary Green construction for arbitrary periodic physical surface two-jets.

metric(s) -> (P, Ps), positive on [0,L]. The integrated radial coordinate is
physical arclength. Both sampled rims use the same equiangular material labels
and contain W=(X,Xs,Xu,Xss,Xsu,Xuu), with increasing s at both ends.
No previous disk, sphere, receiving pose or specific first fundamental form is assumed.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

def harmonic(mode,v,width):
    if mode==0:
        h=np.stack((1-v/width,v/width),axis=-1)
        d=np.empty_like(h);d[...,0]=-1/width;d[...,1]=1/width
        return h,d
    n=mode;den=-np.expm1(-2*n*width)
    a=np.exp(-n*v);b=np.exp(-n*(width-v))
    h=np.stack((a*(-np.expm1(-2*n*(width-v))),b*(-np.expm1(-2*n*v))),axis=-1)/den
    d=n*np.stack((-a*(1+b*b),b*(1+a*a)),axis=-1)/den
    return h,d

def boundary_force(W,P,Ps):
    return W[3]+(Ps/P)*W[1]+W[5]/P**2

def _stations(requested,breaks,L,metric,nmax,order):
    points=np.unique(np.r_[0.,requested,breaks,L])
    if points[0]!=0 or points[-1]!=L or L<=0:raise ValueError('radial stations outside [0,L]')
    output=[points[0]]
    for a,b in zip(points[:-1],points[1:]):
        p=np.asarray(metric(np.array([a,(a+b)/2,b]))[0])
        if np.min(p)<=0:raise ValueError('nonpositive radius inside a cylinder')
        count=max(1,int(np.ceil(nmax*(b-a)/(np.min(p)*max(1.,order/2)))))
        vals=np.linspace(a,b,count+1)[1:];output.extend(vals)
    return np.array(output)

def solve(metric,length,inner_W,outer_W,requested,angles,*,breaks=(),max_mode=None,order=12):
    """Return actual six-jets at requested arclengths and angles and assembly diagnostics.

    The evaluation of supplied angular arrays is their explicit real Fourier projection;
    report endpoint truncation error against native traces when exact curves are nonpolynomial.
    Quadrature convergence for the given metric should be checked by raising order.
    """
    inner_W=np.asarray(inner_W);outer_W=np.asarray(outer_W)
    if inner_W.shape!=outer_W.shape or inner_W.ndim!=3 or inner_W.shape[0]!=6 or inner_W.shape[2]!=3:
        raise ValueError('both input rims must have shape (6,N,3)')
    N=inner_W.shape[1];highest=(N-1)//2
    if max_mode is None:max_mode=highest
    if not 0<=max_mode<=highest:raise ValueError('mode exceeds the two-sided material Fourier range')
    u=np.atleast_1d(angles).astype(float);at=np.atleast_1d(requested).astype(float);L=float(length)
    s=_stations(at,breaks,L,metric,max_mode,order);ids=np.searchsorted(s,at)
    if not np.array_equal(s[ids],at):raise ArithmeticError('lost requested station')
    ds=np.diff(s);g,w=leggauss(order);g=(1+g)/2;w=w/2
    quad=s[:-1,None]+ds[:,None]*g
    p,ps=metric(s)[:2];pq=metric(quad)[:1][0]
    sub=s[:-1,None,None]+(ds[:,None]*g)[:,:,None]*g
    v=np.r_[0.,np.cumsum(ds*((1/pq)@w))]
    vq=v[:-1,None]+(ds[:,None]*g)*((1/metric(sub)[0])@w)
    T=v[-1]
    # f0 interpolates the two nonzero true physical Laplacians; the free term
    # vanishes at the endpoints so that the true radial second derivatives agree.
    def cut(x):
        z=x/L
        return z**3*(10+z*(-15+6*z)),16*(z*(1-z))**2
    cut_s,eta_s=cut(s);cut_q,eta_q=cut(quad)
    W0=np.fft.rfft(inner_W,axis=1)/N;W1=np.fft.rfft(outer_W,axis=1)/N
    f0=boundary_force(W0,p[0],ps[0]);f1=boundary_force(W1,p[-1],ps[-1])
    result=np.zeros((6,len(at),len(u),3));conditions=[];loads=[];errs=[]
    for k in range(max_mode+1):
        h,hp=harmonic(k,v,T);hq,_=harmonic(k,vq,T)
        ends=np.stack([W0[0,k],W1[0,k]])
        # Green boundary form at lower and upper ends.
        rhs=np.stack((hp[0]@ends-p[0]*W0[1,k],p[-1]*W1[1,k]-hp[-1]@ends))
        fref=(1-cut_q[:,:,None])*f0[k]+cut_q[:,:,None]*f1[k]
        force_ref_moment=np.einsum('i,j,ij,ijk,ijm->km',ds,w,pq,hq,fref)
        M=np.einsum('i,j,ij,ijk,ijl->kl',ds,w,pq*eta_q,hq,hq)
        lam=np.linalg.solve(M,rhs-force_ref_moment)
        fq=fref+eta_q[:,:,None]*(hq@lam)
        force=(1-cut_s[:,None])*f0[k]+cut_s[:,None]*f1[k]+eta_s[:,None]*(h@lam)
        if k==0:
            j0=np.concatenate((np.zeros((1,3)),np.cumsum(ds[:,None]*np.einsum('ij,ijm,j->im',pq*hq[:,:,1],fq,w),axis=0)),axis=0)
            j1=np.concatenate((np.cumsum((ds[:,None]*np.einsum('ij,ijm,j->im',pq*hq[:,:,0],fq,w))[::-1],axis=0)[::-1],np.zeros((1,3))),axis=0)
            y=h@ends-T*(h[:,0,None]*j0+h[:,1,None]*j1)
            yv=hp@ends-T*(hp[:,0,None]*j0+hp[:,1,None]*j1)
        else:
            # Both convolutions decay. This avoids intermediate sinh(k*T) and also
            # avoids cancellation between exponentially growing mode solutions.
            den=-np.expm1(-2*k*T);decay=np.exp(-k*np.diff(v))
            d0=-np.expm1(-2*k*vq);d1=-np.expm1(-2*k*(T-vq))
            left=ds[:,None]*np.einsum('ij,ijm,j->im',np.exp(-k*(v[1:,None]-vq))*d0*pq,fq,w)
            right=ds[:,None]*np.einsum('ij,ijm,j->im',np.exp(-k*(vq-v[:-1,None]))*d1*pq,fq,w)
            jl=np.zeros((len(v),3),complex);jr=jl.copy()
            for j in range(len(ds)):
                jl[j+1]=decay[j]*jl[j]+left[j]
            for j in range(len(ds)-1,-1,-1):
                jr[j]=decay[j]*jr[j+1]+right[j]
            a=np.exp(-2*k*v);b=np.exp(-2*k*(T-v))
            y=h@ends-((-np.expm1(-2*k*(T-v)))[:,None]*jl+(-np.expm1(-2*k*v))[:,None]*jr)/(2*k*den)
            yv=hp@ends+((1+b[:,None])*jl-(1+a[:,None])*jr)/(2*den)
        ys=yv/p[:,None]
        yss=(k*k*y+p[:,None]**2*force-ps[:,None]*yv)/p[:,None]**2
        modes=np.stack((y,ys,1j*k*y,yss,1j*k*ys,-k*k*y))
        phase=(1 if k==0 else 2)*np.exp(1j*k*u)
        result+=np.real(modes[:,ids,None,:]*phase[None,None,:,None])
        errs.append(float(max(np.max(abs(modes[:,0]-W0[:,k])),np.max(abs(modes[:,-1]-W1[:,k])))))
        conditions.append(float(np.linalg.cond(M)));loads.append(lam)
    return result,dict(arclength_grid=s,conformal_v=v,force_coefficients=np.array(loads),
                       mode_gram_conditions=np.array(conditions),six_trace_errors_by_mode=np.array(errs),
                       retained_modes=max_mode,native_angular_nodes=N,gauss_order=order)
