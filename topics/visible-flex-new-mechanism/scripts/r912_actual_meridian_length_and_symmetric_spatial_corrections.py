"""Entire R912 meridian lengths and a shared real spatial correction, with both complete hard jets fixed."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r885_complete_named_scientific_operands import aid
from r912_displaced_circular_meridian_and_folded_sheet import END,splitpoints
from r912_original_three_component_material_on_the_whole_connector import material_box


def ramps(t,left,right):
    if not 0<left<END-right<END:raise ValueError('two boundary ramps must be disjoint')
    t=np.asarray(t,float);i=t<left;j=t>END-right
    x=np.where(i,t/left,np.where(j,(END-t)/right,1.))
    d=np.where(i,1/left,np.where(j,-1/right,0.))
    return (x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2*d,60*x*(1-x)*(1-2*x)*d*d)


def integration_mesh(knots,order):
    if order<3 or len(knots)<2 or not np.all(np.diff(knots)>0):raise ValueError('invalid quadrature')
    x,w=leggauss(order);knots=np.asarray(knots)
    h=np.diff(knots)[:,None]/2;mid=(knots[1:]+knots[:-1])[:,None]/2
    return mid+h*x,h*w


def original_rows(W,par,p,left,right,order):
    p=np.asarray(p,float);breaks=np.unique(np.r_[splitpoints(),left,END-right])
    x,w=W.book.unit('R912_shared_radial_positive_gauss_cells',[aid(breaks),order],
                     lambda:integration_mesh(breaks,order))
    xx=x.reshape(-1,1)
    # The base field and single original material are consumed outside higher charged units.
    Y=W.read(par,xx,p[None,:])['six']
    ends=W.read(par,np.array([0.,END])[:,None],p[None,:])['six']
    m=np.sqrt(material_box(W.book,xx)[...,0,0])
    return dict(nodes=x,weight=w,phi=p,world=Y,ends=ends,m=m,breaks=breaks)


def length_data(src,left,right):
    p=src['phi'];dt=src['weight'].reshape(-1,1);xx=src['nodes'].reshape(-1)
    U=src['world'][...,1,:];old=np.linalg.norm(U,axis=-1)
    A,B=src['ends'][...,1,:];A=A/np.linalg.norm(A,axis=-1,keepdims=True)
    B=B/np.linalg.norm(B,axis=-1,keepdims=True)
    V=A-B;V=V/np.linalg.norm(V,axis=-1,keepdims=True)
    wp=ramps(xx,left,right)[1];Z=wp[:,None,None]*V[None,:,:]
    target=float(np.sum(dt*src['m']))
    def measure(a):
        vals=U+np.asarray(a)[None,:,None]*Z
        v=np.linalg.norm(vals,axis=-1)
        if not np.all(np.isfinite(v)) or np.min(v)<=1.e-13:raise ValueError('finite meridian lost speed')
        deriv=np.einsum('rpi,rpi->rp',vals,Z)/v
        return np.sum(dt*v,axis=0),np.sum(dt*deriv,axis=0),v.min(axis=0)
    return p,V,target,measure


def roots(src,left,right,extent):
    p,V,L,measure=length_data(src,left,right)
    n=len(p);zero=np.zeros(n);lo=np.full(n,-extent);hi=np.full(n,extent)
    l0,g0,min0=measure(zero);lhi,ghi,_=measure(hi);llo,glo,_=measure(lo)
    # On each original angle calculate the minimum of the exact finite convex
    # quadrature on the specified interval. A right-hand root then has the
    # same branch on every angle. Preserve even a genuine infeasible minimum.
    a,b=lo.copy(),hi.copy()
    for _ in range(53):
        mid=(a+b)/2;_,g,_=measure(mid)
        a=np.where(g<0,mid,a);b=np.where(g<0,b,mid)
    amin=np.where(glo>=0,lo,np.where(ghi<=0,hi,(a+b)/2))
    lm,gm,_=measure(amin)
    ok=(lm<L)&(lhi>=L)&(ghi>0)
    a=amin.copy();b=hi.copy()
    for _ in range(53):
        mid=(a+b)/2;l,g,_=measure(mid);a=np.where(l<L,mid,a);b=np.where(l<L,b,mid)
    root=(a+b)/2;length,slope,vmin=measure(root)
    return dict(root=root,direction=V,length=length,slope=slope,min_speed=vmin,target=L,
        extent=float(extent),angles=p,old_length=l0,old_slope=g0,old_min_speed=min0,low=llo,high=lhi,
        true_finite_minimum=lm,minimum_at=amin,bracket_pass=ok,whole_sampled_branch=bool(np.all(ok)),
        missing_lower=lm-L,missing_upper=L-lhi,continuous_quadrature_and_roundoff_certified=False)


def paid(W,par,p,left,right,extent,order):
    z=original_rows(W,par,p,left,right,order)
    key=[W.tag(par),aid(p),left,right,extent,order,aid(z['nodes'])]
    return W.book.unit('R912_actual_whole_meridian_convex_spatial_length_roots',key,
                       lambda:roots(z,left,right,extent))


def coeff(a):
    if len(a)%2==0:raise ValueError('use odd original angular sample count')
    return np.fft.rfft(a,axis=0)/len(a)


def angular(c,p,derivative=0):
    p=np.asarray(p,float);k=np.arange(len(c));a=(1j*k)**derivative
    phase=np.exp(1j*p[...,None]*k)*a
    w=np.full(len(k),2.);w[0]=1.
    return np.einsum('...k,kj->...j',phase*w,c).real


class Corrected:
    # One actual finite Fourier vector and a raw radial quintic waist. All
    # world two-jets are obtained from the represented position itself.
    def __init__(self,W,par,left,right,record,mode='bracketed'):
        if mode not in ('bracketed','best_attainable'):raise ValueError('unknown meridional root rule')
        if mode=='bracketed' and not record['whole_sampled_branch']:
            raise ValueError('incomplete common meridional root branch')
        p=record['angles'];expected=2*np.pi*np.arange(len(p))/len(p)
        if np.max(abs(p-expected))>4.e-15:raise ValueError('unaligned Fourier labels')
        self.W=W;self.par=par;self.left=left;self.right=right
        self.record=record;self.mode=mode
        # Outside a right-hand root bracket retain the closest attainable
        # endpoint of that same convex branch, plus every true missing amount.
        rootkey=[W.tag(par),left,right,mode,aid(p),aid(record['root']),aid(record['direction']),
                 aid(record['minimum_at']),aid(record['bracket_pass']),aid(record['high']),
                 record['extent'],record['target']]
        def interpolate():
            fallback=np.where(record['high']<record['target'],record['extent'],record['minimum_at'])
            amplitude=np.where(record['bracket_pass'],record['root'],fallback)
            return coeff(amplitude[:,None]*record['direction'])
        self.c=W.book.unit('R912_complete_finite_angular_Cartesian_length_correction',rootkey,interpolate)
        self.key=[W.tag(par),left,right,mode,aid(self.c)]
    def read(self,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        raw=self.W.read(self.par,tt,pp)['six']
        def evaluate():
            a,b,c=ramps(tt,self.left,self.right)
            V,Vp,Vpp=(angular(self.c,pp,j) for j in range(3))
            six=raw.copy()
            for i,(w,v) in enumerate(((a,V),(b,V),(a,Vp),(c,V),(b,Vp),(a,Vpp))):
                six[...,i,:]+=w[...,None]*v
            return six
        return self.W.book.unit('R912_real_Cartesian_meridional_length_corrected_six',
                 [self.key,aid(tt),aid(pp)],evaluate)
