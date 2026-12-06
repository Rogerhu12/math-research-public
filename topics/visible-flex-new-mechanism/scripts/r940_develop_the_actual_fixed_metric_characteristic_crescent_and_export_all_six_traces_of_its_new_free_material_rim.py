"""Develop a nonlinear fixed-metric deformation in a characteristic cap of the actual reverse minimal annulus."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.spatial.transform import Rotation

KPOWER=2.5
R0=3.34
QCUT=.01
RC=((1-QCUT)/(11+QCUT))**(KPOWER/12)
CWIDTH=.0008
CWEIER=2*R0*(1/11)**(1/12)/(1+1/11)
BFORM=6*CWEIER/KPOWER**2


def scalar_geometry(X,Y):
    rw=np.hypot(X,Y)
    a=np.arctan2(Y,X)
    rho=rw**(1/KPOWER)
    t=rho**12
    r=CWEIER*(1+t)/(2*rho)
    slope=(11*t-1)/(1+t)
    sigma_x=(slope/KPOWER-1)*X/rw**2
    sigma_y=(slope/KPOWER-1)*Y/rw**2
    return rho,(a+np.pi/4)/KPOWER,r,slope,sigma_x,sigma_y


def vectors(h,z):
    return np.stack(np.broadcast_arrays(h.real,h.imag,z),axis=-1)


def base(X,Y):
    rho,u,r,p,_,_=scalar_geometry(X,Y)
    e=np.exp(1j*u)/rho;f=rho**11*np.exp(11j*u)
    zc=CWEIER*rho**5*np.cos(5*u);zs=CWEIER*rho**5*np.sin(5*u)
    c=CWEIER/2
    P=vectors(-c*(e+f/11),zc/5)
    dl=vectors(c*(e-f),zc)
    du=vectors(-1j*c*(e+f),-zs)
    dll=vectors(-c*(e+11*f),5*zc);dlu=vectors(1j*c*(e-11*f),-5*zs)
    duu=vectors(c*(e+11*f),-5*zc)
    J=np.stack((P,-dl/r[...,None],du,(dll-p[...,None]*dl)/r[...,None]**2,
                -dlu/r[...,None],duu),axis=-2)
    n=np.cross(dl,du)/r[...,None]**2
    rw=np.hypot(X,Y)
    ex=(dl*X[...,None]-du*Y[...,None])/(r*rw)[...,None]
    ey=(dl*Y[...,None]+du*X[...,None])/(r*rw)[...,None]
    scale=r/(KPOWER*rw)
    return J,n,ex,ey,scale


def bump(x):
    z=x/CWIDTH
    v=np.zeros_like(z)
    keep=(z>0)&(z<1.8)
    # Smoothly vanishes at either edge. The scalar is strictly increasing near the true characteristic.
    v[keep]=np.exp(-.06/z[keep]-.06/(1.8-z[keep]))
    return v


def scalar_field(l,v):
    G=v*l/(-2*BFORM+l-v)
    return l+G,G,G-v


def diff(f,dx):
    out=np.empty_like(f)
    out[1:-1]=(f[2:]-f[:-2])/(2*dx)
    out[0]=(f[1]-f[0])/dx;out[-1]=(f[-1]-f[-2])/dx
    return out


def source(x,t,l,v,dx):
    L,M,N=scalar_field(l,v)
    _,_,_,_,sx,sy=scalar_geometry(RC+x,t-x)
    dG=diff(M,dx);tr=L+N
    return dG+tr*sy,dG-tr*sx


def trace(cfg,n,amp,out):
    dx=CWIDTH/n
    # Characteristic speed 1 advances exactly one cell per step for the fast reference field.
    j=np.arange(-n//4,2*n+1)
    x=j*dx
    ntime=int(np.ceil((1.35*np.sqrt(2*RC*CWIDTH+CWIDTH**2)+2*CWIDTH)/dx))
    t0=-ntime*dx
    stride=max(1,int(round((cfg['y_spacing_at_48']*48/n)/dx)))
    yr=np.arange(-ntime+2*n,ntime-2*n+1,stride,dtype=int)
    y=yr*dx
    outl=np.full((len(y),len(x)),np.nan);outv=outl.copy()
    l=amp*BFORM*bump(x);v=np.zeros_like(x)
    def save(k):
        idx=k-j-yr[0]
        good=(idx>=0)&(idx<stride*len(y))&(idx%stride==0)
        ii=idx[good]//stride
        jj=np.nonzero(good)[0]
        outl[ii,jj]=l[jj];outv[ii,jj]=v[jj]
    def shifted(vec):
        return np.r_[0.,vec[:-1]]
    for k in range(-ntime,ntime+1):
        save(k)
        if k==ntime:break
        t=k*dx
        fl,fv=source(x,t,l,v,dx)
        lp=l+dx*fl;vp=shifted(v+dx*fv)
        pl,pv=source(x,t+dx,lp,vp,dx)
        l=l+dx*(fl+pl)/2
        v=shifted(v+dx*fv/2)+dx*pv/2
        # The complete fixed material arc x<=0 is the proved base solution.
        # x>=1.9 widths is outside the output and its source-free slow component is negligible.
        l[x<=0]=0;v[x<=0]=0
    assert np.isfinite(outl).all() and np.isfinite(outv).all()
    keep=(x>=0)&(x<=1.15*CWIDTH)
    x=x[keep];l=outl[:,keep];v=outv[:,keep]
    X,Y=np.broadcast_arrays(RC+x[None,:],y[:,None])
    jet,nn,ex,ey,scale=base(X,Y)
    L,M,N=scalar_field(l,v)
    spins=(M[...,None]*ex-L[...,None]*ey)/scale[...,None]
    spins_y=(N[...,None]*ex-M[...,None]*ey)/scale[...,None]
    shape=(len(y),len(x))
    rot=np.empty((*shape,3,3));disp=np.zeros((*shape,3))
    rot[:,0]=np.eye(3)
    for j in range(1,len(x)):
        d=x[j]-x[j-1]
        E=Rotation.from_rotvec(d*(spins[:,j]+spins[:,j-1])/2).as_matrix()
        rot[:,j]=rot[:,j-1]@E
        f0=np.einsum('nij,nj->ni',rot[:,j-1]-np.eye(3),scale[:,j-1,None]*ex[:,j-1])
        f1=np.einsum('nij,nj->ni',rot[:,j]-np.eye(3),scale[:,j,None]*ex[:,j])
        disp[:,j]=disp[:,j-1]+d*(f0+f1)/2
    valid=(X**2+Y**2<=(RC+CWIDTH)**2)&(X**2+Y**2>=RC**2)
    def central_y(f):
        return (f[2:]-f[:-2])/(y[2:]-y[:-2]).reshape((-1,)+(1,)*(f.ndim-1))
    wy=central_y(disp)
    ref=np.einsum('...ij,...j->...i',rot-np.eye(3),scale[...,None]*ey)
    dxy=np.linalg.norm(wy-ref[1:-1],axis=-1)/scale[1:-1]
    dyrot=central_y(rot)
    residual=(rot[1:-1].swapaxes(-1,-2)@dyrot)
    ax=np.stack((residual[...,2,1]-residual[...,1,2],residual[...,0,2]-residual[...,2,0],
                 residual[...,1,0]-residual[...,0,1]),axis=-1)/2
    curv=np.maximum(abs((L+N)/2+np.hypot((L-N)/2,BFORM+M)),
                    abs((L+N)/2-np.hypot((L-N)/2,BFORM+M)))/scale**2
    mean=(L+N)/(2*scale**2)
    # Differentiate the developed XYZ correction in both chart directions to audit the actual finite geometry.
    ddx=(disp[1:-1,2:]-disp[1:-1,:-2])/(2*dx)
    ddy=wy[:,1:-1]
    sg=scale[1:-1,1:-1,None]
    px=ex[1:-1,1:-1]+ddx/sg
    py=ey[1:-1,1:-1]+ddy/sg
    e0=(px*px).sum(axis=-1)-1
    e1=(py*py).sum(axis=-1)-1
    f=(px*py).sum(axis=-1)
    spec=(abs(e0+e1)+np.hypot(e0-e1,2*f))/2
    turn_mask=valid[1:-1,1:-1]
    # Independent second derivatives of the integrated position, with the exact base jets added analytically.
    ddy_step=y[1]-y[0]
    corr_xx=(disp[1:-1,2:]-2*disp[1:-1,1:-1]+disp[1:-1,:-2])/dx**2
    corr_yy=(disp[2:,1:-1]-2*disp[1:-1,1:-1]+disp[:-2,1:-1])/ddy_step**2
    corr_xy=(disp[2:,2:]-disp[2:,:-2]-disp[:-2,2:]+disp[:-2,:-2])/(4*dx*ddy_step)
    _,_,_,_,sx,sy=scalar_geometry(X[1:-1,1:-1],Y[1:-1,1:-1])
    X1=sg*ex[1:-1,1:-1];Y1=sg*ey[1:-1,1:-1]
    B0=sx[...,None]*X1-sy[...,None]*Y1
    B1=sy[...,None]*X1+sx[...,None]*Y1+BFORM*nn[1:-1,1:-1]
    norm=np.cross(px,py);norm/=np.linalg.norm(norm,axis=-1)[...,None]
    bxx=np.sum(norm*(B0+corr_xx),axis=-1)/sg[...,0]**2
    bxy=np.sum(norm*(B1+corr_xy),axis=-1)/sg[...,0]**2
    byy=np.sum(norm*(-B0+corr_yy),axis=-1)/sg[...,0]**2
    det=(1+e0)*(1+e1)-f*f
    halftrace=((1+e1)*bxx+(1+e0)*byy-2*f*bxy)/(2*det)
    maxk=abs(halftrace)+np.sqrt(np.maximum(0,halftrace**2-(bxx*byy-bxy*bxy)/det))
    curve=RC+CWIDTH
    u=2*np.pi*np.arange(cfg['rim_angles'])/cfg['rim_angles']
    uc=np.pi/(4*KPOWER)
    angle=KPOWER*(u-uc)
    # The natural coordinate is local; the other copies of its branch stay unchanged.
    xr=curve*np.cos(angle)-RC;yy=curve*np.sin(angle)
    inside=(abs(u-uc)<.15)&(xr>0)
    xx=RC+xr;rrU=(curve**(1/KPOWER))**12
    # For the whole material circle evaluate the original powers directly without an arg branch.
    co=np.cos(angle);si=np.sin(angle)
    rho=np.full_like(u,curve**(1/KPOWER));A=CWEIER/2
    rad=CWEIER*(1+rho**12)/(2*rho);sl=(11*rho**12-1)/(1+rho**12)
    e=np.exp(1j*u)/rho;f=rho**11*np.exp(11j*u)
    zc=CWEIER*rho**5*np.cos(5*u);zs=CWEIER*rho**5*np.sin(5*u)
    P=vectors(-A*(e+f/11),zc/5);dl=vectors(A*(e-f),zc);du=vectors(-1j*A*(e+f),-zs)
    dll=vectors(-A*(e+11*f),5*zc);dlu=vectors(1j*A*(e-11*f),-5*zs);duu=vectors(A*(e+11*f),-5*zc)
    sourcejet=np.stack((P,-dl/rad[:,None],du,(dll-sl[:,None]*dl)/rad[:,None]**2,-dlu/rad[:,None],duu),axis=1)
    rim=sourcejet.copy()
    pts=np.stack((yy[inside],xr[inside]),axis=1)
    def interp(v):
        return RegularGridInterpolator((y,x),v,bounds_error=True)(pts)
    ir=Rotation.from_rotvec(interp(Rotation.from_matrix(rot.reshape(-1,3,3)).as_rotvec().reshape(*shape,3))).as_matrix()
    rim[inside,0]+=interp(disp)
    Ls,Ms,Ns=interp(L),interp(M),interp(N)
    b11=np.stack((Ls,Ms),axis=-1);b12=np.stack((Ms,Ns),axis=-1)
    b=np.stack((b11,b12),axis=-2)
    S=curve*KPOWER/rad[inside]
    ds=np.stack((-S*co[inside],-S*si[inside]),axis=-1)
    au=np.stack((-curve*KPOWER*si[inside],curve*KPOWER*co[inside]),axis=-1)
    nor=np.cross(dl[inside],du[inside])/rad[inside,None]**2
    for k,(f0,f1) in enumerate(((ds,ds),(ds,au),(au,au)),3):
        rim[inside,k]+=np.einsum('ni,nij,nj->n',f0,b,f1)[:,None]*nor
    rim[inside,1:]=np.einsum('nij,nkj->nki',ir,rim[inside,1:])
    dv=rim-sourcejet
    data=dict(n=n,amd=amp,timestep=dx,actual_time_steps=2*ntime,physical_rim_q=float(-sl[0]),
              valid_sites=int(valid.sum()),endpoint_changed_samples=int(inside.sum()),
              actual_finite_principal=float(maxk[turn_mask].max()),actual_finite_mean=float(abs(halftrace[turn_mask]).max()),
              finite_xyz_gram=float(spec[turn_mask].max()),max_mean=float(abs(mean[valid]).max()),max_curvature=float(curv[valid].max()),
              max_position=float(np.linalg.norm(disp,axis=-1)[valid].max()),
              frame_y_error=float(np.linalg.norm(ax-spins_y[1:-1],axis=-1)[valid[1:-1]].max()),
              position_y_error=float(dxy[valid[1:-1]].max()),
              rim_six_difference=np.linalg.norm(dv,axis=-1).max(axis=0).tolist())
    np.savez_compressed(out/f'moonlet-{n}-{amp}.npz',u=u,rim_material_s_u_six=rim,
                        base_rim_six=sourcejet,cartesian_x=x,cartesian_y=y,
                        two_chart_fields=np.stack((l,v)),metric_scale=scale,rotation=rot,correction=disp,
                        actual_material_mask=valid,world_points=jet[:,:,0,:]+disp)
    return data,rim


def run(cfg,out):
    out.mkdir(parents=True,exist_ok=True)
    records=[]
    for amp in cfg['amplitudes']:
        prior=None
        for level in cfg['levels']:
            row,rim=trace(cfg,level,amp,out)
            if prior is not None:
                row['actual_interlevel_rim']=np.linalg.norm(rim-prior,axis=-1).max(axis=0).tolist()
            prior=rim
            records.append(row)
            print('TRUE_FIXED_METRIC_CRESCENT',json.dumps(row),flush=True)
            (out/'continuation.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
