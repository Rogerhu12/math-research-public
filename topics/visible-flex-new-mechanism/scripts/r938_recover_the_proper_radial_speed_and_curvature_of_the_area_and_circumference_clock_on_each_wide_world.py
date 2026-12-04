"""Read the rotational clock that matches every native circumference and the physical area of every radial band."""
import numpy as np


def primitive(values):
    n=values.shape[-1];z=np.fft.rfft(values,axis=-1);k=np.arange(z.shape[-1])
    z[:,0]=0.;z[:,1:]/=1j*k[None,1:]
    if n%2==0:z[:,-1]=0.
    v=np.fft.irfft(z,n=n,axis=-1)
    return v-v[:,:1]


def read(Y,x,nu):
    # Keep the same meridian at angle zero for the marked lift. Its derivative is
    # fixed by integrating the actual mixed spatial jet, including its mean.
    u=np.arange(nu)*2*np.pi/nu;parts=[]
    for start in range(0,len(x),10):
        z=x[start:start+10];P,T,U,A,M,D=Y.field(z,u)
        h=np.linalg.norm(U,axis=-1);cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
        if min(h.min(),area.min())<=1e-10:raise ArithmeticError('Degenerate sampled material annulus')
        e=U/h[...,None];N=cross/area[...,None]
        ht=np.sum(e*M,axis=-1);hu=np.sum(e*D,axis=-1)
        eu=(D-hu[...,None]*e)/h[...,None]
        p=h.mean(axis=1);v=ht.mean(axis=1)
        w=((np.sum(M*M,axis=-1)-ht**2)/h-np.sum(eu*A,axis=-1)).mean(axis=1)
        lam=area.mean(axis=1)/p
        dt=np.sum(N*(np.cross(M,T)+np.cross(U,A)),axis=-1).mean(axis=1)/p-lam*v/p
        a=p[:,None]
        theta_t=primitive(ht/a-h*v[:,None]/a**2)
        shear=(np.sum(e*T,axis=-1)-a*theta_t)/lam[:,None];speed=area/h/lam[:,None]
        E=speed**2+shear**2
        err=abs((E-1)/2)+np.hypot((E-1)/2,shear)
        K=-(w*lam-v*dt)/(p*lam**3)
        parts.append(np.column_stack([p,v,w,lam,dt,K,err.max(axis=1),
                    np.max(abs(shear),axis=1),np.min(speed,axis=1),np.max(speed,axis=1)]))
    rows=np.vstack(parts)
    ends=[[float(v[0]),float(v[1]/v[3]),float(v[5]),float(v[6])] for v in rows[[0,-1]]]
    return rows,dict(angular_nodes=nu,end_radius_proper_slope_Gauss_metric_error=ends,
            minimum_lapse=float(rows[:,3].min()),maximum_lapse=float(rows[:,3].max()),
            Gaussian_range=[float(rows[:,5].min()),float(rows[:,5].max())],
            maximum_relative_Gram=float(rows[:,6].max()),absolute_mixed_peak=float(rows[:,7].max()),
            relative_transverse_speed_range=[float(rows[:,8].min()),float(rows[:,9].max())])
