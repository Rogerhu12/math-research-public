"""Project a completed R792 actual shape, its two radial traces, and its material centroid.

The retained literal pre-polar coefficients and centroid Hermite data define the new
reference. Only the genuine two attachment circles get the inherited mirror condition.
"""
import numpy as np
from scipy.interpolate import BPoly
from r792_registered_closed_curve_jets import angular
from r799_general_spatial_stiefel_ring import adj,mul,mp,el,ax,add,scale


def invert(x):
    a,b,c=x
    return 1/a,-b/a**2,2*b*b/a**3-c/a**2


def sqrt_jet(x):
    a,b,c=x
    if np.any(a<=0):raise FloatingPointError('Nonpositive scalar square-root in the donor lifting chart.')
    y=np.sqrt(a);d=b/(2*y)
    return y,d,(c-2*d*d)/(2*y)


def gram_polar(z):
    m,mr,mrr=mul(tuple(map(adj,z)),z,mp)
    vals,u=np.linalg.eigh(m)
    if np.any(vals<=0):raise FloatingPointError('Dependent spinor columns at an actual radial label.')
    root=np.sqrt(vals)
    inv=(u*(1/root)[:,None,:])@adj(u)
    denom=root[:,:,None]+root[:,None,:]
    def syl(rhs):
        return u@((adj(u)@rhs@u)/denom)@adj(u)
    br=syl(mr);brr=syl(mrr-2*br@br)
    ir=-inv@br@inv
    irr=2*inv@br@inv@br@inv-inv@brr@inv
    return mul(z,(inv,ir,irr),mp),vals


def latitude_lift(r,body,frequencies):
    r=np.asarray(r)[:,None,None]
    g,g1,g2=(angular(a,1) for a in body)
    h=g/r;h1=(g1-h)/r;h2=(g2-2*h1)/r;H=(h,h1,h2)
    dot=lambda a,b:np.sum(a*b,axis=-1)
    speed=sqrt_jet(mul(H,H,dot))
    ell=tuple(v.mean(axis=1,keepdims=True) for v in speed)
    il=invert(ell);j=mul(speed,il,el)
    tan=mul(H,ax(invert(speed)),el)
    phi=2*np.pi*np.arange(h.shape[1])/h.shape[1]
    flat=np.stack((-np.sin(phi),np.cos(phi),np.zeros_like(phi)),axis=1)
    hcap=tuple(dot(v,flat) for v in tan);hcap=(1+hcap[0],hcap[1],hcap[2])
    n=sqrt_jet(scale(hcap,.5))
    p=np.exp(.5j*phi)[None,:]/np.sqrt(2.)
    q=-1j*np.exp(-.5j*phi)[None,:]/np.sqrt(2.)
    spin=[]
    for a,t in enumerate(tan):
        x,y,z=t.transpose(2,0,1);one=float(a==0)
        spin.append(.5*np.stack(((one+z)*p+(x+1j*y)*q,(x-1j*y)*p+(one-z)*q),axis=-1))
    spin=mul(spin,ax(mul(sqrt_jet(j),invert(n),el)),el)
    nu=np.asarray(frequencies);b=np.exp(-1j*phi[:,None]*nu[None,:])/len(phi)
    z=np.sqrt(2.)*np.array([np.einsum('rpc,pk->rkc',v,b,optimize=True) for v in spin])
    mean=tuple(v.mean(axis=1) for v in mul(body,ax(mul(j,il,el)),el))
    return z,np.array(mean),dict(minimum_full_chart_sample=float(np.min(n[0]**2)),minimum_speed=float(speed[0].min()))


def mirror(z):
    reflected=np.stack((1j*z[...,::-1,1],-1j*z[...,::-1,0]),axis=-1)
    return (z+reflected)/2


def project_master(grid,x,theta,frequencies,n,step=20):
    from copy import copy
    from r792_fourier_body_and_anchored_pose import trig
    indices=np.arange(len(grid.r));out=[];cent=[];stats=[]
    if n%2!=1 or n<8*max(grid.D.columns,len(frequencies))+1:raise ValueError('Insufficient independent transfer angles.')
    for block in np.array_split(indices,max(1,(len(indices)+step-1)//step)):
        h=copy(grid);h.r=grid.r[block];h.seed=grid.seed[:,block];h.b=grid.b[:,block,:];h.w=grid.w[:,block]
        h.phi=2*np.pi*np.arange(n)/n;h.T=trig(h.phi,h.D.columns)
        body,_=h.inputs(x,theta);z,c,obs=latitude_lift(h.r,body,frequencies)
        out.append(z);cent.append(c);stats.append(obs)
    z=np.concatenate(out,axis=1);cent=np.concatenate(cent,axis=1)
    z0=z.copy();c0=cent.copy()
    # grid contains also both exact flat cap circles. The adjacent ordinary circle
    # is the LEFT attachment. Every other radius retains its unrestricted traces.
    rim=[0,1,z.shape[1]-2,z.shape[1]-1]
    z[:,rim]=mirror(z[:,rim]);cent[:,rim,1]=0.
    return dict(r=grid.r.copy(),frequencies=np.array(frequencies),z=z,body_centroid=cent,
       projection_angles=n,chart_minimum=min(d['minimum_full_chart_sample'] for d in stats),
       sampled_speed_lower=min(d['minimum_speed'] for d in stats),
       mirror_change_max=np.max(abs(z-z0),axis=(1,2,3)),centroid_change_max=np.max(abs(cent-c0),axis=(1,2)))


class Master:
    def __init__(self,data):
        self.data=data;self.frequencies=np.asarray(data['frequencies'])
        self.z=BPoly.from_derivatives(data['r'],np.swapaxes(data['z'],0,1))
        self.c=BPoly.from_derivatives(data['r'],np.swapaxes(data['body_centroid'],0,1))

    def eval(self,r,frequencies):
        nn=np.asarray(frequencies);ids=np.searchsorted(nn,self.frequencies)
        if np.any(ids>=len(nn)) or not np.array_equal(nn[ids],self.frequencies):raise ValueError('Missing original coefficient on refinement.')
        z=[self.z(r,nu=i) for i in range(3)];c=[self.c(r,nu=i) for i in range(3)]
        knots=self.data['r'];ix=np.minimum(np.searchsorted(knots,r),len(knots)-1);exact=(knots[ix]==r)
        for i in range(3):
            z[i][exact]=self.data['z'][i,ix[exact]]
            c[i][exact]=self.data['body_centroid'][i,ix[exact]]
        base,vals=gram_polar(z)
        result=[]
        for v in base:
            out=np.zeros((len(r),len(nn),2),complex);out[:,ids]=v;result.append(out)
        return tuple(result),tuple(c),vals
