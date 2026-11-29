"""R862. One finite Cartesian synchronization correction for every material point.

Two-jets at each original radial knot and a real finite Fourier series define
the representative. A height root or a radial inverse used to set these
controls is a preparation operation. All observed world derivatives are then
taken from the same controls. One branch is chosen for the whole circle.
"""
import numpy as np
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))


def bump(t):
    """A compact positive height shape in the central original material."""
    t=np.asarray(t)
    h=(3/4)*T0
    y=(t-T0/8)/h
    v=np.clip(y,0,1)
    g=v*(1-v)
    body=(y>0)&(y<1)
    return np.stack((64*g**3,192*g**2*(1-2*v)/h,
                     np.where(body,384*(g*(1-2*v)**2-g**2)/h**2,0.)))


def coeff(radial_three):
    v=np.asarray(radial_three)
    if v.ndim!=4 or v.shape[0]!=3 or v.shape[2]%2!=1:
        raise ValueError('real periodic control table needs three radial orders and one complete odd full circle')
    return np.fft.rfft(v,axis=2)/v.shape[2]


def basis(u,order):
    """Six cardinal Hermite polynomials, with each nodal scale applied later."""
    # Rows correspond to (value, first, second) at 0 and at 1.
    a=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],dtype=float)
    for _ in range(order):
        a=a[:,1:]*np.arange(1,a.shape[1])
    return np.polynomial.polynomial.polyval(u,a.T)


def weights(knot,t,orders):
    i=np.searchsorted(knot,t,side='right')-1
    i=np.clip(i,0,len(knot)-2)
    h=knot[i+1]-knot[i]
    u=(t-knot[i])/h
    ans={}
    for j in orders:
        v=basis(u,j)
        powers=(0,1,2,0,1,2)
        ans[j]=np.stack([v[k]*h**(m-j) for k,m in enumerate(powers)])
    return i,ans


def at(knot,data,t,phi,orders=ORD):
    """Evaluate the actual periodic/quintic two-jet tensor at arbitrary paired labels."""
    t,phi=np.broadcast_arrays(np.asarray(t,float),np.asarray(phi,float))
    if t.size==0 or data.shape[:2]!=(3,len(knot)) or (t.min()<knot[0] or t.max()>knot[-1]):
        raise ValueError('invalid finite chart domain or tensor')
    shape=t.shape
    t=t.reshape(-1);phi=phi.reshape(-1)
    ans=np.empty((len(orders),len(t),data.shape[-1]))
    k=np.arange(data.shape[2])
    for start in range(0,len(t),512):
        end=min(len(t),start+512)
        x=t[start:end];p=phi[start:end]
        i,w=weights(knot,x,sorted({z[0] for z in orders}))
        exp=np.exp(1j*p[:,None]*k)
        for radial in sorted(w):
            h=w[radial]
            c=sum(h[j,:,None,None]*data[j%3,i+(j//3)] for j in range(6))
            for n,(dd,angular) in enumerate(orders):
                if dd!=radial:continue
                val=2*np.einsum('nk,nkc,k->nc',exp,c,(1j*k)**angular,optimize=True).real
                if angular==0:val-=c[:,0].real
                ans[n,start:end]=val
    return ans.reshape((len(orders),)+shape+(data.shape[-1],))


def nondecreasing_integral(t,values):
    return np.concatenate((np.zeros((1,values.shape[1])),
                           np.cumsum(np.diff(t)[:,None]*(values[1:]+values[:-1])/2,axis=0)),axis=0)


def invert_pl_speed(t,speed,integral,wanted,phi):
    """Invert one actual positive piecewise-linear speed primitive at each raw angle."""
    T=np.empty((len(wanted),len(phi)))
    vt=np.empty_like(T);vgrad=np.empty_like(T)
    for j in range(len(phi)):
        i=np.searchsorted(integral[:,j],wanted,side='right')-1
        i=np.clip(i,0,len(t)-2)
        h=t[i+1]-t[i]
        a=speed[i,j];slope=(speed[i+1,j]-a)/h
        delta=np.maximum(0.,wanted-integral[i,j])
        disc=a*a+2*slope*delta
        if np.any(disc<=0):raise ValueError('the represented positive radial inverse lost its branch')
        step=2*delta/(a+np.sqrt(disc))
        step=np.minimum(h,step)
        T[:,j]=t[i]+step;vt[:,j]=a+slope*step;vgrad[:,j]=slope
    T[0]=t[0];T[-1]=t[-1]
    return T,vt,vgrad


def sync(world_t,spatial,phi,observation_t,output_t,m_target,md_target,ell_target,
         *,tail_start,minimum_speed=1.e-10):
    """Construct the new correction on [0,1] relative to the same source.

    spatial contains the three surrogate Hermite/Fourier controls of the
    *uncorrected* source (full Cartesian shape). The caller adds the returned
    correction to the genuine unprojected hard and true-W field, not to a
    differently parameterized sample. m, m', and ell are at output_t.
    """
    world_t=np.asarray(world_t);raw_t=np.asarray(observation_t);out_t=np.asarray(output_t)
    phi=np.asarray(phi);m_target=np.asarray(m_target);md_target=np.asarray(md_target);ell_target=np.asarray(ell_target)
    for nodes in (world_t,raw_t,out_t):
        if len(nodes)<3 or nodes[0]!=0 or nodes[-1]!=1 or np.any(np.diff(nodes)<=0):
            raise ValueError('a complete shared material knot table is required')
    canonical=np.arange(len(phi))*(2*np.pi/len(phi))
    if len(phi)%2!=1 or not np.array_equal(phi,canonical):
        raise ValueError('use the registered odd uniform cyclic control table')
    if ell_target[0]!=0 or np.any(np.diff(ell_target)<=0) or np.any(m_target<=0):
        raise ValueError('need the complete increasing actual target length')
    length=float(ell_target[-1]);target=length
    axes=np.broadcast_to(phi[None,:],(len(raw_t),len(phi)))
    vel=at(world_t,spatial,raw_t[:,None],axes,((1,0),))[0]
    xy=np.sum(vel[:,:,:2]**2,axis=2);z=vel[:,:,2]
    cprime=bump(raw_t)[1,:,None]
    weight=np.r_[np.diff(raw_t)[0],np.diff(raw_t)[1:]+np.diff(raw_t)[:-1],np.diff(raw_t)[-1]]/2
    def speed(a):
        return np.sqrt(xy+(z+cprime*a[None,:])**2)
    def result(a):
        return weight@speed(a)-target
    zeros=np.zeros(len(phi));initial=result(zeros)
    xmin=float(np.sqrt(xy.min()))
    def fallback(reason):
        return dict(branch='full_raw_Cartesian_branch',reason=reason,control_t=out_t,
                    coeff=np.zeros((3,len(out_t),(len(phi)+1)//2,3),complex),
                    initial_length_error=initial,minimum_sampled_horizontal_speed=xmin)
    if np.any(initial>=0) or xmin<=minimum_speed:
        return fallback('positive common-length branch unavailable on the complete control ring')
    right=np.ones(len(phi))
    for _ in range(30):
        bad=result(right)<=0
        if not bad.any():break
        right[bad]*=2
    else:return fallback('could not enclose all positive finite quadrature roots')
    left=zeros.copy()
    for _ in range(54):
        mid=(left+right)/2
        below=result(mid)<0
        left=np.where(below,mid,left);right=np.where(below,right,mid)
    a=(left+right)/2
    v=speed(a)
    s=nondecreasing_integral(raw_t,v)
    signed_root=s[-1]-length
    # The normalization of the literal increasing lookup removes numerical
    # endpoint cancellation while retaining its full measured discrepancy.
    scal=length/s[-1]
    v=v*scal;s=s*scal
    inv,vt,vgrad=invert_pl_speed(raw_t,v,s,ell_target,phi)
    rr=m_target[:,None]/vt
    rrr=(md_target[:,None]-vgrad*rr**2)/vt
    p=np.broadcast_to(phi,inv.shape)
    orders=((0,0),(1,0),(2,0))
    old=at(world_t,spatial,out_t[:,None],p,orders)
    val,dr,ddr=at(world_t,spatial,inv,p,orders)
    add=bump(inv)*a[None,None,:]
    val[:,:,2]+=add[0];dr[:,:,2]+=add[1];ddr[:,:,2]+=add[2]
    correction=np.stack((val,dr*rr[...,None],ddr*rr[...,None]**2+dr*rrr[...,None]))-old
    end_mismatch=correction[:,[0,-1]].copy()
    if not T0<tail_start<1 or not np.any(out_t==tail_start):
        raise ValueError('the true unmodified deep comparison requires its actual shared radial knot')
    # Every cutoff and deeper node shares the value and both zero radial
    # traces. The preceding interval has a genuine C2 Hermite transition.
    correction[:,out_t>=tail_start]=0.
    correction[:,0]=0.
    return dict(branch='represented_positive_height_and_synchronized_material_clock',
                control_t=out_t,coeff=coeff(correction),height_nodes=a,initial_length_error=initial,
                minimum_sampled_horizontal_speed=xmin,actual_signed_length_error=signed_root,
                actual_clock_endpoint_normalization=scal,deep_correction_zero_from=tail_start,
                actual_height_root_slope=weight@((z+cprime*a[None,:])*cprime/speed(a)),
                finite_clock_r=rr,finite_clock_rr=rrr,
                projected_hard_jet_change=end_mismatch,
                registered_full_angle_periodic_height=np.fft.rfft(a)/len(a),
                original_exact_chart_or_ordinary_Gram_at_finite_nodes_qualified=False)
