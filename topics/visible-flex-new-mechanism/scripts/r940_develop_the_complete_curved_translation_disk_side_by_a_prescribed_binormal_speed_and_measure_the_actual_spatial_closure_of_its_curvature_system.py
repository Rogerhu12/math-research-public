"""Develop the whole curved disk side with prescribed binormal speed. Numerical fields and independent compatibility checks."""
import json
from pathlib import Path
import sys
import time
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from numpy.polynomial import Polynomial
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as disk

P = np.tanh(.99*3.2)
M = 1/np.cosh(.99*3.2)
R = .6
WINDOW = (Polynomial([1,0,-1])**6)*Polynomial([1,.35])
FIRST = WINDOW.integ()
SECOND = FIRST.integ()


def normalized_source():
    y = np.linspace(-1.025,1.025,16385)
    p,_,_ = disk.clip_parameter(y,.85)
    q = disk.EPS/disk.BETA*np.tanh(disk.BETA*p)
    ds = np.sqrt(1-(P*q)**2)
    arc = cumulative_simpson(ds,x=y,initial=0)
    arc -= arc[len(y)//2]
    return CubicSpline(arc,y),float(np.interp(1,y,arc))


INVERSE, EDGE = normalized_source()


def geometry(w,lam):
    y = INVERSE(w)
    yy,f,b,q,d2b,qp = disk.planar_generator(y,.85,.3,disk.EPS/(disk.BETA*lam))
    f,q,qp = lam*f,lam*q,lam*qp
    ell = np.sqrt(1-(P*q)**2)
    m = np.sqrt(lam**-2-P**2)
    c = np.sqrt(1-(lam*P)**2)
    L = np.array([c,0,lam*P])
    n = np.array([-lam*P,0,c])
    ey = np.array([0.,1.,0.])
    x0,z0,*_ = disk.planar_generator(3.27,3.2,.99,lam)
    Y = np.array([x0,0,z0])+yy[...,None]*ey+(m*f)[...,None]*n
    T = (b[...,None]*ey+(m*q)[...,None]*n)/ell[...,None]
    N = (b[...,None]*n-(m*q)[...,None]*ey)/ell[...,None]
    k = m*qp/(b*ell**3)
    return Y,T,N,L,k,f,q/ell,qp/ell**4


def profile(w,lam,kind):
    if kind=='reference':
        return geometry(w,lam)[5:]
    z = w/R
    v = np.clip(z,-1,1)
    H = disk.EPS*R*R*(SECOND(v)+(z-v)*FIRST(v))
    Hw = disk.EPS*R*FIRST(v)
    Hww = disk.EPS*np.maximum(1-z*z,0.)**6*(1+.35*v)
    return H,Hw,Hww


def ease(s):
    t = np.clip(s/.2,0,1)
    return t**3*(10+t*(-15+6*t))


def rotations(n,angle):
    return Rotation.from_rotvec(np.asarray(angle)[...,None]*n).as_matrix()


def flat_at(s,w,lam,amplitude):
    # Exact development of h=a(s)+b(s)w on each exterior strip, followed by the original cylinder.
    H,Hw,_ = profile(np.asarray(w),lam,'compact')
    a = H-Hw*w
    def integral(v):
        t = np.clip(v/.2,0,1)
        return .2*(2.5*t**4-3*t**5+t**6)+np.maximum(v-.2,0)
    xg,wg = ANGLE_GAUSS
    values=np.asarray(w)
    cx=np.zeros_like(values);cy=np.zeros_like(values)
    for lo,hi in [(0,min(.2,s)),(.2,max(.2,s))]:
        half=(hi-lo)/2
        if not half:continue
        v=lo+half*(xg+1)
        ang=-amplitude*Hw[...,None]*integral(v)
        weight=(1+amplitude*ease(v)*a[...,None])*wg*half
        cx+=np.sum(weight*np.cos(ang),axis=-1);cy+=np.sum(weight*np.sin(ang),axis=-1)
    eta=-amplitude*Hw*integral(s)
    c,t=np.cos(eta),np.sin(eta)
    xi,zeta=cx-values*t,cy+values*c
    Y,T,N,L,k,*_=geometry(zeta,lam)
    return Y+xi[...,None]*L,c[...,None]*T-t[...,None]*L,N,c[...,None]*L+t[...,None]*T,k*c*c,-k*t*c


def ref_at(s,w,lam,amplitude):
    # At the oblique cut, the effective vertical f coefficient is m. The support derivative turns by -v/m.
    Y,T,N,L,k,f,fw,fww=geometry(w,lam);m=np.sqrt(lam**-2-P**2)
    t=np.clip(s/.2,0,1)
    angle=-amplitude*(.2*(2.5*t**4-3*t**5+t**6)+np.maximum(s-.2,0))/m
    ey=np.array([0.,1.,0.])
    rot=rotations(ey,-angle)
    n=np.array([-lam*P,0,np.sqrt(1-(lam*P)**2)])
    xg,wg=np.polynomial.legendre.leggauss(16)
    move=np.zeros(3)
    for lo,hi in [(0,min(.2,s)),(.2,max(.2,s))]:
        half=(hi-lo)/2
        v=lo+half*(xg+1);r=np.clip(v/.2,0,1)
        a=-amplitude*(.2*(2.5*r**4-3*r**5+r**6)+np.maximum(v-.2,0))/m
        move+=half*np.einsum('n,nij,j->i',wg,rotations(ey,-a),L)
    return Y+move+m*f[...,None]*(rot@n-n),T@rot.T,N@rot.T,rot@L,k,np.zeros_like(k)


def limit(a,b):
    return np.where(a*b>0,np.sign(a)*np.minimum(abs(a),abs(b)),0.)


def rhs(U,amp,hh,hw,dd,dw,ghost):
    k,tau=U
    if np.min(k)<=0 or not np.all(np.isfinite(U)):
        raise ArithmeticError('Loss of positive signed cross curvature')
    lo,hi=ghost
    v=np.column_stack((lo,lo,U,hi,hi))
    slope=limit(v[:,1:-1]-v[:,:-2],v[:,2:]-v[:,1:-1])
    a=v[:,1:-2]+slope[:,:-1]/2
    b=v[:,2:-1]-slope[:,1:]/2
    def flux(q):
        z=q[1]/q[0]
        return np.array([hh*q[1],hh*z*q[1]-dd/q[0]]), hh*abs(z)+np.sqrt(hh*dd)/q[0]
    fa,ca=flux(a);fb,cb=flux(b)
    speed=np.maximum(ca,cb)
    F=(fa+fb-speed*(b-a))/2
    return -(F[:,1:]-F[:,:-1])/dw+np.array([-hw*tau,hw*k]),float(speed.max())


def integrate_frames(w,k,tau,initial):
    Y,T,N,B=initial[:4]
    R0=np.column_stack([T,N,B]);first=np.array([1.,0.,0.])
    frames=[R0];points=[Y]
    dw=w[1]-w[0]
    omega=np.vstack(((tau[1:]+tau[:-1])/2,np.zeros(len(w)-1),(k[1:]+k[:-1])/2)).T
    steps=Rotation.from_rotvec(dw*omega).as_matrix()
    half=Rotation.from_rotvec(.5*dw*omega).as_matrix()
    for A,Ah in zip(steps,half):
        R=frames[-1]
        points.append(points[-1]+dw*(R@((first+4*Ah[:,0]+A[:,0])/6)))
        frames.append(R@A)
    return np.stack(points),np.stack(frames)


def solve(n,lam,amplitude,kind,L,out):
    start=time.perf_counter()
    w=np.linspace(-.79,.79,n);dw=w[1]-w[0]
    faces=np.r_[w-dw/2,w[-1]+dw/2]
    H,Hw,Hww=profile(w,lam,kind);HF,_,DDF=profile(faces,lam,kind)
    _,_,_,_,k0,*_=geometry(w,lam)
    U=np.array([k0.copy(),np.zeros_like(k0)])
    boundary=ref_at if kind=='reference' else flat_at
    ghost_w=np.array([w[0]-dw,w[-1]+dw])
    if kind=='reference':
        base=geometry(ghost_w,lam)[4]
    else:
        # In these disjoint exterior flat zones the affine slope is constant for the entire characteristic footprint.
        sl=profile(ghost_w,lam,kind)[1]
        outer_intercept=profile(ghost_w,lam,kind)[0]-sl*ghost_w
    def exterior(s):
        if kind=='reference':return np.array([base,np.zeros_like(base)]).T
        ti=np.clip(s/.2,0,1)
        inte=.2*(2.5*ti**4-3*ti**5+ti**6)+max(0,s-.2)
        eta=-amplitude*sl*inte
        # The exact boundary base curvature shifts by less than the grid spacing, but use its actual shifted position.
        rg,wg=GAUSS
        cy=np.zeros(2)
        hv=outer_intercept
        for a,b in [(0,min(.2,s)),(.2,max(.2,s))]:
            z=(b-a)*(rg+1)/2+a;tt=np.clip(z/.2,0,1)
            integral=.2*(2.5*tt**4-3*tt**5+tt**6)+np.maximum(0,z-.2)
            for j in (0,1):
                cy[j]+=(b-a)/2*np.dot(wg,(1+amplitude*ease(z)*hv[j])*np.sin(-amplitude*sl[j]*integral))
        zeta=cy+ghost_w*np.cos(eta)
        # zeta stays in the original smooth tanh branch, with an already registered arclength inverse.
        y=INVERSE(zeta);q=disk.EPS/disk.BETA*np.tanh(disk.BETA*y)
        k=np.sqrt(lam**-2-P*P)*disk.EPS/np.cosh(disk.BETA*y)**2/(np.sqrt(1-q*q/lam**2)*(1-(P*q)**2)**1.5)
        return np.stack([k*np.cos(eta)**2,-k*np.sin(eta)*np.cos(eta)],axis=-1)
    def step(U,s):
        v=amplitude*ease(s)
        return rhs(U,v,1+v*HF,v*Hw,v*DDF,dw,exterior(s))
    t=0.;steps=0;seen=[];fields=[];frames=[];stats=[]
    for end in np.linspace(0,L,81):
        while t<end-2e-14:
            if np.min(U[0])<=0 or not np.all(np.isfinite(U)):
                raise ArithmeticError(('Source characteristic chart lost its sign',float(t),steps,float(np.nanmin(U[0]/k0))))
            r,speed=step(U,t)
            dt=min(end-t,.32*dw/max(speed,.45),.003)
            tmp=U+dt*r
            while (not np.all(np.isfinite(tmp)) or np.min(tmp[0])<=0) and dt>1e-8:
                dt*=.45;tmp=U+dt*r
            if dt<=1e-8:raise ArithmeticError(('Positive curvature step underflow',t,dt,steps,float(np.min(U[0]/k0))))
            r2,s2=step(tmp,t+dt)
            if dt*s2>dw*.85:
                dt*=.36;tmp=U+dt*r;r2,s2=step(tmp,t+dt)
            U=(U+tmp+dt*r2)/2;t+=dt;steps+=1
            if steps>240000 or float(np.min(U[0]/k0))<.025:raise ArithmeticError(('Characteristic crowding',t,steps,float(np.min(U[0]/k0))))
        Y,R=integrate_frames(w,*U,boundary(t,w[0],lam,amplitude))
        yr=boundary(t,w[-1],lam,amplitude)
        frameerr=float(abs(R[-1]-np.column_stack(yr[1:4])).max())
        poserr=float(np.linalg.norm(Y[-1]-yr[0]))
        v=amplitude*ease(t);h=1+v*H;d=(v*Hww-h*U[1]**2)/U[0]
        # The orthonormal shape pencil has diagonal -d/h,k and off diagonal -tau for normal N.
        kx=-d/h;ky=U[0];off=-U[1];maxk=float(np.max((abs(kx+ky)+np.sqrt((kx-ky)**2+4*off**2))/2))
        stats.append([t,maxk,frameerr,poserr,float(U[0].min()),float(abs(U[1]).max())])
        seen.append(U.copy());fields.append(Y);frames.append(R)
    s=np.linspace(0,L,81);X=np.array(fields);frames=np.array(frames);stats=np.asarray(stats)
    T=np.gradient(X,w,axis=1,edge_order=2);S=np.gradient(X,s,axis=0,edge_order=2)
    h=1+amplitude*ease(s)[:,None]*H
    err=float(np.max(abs(S-frames[:,:,:,2]*h[:,:,None])))
    ratio=np.stack([np.sum(S*S,axis=2)/h**2,np.sum(S*T,axis=2)/h,np.sum(T*T,axis=2)],axis=2)
    ev=np.linalg.eigvalsh(np.stack([ratio[:,:,0],ratio[:,:,1],ratio[:,:,1],ratio[:,:,2]],axis=2).reshape(len(s),n,2,2))
    Xc=X[-1]-X[-1].mean(axis=0);sv=np.linalg.svd(Xc,compute_uv=False)
    probe=float(sv[-1]/np.sqrt(n));rms=float(np.linalg.norm(np.cross(S,T),axis=2).min())
    finite=dict(samples=n,time_parameter=lam,length=L,coefficient=amplitude,kind=kind,finite_volume_steps=steps,
                material_gram_error=float(abs(ev-1).max()),axial_frame_error=err,max_abs_curvature=float(stats[:,1].max()),
                right_seam_frame=float(stats[:,2].max()),right_seam_position=float(stats[:,3].max()),terminal_curve_plane_rms=probe,
                max_abs_torsion=float(stats[:,5].max()),minimum_surface_area_element=rms,seconds=time.perf_counter()-start)
    if kind=='reference':
        truth=ref_at(L,w,lam,amplitude)
        finite['complete_analytic_terminal_position_error']=float(abs(X[-1]-truth[0]).max())
        finite['complete_analytic_terminal_k_error']=float(abs(U[0]-truth[4]).max())
    outer_w=np.r_[np.linspace(-EDGE,w[0],41),np.linspace(w[-1],EDGE,41)]
    outer=[boundary(a,outer_w,lam,amplitude) for a in s]
    external_X=np.array([a[0] for a in outer])
    external_frames=np.array([np.stack([a[1],a[2],np.broadcast_to(a[3],a[1].shape)],axis=-1) for a in outer])
    finite['complete_generator_material_interval']=INVERSE(outer_w[[0,-1]]).tolist()
    finite['whole_position_range']=[np.minimum(X.min(axis=(0,1)),external_X.min(axis=(0,1))).tolist(),np.maximum(X.max(axis=(0,1)),external_X.max(axis=(0,1))).tolist()]
    return finite,dict(s=s,w=w,material_y=INVERSE(w),X=X,frames=frames,curvature_torsion=np.array(seen),diagnostics=stats,gram_relative=ratio,
                       outer_w=outer_w,outer_X=external_X,outer_frames=external_frames)


ANGLE_GAUSS=np.polynomial.legendre.leggauss(12)
GAUSS=np.polynomial.legendre.leggauss(5)


def main(cfg,out):
    out.mkdir(exist_ok=True);rows=[]
    for lam in cfg['phases']:
        for kind,amplitude in cfg['profiles']:
            for n in cfg['width_nodes']:
                try:
                    row,data=solve(n,lam,amplitude,kind,cfg['length'],out)
                    np.savez_compressed(out/f'side-{kind}-{amplitude}-{lam}-{n}.npz',**data)
                except ArithmeticError as exc:
                    row=dict(time_parameter=lam,kind=kind,coefficient=amplitude,samples=n,failure=str(exc))
                rows.append(row);(out/'summary.json').write_text(json.dumps(rows)+'\n')
                print('REGISTERED_COMPLETE_BINORMAL_SIDE',json.dumps(row),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
