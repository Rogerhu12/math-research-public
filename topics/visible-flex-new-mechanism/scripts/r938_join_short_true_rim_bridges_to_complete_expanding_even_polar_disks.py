"""Develop a complete variable-curvature polar donor and join new physical J12 bridges.

The finite controls come from the previously returned meridian. The polar disk is solved
from its own regular pole, independently of the bridge. Neither the old shoulder nor any
previous shape optimization is integrated again.
"""
import argparse
import json
import time
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.spatial.distance import pdist

import r938_close_all_nonconstant_traces_and_the_mean_Gauss_equations_of_the_true_rim_bridge as old
import r938_shoot_the_true_J12_rim_with_mean_Gauss_and_a_free_spherical_Robin_cap as prior
from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import clean,digest,dump,pose_step,unit

integrals,cut_bump=old.integrals,old.cut_bump

def restore(o,cfg):
    for k,h in cfg['input_sha256'].items():
        if digest(getattr(o,k))!=h:raise ValueError('changed actual input '+k)
    parent=json.loads(o.parent_summary.read_bytes())
    left=json.loads(o.rim_summary.read_bytes())
    if (parent['source_sha256']!=cfg['parent_science_source_sha256'] or
        parent['designs'][0]['field_state']['sha256']!=digest(o.parent_field) or
        not parent['designs'][0]['scalar_root_admitted'] or
        left['registered_Fourier_file']['sha256']!=digest(o.rim) or
        left['registered_sixjet_file']['sha256']!=digest(o.xyz)):
        raise ValueError('different registered material or seventh-generation state')
    with np.load(o.rim,allow_pickle=False) as q:
        r=q['re_one_sided_coefficients'].copy();ts=Fraction(str(q['exact_t']))
        if r.shape!=(3,1025) or not np.array_equal(q['j'],np.arange(1025)):
            raise ValueError('different angle convention')
    with np.load(o.xyz,allow_pickle=False) as q:
        lo,hi=q['lower'].astype(float),q['upper'].astype(float)
        if (str(q['exact_time'])!=str(ts) or (hi<lo).any() or lo.shape!=(256,8,3) or
            not np.array_equal(q['original_material_pi_numerator'],np.arange(256)) or
            int(q['original_material_pi_denominator'])!=256 or
            list(q['quantity_order'])!=['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']):
            raise ValueError('different true physical frame')
    bank=SimpleNamespace(tstar=float(ts),half=(lo+hi)/2,rim=r)
    bank.p0=1+bank.tstar**4/64;bank.v0=bank.tstar**3/16;bank.a0=3*bank.tstar**2/16
    bank.L0=bank.p0*r[0].real;bank.M0=float(bank.p0**2*r[1,0].real)
    with np.load(o.parent_field,allow_pickle=False) as q:
        t,p,m,n=[q[a].copy() for a in ('t','p','m','n')]
        if str(q['absolute_inlet'])!=str(ts) or m.shape!=(len(t),1025) or n.shape!=m.shape:
            raise ValueError('different physical seed')
    # Real mirror sector defines this new donor seed. Complex interior controls are
    # permitted again after interpolation. Record exactly how much of the parent was cut.
    mirror_error=[float(abs(m.real[:,1:]).max()),float(abs(n.imag[:,1:]).max())]
    k=2*np.arange(1,1025);x=(t-t[0])/(t[-1]-t[0])
    B=p[:,None]**2*m[:,1:].imag
    Bx=(t[-1]-t[0])*k*p[:,None]*n[:,1:].real
    seed=CubicHermiteSpline(x,B,Bx,axis=0)
    return bank,seed,dict(initial_time=str(ts),sixjet_max_box_width=float((hi-lo).max()),
        parent_radial_samples=len(t),removed_mirror_complements=mirror_error)

def solve_radial(W,tau,rtol):
    # First regular terms at the origin; the separate quadrature variable is
    # 2c times distance from the material pole.
    eps=1.e-7
    sh,ch=np.sinh(W),np.cosh(W)
    init=[W-sh*eps**2/4+sh*ch*eps**4/64,
          -sh*eps/2+sh*ch*eps**3/16,np.exp(W/2)*(eps-sh*eps**3/24)]
    def rhs(s,Y):
        w,ws,_=Y
        return [ws,-np.sinh(w)-ws/s,np.exp(w/2)]
    def event(s,Y):return Y[0]-tau
    event.direction=-1;event.terminal=True
    sol=solve_ivp(rhs,(eps,2.55),init,method='DOP853',rtol=rtol,atol=rtol*.04,
                  dense_output=True,events=event,max_step=.04)
    if not sol.success or len(sol.t_events[0])!=1:
        raise ArithmeticError('first descending polar level not located')
    s=float(sol.t_events[0][0]);ws=float(sol.y_events[0][0,1])
    return -s*ws,sol,s

def select_disk(V,tau,rtol):
    if not (0<=V<1 and tau>0):raise ValueError('this new experiment selects positive-level expanding donors')
    wanted=2*(1+V);lower=tau+1.e-5
    upper=max(1.,tau+1.)
    for W in [upper,2.,3.,4.,5.,6.,8.,10.,12.]:
        if W<=lower:continue
        b=solve_radial(W,tau,rtol)[0]
        if b>=wanted:break
        lower=W
    else:raise ArithmeticError('no regular shooting bracket in configured window')
    W=brentq(lambda v:solve_radial(v,tau,rtol)[0]-wanted,lower,W,
             xtol=5e-13,rtol=5e-14)
    b,sol,s=solve_radial(W,tau,rtol)
    return SimpleNamespace(W=W,tau=tau,V=V,b=b,sol=sol,s=s,mu=.5*s*s*np.sinh(tau))

class Metric:
    def __init__(self,bank,L,cap,osc):
        self.L=L;V=cap.V;mu=cap.mu
        base=bank.p0+L*(bank.v0+V)/2+L*L*bank.a0/10
        self.P=.5*(base+np.sqrt(base**2+.4*L**2*mu))
        cap.c=cap.s*np.exp(cap.tau/2)/(2*self.P)
        x=Polynomial([0.,1.]);S=3*x*x-2*x**3
        pulse=30*x**2*(1-x)**2
        coeff=(V-bank.v0)/L-.5*(bank.a0-mu/self.P)
        acc=bank.a0*(1-S)-(mu/self.P)*S+coeff*pulse
        # This change is the second derivative of a clamped bump; both integrals
        # vanish and each prescribed endpoint two-jet is preserved.
        acc=acc+osc*(64*x**3*(1-x)**3).deriv(2)
        self.vpol=bank.v0+L*acc.integ();self.ppol=bank.p0+L*self.vpol.integ()
        self.apol=acc
        if max(abs(self.ppol(1)-self.P),abs(self.vpol(1)-V),
               abs(acc(1)+mu/self.P))>1e-10:raise ArithmeticError('metric end jets')
    def read(self,t):
        x=np.asarray(t)/self.L
        return self.ppol(x),self.vpol(x),self.apol(x)

def cap_rings(cap,radial):
    s=np.linspace(0.,cap.s,radial)
    w=np.empty_like(s);ws=np.zeros_like(s);travel=np.zeros_like(s)
    w[0]=cap.W
    w[1:],ws[1:],travel[1:]=cap.sol.sol(s[1:])
    p=s*np.exp(w/2)/(2*cap.c);travel/=2*cap.c
    v=-1.-s*ws/2
    u=np.arange(512)*np.pi/256
    # Inward material t on an upper cap: reverse the mixed component.
    a=cap.sign*cap.c*np.exp(-w[:,None])
    ell=cap.c+a*np.cos(2*u);m=-a*np.sin(2*u);n=cap.c-a*np.cos(2*u)
    return dict(s=s,w=w,ws=ws,p=p,v=v,travel=travel,ell=ell,m=m,n=n,u=u)

def advance(t,m,n,F,X):
    frames=[F.copy()];points=[X.copy()]
    for i,h in enumerate(np.diff(t)):
        spin=np.stack(((n[i+1]+n[i])/2,-(m[i+1]+m[i])/2,np.zeros_like(n[i])),axis=-1)
        F,X=pose_step(F,X,spin,h,1.,1)
        frames.append(F.copy());points.append(X.copy())
    return np.asarray(frames),np.asarray(points)

def circle_check(fr,x,p,v,l,m,ids):
    N=x.shape[1];ff=fr[ids,0].copy();xx=x[ids,0].copy();worst=np.zeros(2)
    for j in range(N):
        k=(j+1)%N
        spin=np.stack((p[ids]*(m[ids,j]+m[ids,k])/2,
             -p[ids]*(l[ids,j]+l[ids,k])/2,-v[ids]),axis=-1)
        ff,xx=pose_step(ff,xx,spin,2*np.pi/N,p[ids,None],0)
        worst=np.maximum(worst,[np.linalg.norm(xx-x[ids,k],axis=-1).max(),
                                np.linalg.norm(ff-fr[ids,k],axis=(-2,-1)).max()])
    return worst

def read_disk(cap,rings,path):
    u=rings['u'];us=np.sin(u);uc=np.cos(u);z=np.zeros_like(u)
    E=np.stack((-us,uc,z),axis=-1)
    T=np.stack((-uc,-us,z),axis=-1)
    F0=np.stack((E,T,np.cross(T,E)),axis=-1)
    F,X=advance(-rings['travel'],rings['m'],rings['n'],F0,np.zeros_like(E))
    outer=-F[:,:,:,2];O=F0[0,:,2]/cap.c
    e=X-O[None,None,:]
    support=(e*outer).sum(axis=-1)
    ids=np.arange(1,len(X))
    cir=circle_check(F,X,rings['p'],rings['v'],rings['ell'],rings['m'],ids)
    # Same-label smooth angular derivatives for the disk parallel rims; their
    # signs and winding are diagnostics and do not alone certify all offsets.
    rim=[]
    offsets=np.unique(np.r_[np.linspace(-.30*rings['p'][-1],.30*rings['p'][-1],17),[-.34,-.30,0.,.30,.34]])
    for delta in offsets:
        pp=rings['p'][-1];ell=rings['ell'][-1];mix=rings['m'][-1]
        E=F[-1,:,:,0];T=F[-1,:,:,1]
        Z=e[-1]+delta*outer[-1]
        Zu=pp*((1+delta*ell[:,None])*E+delta*mix[:,None]*T)
        horizontal=(Z[:,:2]**2).sum(axis=1)
        theta=(Z[:,0]*Zu[:,1]-Z[:,1]*Zu[:,0])/np.maximum(horizontal,1e-300)
        nr=np.linalg.norm(Z,axis=1);ss=Z/nr[:,None];latitude=ss[:,2]
        eta_u=(Zu[:,2]-latitude*(ss*Zu).sum(axis=1))/nr
        eta_d=(outer[-1,:,2]-latitude*(ss*outer[-1]).sum(axis=1))/nr
        phi_d=(Z[:,0]*outer[-1,:,1]-Z[:,1]*outer[-1,:,0])/np.maximum(horizontal,1e-300)
        rate=(eta_d-eta_u*phi_d/theta) if theta.min()>1e-8 else None
        radial_rate=((ss*outer[-1]).sum(1)-(ss*Zu).sum(1)*phi_d/theta) if theta.min()>1e-8 else None
        nextz=np.roll(Z,-1,axis=0)
        winding=np.arctan2(Z[:,0]*nextz[:,1]-Z[:,1]*nextz[:,0],(Z[:,:2]*nextz[:,:2]).sum(axis=1)).sum()/(2*np.pi)
        rim.append(dict(offset=delta,support_min=(support+delta).min(),XY_radius_min=np.sqrt(horizontal.min()),
               azimuth_rate_range=[theta.min(),theta.max()],polygon_winding=winding,
               latitude_offset_derivative_at_fixed_azimuth_range=(None if rate is None else [rate.min(),rate.max()]),
               radius_offset_derivative_at_fixed_azimuth_range=(None if radial_rate is None else [radial_rate.min(),radial_rate.max()])))
    # Finite surface-only ordered chords; skip the multiple coordinates
    # of the same smooth pole, and monitor every distinct positive separation.
    xx=np.concatenate([X[:1,:1].reshape(1,3),X[1::4,::8].reshape(-1,3)])
    nn=np.concatenate([outer[:1,:1].reshape(1,3),outer[1::4,::8].reshape(-1,3)])
    least=np.inf;pair=None; coincident=0
    for i in range(0,len(xx),32):
        d=xx[None,:,:]-xx[i:i+32,None,:]
        d2=np.einsum('ijk,ijk->ij',d,d)
        dn=np.abs(np.einsum('ijk,ik->ij',d,nn[i:i+32]))
        diag=np.arange(min(32,len(xx)-i))
        d2[diag,i+diag]=np.inf
        coincident+=np.count_nonzero(d2==0)
        rat=np.divide(d2,2*dn,out=np.full_like(d2,np.inf),where=dn>0)
        k=np.unravel_index(np.argmin(rat),rat.shape)
        if rat[k]<least:least=float(rat[k]);pair=[int(i+k[0]),int(k[1])]
    K=cap.c**2*(-np.expm1(-2*rings['w']))
    kmax=cap.c*(1+np.exp(-rings['w'])).max()
    state=path/'independent-pole-disk.npz'
    np.savez_compressed(state,**rings,position=X[::2],frame=F[::2],spatial_ring_indices=np.arange(0,len(X),2),
                support_center=O,c=cap.c,angle_sign=cap.sign)
    P=rings['p'][-1];V=rings['v'][-1];A=-K[-1]*P**2-V*V
    L0=P*cap.c;L2=cap.sign*L0*np.exp(-cap.tau)
    B2=P*L2
    H2=V/P*B2-2*L2
    W=L0**2+V**2+.5*(L2**2-H2**2/(4+A)) if abs(4+A)>1e-9 else None
    return F,X,dict(file=prior.meta(state),s_rim=cap.s,center_w=cap.W,rim_w=cap.tau,c=cap.c,
                radius=P,v_in=V,radial_arclength=rings['travel'][-1],Gauss_range=[K.min(),K.max()],
                principal_max=kmax,sampled_center_support_min=support.min(),rim_parallel=rim,
                diameter_selected=pdist(xx).max(),ordered_chord_min=least,ordered_witness=pair,
                duplicate_positions_excluding_pole=coincident,closed_latitude_position_frame_err=cir,
                signed_W_rim=W,scalar_shoot_error=cap.b-2*(1+cap.V))

def geometry(bank,rings,df,dx,f,path):
    p=f['p'];v=f['v'];tt=f['t'];nu=512;u=rings['u']
    Y=np.concatenate((bank.half,bank.half*np.array([-1.,-1.,1.])),axis=0)
    E=unit(Y[:,2]);N=unit(np.cross(Y[:,1],E));T=unit(np.cross(E,N))
    F0=np.stack([E,T,N],axis=-1)
    l,m,n=(np.tile(prior.sample(f[k],256,0),(1,2)) for k in ('l','m','n'))
    F,X=advance(tt,m,n,F0,Y[:,0])
    old_b=F[-1,0]@df[-1,0].T
    old_d=X[-1,0]-old_b@dx[-1,0]
    reg=dx@old_b.T+old_d
    regf=np.einsum('ij,abjk->abik',old_b,df)
    def err(sim,obs):
        return np.linalg.norm(sim-obs,axis=-1).max()
    # Best one rigid position registration of the complete rim, separately from
    # the physically fixed single-frame congruence used to glue the whole disk.
    y=dx[-1];x=X[-1];U,_,Vt=np.linalg.svd((y-y.mean(axis=0)).T@(x-x.mean(axis=0)))
    cc=np.eye(3);cc[-1,-1]=np.linalg.det(U@Vt);rb=U@cc@Vt
    best=(y-y.mean(axis=0))@rb+x.mean(axis=0)
    rr=rings['travel'][-1]-rings['travel'][::-1]
    Fd,Xd=advance(rr,rings['m'][::-1],rings['n'][::-1],F[-1],X[-1])
    rayx=np.concatenate([X,Xd[1:]]);rayf=np.concatenate([F,Fd[1:]])
    clock=np.r_[tt,tt[-1]+rr[1:]];pr=np.r_[p,rings['p'][-2::-1]]
    vr=np.r_[v,rings['v'][-2::-1]]
    ell=np.r_[l,rings['ell'][-2::-1]];mix=np.r_[m,rings['m'][-2::-1]]
    errall=circle_check(rayf,rayx,pr,vr,ell,mix,np.arange(len(rayx)-1))
    xu=np.fft.ifft(1j*np.fft.fftfreq(nu)[None,:,None]*nu*np.fft.fft(rayx[:-1],axis=1),axis=1).real/pr[:-1,None,None]
    xt=np.gradient(rayx,clock,axis=0,edge_order=2)[:-1]
    a=prior.dot(xt,xt)-1;b=prior.dot(xu,xt);c=prior.dot(xu,xu)-1
    gram=abs(a+c)/2+np.hypot((a-c)/2,b)
    state=path/'whole-independent-and-radial-developments.npz'
    np.savez_compressed(state,position=rayx,frame=rayf,coord=clock+bank.tstar,p=pr,u=u,gram=gram,
                independent_disk_rigid_rotation=old_b,independent_disk_rigid_translation=old_d,
                registered_rim=reg[-1],bridge_rim=X[-1])
    return dict(archive=prior.meta(state),one_frame_whole_rim_max=err(reg[-1],X[-1]),
          one_frame_whole_rim_frame=np.linalg.norm(regf[-1]-F[-1],axis=(-2,-1)).max(),
          best_single_rigid_rim=err(best,X[-1]),registered_independent_disk_vs_radial=err(reg[::-1],Xd),
          pole_spread=err(Xd[-1],Xd[-1].mean(0)),independent_orbit_vs_rays=errall,
          bridge_Gram=gram[:len(tt)].max(),whole_Gram=gram.max())

class Chart(old.Bridge):
    def __init__(self,bank,seed,metric,cap,cfg,refine,seed_scale,frozen=None):
        self.cfg,self.bank,self.nl=cfg,bank,cfg['angular_controls']
        length=end=metric.L
        anchors=np.unique(np.r_[seed.x,np.arange(cfg['radial_cells']+1)/cfg['radial_cells'],
          [0.,.05,.13,.18,.23,.25,.28,.38,.49,.5,.55,.62,.70,.72,.73,.76,.87,.92,1.]])
        anchors=anchors[np.r_[True,np.diff(anchors)>1e-12]];anchors[-1]=1.
        if refine==2:anchors=np.sort(np.r_[anchors,(anchors[1:]+anchors[:-1])/2])
        x=np.sort(np.r_[anchors,(anchors[:-1]+anchors[1:])/2])
        self.y=self.t=y=length*x;self.speed=np.ones_like(y)
        self.p,self.v,self.acc=metric.read(y)
        if self.p.min()<=0:raise ArithmeticError('nonpositive annular radius')
        self.g=self.v/self.p;self.A=self.p*self.acc-self.v**2
        self.rim=np.zeros((3,1025),complex)
        self.rim[0,0]=self.rim[2,0]=cap.c
        a=cap.sign*cap.c*np.exp(-cap.tau)
        self.rim[:,1]=[a,1j*a,-a]
        self.L0=bank.L0[0];self.M0=bank.M0;self.target=self.p[-1]*cap.c
        self.ids=np.unique(np.r_[0,np.searchsorted(x,np.linspace(0,1,cfg['observations'])),len(y)-1])
        kr=np.arange(1,1025)*2
        self.base_read=[np.zeros((len(self.ids),1025),complex) for _ in range(3)]
        self.low=np.zeros((3,len(y),self.nl),float)
        self.bmean=-self.acc+self.M0**2/self.p**3
        self.moment_shapes=[]
        for a0,a1 in ((.05,.38),(.18,.55),(.38,.76),(.62,.92),(.13,.87)):
            h,hx=cut_bump(x,a0,a1)
            self.moment_shapes.append((h,hx/length))
        vals=seed_scale*seed(x);diff=seed_scale*seed(x,1)/length
        self.corr_choices=[];self.corr_weights=[]
        zf=np.clip(x/.23,0.,1.)
        uf=1-zf**3*(10-15*zf+6*zf*zf)
        uf1=-30*zf**2*(1-zf)**2/(.23*length)
        # Right Hermite correction to M and dM/dy, supported in the last quarter.
        right=.72; w=(1-right)*length
        q=np.clip((x-right)/(1-right),0,1)
        u=q**3*(10-15*q+6*q*q);u1=30*q*q*(1-q)**2/w
        h=(y-end)*u;h1=u+(y-end)*u1
        for j in range(0,1024,48):
            sl=slice(j,min(1024,j+48));ix=np.arange(1024)[sl];k=kr[sl]
            base=vals[:,sl];db=diff[:,sl]
            # Clamped left correction preserves all actual material M and M_t coefficients.
            lbd=bank.p0**2*bank.rim[1,ix+1].imag-base[0]
            ldd=k*bank.p0*bank.rim[2,ix+1].real-db[0]
            base=base+uf[:,None]*lbd+(y*uf)[:,None]*ldd
            db=db+uf1[:,None]*lbd+(uf+y*uf1)[:,None]*ldd
            bd=self.p[-1]**2*self.rim[1,ix+1].imag-base[-1]
            dd=k*self.p[-1]*self.rim[2,ix+1].real-db[-1]
            B=base+u[:,None]*bd+h[:,None]*dd
            By=db+u1[:,None]*bd+h1[:,None]*dd
            kernel=self.speed[:,None]*(k[None,:]**2+self.A[:,None])/self.p[:,None]**2
            gB=self.g[:,None]*B/k
            D0=bank.L0[ix+1]-gB[0]
            L=D0+gB-integrals(y,kernel*B)[...,:]/k
            required=k*(L[-1]-self.p[-1]*self.rim[0,ix+1].real)
            moment=np.stack([integrals(y,kernel*f[:,None])[-1] for f,fp in self.moment_shapes])
            which=np.argmax(abs(moment),axis=0) if frozen is None else frozen['which'][ix]
            denominator=moment[which,np.arange(len(k))]
            if np.min(abs(denominator)/k**2)<1e-5:
                raise ArithmeticError('insufficient independent right moment')
            weights=required/denominator if frozen is None else frozen['weights'][ix]
            for a,(f,fp) in enumerate(self.moment_shapes):
                cfac=np.where(which==a,weights,0)
                B+=f[:,None]*cfac;By+=fp[:,None]*cfac
            L=D0+self.g[:,None]*B/k-integrals(y,kernel*B)/k
            n=By/(k*self.p[:,None]*self.speed[:,None])
            self.bmean+=np.sum(.5*(B**2/self.p[:,None]**3-L*n),axis=1)
            read=self.ids
            self.base_read[0][:,ix+1]=L[read]/self.p[read,None]
            self.base_read[1][:,ix+1]=1j*B[read]/self.p[read,None]**2
            self.base_read[2][:,ix+1]=n[read]
            take=ix<self.nl
            if take.any():
                self.low[0][:,ix[take]]=L[:,take];self.low[1][:,ix[take]]=B[:,take];self.low[2][:,ix[take]]=n[:,take]
            self.corr_choices.extend(which.tolist());self.corr_weights.extend(weights.tolist())
        del vals,diff
        self.fs=[];self.columns=[];self.fac=[];self.norm=[]
        frozen_id=0
        for kidx in range(self.nl):
            k=2*(kidx+1); kernel=self.speed*(k*k+self.A)/self.p**2
            a=self.corr_choices[kidx];mf,mfp=self.moment_shapes[a]
            den=integrals(y,kernel*mf)[-1]
            for region,(aa,bb) in enumerate(((0.,.25),(.05,.49),(.28,.70),(.5,.92),(.73,1.))):
                for parity in ('symmetric','antisymmetric'):
                    seed,seedp=cut_bump(x,aa,bb)
                    fac=integrals(y,kernel*seed)[-1]/den if frozen is None else frozen['colfac'][frozen_id]
                    B=seed-fac*mf; By=seedp/length-fac*mfp
                    L=(self.g*B-integrals(y,kernel*B))/k
                    N=By/(k*self.speed*self.p)
                    norm=max(abs(L/self.p).max(),abs(B/self.p**2).max(),abs(N).max()) if frozen is None else frozen['norm'][frozen_id]
                    if norm<1e-7:
                        raise ArithmeticError('degenerate planned physical control')
                    self.fac.append(fac);self.norm.append(norm);frozen_id+=1
                    phase=1. if parity=='symmetric' else 1j
                    self.columns.append((kidx,phase*np.array([L,B,N])/norm))
                    self.fs.append((k,region,parity))
        self.design=dict(which=np.asarray(self.corr_choices),weights=np.asarray(self.corr_weights),
                         colfac=np.asarray(self.fac),norm=np.asarray(self.norm))
        self.quad=self.end_polynomial()


def info(model,f,wm,endpoint):
    rr=prior.band_read(f,model.cfg['full_angles'])
    traces=[]
    for j,d in ((0,model.bank.rim),(-1,model.rim)):
        co=np.array([f[k][j]-d[i] for i,k in enumerate(('l','m','n'))])
        traces.append(dict(sampled=abs(prior.fft_field(co,model.cfg['full_angles'],.37)).max(axis=1),
                      DC=co[:,0].real,nonDC_l1=abs(co[:,1:]).sum(axis=1)))
    p,v,a=f['p'],f['v'],f['acc'];k=2*np.arange(1,1025);A=p*a-v*v
    den=k[None,:]**2+A[:,None]
    W=None
    if abs(den).min()>1e-6:
        L=p[:,None]*f['l'][:,1:];B=-1j*p[:,None]**2*f['m'][:,1:]
        H=(v/p)[:,None]*B-L*k
        W=(p*f['l'][:,0].real)**2+v**2+(p*f['m'][:,0].real)**2+.5*np.sum(abs(L)**2-abs(H)**2/den,axis=1)
    return dict(sampled_squared_mean_min=wm,direct_endpoint_squared=endpoint,three_shape_trace=traces,
         metric_K_rims=[-a[0]/p[0],-a[-1]/p[-1]],mean_Gauss=rr['max_abs_angular_mean'],
         Gauss_rms=rr['rms_prefix'][-1],Gauss_peak=rr['gauss_peak_prefix'][-1],
         peak_radius=f['t'][np.argmax(rr['circle_peak'])],kappa=rr['kappa_prefix'][-1],
         angular_Gauss_energies=rr['power_prefix'][-1],area_rims=[rr['area_ratio'][0],rr['area_ratio'][-1]],
         W_endpoints=(None if W is None else W[[0,-1]]),min_abs_k2_plus_A=abs(den).min())

def alternative_mean(model,z):
    # Keep both nonconstant traces. If no positive squared-mean root was found,
    # use an independent, fully specified physical candidate with all two-sided
    # means and the mean Codazzi equation, and explicitly measure its mean Gauss.
    y=model.y;p=model.p;v=model.v
    L,B,n=model.nonzero(z)
    aa,bb,cc=[a.copy() for a in model.base_read];ii=model.ids
    aa[:,1:1+model.nl]=L[ii]/p[ii,None]
    bb[:,1:1+model.nl]=1j*B[ii]/p[ii,None]**2
    cc[:,1:1+model.nl]=n[ii]
    x=y/y[-1];hist=x*x*(3-2*x)
    n0=(1-hist)*model.bank.rim[2,0].real+hist*model.rim[2,0].real
    qshape=v*64*x**3*(1-x)**3
    coef=(model.target-model.L0-integrals(y,v*n0)[-1])/integrals(y,v*qshape)[-1]
    n0+=coef*qshape
    L0=model.L0+integrals(y,v*n0)
    aa[:,0]=L0[ii]/p[ii];bb[:,0]=model.M0/p[ii]**2;cc[:,0]=n0[ii]
    return dict(t=y[ii],p=p[ii],v=v[ii],acc=model.acc[ii],l=aa,m=bb,n=cc),float(coef)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent-summary','parent-field','rim-summary','rim','xyz','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());o.out.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter_ns()
    report=dict(status='entered',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
          old_Cauchy_integrations=0,old_disk_MA_solves=0,old_bridge_fits=0,designs=[],
          scope='Finite sampling of exact analytic polar-cap equations and a new Codazzi bridge, with independently developed full disk and radial trial positions. Interval certification, closure, uniform reach and a complete labelled family remain open.')
    def save(name,payload):
        report['science_ns']=time.perf_counter_ns()-started;dump(o.out/'summary.json',report)
        print('EXPANDING_CAP_STAGE',name,json.dumps(clean(payload),allow_nan=False,separators=(',',':')),flush=True)
    try:
        bank,seed,report['restored']=restore(o,cfg)
        for i,(L,V,tau,sg,osc,seed_scale) in enumerate(cfg['geometries']):
            path=o.out/('expanding-'+str(i));path.mkdir(exist_ok=True)
            cap=select_disk(V,tau,cfg['ode_rtol']);cap.sign=sg
            mer=Metric(bank,L,cap,osc)
            rings=cap_rings(cap,cfg['disk_radii'])
            df,dx,disk=read_disk(cap,rings,path)
            rec=dict(index=i,parameters=[L,V,tau,sg,osc,seed_scale],disk=disk,
                     endpoint_metric=[mer.read(0.),mer.read(L)],folder=path.name)
            report['designs'].append(rec);save('independent-whole-polar-disk',dict(index=i,read=disk))
            model=Chart(bank,seed,mer,cap,cfg,1,seed_scale)
            z,qr=old.record_stage(model,old.Work(model),path)
            rec['quadratic_root_search']=qr
            state=path/'frozen-bridge-controls.npz'
            np.savez_compressed(state,z=z,polynomial=mer.ppol.coef,constant=model.quad[0],linear=model.quad[1],
                     quadratic=model.quad[2],directions=np.asarray(model.fs,dtype=str),**model.design)
            rec['parameter_state']=prior.meta(state)
            design=model.design;del model
            fine=Chart(bank,seed,mer,cap,cfg,2,seed_scale,frozen=design)
            rec['fine_integral_nodes']=len(fine.y)
            try:
                f,wm,endpoint=fine.candidate_fields(z,True)
                rec['frozen_mean_candidate']=info(fine,f,wm,endpoint)
            except ArithmeticError as e:
                rec['frozen_mean_failure']=str(e)
            root=old.project(fine.quad,z) if qr['positive_read_count'] else None
            admissible=False
            if root is not None:
                try:
                    f,wm,endpoint=fine.candidate_fields(root,True)
                    if abs(endpoint)>5e-8:raise ArithmeticError('endpoint scalar recomputation')
                    rec['fine_held']=info(fine,f,wm,endpoint);admissible=True
                except ArithmeticError as e:rec['reclosed_mean_failure']=str(e)
            if not admissible:
                root=z.copy();f,coef=alternative_mean(fine,root)
                rec['alternative_mean_Codazzi_coefficient']=coef;rec['fine_held']=info(fine,f,None,None)
            rec['all_radial_mean_root_admitted']=admissible
            state=path/'actual-full-expanding-bridge-fields.npz'
            np.savez_compressed(state,**f,controls=root,c=cap.c,W=cap.W,tau=cap.tau,sign=cap.sign,
                               metric_polynomial_in_x=mer.ppol.coef,bridge_length=L)
            rec['field_state']=prior.meta(state);save('actual-bridge',dict(index=i,held=rec['fine_held'],admitted=admissible))
            rec['geometry']=geometry(bank,rings,df,dx,f,path)
            rec['geometry']['support']=prior.support_read(path/'whole-independent-and-radial-developments.npz',
                                       max(disk['principal_max'],rec['fine_held']['kappa']))
            save('whole-development',dict(index=i,read=rec['geometry']))
        report['status']='completed all actual expanding bridge and independent whole polar disk reads'
        save('complete',report['status'])
        print('EXPANDING_CAP_RETURN',json.dumps(clean(report),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as e:
        report.update(status='partial; completed new states retained',error=repr(e));save('error',repr(e));raise

if __name__=='__main__':main()
