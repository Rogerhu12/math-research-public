"""Develop a new fixed-metric outer rim on the actual saddle above the wide flat lid.

The radial field is unchanged on the full material disk through q.  Four disjoint
natural-coordinate caps have the same normalized Cauchy system and alternate
the sign of the base mixed shape entry.  Returned samples approximate the
smooth Cauchy development.  Separate numerical derivatives audit its position.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.spatial.transform import Rotation

from r940_develop_the_actual_fixed_metric_characteristic_crescent_and_export_all_six_traces_of_its_new_free_material_rim import diff, vectors


def point(z, height):
    return vectors(z - z.conj()**3 / 3, height + (z*z).real)


def first(z, d):
    return vectors(d - z.conj()**2 * d.conj(), 2*(z*d).real)


def second(z, d, e):
    return vectors(-2*z.conj()*d.conj()*e.conj(), 2*(d*e).real)


def cartesian(X, Y, heading, height):
    direction = np.exp(1j*heading)
    z = direction * (X + 1j*Y)
    Px = first(z, direction)
    Py = first(z, 1j*direction)
    scale = 1 + abs(z)**2
    normal = np.cross(Px, Py) / scale[..., None]**2
    return point(z, height), Px, Py, normal, scale


def polar(rad, u, height):
    unit = np.exp(1j*u)
    z = rad*unit
    p_s = 1/(1+rad**2)
    zs = p_s*unit
    zu = 1j*z
    zss = -2*rad*p_s**3*unit
    data = (point(z, height), first(z, zs), first(z, zu),
            second(z, zs, zs)+first(z, zss),
            second(z, zs, zu)+first(z, 1j*zs),
            second(z, zu, zu)-first(z, z))
    return np.stack(data, axis=1)


def shape(l, v):
    G = l*v/(-2+l-v)
    return l+G, G, G-v


def seed(x, width):
    s = x/width
    y = np.zeros_like(s)
    good = s > 0
    y[good] = np.exp(-.06/s[good])
    a = np.clip((s-1.1)/.6, 0, 1)
    # The evaluation collar uses only x<=width, before the cut.
    j = (a>0)&(a<1)
    y[j] *= 1/(1+np.exp(np.clip(1/(1-a[j])-1/a[j], -700, 700)))
    y[a>=1] = 0
    return y


def cauchy(q, width, level, amp):
    dx = width/level
    j = np.arange(-level//4, 2*level+1)
    x = dx*j
    nt = int(np.ceil((1.28*np.sqrt(2*q*width+width**2)+3*width)/dx))
    # Subsample the truly evaluated y rows, keeping the actual chart origin.
    stride = max(1, int(round(.00016*32/level/dx)))
    kmax = (nt-2*level)//stride
    y = np.arange(-kmax,kmax+1)*stride*dx
    data = np.full((2,len(y),len(x)), np.nan)
    l = amp*seed(x,width)
    v = np.zeros_like(l)

    def source(t,l,v):
        L,M,N = shape(l,v)
        X,Y = q+x,t-x
        den=1+X*X+Y*Y
        dG=diff(M, dx)
        return dG+(L+N)*2*Y/den, dG-(L+N)*2*X/den

    def shift(f):
        return np.r_[0., f[:-1]]

    for k in range(-nt,nt+1):
        yi=k-j
        mask=(abs(yi)<=kmax*stride)&(yi%stride==0)
        indices=np.nonzero(mask)[0]
        data[:,yi[mask]//stride+kmax,indices]=np.stack((l[mask],v[mask]))
        if k==nt:
            break
        fl,fv=source(k*dx,l,v)
        lp=l+dx*fl
        vp=shift(v+dx*fv)
        pl,pv=source((k+1)*dx,lp,vp)
        l=l+dx*(fl+pl)/2
        v=shift(v+dx*fv/2)+dx*pv/2
        l[x<=0]=0
        v[x<=0]=0
    keep=(x>=0)&(x<=1.12*width)
    data=data[:,:,keep]
    if not np.isfinite(data).all():
        raise ValueError('incomplete characteristic chart')
    return x[keep],y,data,2*nt


def one(cfg, level, amp, out):
    q,w,height=(cfg[k] for k in ('disk_q','radial_width','height'))
    x,y,uv,steps=cauchy(q,w,level,amp)
    X,Y=np.broadcast_arrays((q+x)[None,:],y[:,None])
    l,m,n=shape(*uv)
    u=np.arange(cfg['angles'])*2*np.pi/cfg['angles']
    end=q+w
    raw=polar(end,u,height)
    rim=raw.copy()
    all_data=dict()
    report=[]
    interval=(X**2+Y**2<end**2)&(X>=q)
    for j in range(4):
        heading=-np.pi/4+j*np.pi/2
        C=2*(-1)**j
        xyz,Px,Py,N,scale=cartesian(X,Y,heading,height)
        ex,ey=Px/scale[...,None],Py/scale[...,None]
        wx=C*(m[...,None]*ex-l[...,None]*ey)/scale[...,None]
        wy=C*(n[...,None]*ex-m[...,None]*ey)/scale[...,None]
        R=np.empty((*X.shape,3,3))
        R[:,0]=np.eye(3)
        d=np.zeros_like(xyz)
        for k in range(1,len(x)):
            h=x[k]-x[k-1]
            fac=Rotation.from_rotvec(h*(wx[:,k-1]+wx[:,k])/2).as_matrix()
            R[:,k]=R[:,k-1]@fac
            tl=np.einsum('...ij,...j->...i',R[:,k-1]-np.eye(3),Px[:,k-1])
            tr=np.einsum('...ij,...j->...i',R[:,k]-np.eye(3),Px[:,k])
            d[:,k]=d[:,k-1]+h*(tl+tr)/2

        dx=x[1]-x[0]
        dy=y[1]-y[0]
        ix=np.s_[1:-1,1:-1]
        ax=Px[ix]+(d[1:-1,2:]-d[1:-1,:-2])/(2*dx)
        ay=Py[ix]+(d[2:,1:-1]-d[:-2,1:-1])/(2*dy)
        s2=scale[ix]**2
        Gxx=np.sum(ax*ax,axis=-1)/s2
        Gyy=np.sum(ay*ay,axis=-1)/s2
        Gxy=np.sum(ax*ay,axis=-1)/s2
        gram=(abs(Gxx+Gyy-2)+np.hypot(Gxx-Gyy,2*Gxy))/2
        nn=np.cross(ax,ay)
        nn/=np.linalg.norm(nn,axis=-1)[...,None]
        z=np.exp(1j*heading)*(X[ix]+1j*Y[ix])
        basis=np.exp(1j*heading)
        hxx=second(z,basis,basis)+(d[1:-1,2:]-2*d[ix]+d[1:-1,:-2])/dx**2
        hxy=second(z,basis,1j*basis)+(d[2:,2:]-d[2:,:-2]-d[:-2,2:]+d[:-2,:-2])/(4*dx*dy)
        hyy=second(z,1j*basis,1j*basis)+(d[2:,1:-1]-2*d[ix]+d[:-2,1:-1])/dy**2
        bxx=np.sum(nn*hxx,axis=-1)/s2
        bxy=np.sum(nn*hxy,axis=-1)/s2
        byy=np.sum(nn*hyy,axis=-1)/s2
        det=Gxx*Gyy-Gxy**2
        half=(Gxx*byy+Gyy*bxx-2*Gxy*bxy)/(2*det)
        kabs=abs(half)+np.sqrt(np.maximum(0,half**2-(bxx*byy-bxy**2)/det))
        valid=interval[ix]
        du=np.arctan2(np.sin(u-heading),np.cos(u-heading))
        xr=end*np.cos(du)-q
        yr=end*np.sin(du)
        changed=(abs(du)<np.pi/4)&(xr>0)
        sample=np.c_[yr[changed],xr[changed]]
        def at(f):
            return RegularGridInterpolator((y,x),f,bounds_error=True)(sample)
        rotvec=Rotation.from_matrix(R.reshape(-1,3,3)).as_rotvec().reshape(*X.shape,3)
        rr=Rotation.from_rotvec(at(rotvec)).as_matrix()
        rim[changed,0]+=at(d)
        bl,bm,bn=C*at(l),C*at(m),C*at(n)
        b=np.stack((np.stack((bl,bm),axis=-1),np.stack((bm,bn),axis=-1)),axis=-2)
        c,s=np.cos(du[changed]),np.sin(du[changed])
        ds=np.c_[c,s]/(1+end**2)
        au=end*np.c_[-s,c]
        nor=np.cross(raw[changed,1],raw[changed,2])
        nor/=np.linalg.norm(nor,axis=-1)[:,None]
        for h,(a,v) in enumerate(((ds,ds),(ds,au),(au,au)),3):
            rim[changed,h]+=np.einsum('ni,nij,nj->n',a,b,v)[:,None]*nor
        rim[changed,1:]=np.einsum('nij,nkj->nki',rr,rim[changed,1:])
        rp=np.einsum('...ij,...j->...i',R,N)
        dyR=(R[2:]-R[:-2])/(2*dy)
        skew=R[1:-1].swapaxes(-1,-2)@dyR
        observed=np.stack((skew[...,2,1]-skew[...,1,2],skew[...,0,2]-skew[...,2,0],
                           skew[...,1,0]-skew[...,0,1]),axis=-1)/2
        report.append(dict(sector=j,real_sites=int(valid.sum()),rim_marks=int(changed.sum()),
            maximum_mean=float(abs(half[valid]).max()),actual_gram_error=float(gram[valid].max()),
            actual_k_max=float(kabs[valid].max()), max_delta_N=float(np.linalg.norm(rp-N,axis=-1)[interval].max()),
            max_delta_X=float(np.linalg.norm(d,axis=-1)[interval].max()),
            frame_y_error=float(np.linalg.norm(observed-wy[1:-1],axis=-1)[interval[1:-1]].max())))
        all_data[f'sector_{j}_rotation']=R
        all_data[f'sector_{j}_displacement']=d
        all_data[f'sector_{j}_world']=xyz+d

    row=dict(amplitude=amp,level=level,steps=steps,working_sector_chart=[len(x),len(y)],
             rim_max_change=np.linalg.norm(rim-raw,axis=-1).max(axis=0).tolist(),sector=report)
    np.savez_compressed(out/f'four-exterior-rim-{level}-{amp}.npz',**all_data,
        u=u,base_material_six=raw,changed_material_six=rim,material_radius=end,
        local_x=x,local_y=y,normalized_cauchy=uv,inside=interval)
    return row,rim


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for amp in cfg['amplitudes']:
        prior=None
        for level in cfg['levels']:
            row,rim=one(cfg,level,amp,out)
            if prior is not None:
                row['interlevel_six']=np.linalg.norm(rim-prior,axis=-1).max(axis=0).tolist()
            rows.append(row)
            prior=rim
            print('NEW_MATERIAL_RIM',json.dumps(row),flush=True)
            (out/'continuation.json').write_text(json.dumps(rows,indent=2))


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
