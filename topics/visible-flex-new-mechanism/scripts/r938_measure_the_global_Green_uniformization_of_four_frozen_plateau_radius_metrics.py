"""One full-hemisphere Green solve on each returned radius metric h.

The independent plateau, disk and first radius fit are restored without new
time evolution, ray development or parameter fitting. Pole singularity is
subtracted analytically; all actual spatial readings use a single regular map.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, CubicSpline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

import r938_recover_an_actual_closed_material_sphere_from_the_squared_radius_on_the_plateau_shoulder_and_shallow_disk as base


def coeff(x,axis):
    c=np.fft.rfft(x,axis=axis,norm='forward')
    ax=[slice(None)]*x.ndim
    ax[axis]=slice(1,-1 if x.shape[axis]%2==0 else None)
    c[tuple(ax)]*=2
    return c


def feval(c,k,u,j):
    return np.real(c @ ((1j*k[:,None])**j*np.exp(1j*k[:,None]*u)))


def pspline(x,allj):
    # allj: knot, physical (value, first t, second t), optional coefficient.
    h=np.diff(x).reshape((-1,)+(1,)*(allj.ndim-2))
    l=allj[:-1];r=allj[1:]
    b=np.stack([l[:,0],l[:,0]+h*l[:,1]/5,l[:,0]+2*h*l[:,1]/5+h*h*l[:,2]/20,
                r[:,0]-2*h*r[:,1]/5+h*h*r[:,2]/20,r[:,0]-h*r[:,1]/5,r[:,0]])
    return BPoly(b,x,extrapolate=False)


class Retained:
    def __init__(self,t,xyz,xt,xtt,p,v,pp,period,polar_height=None):
        raw=np.stack([base.dot(xyz,xyz)/2,base.dot(xyz,xt),base.dot(xt,xt)+base.dot(xyz,xtt)],axis=1)
        fourier=coeff(raw,2)
        self.pole_correction={}
        if polar_height is not None:
            # Define one smooth-pole scalar interpolant from the independent
            # disk. At the central point only the trace and traceless quadratic
            # parts are Cartesian two-jets. Record every discarded coefficient.
            original=fourier[-1].copy()
            fourier[-1,0:2]=0.
            fourier[-1,0,0]=polar_height**2/2
            mask=np.arange(fourier.shape[2]);fourier[-1,2,(mask!=0)&(mask!=2)]=0.
            self.pole_correction['scalar_absolute_l1_by_jet']=np.sum(abs(original-fourier[-1]),axis=1)
            p,v,pp=p.copy(),v.copy(),pp.copy()
            self.pole_correction['warping_jet_change']=[-p[-1],-1-v[-1],-pp[-1]]
            p[-1],v[-1],pp[-1]=0.,-1.,0.
        self.s=pspline(t,fourier);self.p=pspline(t,np.stack([p,v,pp],axis=1))
        self.k=2*np.pi/period*np.arange(raw.shape[2]//2+1)
        self.ends=t[[0,-1]]

    def eval(self,t,u):
        t=np.clip(t,*self.ends)
        w=[feval(self.s(t,nu=i),self.k,u,j) for i,j in base_orders]
        return w,[self.p(t,nu=i)[:,None] for i in range(3)]


base_orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
names=('w','wt','wu','wtt','wtu','wuu','p','v','pp')


class RetainedPosition:
    """One archived finite world position, with physical t and angular derivatives."""
    def __init__(self,t,x,xt,xtt,period):
        self.ends=t[[0,-1]]
        field=np.stack([x,xt,xtt],axis=1)
        self.s=pspline(t,coeff(field,2));self.k=2*np.pi/period*np.arange(x.shape[1]//2+1)

    def eval(self,t,u):
        t=np.clip(t,*self.ends)
        base_phase=np.exp(1j*self.k[:,None]*u)
        return np.stack([np.real(np.einsum('akd,ku->aud',self.s(t,nu=i),
                          (1j*self.k[:,None])**j*base_phase,optimize=True)) for i,j in base_orders])


class Complete:
    def __init__(self,D,z,cfg):
        self.D,self.z,self.cfg=D,z,cfg
        L,P,h=z[-3:];self.L,self.P=L,P
        a=P/D.pend;d=D.disk
        y=D.retained;st=D.shoulder_time
        self.cyl=.01
        self.tl=self.cyl+st[-1];self.tr=self.tl+L
        self.shoulder=Retained(st+self.cyl,y[:,:,0],y[:,:,1],y[:,:,3],
            1+st**4/64,st**3/16,3*st**2/16,np.pi)
        # World positions are anti-periodic in horizontal coordinates on the
        # half shoulder; use its full circle for physical seam reflection.
        xx=np.concatenate((y,y*np.array([-1.,-1.,1.])),axis=1)
        self.shoulder_world=RetainedPosition(st+self.cyl,xx[:,:,0],xx[:,:,1],xx[:,:,3],2*np.pi)
        self.waist_world=xx[0,:,0].copy();self.waist_world[:,2]=0.
        self.waist=coeff(.5*base.dot(y[0,:,0,:2],y[0,:,0,:2]),0)[None,:]
        self.kw=2*np.arange(self.waist.shape[1])
        ii=d['spatial_ring_indices'][::-1]
        travel=d['travel'][ii];self.total=self.tr+a*travel[0]
        cap_t=self.tr+a*(travel[0]-travel)
        X=a*d['position'][::-1]+[0.,0.,h];T=d['frame'][::-1,:,:,1];N=d['frame'][::-1,:,:,2]
        pp=-d['c']**2*(-np.expm1(-2*d['w'][ii]))*d['p'][ii]/a
        self.disk=Retained(cap_t,X,T,d['n'][ii,:,None]*N/a,
                           a*d['p'][ii],d['v'][ii],pp,2*np.pi,polar_height=h)
        self.disk_world=RetainedPosition(cap_t,X,T,d['n'][ii,:,None]*N/a,2*np.pi)
        self.right=D.right(P,h)
        self.rleft=1-self.tl/self.total;self.rright=1-self.tr/self.total

    def material(self,r,u):
        r=np.asarray(r);u=np.asarray(u);t=self.total*(1-r)
        n=len(t);m=len(u)
        vals={k:np.empty((n,m if i<6 else 1)) for i,k in enumerate(names)}
        group=np.where(t<self.cyl,0,np.where(t<=self.tl,1,np.where(t<self.tr,2,3)))
        for g in np.unique(group):
            rows=np.flatnonzero(group==g);t0=t[rows]
            if g==0:
                zz=t0[:,None]+0*u;ww=[feval(self.waist,self.kw,u,j) for j in range(3)]
                raw=[ww[0]+zz**2/2,zz,0*zz+ww[1],1+0*zz,0*zz,0*zz+ww[2]]
                pp=[np.ones((len(t0),1)),np.zeros((len(t0),1)),np.zeros((len(t0),1))]
            elif g==2:
                old=base.Chart(self.D,(t0-self.tl)/self.L,u,self.cfg).fields(self.z)
                raw=[old[k] for k in names[:6]];pp=[old[k] for k in names[6:]]
            else:
                raw,pp=(self.shoulder if g==1 else self.disk).eval(t0,u)
            for key,a in zip(names,raw+pp,strict=True):vals[key][rows]=a
        return vals


def metric(f,total):
    w,wt,wu,p=(f[k] for k in ('w','wt','wu','p'))
    R2=2*w
    if R2.min()<=0:raise ValueError('Nonpositive squared world radius')
    rt=wt/np.sqrt(R2);ru=wu/np.sqrt(R2)
    delta=1-rt**2-(ru/p)**2
    if delta.min()<=0:raise ValueError('Indefinite complete angular-direction metric: minimum determinant factor '+str(delta.min()))
    # Coordinates are r=(total-t)/total, increasing from pole toward waist, u.
    a=total**2*(1-rt**2);b=total*rt*ru;c=p**2-ru**2
    det=total*p*np.sqrt(delta)
    return (c/det,-b/det,a/det),det/R2,R2*delta


def node_ids(i,j,nu):
    return np.where(i==0,0,1+(i-1)*nu+np.mod(j,nu)).astype(int)


def green_solve(mat,nr,nu):
    # The free and retained material coordinates agree exactly at every union
    # knot. Central polar cell has a single vertex for all angular sectors.
    r=np.unique(np.r_[np.linspace(0,1,nr+1),mat.rright,mat.rleft,1-mat.cyl/mat.total])
    r=r[np.r_[True,np.diff(r)>2e-12]]
    dr=np.diff(r);nt=len(dr);du=2*np.pi/nu
    i,j=np.meshgrid(np.arange(nt),np.arange(nu),indexing='ij')
    ids=np.stack([node_ids(i,j,nu),node_ids(i,j+1,nu),node_ids(i+1,j,nu),node_ids(i+1,j+1,nu)],axis=-1)
    nall=1+nt*nu
    local=np.zeros((nt,nu,4,4));force=np.zeros((nt,nu,4))
    min_s=np.inf;area=0.;gauss=0.
    xi,weights=np.polynomial.legendre.leggauss(2);xi=(xi+1)/2;weights=weights/2
    for z,wz in zip(xi,weights,strict=True):
        rv=r[:-1]+z*dr
        for eta,we in zip(xi,weights,strict=True):
            u=(np.arange(nu)+eta)*du
            f=mat.material(rv,u); (A,B,C),vol,s2=metric(f,mat.total)
            p,v,pp=f['p'],f['v'],f['pp']
            a11=1-f['wtt'];a12=-(f['wtu']-v*f['wu']/p)/p
            a22=1-f['wuu']/p**2-v*f['wt']/p
            E=a11*a22-a12**2+(pp/p)*s2
            Kh=1-(2*f['w']/s2)**2*E
            dvol=wz*we*dr[:,None]*du*vol
            area+=np.sum(dvol);gauss+=np.sum(Kh*dvol)
            min_s=min(min_s,s2.min())
            vr=np.array([-(1-eta),-eta,1-eta,eta])[None,None,:]/dr[:,None,None]
            vu=np.array([-(1-z),1-z,-z,z])[None,None,:]/du
            measure=wz*we*dr[:,None,None]*du
            local+=measure[...,None]*(A[:,:,None,None]*vr[...,None]*vr[...,None,:]
                +B[:,:,None,None]*(vr[...,None]*vu[...,None,:]+vu[...,None]*vr[...,None,:])
                +C[:,:,None,None]*vu[...,None]*vu[...,None,:])
            # In polar coordinates the flat reference energy tensor is
            # diag(r,1/r). Its log r energy pairs exactly to -2pi v(pole).
            force-=measure*((A/rv[:,None]-1)[:,:,None]*vr+(B/rv[:,None])[:,:,None]*vu)
    ii=np.broadcast_to(ids[...,None],local.shape);jj=np.broadcast_to(ids[...,None,:],local.shape)
    K=coo_matrix((local.ravel(),(ii.ravel(),jj.ravel())),shape=(nall,nall)).tocsr()
    rhs=np.zeros(nall);np.add.at(rhs,ids.ravel(),force.ravel())
    last=1+(nt-1)*nu;m=K[:last,:last]
    reg=np.r_[spsolve(m,rhs[:last]),np.zeros(nu)]
    g=np.vstack((np.full(nu,reg[0]),reg[1:].reshape(nt,nu)))
    err=m@reg[:last]-rhs[:last]
    return r,g,dict(new_Dirichlet_systems=1,unknowns=last,
        Galerkin_relative_residual=np.linalg.norm(err)/max(np.linalg.norm(rhs[:last]),1e-30),
        minimum_s2_quadrature=min_s,hemisphere_h_area=area,hemisphere_intrinsic_curvature_integral=gauss,
        gauss_bonnet_difference=gauss-2*np.pi,pole_regular_part=reg[0],max_regular_part=np.max(abs(g)))


def trig_spline(x,values,left,right):
    c=coeff(values,1);k=np.arange(c.shape[1])
    l=coeff(np.broadcast_to(left,(values.shape[1],)),0)
    rr=coeff(np.broadcast_to(right[1],(values.shape[1],)),0)
    sp=CubicSpline(x,c,axis=0,bc_type=((1,l),(right[0],rr)))
    def eval(r,u):
        return [feval(sp(r,nu=i),k,u,j) for i,j in base_orders]
    return eval


def scalar_jets(v,axis=None):
    out=[np.asarray(v)]+[np.zeros_like(v) for _ in range(5)]
    if axis is not None:out[1+axis]=np.ones_like(v)
    return np.array(out)


def product(a,b):
    return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])


def unary(a,f,d,dd):
    x=a[0];b=d(x);c=dd(x)
    return np.array([f(x),b*a[1],b*a[2],b*a[3]+c*a[1]**2,b*a[4]+c*a[1]*a[2],b*a[5]+c*a[2]**2])


def ang_metric(f,total,r,G):
    (A,B,C),volume,s2=metric(f,total)
    H=np.log(r[:,None])+G[0];hr=1/r[:,None]+G[1];hu=G[2]
    vr=A*hr+B*hu;vt=-(B*hr+C*hu)
    a=r[:,None]*np.exp(G[0]);sech2=(2*a/(1+a**2))**2
    factor=sech2*(hr*vr-hu*vt)/volume
    return factor,vr,vt,hr,H,s2


def raw_world(mat,r,u,hfun,psifun):
    f=mat.material(r,u)
    G=hfun(r,u);psi=psifun(r,u)
    z=np.broadcast_to(r[:,None],G[0].shape)
    v=np.broadcast_to(u[None,:],z.shape)
    A=product(scalar_jets(z,0),unary(G,np.exp,np.exp,np.exp))
    Z=product(A,A);one=scalar_jets(np.ones_like(z))
    inv=unary(one+Z,lambda a:1/a,lambda a:-1/a**2,lambda a:2/a**3)
    az=scalar_jets(v,1)+psi
    hor=product(2*A,inv);lat=product(one-Z,inv)
    omega=np.stack((product(hor,unary(az,np.cos,lambda a:-np.sin(a),lambda a:-np.cos(a))),
                    product(hor,unary(az,np.sin,np.cos,lambda a:-np.sin(a))),lat),axis=-1)
    T=mat.total
    wj=2*np.array([f['w'],-T*f['wt'],f['wu'],T*T*f['wtt'],-T*f['wtu'],f['wuu']])
    R=unary(wj,np.sqrt,lambda a:.5/np.sqrt(a),lambda a:-.25/a**1.5)
    world=product(R[:,:,:,None],omega)
    for i,scale in ((1,-1/T),(3,1/T**2),(4,-1/T)):world[i]*=scale
    return world,omega,f,G,psi



def conjugate(mat,r,reg,nu):
    u=np.arange(nu)*2*np.pi/nu
    # On the material center G_r=0 by horizontal half-turn. Across the flat
    # mirrored waist H is odd in signed distance, so G_rr=1 at r=1.
    Hfun=trig_spline(r,reg,0.,(2,1.))
    r0=r[1:];g=Hfun(r0,u);f=mat.material(r0,u)
    fac,phiu,_,_,_,_=ang_metric(f,mat.total,r0,g)
    flux=phiu.mean(axis=1)
    if np.any(abs(flux)<1e-7):raise ValueError('Vanishing ring flux in recovered conjugate')
    target=phiu/flux[:,None]-1.
    k=np.fft.rfftfreq(nu)*nu;spec=np.fft.rfft(target,axis=1)/nu
    out=np.zeros_like(spec);out[:,1:]=spec[:,1:]/(1j*k[None,1:])
    # The real Nyquist primitive is a sine vanishing at the nodes. Its actual
    # coefficient and the resulting conjugacy error are reported independently.
    psi=np.fft.irfft(out*nu,n=nu,axis=1)
    psi-=psi[:,:1]
    psi=np.vstack((np.zeros(nu),psi))
    # Odd H and even longitude across the reflected waist; the horizontal
    # half turn at the pole leaves a regular angular direction to second order.
    Pfun=trig_spline(r,psi,0.,(1,0.))
    return Hfun,Pfun,psi,dict(min_spherical_factor=fac.min(),max_spherical_factor=fac.max(),
              flux_over_2pi_range=[flux.min(),flux.max()],max_abs_flux_error=np.max(abs(flux-1)),
              omitted_nyquist_phase_derivative=np.max(abs(spec[:,-1])))


def summary(fields):
    return {k:v for k,v in fields.items() if np.ndim(v)==0 or isinstance(v,(list,dict))}


def boundaries(mat,Hfun,Pfun,ne):
    u=np.arange(ne)*2*np.pi/ne
    r=np.array([mat.rleft,mat.rright]);world,*_=raw_world(mat,r,u,Hfun,Pfun)
    actual=[base.fft_eval(mat.D.left,u),base.fft_eval(mat.right,u)]
    out=[]
    for edge,src in enumerate(actual):
        out.append([src[:,j]-world[j,edge] for j in [0,1,3]])
    return out,dict(world_fixed_pose_twojet_max=[[base.normmax(a) for a in edges] for edges in out],
                    single_pose='true archived axis and its zero material meridian, identity rotation for both donors')


def seam_read(mat,x,u,W,hfun,pfun,width):
    # Continue the actual difference from inside each retained physical donor
    # using the C2 three-reflection extension, then cut it off on the bridge.
    # No angular re-interpolation of a sampled mismatch is needed.
    from math import comb
    out=W.copy()
    for sign,edge,donor in ((1,mat.tl,mat.shoulder_world),(-1,mat.tr,mat.disk_world)):
        width_t=min(width*mat.L,.32*np.diff(donor.ends)[0])
        offset=mat.L*(x if sign==1 else 1-x)
        ids=np.flatnonzero((offset>=-1e-12)&(offset<width_t))
        if not len(ids):continue
        y=np.clip(offset[ids]/width_t,0,1)
        ext=np.zeros_like(W[:,ids])
        for m,weight in ((1,6.),(2,-8.),(3,3.)):
            sample_t=edge-sign*m*offset[ids]
            ref=donor.eval(sample_t,u)
            raw,*_=raw_world(mat,1-sample_t/mat.total,u,hfun,pfun)
            for k,(it,_) in enumerate(base_orders):
                ext[k]+=weight*(-m)**it*(ref[k]-raw[k])
        for k,(it,iu) in enumerate(base_orders):
            for j in range(it+1):
                cutoff=base.HERM[0](y,nu=it-j)*(sign/width_t)**(it-j)
                out[k,ids]+=comb(it,j)*cutoff[:,None,None]*ext[base_orders.index((j,iu))]
    return out


def physical(mat,rmesh,reg,nu,opt,out):
    Hfun,Pfun,psi,chart=conjugate(mat,rmesh,reg,nu)
    # This deliberately differs from the quadrature mesh used to get the
    # Green field. The full real position and the q prediction are read
    # independently; the latter is not applied to the former by assumption.
    u=(np.arange(nu)+.287)*2*np.pi/nu
    du=2*np.pi/nu
    r=np.sort(np.r_[rmesh[1:],rmesh[:-1]+.418*np.diff(rmesh)])
    W,omega,f,G,psiJ=raw_world(mat,r,u,Hfun,Pfun)
    fac,Fu,Fr,Hr,H,s2=ang_metric(f,mat.total,r,G)
    if fac.min()<=0:raise ValueError('Green derivative vanished at an observed regular label')
    q=.5*np.log(fac)
    Qu=base.grid_deriv(q[:,:,None],1)[:,:,0]
    Qr=np.gradient(q,r,axis=0,edge_order=2)
    (A,B,C),vol,_=metric(f,mat.total)
    qnorm=np.sqrt(np.maximum(0.,(A*Qr**2+2*B*Qr*Qu+C*Qu**2)/vol))
    det=Hr*(1+psiJ[2])-G[2]*psiJ[1]
    actual,forms=base.world_forms(*W,f['p'])
    # Use a weighted error for the Cauchy--Riemann covector, also valid
    # near the pole where its unweighted radial component is coordinate-large.
    er=psiJ[1]-Fr;eu=1+psiJ[2]-Fu
    CR=np.sqrt(np.maximum(0.,(A*er**2+2*B*er*eu+C*eu**2)/vol))
    crrel=CR/np.sqrt(np.maximum(fac,1e-40)) /np.cosh(H)
    epoch=mat.total*(1-r)
    groups=(('waist',epoch<=mat.cyl),('shoulder',(epoch>mat.cyl)&(epoch<mat.tl)),
            ('bridge',(epoch>=mat.tl)&(epoch<=mat.tr)),('disk',epoch>mat.tr))
    pieces={}
    for name,msk in groups:
        if np.any(msk):
            j=np.unravel_index(np.argmax(abs(q[msk])),q[msk].shape)
            loc=np.flatnonzero(msk)[j[0]]
            subW=W[:,msk]
            met,_=base.world_forms(*subW,f['p'][msk])
            pieces[name]=dict(log_scale_range=[q[msk].min(),q[msk].max()],
                    maximum_q_gradient_sample=qnorm[msk].max(),
                    q_worst_physical_t_u=[epoch[loc],u[j[1]]],actual=met)
    near_pole_Q=np.exp(2*reg[0,0])*(2*mat.z[-1]/mat.total)**2
    cscale=2*mat.z[-1]*np.exp(reg[0,0])/mat.total
    # Polar horizontal Cartesian two-jet is regular by the imposed G_r and
    # psi_r at zero. The positive disk has only harmonics 0,2 in R_tt here.
    ff=mat.material(np.array([0.]),np.array([0.,np.pi/4,np.pi/2]))
    dcurv=(4*mat.z[-1]*np.exp(2*reg[0,0])/mat.total**2-ff['wtt'][0]/mat.z[-1])/cscale**2
    cross=dcurv[1]-(dcurv[0]+dcurv[2])/2
    kp=np.linalg.eigvalsh([[dcurv[0],cross],[cross,dcurv[2]]])
    ne=max(512,nu)
    _,seam=boundaries(mat,Hfun,Pfun,ne)
    xx=np.unique(np.r_[np.linspace(0,1,opt['world_bridge_rings']),
                      (epoch[(epoch>mat.tl)&(epoch<mat.tr)]-mat.tl)/mat.L])
    rr=1-(mat.tl+xx*mat.L)/mat.total
    WW,_,bf,_,_=raw_world(mat,rr,u,Hfun,Pfun)
    WW=seam_read(mat,xx,u,WW,Hfun,Pfun,opt['repair_width'])
    fixed,fixedforms=base.world_forms(*WW,bf['p'])
    ends=[base.fft_eval(mat.D.left,u),base.fft_eval(mat.right,u)]
    seam['sixjet_after_interpolation']=[[base.normmax(WW[j,i]-ends[k][:,j]) for k,i in enumerate([0,-1])]
                                        for j in range(6)]
    kept={}
    for name,donor,mask in (('shoulder',mat.shoulder_world,(epoch>=mat.cyl)&(epoch<=mat.tl)),
                            ('disk',mat.disk_world,epoch>=mat.tr)):
        if np.any(mask):
            kept[name],_=base.world_forms(*donor.eval(epoch[mask],u),f['p'][mask])
    xv=base.fft_eval(mat.waist_world,u);xv[:,2]=mat.cyl
    tv=np.zeros_like(xv);tv[:,2]=1.
    wj=[xv,tv,base.fft_eval(mat.waist_world,u,1),0*tv,0*tv,base.fft_eval(mat.waist_world,u,2)]
    kept['waist_outer_edge'],_=base.world_forms(*[a[None] for a in wj],np.ones(1))
    seam['true_extension_widths']=[min(opt['repair_width']*mat.L,.32*np.diff(d.ends)[0])
                                   for d in (mat.shoulder_world,mat.disk_world)]
    seam['twojet_repair']='6,-8,3 donor-minus-map extension evaluated continuously, quintic C2 cutoff'
    iw=np.unravel_index(np.argmax(abs(q)),q.shape)
    adj_rad=mat.total*(1-r[iw[0]])
    result=dict(conjugate=chart,protected_seams=seam,all_q_range=[q.min(),q.max()],
        raw_metric_error_from_conformal_factor=np.max(abs(fac-1)),
        all_material_max_q_gradient_sample=qnorm.max(),q_max_location=[adj_rad,u[iw[1]]],
        pole_metric_factor=near_pole_Q,pole_cartesian_principal_curvatures=kp,
        minimum_positive_oriented_polar_map_jacobian=np.min(det*r[:,None]),
        green_radial_monotonicity=np.min(Hr*r[:,None]),max_relative_conjugacy_error=crrel.max(),
        sampled_unprotected_actual_world=actual,sampled_protected_physical_bridge=fixed,
        sampled_retained_world_interpolants=kept,pieces=pieces)
    # On the sampled map compare its three actual components to the predicted
    # pullback e^(2q)h rather than assuming the discrete conjugate is exact.
    pg=f['p'];rad=np.sqrt(2*f['w'])
    rt=f['wt']/rad;ru=f['wu']/rad
    target=np.stack((rt**2+fac*(1-rt**2),(1-fac)*rt*ru,ru**2+fac*(pg**2-ru**2)))
    delta=forms['first']-target
    result['phase_projection_discrepancy']=np.max(abs(delta/np.stack([np.ones_like(pg),pg,pg**2])))
    # Save fixed fields and both parts of the linear chart. Real 6-jet
    # archives from this particular seam repair are reproducible from these.
    result['field']=base.archive(out/'complete-radius-metric-Green.npz',r_nodes=rmesh,green_regular_nodes=reg,
         phase_periodic_nodes=psi,theta_nodes=np.arange(nu)*du,read_r=r,read_u=u,q=q,
         q_gradient_sample=qnorm,scalar_s2=s2,unprotected_physical_gram=forms['first'],
         protected_t=mat.tl+xx*mat.L,protected_gram=fixedforms['first'],
         protected_second=fixedforms['second'],controls=mat.z,axis_yaw=0.)
    return result



class Round:
    total=np.pi/2
    rleft=.72
    rright=.24
    cyl=.01

    def material(self,r,u):
        t=self.total*r[:,None];z=np.zeros((len(r),len(u)))
        return dict(w=.5+z,wt=z,wu=z,wtt=z,wtu=z,wuu=z,
                    p=np.sin(t),v=-np.cos(t),pp=-np.sin(t))


def round_control():
    m=Round();r,reg,info=green_solve(m,24,64)
    hfun,pfun,_,conj=conjugate(m,r,reg,64)
    R=r.copy();R[0]=1.
    exact=np.log(np.tan(np.pi*R/4)/R);exact[0]=np.log(np.pi/4)
    pts=r[:-1]+.43*np.diff(r);u=np.arange(64)*2*np.pi/64
    factor,*_=ang_metric(m.material(pts,u),m.total,pts,hfun(pts,u))
    return dict(system=info,conjugate=conj,max_exact_regular_value_error=np.max(abs(reg-exact[:,None])),
                max_exact_factor_error=np.max(abs(factor-1)),max_longitude_error=np.max(abs(pfun(pts,u)[0])))


def parents(o,c):
    named={'prior_config':o.prior_config,'prior_return':o.prior_return,'prior_fields':o.prior_fields,
           'shoulder':o.shoulder,'disk':o.disk}
    for k,path in named.items():
        if base.digest(path)!=c[k+'_sha256']:
            raise ValueError('parent digest mismatch: '+k)
    d=json.loads(o.prior_return.read_bytes());prior=json.loads(o.prior_config.read_bytes())
    if d['source_sha256']!=c['prior_source_sha256'] or d['config_sha256']!=c['prior_config_sha256']:
        raise ValueError('wrong radius calculation')
    arc=d['world_levels']['world-145x512']['scalar_state']
    if arc['sha256']!=base.digest(o.prior_fields) or arc['bytes']!=o.prior_fields.stat().st_size:
        raise ValueError('radius receipt does not identify archived controls')
    with np.load(o.prior_fields) as zz: frozen=zz['controls'].copy()
    if not np.array_equal(frozen,np.asarray(d['final_controls'])):raise ValueError('changed final controls')
    states=[('frozen',frozen,d['world_levels']['world-145x512']['scalar'])]
    for j,pars in enumerate(c['other_existing_placements']):
        match=[a['held'] for a in d['actual_initial_conditions'] if np.array_equal(a['end_parameters'],pars)]
        if len(match)!=1 or min(match[0][k] for k in (
            'support_squared_slack','radius_squared_slack','curvature_squared_slack'))<=0:
            raise ValueError('missing geometry-feasible stored placement '+repr(pars))
        new=np.zeros_like(frozen);new[-3:]=pars
        states.append((f'feasible-{j+1}',new,match[0]))
    return prior,states


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','prior-config','prior-return','prior-fields','shoulder','disk','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    o=ap.parse_args();c=json.loads(o.config.read_bytes())
    o.out.mkdir(parents=True,exist_ok=True)
    t=time.perf_counter_ns()
    rep=dict(status='started',source_sha256=base.digest(Path(__file__)),config_sha256=base.digest(o.config),
             old_shoulder_steps=0,old_disk_developments=0,old_scalar_fits=0,candidates=[])
    def save():
        rep['science_ns']=time.perf_counter_ns()-t
        (o.out/'summary.json').write_text(json.dumps(base.clean(rep),allow_nan=False,separators=(',',':')),encoding='utf-8')
    try:
        old,states=parents(o,c);donors=base.Donors(o,old)
        rep['round_control']=round_control();save()
        for key,z,receipt in states:
            mat=Complete(donors,z,old)
            row=dict(name=key,controls=z,prior_geometry_read=receipt,
                     polar_normalization=mat.disk.pole_correction,levels=[])
            rep['candidates'].append(row);save()
            for nr,nu in c['new_Green_levels']:
                tag=f'{key}-{nr}x{nu}'
                out=o.out/tag;out.mkdir(exist_ok=True)
                level=dict(radial_subdivisions=nr,angular_subdivisions=nu,folder=tag);row['levels'].append(level)
                try:
                    r,reg,info=green_solve(mat,nr,nu)
                    level['system']=info
                    level['existing_green_field']=base.archive(out/'converged-linear-field.npz',r=r,regular_G=reg,
                                                                controls=z,total_material_length=mat.total)
                    save()
                    level['physical']=physical(mat,r,reg,nu,c,out)
                    level['status']='complete finite uniformization and registered two-end correction'
                except (ValueError,ArithmeticError) as ex:
                    level['status']='finite chart or geometry failure'
                    level['error']=type(ex).__name__+': '+str(ex)
                save()
                print('COMPLETE_RADIUS_GREEN_LEVEL',tag,json.dumps(base.clean(level),allow_nan=False,separators=(',',':')),flush=True)
        rep['scope']=('Each stored candidate has one piecewise quintic radius and one metric. The two layouts '
            'independently approximate one singular Green problem with waist zero and pole flux 2pi. '
            'Reported q and its gradient use sampled fields. The Fourier conjugate is tested on the physical map. '
            'The protected bridge enforces stored two-end traces; donor truth, exact all-phase metric, and global reach remain separate.')
        rep['status']='returned all requested systems and their geometry diagnostics'
        if not any('physical' in v for a in rep['candidates'] for v in a['levels']):
            raise ArithmeticError('no complete physical return; all original states and failures saved')
        save();print('COMPLETE_RADIUS_GREEN_RETURN',json.dumps(base.clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as ex:
        rep['status']='failed after saved whole-state checkpoints';rep['error']=type(ex).__name__+': '+str(ex)
        save();raise


if __name__=='__main__':
    main()
