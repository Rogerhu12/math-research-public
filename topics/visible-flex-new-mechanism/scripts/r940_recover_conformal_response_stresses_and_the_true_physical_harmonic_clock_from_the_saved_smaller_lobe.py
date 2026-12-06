"""Recover the true physical stresses and harmonic trace columns from the saved annulus."""
import argparse
import json
from pathlib import Path

import numpy as np


def angular_modes(u,n):
    k=np.arange(1,n+1)
    t=np.outer(u,k)
    cs,sn=np.cos(t),np.sin(t)
    return (np.column_stack((np.ones(len(u)),cs,sn)),
            np.column_stack((np.zeros(len(u)),-sn*k,cs*k)),
            np.column_stack((np.zeros(len(u)),-cs*k**2,-sn*k**2)))


def value_and_jets(a,x,grid,cell,ang):
    scale=1/np.diff(grid)[cell,None]
    slope=(a[cell+1]-a[cell])*scale
    value=a[cell]+(x-grid[cell])[:,None]*slope
    b,d,e=ang
    return np.stack([value@b.T,slope@b.T,value@d.T,
                     np.zeros((len(x),len(b))),slope@d.T,value@e.T],axis=-1)


def geometry(y):
    p=y[:,:,1:3,:]
    n=np.cross(p[:,:,0],p[:,:,1])
    area=np.linalg.norm(n,axis=-1)
    n=n/area[:,:,None]
    gram=p@p.swapaxes(-1,-2)
    inv=np.linalg.inv(gram)
    lift=p.swapaxes(-1,-2)@inv
    proj=lift@p
    ii=np.einsum('...ki,...i->...k',y[:,:,3:],n)
    ii=ii[:,:,[0,1,1,2]].reshape(*area.shape,2,2)
    shape=lift@ii@lift.swapaxes(-1,-2)
    return p,area,n,lift,proj,shape


def stress(grad,proj):
    return np.sum(grad*grad,axis=-1)[:,:,None,None]*proj-2*grad[:,:,:,None]*grad[:,:,None,:]


def energy(cov,p):
    gram=p@p.swapaxes(-1,-2)
    area=np.linalg.norm(np.cross(p[:,:,0],p[:,:,1]),axis=-1)
    sol=np.linalg.solve(gram,cov[...,None])[...,0]
    return area*np.sum(cov*sol,axis=-1)


def rotate(f,t):
    n=(len(f)-1)//2
    k=np.arange(1,n+1)
    a,b=f[1:n+1],f[n+1:]
    return np.r_[f[0],a*np.cos(k*t)+b*np.sin(k*t),-a*np.sin(k*t)+b*np.cos(k*t)]


def compact(z):
    active=(z>0)&(z<1.30)
    t=np.where(active,np.pi*z/1.30,0)
    return np.sin(t)**4,4*np.pi/1.30*np.sin(t)**3*np.cos(t)*active


def ambient_fields(X):
    I=np.eye(3)
    b,bp=compact(X[:,:,2])
    ez=I[2]
    x,y,z=X.transpose(2,0,1)
    J=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])
    P=np.diag([1.,1.,0.])
    yield 'vertical',bp[:,:,None,None]*np.outer(ez,ez)
    yield 'x_slide',bp[:,:,None,None]*np.outer(I[0],ez)
    yield 'y_slide',bp[:,:,None,None]*np.outer(I[1],ez)
    for name,M in [('yaw',J),('radial',P),('anisotropic',np.diag([1.,-1.,0.])),
                   ('diagonal_shear',np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]]))]:
        v=X@M.T
        yield name,b[:,:,None,None]*M+bp[:,:,None,None]*v[:,:,:,None]*ez
    for name,zz,gx,gy in [('vertical_cos2',x*x-y*y,2*x,-2*y),('vertical_sin2',2*x*y,2*y,2*x)]:
        gr=np.stack([b*gx,b*gy,bp*zz],axis=-1)
        yield name,ez[:,None]*gr[:,:,None,:]


def recover(directory,out,tag):
    f=np.load(directory/(tag+'.npz'))
    raw=f['witness'];n=(len(raw)-1)//2;dim=len(raw)
    rr=json.loads((directory/'two-rim-response.json').read_text())[tag]
    phase=rr['best'][0]
    v=rotate(raw,phase)
    eh=float(raw@f['upper']@raw);low=float(v@f['lower']@v)
    quotient=low/eh
    pr=(f['primal']@raw).reshape(-1,dim)
    dp=f['dual']@v
    dfield=dp[:-1].reshape(-1,dim); period=dp[-1]
    sig=f['primal'][:,0].reshape(-1,dim)
    row0=0;summary=[];aggregate={};mass=[0.,0.]
    for i in range(1,6):
        d=np.load(directory/(tag+'-actual-piece-'+str(i)+'.npz'))
        x,u,w,grid=d['x'],d['angle'],d['weights'],d['cell_grid']
        cell=np.repeat(np.arange(len(grid)-1),d['nodes_per_cell'])
        assert len(x)==len(cell)
        sl=slice(row0,row0+len(grid));row0+=len(grid)-1
        ang=angular_modes(u,n)
        h=value_and_jets(pr[sl],x,grid,cell,ang)[:,:,1:3]
        g=value_and_jets(dfield[sl],x,grid,cell,ang)[:,:,1:3]
        g[:,:,1]+=period
        sigma=value_and_jets(sig[sl],x,grid,cell,ang)
        y=d['jets'];p,area,normal,lift,proj,shape=geometry(y)
        intrinsic=(lift@sigma[:,:,1:3,None])[...,0]
        hess=sigma[:,:,3:]-np.einsum('...i,...ki->...k',intrinsic,y[:,:,3:])
        gh=(lift@h[...,None])[...,0];gg=(lift@g[...,None])[...,0]
        T=-(stress(gg,proj)+quotient*stress(gh,proj))/eh
        # dN|T is minus the form X_ij.N with one index raised.
        normal_load=-np.sum(T*shape,axis=(-2,-1))
        weight=w[:,None]*(2*np.pi/len(u));dv=area*weight
        maxnorm=np.linalg.norm(intrinsic,axis=-1)
        piece={'piece':i,'clock_gradient_min':float(np.min(maxnorm)),
               'clock_gradient_max':float(np.max(maxnorm)),'actual_points':int(len(x)*len(u)),
               'normal_pressure_integral':float(np.sum(normal_load*dv)),
               'normal_pressure_absolute_integral':float(np.sum(abs(normal_load)*dv)),
               'max_normal_pressure':float(abs(normal_load).max())}
        mass[0]+=float(np.sum(energy(h,p)*weight));mass[1]+=float(np.sum(energy(g,p)*weight))
        for name,J in ambient_fields(y[:,:,0]):
            val=float(np.sum(np.sum(T*J,axis=(-2,-1))*dv))
            e=1.e-5
            DJ=p@J.swapaxes(-1,-2)
            pp=p+e*DJ;pm=p-e*DJ
            # These are the same fixed admissible trial fields on the actual
            # spatial maps X+/-eV(X); no field is differentiated twice.
            deh=float(np.sum((energy(h,pp)-energy(h,pm))*weight))/(2*e)
            deg=float(np.sum((energy(g,pp)-energy(g,pm))*weight))/(2*e)
            fd=-(deg+quotient*deh)/eh
            q=aggregate.setdefault(name,[0.,0.,0.]);q[0]+=val;q[1]+=fd;q[2]+=abs(fd-val)
        np.savez_compressed(out/(tag+'-physical-clock-stress-'+str(i)+'.npz'),x=x,angle=u,
                sigma_native_six=sigma,sigma_cartesian_gradient=intrinsic,
                sigma_covariant_hessian_xx_xu_uu=hess,primal_covector=h,stream_covector=g,
                ambient_gradient_of_ratio=T,normal_gradient_of_ratio=normal_load,
                surface_integration_weights=dv)
        summary.append(piece)
    if row0+1 != len(sig):
        raise ArithmeticError('missing a radial cell')
    if abs(mass[0]-eh)>2.e-7*max(1.,abs(eh)) or abs(mass[1]-low)>2.e-7*max(1.,abs(low)):
        raise ArithmeticError(('energy recovery disagrees with archived forms',mass,eh,low))
    print('ORIGINAL_RESPONSE_REPLAY',tag,eh,low,quotient,'masses',mass,flush=True)
    print('PHYSICAL_LOAD',tag,json.dumps(aggregate,allow_nan=False),flush=True)
    print('PHYSICAL_HARMONIC_CLOCK',tag,json.dumps(summary,allow_nan=False),flush=True)
    return dict(quotient=quotient,primal_energy=eh,stream_energy=low,ambient=aggregate,pieces=summary)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('original',type=Path);parser.add_argument('out',type=Path)
    args=parser.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    summary={}
    for tag in ('coarse','fine'):
        summary[tag]=recover(args.original,args.out,tag)
        (args.out/'physical-stress-summary.json').write_text(json.dumps(summary,allow_nan=False))


if __name__=='__main__':
    main()
