"""Complete bridge on the plateau material, using the squared-radius Darboux equation.

The archived shoulder and normalized positive disk are read, never reintegrated.
A trial has a single scalar w, one common positive parallel radius p, physical
length, disk scale and deposited pole height. Reconstructable trials are also
read as actual glued positions, independently of their scalar residual.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def archive(path, **data):
    np.savez_compressed(path, **data)
    return dict(file=path.name, bytes=path.stat().st_size, sha256=digest(path))


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    if isinstance(x, np.ndarray):
        return clean(x.tolist())
    if isinstance(x, (np.integer, np.bool_)):
        return x.item()
    if isinstance(x, (float, np.floating)):
        return float(x) if np.isfinite(x) else None
    return x


def dot(a, b):
    return np.sum(a*b, axis=-1)


def unit(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-40)


def normmax(a):
    return np.max(np.linalg.norm(a, axis=-1))


def interp_poly(left, right):
    return BPoly.from_derivatives([0., 1.], [left, right])


# Quintic Hermite functions for physical two-jets, and interior C2-clamped modes.
HERM = [interp_poly(np.eye(3)[j] if e == 0 else np.zeros(3),
                    np.eye(3)[j] if e == 1 else np.zeros(3))
        for e in range(2) for j in range(3)]


def herm(x, k):
    return np.stack([poly(x, nu=k) for poly in HERM], axis=-1)


def interior(x, order, k):
    from numpy.polynomial import Polynomial, Legendre
    q = Polynomial([0., 1.])
    window = (4*q*(1-q))**3
    return np.stack([(window * Legendre.basis(j).convert(kind=Polynomial)(2*q-1)).deriv(k)(x)
                     for j in range(order)], axis=-1)


def fft_eval(a, u, derivative=0, period=2*np.pi):
    # Real even-size DFT interpolation with split Nyquist: a sample cosine at
    # Nyquist, not an unpaired complex wave at off-grid material angles.
    a = np.asarray(a)
    c = np.fft.rfft(a, axis=0, norm='forward')
    c[1:] *= 2.
    if len(a) % 2 == 0:
        c[-1] *= .5
    wave = 2*np.pi/period*np.arange(len(c))
    phase = np.exp(1j*np.outer(u, wave))*(1j*wave)**derivative
    return np.real(np.tensordot(phase, c, axes=(1, 0)))


def grid_deriv(a, order):
    k = np.fft.rfftfreq(a.shape[1])*a.shape[1]
    fac = (1j*k)**order
    if a.shape[1] % 2 == 0 and order % 2:
        fac[-1] = 0
    shape = (1,-1)+(1,)*(a.ndim-2)
    return np.fft.irfft(np.fft.rfft(a,axis=1)*fac.reshape(shape), n=a.shape[1],axis=1)


def scalar_trace(X):
    x,t,u,tt,tu,uu = np.moveaxis(X, 1, 0)
    return np.stack((.5*dot(x,x),dot(x,t),dot(t,t)+dot(x,tt)),axis=1)


def fullframe(t, e):
    t = unit(t)
    e = unit(e - dot(e,t)[:,None]*t)
    return np.stack((t,e,-np.cross(t,e)),axis=-1)


class Donors:
    def __init__(self, opts, cfg):
        for name, path in [('shoulder', opts.shoulder), ('disk', opts.disk)]:
            if digest(path) != cfg[name+'_sha256']:
                raise ValueError('incorrect registered '+name)
        sh, ds = np.load(opts.shoulder), np.load(opts.disk)
        if list(sh['quantity_order']) != ['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']:
            raise ValueError('shoulder sixjet schema mismatch')
        t = sh['t']
        self.t0=float(t[-1])
        if abs(self.t0-102182569769302185/288230376151711744)>1e-13:
            raise ValueError('shoulder terminates at another label')
        u=sh['material_u']
        if not np.allclose(u,np.arange(len(u))*np.pi/len(u),rtol=0,atol=1e-14):
            raise ValueError('uniform half-circle required')
        self.retained=np.asarray(sh['material_jets'],dtype=float)
        self.shoulder_time=t.copy()
        left=self.retained[-1,:,:6]
        self.left=np.concatenate((left,left*np.array([-1.,-1.,1.])),axis=0)
        self.native_u=ds['u']
        if not np.allclose(self.native_u,2*np.pi*np.arange(len(self.native_u))/len(self.native_u),rtol=0,atol=1e-13):
            raise ValueError('disk material angles incompatible')
        self.disk={a:ds[a] for a in ('position','frame','p','v','n','m','ell','c','w','travel','spatial_ring_indices')}
        self.v=float(ds['v'][-1])
        self.pend=float(ds['p'][-1])
        self.Kend=float(ds['c'])**2*(-np.expm1(-2*float(ds['w'][-1])))
        if abs(self.v+.95)>1e-8 or abs(self.pend-1)>1e-8:
            raise ValueError('unexpected shallow disk')
        F=ds['frame'][-1]
        E,T,N=F[:,:,0],F[:,:,1],F[:,:,2]
        # Sixjet for a translated/dilated cap: coefficients of the scalar
        # traces as functions of scale a and height h are supplied analytically.
        self.Xbase=ds['position'][-1]
        self.T=T
        self.E=E
        self.N=N
        self.m=ds['m'][-1]
        self.ell=ds['ell'][-1]
        self.n=ds['n'][-1]
        self.lintrace=scalar_trace(self.left)
        xx,xt,xtt=self.Xbase,T,self.n[:,None]*N
        self.rightbasis=np.stack((.5*dot(xx,xx),xx[:,2],dot(xx,xt),xt[:,2],dot(xx,xtt),xtt[:,2]),axis=1)
        self.p0=np.array([1+self.t0**4/64,self.t0**3/16,3*self.t0**2/16])

    def right(self,P,h):
        a=P/self.pend
        x=a*self.Xbase+np.array([0.,0.,h])
        return np.stack((x,self.T,P*self.E,self.n[:,None]*self.N/a,
                         self.v*self.E+self.pend*self.m[:,None]*self.N,
                         P*(-self.v*self.T+self.pend*self.ell[:,None]*self.N)),axis=1)


class Chart:
    def __init__(self,D,x,u,cfg):
        self.D,self.x,self.u=D,np.asarray(x),np.asarray(u)
        self.h=[herm(self.x,k) for k in range(3)]
        self.q=[interior(self.x,cfg['radial_modes'],k) for k in range(3)]
        self.qp=[interior(self.x,cfg['metric_modes'],k) for k in range(3)]
        self.k=np.arange(cfg['cosine_modes'])*2
        self.a=[np.real(np.exp(1j*np.outer(u,self.k))*(1j*self.k)**j) for j in range(3)]
        self.l=[fft_eval(D.lintrace,u,j) for j in range(3)]
        self.r=[fft_eval(D.rightbasis,u,j) for j in range(3)]
        self.nc=cfg['cosine_modes']*cfg['radial_modes']
        self.np=cfg['metric_modes']
        self.shape=(cfg['radial_modes'],cfg['cosine_modes'])
        self.rho=cfg['rho']
        self.rmax=cfg['origin_radius']
        self.s0=cfg['minimum_support']

    def fields(self,z):
        ctrl=z[:self.nc].reshape(self.shape)
        pc=z[self.nc:self.nc+self.np]
        L,P,h=z[-3:]
        a=P/self.D.pend
        ends=np.r_[self.D.p0,[P,self.D.v,-self.D.Kend*P/a**2]]
        pjets=[self.h[i]@(ends*np.tile([1,L,L**2],2))/L**i+self.qp[i]@pc/L**i
               for i in range(3)]
        p,v,pp=[g[:,None] for g in pjets]
        values={}
        for du in range(3):
            q=self.r[du]
            z0=a*a*q[:,0]+a*h*q[:,1]+(.5*h*h if du==0 else 0)
            z1=a*q[:,2]+h*q[:,3]
            z2=((1. if du==0 else 0.)+q[:,4]+(h/a)*q[:,5])
            ends=np.column_stack((self.l[du],z0,z1,z2))*np.tile([1,L,L**2],2)
            for dt in range(3-du):
                values[dt,du]=(self.h[dt]@ends.T+self.q[dt]@ctrl@self.a[du].T)/L**dt
        w,wt,wu,wtt,wtu,wuu=[values[i] for i in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
        # The log/barrier for trial p is handled explicitly; the meridian
        # metric is meaningful only for p>0, and every selected trial checks it.
        if np.min(p)<=.025:
            raise ArithmeticError('common metric crosses zero')
        a11=1-wtt
        a12=-(wtu-v*wu/p)/p
        a22=1-wuu/p**2-v*wt/p
        s2=2*w-wt**2-(wu/p)**2
        E=a11*a22-a12**2+(pp/p)*s2
        dn=np.hypot((a11-a22)/2,a12)
        eig=np.abs((a11+a22)/2)+dn
        return dict(w=w,wt=wt,wu=wu,wtt=wtt,wtu=wtu,wuu=wuu,p=p,v=v,pp=pp,
                    a11=a11,a12=a12,a22=a22,s2=s2,E=E,eig=eig)

    def sq_residual(self,z):
        n=len(self.x)*len(self.u)
        try:
            f=self.fields(z)
        except ArithmeticError:
            # Simple fixed length penalty, used only for rejected trial clocks.
            return np.full((4*n,),1000.+np.linalg.norm(z))
        return np.concatenate((f['E'].ravel(),(6*np.maximum(self.s0**2-f['s2'],0)).ravel(),
                (4*np.maximum(self.rho**2*f['eig']**2-f['s2'],0)).ravel(),
                (4*np.maximum(2*f['w']-self.rmax**2,0)).ravel()))

    def jac(self,z):
        f=self.fields(z)
        p,v,pp=f['p'],f['v'],f['pp']
        trace=(f['a11']+f['a22'])/2
        dif=(f['a11']-f['a22'])/2
        dn=np.hypot(dif,f['a12'])
        sd=np.divide(dif,dn,out=np.zeros_like(dif),where=dn>1e-13)
        sm=np.divide(f['a12'],dn,out=np.zeros_like(dn),where=dn>1e-13)
        rows=[]
        for i in range(self.shape[0]):
            qa=[b[:,i,None] for b in self.q]
            for j in range(self.shape[1]):
                ab=[v0[:,j][None,:] for v0 in self.a]
                L=z[-3]
                w,wt,wu=qa[0]*ab[0],qa[1]*ab[0]/L,qa[0]*ab[1]
                A=-qa[2]*ab[0]/L**2
                B=-(qa[1]*ab[1]/L-v*wu/p)/p
                C=-qa[0]*ab[2]/p**2-v*wt/p
                ds=2*(w-f['wt']*wt-f['wu']*wu/p**2)
                dE=f['a22']*A+f['a11']*C-2*f['a12']*B+pp/p*ds
                dspec=np.sign(trace)*(A+C)/2+sd*(A-C)/2+sm*B
                rows.append(np.concatenate((dE.ravel(),(-6*ds*(f['s2']<self.s0**2)).ravel(),
                    (4*(2*self.rho**2*f['eig']*dspec-ds)*(self.rho**2*f['eig']**2>f['s2'])).ravel(),
                    (8*w*(2*f['w']>self.rmax**2)).ravel())))
        # These few columns differentiate the same complete new end data, metric
        # profile, physical length and disk scale. No new donor solve is used.
        for i in range(self.nc,len(z)):
            dq=np.zeros_like(z);dq[i]=2.e-6*max(1.,abs(z[i]))
            rows.append((self.sq_residual(z+dq)-self.sq_residual(z-dq))/(2*dq[i]))
        return np.column_stack(rows)

    def review(self,z):
        f=self.fields(z)
        E=f['E'];idx=np.unravel_index(np.argmax(abs(E)),E.shape)
        mask=f['s2']>0
        kmax=np.max(f['eig'][mask]/np.sqrt(f['s2'][mask])) if np.any(mask) else None
        return dict(Emax=np.max(abs(E)),Erms=np.sqrt(np.mean(E**2)),Eworst=[self.x[idx[0]],self.u[idx[1]]],
                    s2min=np.min(f['s2']),nonpositive_support_values=np.sum(~mask),
                    curvature_if_defined=kmax,curvature_squared_slack=np.min(f['s2']-self.rho**2*f['eig']**2),
                    support_squared_slack=np.min(f['s2']-self.s0**2),
                    radius_squared_slack=np.min(self.rmax**2-2*f['w']),pmin=np.min(f['p']),
                    max_radius=np.sqrt(max(0.,2*np.max(f['w']))),
                    mean_E_absmax=np.max(abs(np.mean(E,axis=1))),
                    inlet_and_outlet_E=[np.max(abs(E[j])) for j in [0,-1]])


def correction(x, width, sign, jets, k, L):
    # sign=+1 at the shoulder, -1 at the polar rim. jets are physical
    # t-derivatives, so the powers of the signed physical strip width matter.
    u=x/width if sign==1 else (1-x)/width
    inside=(u>=-1e-14)&(u<1.)
    q=np.zeros((len(x),)+jets[0].shape)
    width_t=width*L*sign
    for j in range(3):
        a=HERM[j](np.clip(u[inside],0.,1.),nu=k)*width_t**(j-k)
        q[inside]+=a[:,None,None]*jets[j]
    return q


def world_forms(x,t,u,tt,tu,uu,p):
    p=np.asarray(p).reshape(-1,1)
    cross=np.cross(u,t)
    area=np.linalg.norm(cross,axis=-1)
    n=cross/np.maximum(area[:,:,None],1e-40)
    g1,g2,g3=dot(t,t),dot(t,u),dot(u,u)
    det=area**2
    ok=det>1e-14
    II1,II2,II3=-dot(n,tt),-dot(n,tu),-dot(n,uu)
    trace=np.divide(g3*II1-2*g2*II2+g1*II3,det,out=np.zeros_like(det),where=ok)
    kd=np.divide(II1*II3-II2**2,det,out=np.zeros_like(det),where=ok)
    kp=np.abs(trace/2)+np.sqrt(np.maximum(0.,(trace/2)**2-kd))
    tg=g1-1;ug=g3/p**2-1;mix=g2/p
    err=np.abs((tg+ug)/2)+np.hypot((tg-ug)/2,mix)
    ps=dot(x,n)
    ha=np.max(g1,axis=1);la=np.min(g1,axis=1)
    hb=np.max(g3,axis=1);lb=np.min(g3,axis=1)
    phase=max(np.max((ha-la)/np.maximum(ha+la,1e-40)),np.max((hb-lb)/np.maximum(hb+lb,1e-40)))
    return dict(min_area=area.min(),degenerate_parameter_points=int(np.sum(~ok)),
                max_abs_principal_regular=kp[ok].max() if np.any(ok) else None,
                minimum_actual_origin_support=ps.min(),maximum_actual_radius=np.sqrt(np.max(dot(x,x))),
                target_metric_max_relative=err.max(),target_metric_rms_relative=np.sqrt(np.mean(err**2)),
                all_phase_common_necessary_diagonal_samples=phase),dict(first=np.stack((g1,g2,g3)),second=np.stack((II1,II2,II3)))



def shifted_angular(a, shift, order):
    """All derivatives of one real angular trigonometric interpolant."""
    k=np.fft.rfftfreq(a.shape[1])*a.shape[1]
    fac=np.exp(1j*k*shift)*(1j*k)**order
    if a.shape[1]%2==0:
        fac[-1]=(k[-1]**order)*np.cos(k[-1]*shift+order*np.pi/2)
    return np.fft.irfft(np.fft.rfft(a,axis=1)*fac.reshape(1,-1,1),n=a.shape[1],axis=1)


def interior_position_read(D,cfg,z,x,u,X,T,TT):
    # A single periodic C2 annular polynomial position on each reported mesh:
    # angular trigonometric interpolation of the value/first/second t jets
    # at each row, followed by quintic Hermite interpolation in physical t.
    # The unarchived true continuous endpoint fields still have data errors.
    L=z[-3];width=L*np.diff(x)
    raw=(X,T,TT)
    spanjet=[a[sl]*width[:,None,None]**k for sl in (slice(None,-1),slice(1,None))
             for k,a in enumerate(raw)]
    reads=[]
    for lam in (.21132486540518713,.5,.7886751345948129):
        tt=[sum(float(HERM[j](lam,nu=i))*spanjet[j] for j in range(6))/width[:,None,None]**i
            for i in range(3)]
        shift=2*np.pi*.37/len(u)
        jets=[shifted_angular(tt[it],shift,iu) for it,iu in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        loc=x[:-1]+lam*np.diff(x)
        c=Chart(D,loc,u[:1],cfg)
        p=c.fields(z)['p']
        report,_=world_forms(*jets,p)
        reads.append(dict(span_fraction=lam,material_angle_offset=shift,world=report))
    return dict(radial_spans=len(width),angular_samples=len(u),
                definition='One tensor-product C2 annular position with all derivatives from its analytic interpolant; the arrays X,Xt,Xtt and material_t/u fully reproduce it.',
                independently_shifted_interior_reads=reads)

def z_rotation(A):
    # One permitted origin-preserving yaw for the entire disk. All donor
    # quantities on every ring use this same rotation, including the pole.
    angle=np.arctan2(A[1,0]-A[0,1],A[0,0]+A[1,1])
    return Rotation.from_rotvec([0,0,angle]).as_matrix(),float(angle)


def develop(D,z,cfg,nr,nu,path):
    x=np.linspace(0.,1.,nr);u=np.arange(nu)*2*np.pi/nu
    grid=Chart(D,x,u,cfg);f=grid.fields(z)
    fm=Chart(D,.5*(x[1:]+x[:-1]),u,cfg).fields(z)
    L,P,h=z[-3:]
    meta=dict(scalar=grid.review(z))
    prefix=path/'whole-scalar-and-metric-fields.npz'
    meta['scalar_state']=archive(prefix,controls=z,unit_meridian=x,u=u,**f)
    Y=fft_eval(D.left,u)
    R=fft_eval(D.right(P,h),u)
    left_f=fullframe(Y[:,1],Y[:,2])
    right_f=fullframe(R[:,1],R[:,2])
    orient=[np.min(dot(a[:,0],frame[:,:,2])) for a,frame in ((Y,left_f),(R,right_f))]
    meta['actual_clamp_support_minima']=orient
    scalar_jet_diff=[]
    for frame, y, j in ((left_f,Y,0),(right_f,R,-1)):
        xx,xt,xu,xtt,xtu,xuu=np.moveaxis(y,1,0)
        direct=(.5*dot(xx,xx),dot(xx,xt),dot(xx,xu),dot(xt,xt)+dot(xx,xtt),
                dot(xt,xu)+dot(xx,xtu),dot(xu,xu)+dot(xx,xuu))
        scalar_jet_diff.append([np.max(abs(f[key][j]-val)) for key,val in
                                zip(('w','wt','wu','wtt','wtu','wuu'),direct)])
    meta['clamped_scalar_trace_vs_independent_sixjet']=scalar_jet_diff
    ms=min(np.min(f['s2']),np.min(fm['s2']))
    meta['node_and_midpoint_minimum_s2']=ms
    if ms<=0 or min(orient)<=0:
        meta['status']='scalar fields saved; a real positive-support development was unavailable on at least one tested label'
        return meta
    s=np.sqrt(f['s2']);sm=np.sqrt(fm['s2'])
    F=np.empty((len(x),len(u),3,3));F[0]=left_f
    step=L*np.diff(x)
    rotvec=np.stack((-fm['a12']/sm,fm['a11']/sm,np.zeros_like(sm)),axis=-1)
    mats=Rotation.from_rotvec((rotvec*step[:,None,None]).reshape(-1,3)).as_matrix().reshape(len(step),len(u),3,3)
    for i,A in enumerate(mats):
        F[i+1]=F[i]@A
    Uvec=np.stack((f['wt'],f['wu']/f['p'],s),axis=-1)
    X=np.einsum('...ij,...j->...i',F,Uvec)
    T=F[:,:,:,0].copy()
    TT=-f['a11'][:,:,None]*F[:,:,:,2]/s[:,:,None]
    Qs=F[-1]@right_f.transpose(0,2,1)
    Q,angle=z_rotation(np.mean(Qs,axis=0))
    target_right=R@Q.T
    d0=[Y[:,a]-b[0] for a,b in zip([0,1,3],(X,T,TT))]
    d1=[target_right[:,a]-b[-1] for a,b in zip([0,1,3],(X,T,TT))]
    meta['unrepaired_meridional_end_mismatch']=dict(left=[normmax(q) for q in d0],
        right_one_yaw=[normmax(q) for q in d1],right_yaw=angle,
        max_frame_to_single_yaw=np.linalg.norm(Qs-Q,axis=(-2,-1)).max(),
        position_meridian_vs_differenced=np.max(np.linalg.norm(np.gradient(X,L*x,axis=0,edge_order=2)-T,axis=-1)))
    # This is an actual C2 two-jet material interpolation, available even when
    # a large residual renders small-error parallel-frame estimates useless.
    # The three scalar equations of the corrected world position are re-read.
    for i,a in enumerate((X,T,TT)):
        a+=correction(x,cfg['repair_width'],1,d0,i,L)+correction(x,cfg['repair_width'],-1,d1,i,L)
    Xu=grid_deriv(X,1);Xtu=grid_deriv(T,1);Xuu=grid_deriv(X,2)
    physical,forms=world_forms(X,T,Xu,TT,Xtu,Xuu,f['p'])
    donor_at_right=target_right
    er=np.array([[normmax(v[0]-Y[:,j]),normmax(v[-1]-donor_at_right[:,j])]
                 for j,v in enumerate((X,T,Xu,TT,Xtu,Xuu))])
    # The normalized disk is archived only once by its original calculation.
    # Restoring it here applies a single scale, world height and global yaw.
    d=D.disk;a=P/D.pend
    disk=(a*d['position']+np.array([0.,0.,h]))@Q.T
    dn=(-d['frame'][:,:,:,2])@Q.T
    shoulder=D.retained[:,:,0];sn=-D.retained[:,:,7]
    capcurv=np.max(d['c']*(1+np.exp(-d['w']))/a)
    left_time=D.t0
    y=np.moveaxis(D.retained[:,:,:6],2,0)
    shoulder_forms,_=world_forms(*y,(1+D.shoulder_time**4/64))
    # The true vertical cylindrical waist is filled at the same horizontal
    # labels between z=-.01 and +.01; the radius is maximal at its two ends.
    retain=dict(whole_positive_disk_radius=np.sqrt(dot(disk,disk)).max(),
        whole_positive_disk_support=dot(disk,dn).min(),exact_disk_formula_sample_kappa=capcurv,
        whole_retained_shoulder_radius=np.sqrt(dot(shoulder,shoulder)).max(),
        whole_retained_shoulder_support=dot(shoulder,sn).min(),shoulder_last_time=left_time,
        finite_shoulder_metric_and_curvature=shoulder_forms,
        bridge_upper_z=np.min(X[:,:,2]),disk_upper_z=np.min(disk[:,:,2]))
    physical['twice_largest_sampled_radius_on_retained_pieces_and_bridge']=2*max(physical['maximum_actual_radius'],
                retain['whole_positive_disk_radius'],retain['whole_retained_shoulder_radius'])
    physical['radius_spread_after_world_correction']=np.max(np.abs(dot(X,X)-2*f['w']))
    meta.update(status='registered tensor-product Hermite bridge with true nodal and shifted interior position derivatives',
        explicit_interpolant=interior_position_read(D,cfg,z,x,u,X,T,TT),
        material_metric=physical,retained=retain,endpoint_jet_error=er,
        position_differentiation_error_after_correction=normmax(np.gradient(X,L*x,axis=0,edge_order=2)-T),
        physical_state=archive(path/'registered-world-bridge.npz',X=X,Xt=T,Xu=Xu,Xtt=TT,Xtu=Xtu,Xuu=Xuu,
             material_t=L*x,u=u,target_p=f['p'][:,0],end_errors=er,donor_yaw=Q,controls=z,**forms))
    return meta


def main():
    ap=argparse.ArgumentParser()
    for name in ['config','shoulder','disk','out']:
        ap.add_argument('--'+name,type=Path,required=True)
    opt=ap.parse_args()
    c=json.loads(opt.config.read_bytes())
    opt.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    report=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(opt.config),
        parents={'theta_shoulder':digest(opt.shoulder),'independently_developed_shallow_disk':digest(opt.disk)},
        old_shoulder_steps=0,old_disk_shoots=0,old_radial_graph_fits=0,trial_history=[])
    def save():
        report['science_ns']=time.perf_counter_ns()-start
        (opt.out/'summary.json').write_text(json.dumps(clean(report),separators=(',',':'),allow_nan=False),encoding='utf-8')
    def record(label,detail):
        save();print('RADIUS_DARBOUX_STAGE',label,json.dumps(clean(detail),separators=(',',':'),allow_nan=False),flush=True)
    try:
        D=Donors(opt,c)
        n=c['train_angles'];nheld=c['audit_angles']
        # Half-period is genuinely fixed by the registered two physical ends,
        # while the independent development uses the whole 2pi material circle.
        xt=np.linspace(0,1,c['train_rings'])
        ua=(np.arange(n)+.13)*np.pi/n
        fit=Chart(D,xt,ua,c)
        hx=np.unique(np.r_[0,(np.arange(c['audit_rings']-1)+.47)/(c['audit_rings']-1),1])
        hold=Chart(D,hx,(np.arange(nheld)+.37)*np.pi/nheld,c)
        seed=np.zeros(fit.nc+fit.np+3)
        # Several physical lengths of the same true outlet and same single
        # positive disk are read from the scalar jet. None reruns a donor.
        init=[]
        for L,P,h in c['initial_placements']:
            z=seed.copy();z[-3:]=[L,P,h]
            read=hold.review(z);init.append((max(0.,.09-read['s2min']),read['Erms'],z.copy(),read))
        _,_,z,first=min(init,key=lambda v:(v[0],v[1]))
        report['actual_initial_conditions']=[dict(end_parameters=q[2][-3:],held=q[3]) for q in init]
        report['selected_initial_conditions']=z[-3:].copy()
        report['initial_state']=archive(opt.out/'initial-scalar-coordinates.npz',controls=z)
        record('true_two_end_scalar_jet',report['selected_initial_conditions'])
        lo=np.r_[np.full(fit.nc,-.9),np.full(fit.np,-.12),c['clock_lower']]
        hi=np.r_[np.full(fit.nc,.9),np.full(fit.np,.12),c['clock_upper']]
        # Objective, state and independent held diagnostics are saved each time.
        for stage,neval in enumerate(c['stage_evaluations']):
            func=fit.sq_residual
            b4=func(z)
            direction=np.linspace(-.5,.5,len(z));direction/=np.linalg.norm(direction)
            eps=1.e-6
            je=fit.jac(z)@direction
            fd=(func(z+eps*direction)-func(z-eps*direction))/(2*eps)
            step=least_squares(func,z,jac=fit.jac,bounds=(lo,hi),max_nfev=neval,
                               x_scale='jac',xtol=2e-8,ftol=2e-8,gtol=2e-8)
            cand=step.x
            before,after=hold.review(z),hold.review(cand)
            def score(a):
                return (max(0.,-a['s2min']),max(a['Emax'],
                       12*max(0.,-a['curvature_squared_slack']),12*max(0.,-a['support_squared_slack']),
                       4*max(0.,-a['radius_squared_slack'])))
            accepted=score(after)<score(before)
            row=dict(stage=stage,new_evaluations=step.nfev,status=step.status,
                cost_before=.5*dot(b4,b4),cost_after=step.cost,
                relative_Jacobian_direction_error=np.linalg.norm(fd-je)/max(1e-14,np.linalg.norm(fd)),
                held_before=before,held_after=after,accepted=accepted,
                file=archive(opt.out/f'new-scalar-stage-{stage}.npz',controls=cand,previous=z))
            report['trial_history'].append(row)
            if accepted:z=cand.copy()
            record('held_stage',row)
            # The second fit samples the previous held peaks in both directions,
            # and gives the remaining material meridian independent angular nodes.
            if stage==0:
                extra_x=np.clip(after['Eworst'][0]+np.array([-.01,0,.01]),0,1)
                fit=Chart(D,np.unique(np.r_[xt,(xt[:-1]+xt[1:])/2,extra_x]),
                          np.unique(np.r_[ua,np.mod(after['Eworst'][1]+np.array([-.008,0,.008]),np.pi)]),c)
        report['final_controls']=z
        for nphi,nrad in c['development_levels']:
            name=f'world-{nrad}x{nphi}';path=opt.out/name;path.mkdir(exist_ok=True)
            out=develop(D,z,c,nrad,nphi,path)
            report.setdefault('world_levels',{})[name]=out
            record(name,out)
        report['status']='completed new squared-radius bridge from the independently registered plateau shoulder and the full positive disk'
        report['scope']='Each layout defines its own explicit Fourier by radial quintic C2 bridge. Interpolant derivatives are measured at nodes and shifted interior stations. The two layouts share the same scalar coefficients and differ in the discrete development and resulting finite positions. Spatial C2 equality with the genuine continuous donors, all-time metric, full reach and diameter require separate verification.'
        save();print('RADIUS_DARBOUX_RETURN',json.dumps(clean(report),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as exc:
        report['status']='failed after saved stages';report['error']=type(exc).__name__+': '+str(exc)
        save();raise


if __name__=='__main__':
    main()
