"""Shoot the true J12 rim into a free common meridian, select the physical cut, and solve its spherical Robin disk.

All T, X and frame inputs are recovered archives. No earlier Cauchy integration, bridge fit or old polar solve is replayed.
"""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator
from scipy.special import eval_jacobi

from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import clean,digest,dump,spectrum,pose_step,unit,dot
from r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace import support_read


def fft_field(co,count,shift=0):
    # Fourier convention is Re sum c_j exp(2iju) on one pi period, including DC once.
    j=np.arange(co.shape[-1]);z=co*np.exp(2j*np.pi*shift*j/count)*(.5*count)
    if j[-1]*2>=count:raise ValueError('angular grid aliases stored field')
    z[...,0]=co[...,0].real*count
    return np.fft.irfft(z,n=count,axis=-1)


def real_field(c,u):
    return (c@np.exp(2j*np.arange(c.shape[-1])[:,None]*np.asarray(u)[None,:])).real


def radial_basis(t,start,end,der=0):
    # Six Bernstein controls with independent terminal value and slope, zero left two-jet.
    q=(np.asarray(t)-start)/(end-start);N=5
    from math import comb
    out=[]
    for j in range(N+1):
        a=j+3;b=N-j
        if der==0:val=q**a*(1-q)**b
        else:
            val=a*q**(a-1)*(1-q)**b
            if b:val-=b*q**a*(1-q)**(b-1)
            val/=(end-start)
        out.append(comb(N,j)*val)
    return np.stack(out,axis=-1)


class Bank:
    def __init__(self,o,cfg,report):
        for key,val in cfg['input_sha256'].items():
            if digest(getattr(o,key))!=val:raise ValueError('different input '+key)
        pre=json.loads(o.old_summary.read_bytes());new=json.loads(o.rim_summary.read_bytes())
        if pre['source_sha256']!=cfg['old_source_sha256'] or pre['audit_fields']['sha256']!=digest(o.old_fields):
            raise ValueError('different released real bridge')
        self.cut=float(Fraction.from_float(.028))
        with np.load(o.rim,allow_pickle=False) as f:
            self.rim=f['re_one_sided_coefficients'].copy()
            self.uniform=f['uniform_true_error'].copy()
            self.rim_time=str(f['exact_t'])
            self.tstar=float(Fraction(self.rim_time))
            if self.rim.shape!=(3,1025) or not np.array_equal(f['j'],np.arange(1025)):
                raise ValueError('not the complete certified Fourier rim')
        if (new.get('status')!='completed entire new genuine quartic collar and original-material traces'
                or new['registered_Fourier_file']['sha256']!=digest(o.rim)
                or new['registered_sixjet_file']['sha256']!=digest(o.xyz)):
            raise ValueError('incomplete new certified 384 mass parent')
        base=Fraction(5882007452315891,18014398509481984)
        if self.tstar!=float(base+Fraction.from_float(self.cut)):raise ValueError('different true cut')
        self.p0=1+self.tstar**4/64;self.v0=self.tstar**3/16
        with np.load(o.xyz,allow_pickle=False) as f:
            lo=f['lower'];hi=f['upper']
            if lo.shape!=(256,8,3) or hi.shape!=lo.shape or np.min(hi-lo)<0:
                raise ValueError('wrong certified same-label spatial rim')
            if (str(f['exact_time'])!=str(Fraction(str(self.rim_time))) or
                not np.array_equal(f['original_material_pi_numerator'],np.arange(256)) or
                int(f['original_material_pi_denominator'])!=256 or
                list(f['quantity_order'])!=['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']):
                raise ValueError('different physical frame/labels/time')
            self.half=(lo.astype(float)+hi.astype(float))/2
            self.xyz_width=float(np.max(hi.astype(float)-lo.astype(float)))
        with np.load(o.old_fields,allow_pickle=False) as f:
            all_t=f['t'];take=all_t>=self.cut
            t=all_t[take].copy();pm=f['p'][take];ell=f['l'][take];m=f['m'][take];n=f['n'][take]
        if t[0]!=self.cut or n.shape[1]!=193:raise ValueError('old bridge cut not recovered')
        self.end=t[-1];self.j=np.arange(1025);self.k=2*self.j;self.k[0]=1
        self.nlow=cfg['low_controls'];self.old_grid=t
        self.mean=PchipInterpolator(t,n[:,0].real)
        # b=Im(p²m); for j>0 the normalization is n_j=b'_j/(k p).
        self.old=CubicHermiteSpline(t,pm[:,None]**2*m.imag,self.k[:len(m[0])]*pm[:,None]*n.real,axis=0)
        self.old_nc=n.shape[1]
        if self.p0<=0:raise ValueError('nonpositive initial scale')
        jy=self.j>0
        target=self.rim.copy()
        report['original_rim']=dict(exact_t=str(base+Fraction.from_float(self.cut)),
            true_error=[str(a) for a in self.uniform],max_XYZ_box_width=self.xyz_width,
            symmetrization_peak=max(abs(target[[0,2]].imag).max(),abs(target[1].real).max()),
            old_three_trace_peak=[np.max(abs(real_field(target[i]-np.pad(row,(0,1025-len(row))),
                         np.arange(2304)*np.pi/2304))) for i,row in enumerate((ell[0],m[0],n[0]))])
        if report['original_rim']['symmetrization_peak']>1e-11:raise ArithmeticError('lost rim parity')
        self.L0=self.p0*target[0].real.copy();self.M0=self.p0**2*float(target[1,0].real)
        self.w=np.minimum(cfg['maximum_end_width'],cfg['end_scale']/self.k)
        b0=np.pad(self.old(t[0]),(0,1025-self.old_nc))
        b1=np.pad(self.old(t[0],1),(0,1025-self.old_nc))
        self.db0=self.p0**2*target[1].imag-b0
        self.db1=self.k*self.p0*target[2].real-b1
        oldL=self.p0*np.pad(ell[0].real,(0,1025-self.old_nc))
        dL=self.L0-oldL
        # For the frozen inlet scale and real b the correction satisfies
        # dL -k*w/p0²*int b + v0/(kp0)*(b(1)-b(0))=0.
        moment=(dL-self.v0*self.db0/(self.k*self.p0))*self.p0**2/(self.k*self.w)
        self.cm=105*(moment-self.db0/3-self.w*self.db1/30)
        self.dmean=target[2,0].real-self.mean(t[0])
        self.Bfix=t[0]+self.w
        report['parent_summary_status']=[pre['status'],new.get('status')]
        report['left_layer']=dict(width=[self.w.min(),self.w.max()],half_modes=1024,
            purpose='actual endpoint trace, then a frozen-scale zero net end moment as a seed; actual moment recomputed in the new ODE')

    def layout(self,t):
        t=np.asarray(t);s=np.minimum(1,(t[:,None]-self.cut)/self.w[None,:])
        one=1-s;phi=(1+4*s)*one**4;psi=s*one**4;eta=s*s*one**4
        base=phi*self.db0+psi*(self.w*self.db1)+eta*self.cm
        der=(-20*s*one**3*self.db0+one**3*(1-5*s)*(self.w*self.db1)
               +2*s*one**3*(1-3*s)*self.cm)/self.w
        base[:,:self.old_nc]+=self.old(t);der[:,:self.old_nc]+=self.old(t,1)
        base[:,0]=0;der[:,0]=0
        mean=self.mean(t)+phi[:,0]*self.dmean
        return base,der/self.k,mean

    def eval_layout(self,t,co):
        x,b,n=self.layout(t);nb=self.nlow
        phi=radial_basis(t,self.cut,self.end);dp=radial_basis(t,self.cut,self.end,1)
        n+=phi@co[0]
        x[:,1:nb+1]+=phi@co[1:].T
        b[:,1:nb+1]+=(dp@co[1:].T)/self.k[1:nb+1]
        return x,b,n


def evolve(bank,grid,control,keep,partial=False):
    # Due to reflection all L and n coefficients are real and M_j=i*b_j (j>0).
    # Storage keeps requested whole physical rows; integration itself uses every mode.
    ids=np.asarray(keep,int);index={k:i for i,k in enumerate(ids)}
    states=np.empty((len(ids),3+len(bank.k)))
    Y=np.r_[bank.p0,bank.v0,bank.L0]
    def rhs(y,b,bp,n0):
        p,v=y[:2];L=y[2:]
        if p<.085 or p>12 or abs(v)>12 or not np.isfinite(y).all():
            raise ArithmeticError('physical mean-meridian flow left safe domain')
        n=bp/p
        dl=-bank.k*b/p**2+v*n;dl[0]=v*n0
        a=-L[0]*n0-.5*(L[1:]@n[1:])+(bank.M0**2+.5*(b[1:]@b[1:]))/p**3
        return np.r_[v,a,dl]
    stop_before=None; failure=None
    for ib in range(0,len(grid)-1,96):
        stop=min(ib+96,len(grid)-1)
        tt=grid[ib:stop+1];half=(tt[:-1]+tt[1:])/2
        bb,dd,nn=bank.eval_layout(tt,control);bm,dm,nm=bank.eval_layout(half,control)
        for j,h in enumerate(np.diff(tt)):
            k=ib+j
            try:
                q1=rhs(Y,bb[j],dd[j],nn[j])
                if k in index:states[index[k]]=np.r_[Y[:2],q1[1],Y[2:]]
                q2=rhs(Y+h*q1/2,bm[j],dm[j],nm[j])
                q3=rhs(Y+h*q2/2,bm[j],dm[j],nm[j])
                q4=rhs(Y+h*q3,bb[j+1],dd[j+1],nn[j+1])
                Y=Y+(h/6)*(q1+2*q2+2*q3+q4)
            except ArithmeticError as exc:
                if not partial:raise
                stop_before=k;failure=repr(exc);break
        if stop_before is not None:break
    if stop_before is not None:
        ids=ids[ids<stop_before]
        if len(ids)<3:raise ArithmeticError('too little physical prefix: '+failure)
        states=states[:len(ids)]
    elif len(grid)-1 in index:
        states[index[len(grid)-1]]=np.r_[Y[:2],rhs(Y,bb[-1],dd[-1],nn[-1])[1],Y[2:]]
    t=grid[ids];p,v,ac=states[:,:3].T
    bb,bp,n0=bank.eval_layout(t,control)
    l=states[:,3:]/p[:,None];m=1j*bb/p[:,None]**2;m[:,0]=bank.M0/p**2
    n=bp/p[:,None];n[:,0]=n0
    return dict(t=t,p=p,v=v,acc=ac,l=l,m=m,n=n)


def band_read(field,count):
    t=field['t'];power=[];peaks=[];focal=[];means=[]
    for i in range(0,len(t),24):
        sl=slice(i,i+24);a,b,c=[fft_field(field[q][sl],count,.37) for q in ('l','m','n')]
        g=a*c-b*b+(field['acc'][sl]/field['p'][sl])[:,None]
        lo,hi=spectrum(a,b,c)
        peaks.extend(np.max(abs(g),axis=1));focal.extend(np.maximum(abs(lo),abs(hi)).max(axis=1))
        means.extend(g.mean(axis=1))
        modes=np.abs(np.fft.rfft(g,axis=1)/count)**2;modes[:,1:]*=2
        if count%2==0:modes[:,-1]*=.5
        power.extend(np.stack((modes[:,0],modes[:,1:5].sum(axis=1),modes[:,5:13].sum(axis=1),
                               modes[:,13:].sum(axis=1)),axis=1))
    power=np.array(power);peaks=np.array(peaks);focal=np.array(focal)
    accum=np.zeros_like(power);accum[1:]=np.cumsum(.5*(power[1:]+power[:-1])*np.diff(t)[:,None],axis=0)
    accum[1:]/=(t[1:]-t[0])[:,None];accum[0]=power[0]
    return dict(power_prefix=accum,rms_prefix=np.sqrt(accum.sum(axis=1)),
                gauss_peak_prefix=np.maximum.accumulate(peaks),kappa_prefix=np.maximum.accumulate(focal),area_ratio=area_ratio(field),
                max_abs_angular_mean=np.max(np.abs(means)),circle_peak=peaks)


def sample(co,count,shift):
    stride=max(1,int(np.ceil((2*co.shape[-1]+1)/count)))
    return fft_field(co,count*stride,shift*stride)[:,::stride]


def harmonic_part(a,rad,shear,count,shift):
    # Exact round linear shear lift, all frequencies, including the nonsingular polar frame limit.
    q=np.tan(a/2); j=np.arange(1,len(shear));rr=rad[:,None]
    weight=rr**(2*j[None,:]-2)*((1+q*q*rr*rr)/(1+q*q))**2
    sm=np.zeros((len(rad),len(shear)),complex);sm[:,1:]=weight*shear[None,1:]
    ell=sample(-1j*sm,count,shift)
    return np.array([ell,sample(sm,count,shift),-ell])


def disk_basis(a,rad,count,shift,modes):
    q=np.tan(a/2);s=np.sin(a);c=np.cos(a)
    rr,uu=np.meshgrid(rad,np.pi*(np.arange(count)+shift)/count,indexing='ij')
    zz=rr*np.exp(1j*uu);x=zz.real;y=zz.imag;t=rr**2;ct=np.cos(uu);st=np.sin(uu)
    conf=(1+q*q*t)**2/(4*q*q)
    lx=-2*q*q*x/(1+q*q*t);ly=-2*q*q*y/(1+q*q*t)
    out=[[],[],[]]
    for k,j in modes:
        g=eval_jacobi(j,0,k,2*t-1)
        g1=(j+k+1)*eval_jacobi(j-1,1,k+1,2*t-1) if j else 0.
        g2=(j+k+1)*(j+k+2)*eval_jacobi(j-2,2,k+2,2*t-1) if j>=2 else 0.
        f=(zz**k).real
        df=k*zz**(k-1) if k else np.zeros_like(zz)
        ddf=k*(k-1)*zz**(k-2) if k>=2 else np.zeros_like(zz)
        wx=g*df.real+2*x*g1*f;wy=-g*df.imag+2*y*g1*f
        tr=wx*lx+wy*ly
        xx=conf*((2*g1+4*x*x*g2)*f+4*x*g1*df.real+g*ddf.real-2*wx*lx+tr)+g*f
        yy=conf*((2*g1+4*y*y*g2)*f-4*y*g1*df.imag-g*ddf.real-2*wy*ly+tr)+g*f
        xy=conf*(4*x*y*g2*f+2*g1*(y*df.real-x*df.imag)-g*ddf.imag-wx*ly-wy*lx)
        ell=st**2*xx-2*st*ct*xy+ct**2*yy
        mix=-(-st*ct*xx+(ct**2-st**2)*xy+st*ct*yy)
        n=ct**2*xx+2*st*ct*xy+st**2*yy
        if k:
            raw=-k*(k-c+2*(j+k+1)*j)/s**2
            h=rr**(k-2)*((1+q*q*t)/(1+q*q))**2
            # raw coefficient is i*raw. Its L is raw*cos, M is -raw*sin, N=-L.
            L=raw*h*np.cos(k*uu)
            ell-=L;mix+=raw*h*np.sin(k*uu);n+=L
        scale=max(1.,(k+2*j+2)**2*(j+1))
        for z,v in zip(out,(ell,mix,n)):z.append(v/scale)
    return np.stack([np.stack(z,axis=-1) for z in out])


class Positive:
    def __init__(self,R,a,m,cfg):
        self.R,self.a=R,a;self.shear=R*m;self.cfg=cfg
        self.modes=[(2*k,j) for k in range(cfg['cap_angular']+1)
            for j in range(cfg['cap_radial']+1) if k+j<=cfg['cap_total']]
        self.c=np.zeros(len(self.modes));self.log=[]
        self.mean_error=abs(m[0]*R)

    def grids(self,rad,n,h):
        base=harmonic_part(self.a,rad,self.shear,n,h)
        base[0]+=1;base[2]+=1
        return base,disk_basis(self.a,rad,n,h,self.modes)

    def field(self,rad,n,h):
        b,a=self.grids(rad,n,h)
        return (b+a@self.c)/self.R

    def solve(self):
        nr,nu=self.cfg['cap_work']
        radial=(1-np.cos(np.linspace(0,np.pi,nr)))/2
        base,cols=self.grids(radial,nu,.17)
        for i in range(self.cfg['cap_iterations']+1):
            l,m,n=base+cols@self.c
            e=l*n-m*m-1;lo,hi=spectrum(l,m,n)
            self.log.append(dict(rms=np.sqrt(np.mean(e**2)),peak=abs(e).max(),minimum=lo.min(),maximum=hi.max()))
            if i==self.cfg['cap_iterations'] or lo.min()<=self.cfg['cap_floor']:break
            A=(n[...,None]*cols[0]+l[...,None]*cols[2]-2*m[...,None]*cols[1]).reshape(e.size,-1)
            dc=np.linalg.lstsq(A,-e.ravel(),rcond=2e-10)[0]
            for h in (1,.5,.25,.125,.0625,.03125,.015625):
                c=self.c+h*dc;aa,bb,dd=base+cols@c
                if (spectrum(aa,bb,dd)[0].min()>self.cfg['cap_floor']
                        and np.linalg.norm(aa*dd-bb**2-1)<np.linalg.norm(e)*(1-1e-12)):
                    self.c=c;break
            else:break
        return self.log

    def checked(self,nr,nu):
        rows=[];rad=(1-np.cos(np.linspace(0,np.pi,nr)))/2
        for i in range(0,nr,3):
            l,m,n=self.R*self.field(rad[i:i+3],nu,.43);e=l*n-m*m-1;lo,hi=spectrum(l,m,n)
            rows.append([e.size,np.sum(e**2),np.max(abs(e)),lo.min(),hi.max()])
        z=np.array(rows)
        return dict(rms=np.sqrt(z[:,1].sum()/z[:,0].sum()),peak=z[:,2].max(),minimum=z[:,3].min(),
                maximum=z[:,4].max(),mean_shear=self.mean_error,unit_scale=True)


def positive_clock(p,v):
    if p<=0 or abs(v)>=1:return None
    return p/np.sqrt(1-v*v),np.arccos(-v)


def area_ratio(field):
    # Write Z=P(i*l+V*m)exp(iu). On the full circle the odd modes 1+2j and
    # 1-2j are different, and <cross(primitive(Z),Z)>=sum |Z_k|²/k.
    L,M=field['l'],field['m'];P,V=field['p'],field['v']
    j=np.arange(1,L.shape[1]);vp=V[:,None]
    plus=np.abs(1j*L[:,1:]+vp*M[:,1:])**2/(1+2*j)
    minus=np.abs(1j*np.conj(L[:,1:])+vp*np.conj(M[:,1:]))**2/(1-2*j)
    return V**2+P**2*(np.abs(1j*L[:,0]+V*M[:,0])**2+.25*np.sum(plus+minus,axis=1))


def area_summary(t,ratio):
    ids=np.flatnonzero((ratio[:-1]-1)*(ratio[1:]-1)<=0)
    j=np.argmin(abs(ratio-1))
    return dict(minimum=ratio.min(),maximum=ratio.max(),nearest=[t[j],ratio[j]],
        adjacent_sample_crossings=[[t[k],t[k+1],ratio[k],ratio[k+1]] for k in ids],
        scope='Finite returned meridian samples; numerical opposite signs do not certify a continuum crossing.')


def candidate(bank,field,read,i,count):
    p=field['p'][i];v=field['v'][i];clock=positive_clock(p,v)
    if not clock:return None
    R,a=clock
    l,m,n=[field[q][i:i+1] for q in ('l','m','n')]
    # The linear full positive cap has (I+Hilbert(m),m,I-Hilbert(m)) on its rim.
    # Only ranks proposals. The direct nonlinear cap is fitted below.
    H=-1j*m[0];H[0]=0
    DL=R*l[0]-R*H;DN=R*n[0]+R*H;DL[0]-=1;DN[0]-=1
    l2=lambda f:np.sqrt(f[0].real**2+.5*(abs(f[1:])**2).sum())
    e=np.array([l2(DL),l2(DN)])
    score=read['rms_prefix'][i]+.75*np.linalg.norm(e)+.06*max(0.,read['kappa_prefix'][i]-3.2)
    return dict(i=int(i),cut=field['t'][i],p=p,v=v,R=R,alpha=a,acute=bool(v<0),area_ratio=read['area_ratio'][i],rank_score=score,linear_rim_rms=e,
        true_mean_meridian_K=-field['acc'][i]/p,required_positive_K=1/R**2,
        max_abs_shear=abs(sample(m,count,.3)).max(),rms_prefix=read['rms_prefix'][i],
        prefix_peak=read['gauss_peak_prefix'][i],prefix_kappa=read['kappa_prefix'][i])


def projected_residual(bank,field,i,goal,angular):
    p=field['p'][i];v=field['v'][i];t=field['t'][:i+1]
    clock=positive_clock(p,v)
    if clock is None:raise ArithmeticError('trial has no positive disk clock')
    R,a=clock
    # Accurate low-mode projections use all 1025 coefficients at a dealiased FFT.
    w=np.gradient(t)/(t[-1]-t[0]);w=np.sqrt(w/np.sum(w))
    low=goal['low_residual_j'];rows=[]
    for j in range(0,i+1,12):
        sl=slice(j,min(j+12,i+1))
        l,m,n=[fft_field(field[q][sl],angular,.23) for q in ('l','m','n')]
        E=l*n-m**2+(field['acc'][sl]/field['p'][sl])[:,None]
        z=(np.fft.rfft(E,axis=1)/angular)[:,1:low+1]
        rows.extend((np.sqrt(2)*w[sl,None]*z.real).ravel())
        rows.extend((np.sqrt(2)*w[sl,None]*z.imag).ravel())
    k=2*np.arange(low+1);m=field['m'][i,:low+1];hh=(-1j*m).real
    one=np.zeros(low+1);one[0]=1
    weights=np.r_[1.,np.full(low,1/np.sqrt(2))]
    rows.extend(.9*(R*field['l'][i,:low+1]-one-R*hh)*weights)
    rows.extend(.9*(R*field['n'][i,:low+1]-one+R*hh)*weights)
    rows.append(.12*(R*R*field['acc'][i]/p+1))
    return np.asarray(rows)


def world(bank,field,i,cap,out):
    # 512 material labels have their own actual spatial rim boxes; use their midpoints, without angular spline interpolation.
    head=bank.half[:,:6,:].transpose(1,0,2)
    six=np.concatenate([head,head*np.array([-1.,-1.,1.])],axis=1)
    X,T,Xu=six[:3];E=unit(Xu);N=unit(np.cross(T,E));T=unit(np.cross(E,N))
    F=np.stack([E,T,N],axis=-1);X=X.copy()
    pick=np.unique(np.r_[np.linspace(0,i,min(i+1,117),dtype=int),i]);t=field['t'][pick]
    bh=[np.tile(sample(field[k][pick],256,0),(1,2)) for k in ('l','m','n')]
    rr=np.linspace(1,0,65)
    cf=np.concatenate([cap.field(rr[k:k+4],256,0) for k in range(0,len(rr),4)],axis=1)
    ds=[np.tile(a,(1,2)) for a in cf]
    theta=2*np.arctan(rr*np.tan(cap.a/2))
    td=t[-1]+cap.R*(cap.a-theta)
    pp=np.r_[field['p'][pick],cap.R*np.sin(theta[1:])]
    vv=np.r_[field['v'][pick],-np.cos(theta[1:])]
    fr=[F.copy()];pos=[X.copy()]
    for clock,m,n in [(t,bh[1],bh[2]),(td,ds[1],ds[2])]:
        for h,step in enumerate(np.diff(clock)):
            om=np.column_stack(((n[h+1]+n[h])/2,-(m[h+1]+m[h])/2,np.zeros(512)))
            F,X=pose_step(F,X,om,step,1.,1)
            fr.append(F.copy());pos.append(X.copy())
    pos=np.array(pos);fr=np.array(fr);tt=np.r_[t,td[1:]]
    ell=np.concatenate([bh[0],ds[0][1:]]);mix=np.concatenate([bh[1],ds[1][1:]])
    fc=fr[:-1,0].copy();xc=pos[:-1,0].copy();err=np.zeros(2)
    for j in range(512):
        k=(j+1)%512;om=np.column_stack((pp[:-1]*(mix[:-1,j]+mix[:-1,k])/2,
                -pp[:-1]*(ell[:-1,j]+ell[:-1,k])/2,-vv[:-1]))
        fc,xc=pose_step(fc,xc,om,np.pi/256,pp[:-1,None],0)
        err=np.maximum(err,[np.linalg.norm(xc-pos[:-1,k],axis=-1).max(),
                             np.linalg.norm(fc-fr[:-1,k],axis=(-2,-1)).max()])
    u=np.arange(512)*np.pi/256
    px=-np.cos(u)[:,None]*F[:,:,1]-np.sin(u)[:,None]*F[:,:,0]
    py=-np.sin(u)[:,None]*F[:,:,1]+np.cos(u)[:,None]*F[:,:,0]
    xt=np.gradient(pos,tt,axis=0,edge_order=2)[:-1]
    modes=np.fft.fftfreq(512)*512
    xu=np.fft.ifft(1j*modes[None,:,None]*np.fft.fft(pos[:-1],axis=1),axis=1).real/pp[:-1,None,None]
    a=dot(xt,xt)-1;b=dot(xt,xu);c=dot(xu,xu)-1
    gram=abs((a+c)/2)+np.hypot((a-c)/2,b)
    path=out/'new-real-meridian-and-variable-cap-development.npz'
    np.savez_compressed(path,u=u,coord=tt+bank.tstar-bank.cut,p=pp,position=pos,frame=fr,gram=gram)
    return dict(radial_vs_latitude=err,pole_scatter=np.max(np.linalg.norm(pos[-1]-pos[-1].mean(axis=0),axis=1)),
                pole_frame_scatter=[np.linalg.norm(z-z.mean(axis=0),axis=1).max() for z in (px,py,F[:,:,2])],
                bridge_Gram=gram[:len(t)].max(),whole_Gram=gram.max(),file=meta(path))


def meta(path):
    return dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))


def observation(grid,n,cut,end):
    target=np.unique(np.r_[np.linspace(cut,end,n),end])
    return np.unique(np.r_[0,np.searchsorted(grid,target).clip(0,len(grid)-1),len(grid)-1])


def rank_caps(bank,field,read,cfg,number):
    rows=[]
    for i in range(2,len(field['t'])):
        if field['t'][i]-bank.cut<cfg['min_bridge_length']:continue
        row=candidate(bank,field,read,i,cfg['output_angles'])
        if row is not None and row['R']<cfg['largest_polar_radius']:
            rows.append(row)
    if not rows:return [],[]
    pick=[]
    def add(row):
        if row is not None and not any(abs(z['cut']-row['cut'])<cfg['distinct_cut'] for z in pick):
            pick.append(row)
    add(rows[-1])
    add(min(rows,key=lambda z:abs(z['area_ratio']-1)))
    for sg in (-1,1):
        q=[v for v in rows if sg*v['v']>0]
        if q:add(min(q,key=lambda z:z['rank_score']))
    for row in sorted(rows,key=lambda z:z['rank_score']):
        if len(pick)>=number:break
        add(row)
    return pick,rows


def physical_disk(field,row,cfg,cap_full=False):
    i=row['i'];R=row['R'];a=row['alpha']
    cap=Positive(R,a,field['m'][i],cfg)
    cap.solve()
    n=cfg['output_angles'] if cap_full else cfg['cap_comparison_angles']
    held=cap.checked(cfg['cap_check_radial'] if cap_full else 23,n)
    end=cap.field(np.array([1.]),n,.43)[:,0]
    ann=np.stack([sample(field[k][i:i+1],n,.43)[0] for k in ('l','m','n')])
    seam=end-ann
    peak=np.max(abs(seam),axis=1);rms=np.sqrt(np.mean(seam**2,axis=1))
    # First-jet mismatch in p and V is zero by the choice of P,R,alpha.
    spin=row['true_mean_meridian_K']-row['required_positive_K']
    merit=(row['rms_prefix']+.75*R*np.linalg.norm(rms)+.06*max(0,row['prefix_kappa']-3.2)+
           .5*held['rms']+3*max(0.,cfg['cap_floor']-held['minimum']))
    record=dict(cut=row['cut'],i=i,R=R,alpha=a,v=row['v'],acute=row['acute'],area_ratio=row['area_ratio'],actual_disk=held,first_MA=cap.log[0],
        corrected_MA=cap.log[-1],corrector_updates=len(cap.log)-1,full_rim_shape_max=peak,
        full_rim_shape_rms=rms,meridian_K_mismatch=spin,physical_score=merit,
        gauss_rms=row['rms_prefix'],gauss_peak=row['prefix_peak'],kappa=row['prefix_kappa'])
    return record,cap


def save_shape(o,bank,field,control,kind):
    path=o.out/(kind+'.npz')
    np.savez_compressed(path,**field,control=control,absolute_inlet=bank.rim_time,
        actual_true_error=bank.uniform,coordinates='bridge relative to old tstar; new start t=.028')
    return meta(path)


def run(o,cfg,rep,push):
    bank=Bank(o,cfg,rep)
    end=bank.end;cut=bank.cut
    # Coarse grid respects every old base span; the archived audit has six interior nodes
    # per old span. Fine grid below uses every stored radius, plus all new layer breaks.
    dense=np.linspace(cut,end,cfg['model_uniform'])
    coarse=np.unique(np.r_[bank.old_grid[::7],bank.Bfix,cut,end,dense]);coarse=coarse[coarse<=end]
    fine=np.unique(np.r_[bank.old_grid,bank.Bfix,dense,spread_mid(dense),cut,end]);fine=fine[fine<=end]
    ids=observation(coarse,cfg['read_radial'],cut,end)
    ctrl=np.zeros((1+bank.nlow,6));f0=evolve(bank,coarse,ctrl,ids,partial=True)
    rep['safe_prefix_covers_requested_bridge']=bool(f0['t'][-1]==end)
    if f0['t'][-1]<end:
        end=f0['t'][-1];coarse=coarse[coarse<=end];fine=fine[fine<=end]
        ids=ids[:len(f0['t'])]
    rep['initial_mean_metric_second_jet_difference']=float(f0['acc'][0]-3*bank.tstar**2/16)
    rep['baseline_file']=save_shape(o,bank,f0,ctrl,'true-rim-mean-Gauss-physical-shoot')
    rd=band_read(f0,cfg['output_angles']);rows,allrows=rank_caps(bank,f0,rd,cfg,cfg['initial_caps'])
    rep['baseline_shoot']=dict(t_end=f0['t'][-1],p_end=f0['p'][-1],v_end=f0['v'][-1],
        min_p=f0['p'].min(),v_range=[f0['v'].min(),f0['v'].max()],full_length_rms=rd['rms_prefix'][-1],
        full_length_peak=rd['gauss_peak_prefix'][-1],full_angular_mean=rd['max_abs_angular_mean'],area_screen=area_summary(f0['t'],rd['area_ratio']),
        full_energy=rd['power_prefix'][-1],eligible_cuts=len(allrows),selected_map=rows)
    push('restored-and-shot',rep['baseline_shoot'])
    if not rows:
        rep['status']='completed new mean-Gauss shoot; no eligible positive outlet';return
    tested=[];best=None;bscore=np.inf
    for row in rows:
        rr,_=physical_disk(f0,row,cfg)
        tested.append(rr)
        if rr['physical_score']<bscore:bscore=rr['physical_score'];best=row
    rep['initial_physical_caps']=tested;rep['steps']=[]
    push('initial-actual-disks',tested)
    # A different true meridian is integrated for all directions, with no frozen p.
    # Work on the already screened cut, which is free to move again in the final read.
    jj=best['i']
    subgrid=coarse[:ids[jj]+1]
    used=np.unique(np.r_[ids[:jj+1:cfg['work_stride']],ids[jj]])
    def low_res(c):
        field=evolve(bank,subgrid,c,used)
        return projected_residual(bank,field,len(used)-1,cfg,cfg['output_angles'])
    for it in range(cfg['corrective_steps']):
        residual=low_res(ctrl)
        vecs=[]
        for mode in range(bank.nlow+1):
            for radial in ((0,1,2),(3,4,5)):
                s=np.zeros_like(ctrl)
                if it%2==0:s[mode,list(radial)]=[1.,1.,1.]
                else:s[mode,list(radial)]=[1.,-.5,1.]
                # n0 is the mean field; positive modes vary Im(p²m).
                s[mode]*=(1. if mode==0 else .4/(1+mode))
                vecs.append(s)
        jac=[];h=cfg['difference']
        for s in vecs:
            plus=low_res(ctrl+h*s);minus=low_res(ctrl-h*s)
            jac.append((plus-minus)/(2*h))
        J=np.column_stack(jac)
        scale=1/np.maximum(np.linalg.norm(J,axis=0),.02);A=J*scale
        dy=-np.linalg.solve(A.T@A+cfg['damping']**2*np.eye(len(scale)),A.T@residual)*scale
        delta=np.einsum('i,ijk->jk',dy,np.asarray(vecs))
        delta/=max(1.,np.max(abs(delta))/cfg['coefficient_step'])
        trials=[];ch=None;minv=bscore
        for h in cfg['trial_steps']:
            c=ctrl+h*delta
            try:
                fs=evolve(bank,coarse,c,ids);rr=band_read(fs,cfg['output_angles'])
                candidate_cuts=[k for k in [jj-3,jj,jj+3] if 2<=k<len(ids)]
                poss=[candidate(bank,fs,rr,k,cfg['output_angles']) for k in candidate_cuts]
                poss=[q for q in poss if q and q['R']<cfg['largest_polar_radius']]
                if not poss:
                    trials.append(dict(h=h,reason='no positive trial outlet'));continue
                q=min(poss,key=lambda a:a['rank_score'])
                rec,_=physical_disk(fs,q,cfg)
                rec['h']=h;trials.append(rec)
                if rec['physical_score']<minv-1e-7:
                    ch=c.copy();minv=rec['physical_score'];next_i=q['i']
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                trials.append(dict(h=h,error=repr(exc)))
        log=dict(index=it,rank=int(np.linalg.matrix_rank(J)),singular_values=np.linalg.svd(A,compute_uv=False),
            correction=delta,old_score=bscore,trials=trials,accepted=ch is not None)
        if ch is not None:
            ctrl=ch;bscore=minv;jj=next_i
            subgrid=coarse[:ids[jj]+1];used=np.unique(np.r_[ids[:jj+1:cfg['work_stride']],ids[jj]])
            pp=o.out/('new-ncontrol-'+str(it)+'.npz')
            np.savez_compressed(pp,control=ctrl,cut=f0['t'][jj]);log['state']=meta(pp)
        rep['steps'].append(log);push('new-low-mode-correction',log)
        if ch is None:break
    # Fully separate RK4 gridding, additional radii and a genuine stereographic disk.
    times=np.unique(np.r_[fine[observation(fine,cfg['fine_radial'],cut,end)],coarse[ids]])
    fine=np.unique(np.r_[fine,times]);ix=np.searchsorted(fine,times)
    ff=evolve(bank,fine,ctrl,ix);rr=band_read(ff,cfg['output_angles'])
    comp=evolve(bank,coarse,ctrl,ids);u=np.searchsorted(times,coarse[ids])
    if not np.array_equal(times[u],coarse[ids]):raise ValueError('unable to compare same radii')
    rep['nested_error']={k:float(abs(ff[k][u]-comp[k]).max()) for k in ('p','v','acc','l','m','n')}
    # Also retain the physical cut actually accepted on the coarse correction path.
    old_i=int(np.argmin(abs(times-f0['t'][jj])))
    candidates,_=rank_caps(bank,ff,rr,cfg,cfg['final_caps'])
    cc=candidate(bank,ff,rr,old_i,cfg['output_angles'])
    if cc and not any(a['i']==old_i for a in candidates):candidates.append(cc)
    rep['fine_shoot_state']=save_shape(o,bank,ff,ctrl,'new-low-mode-volterra-and-all-frequency-shapes')
    rep['fine_all_mean']=rr['max_abs_angular_mean']
    rep['fine_area_screen']=area_summary(ff['t'],rr['area_ratio'])
    records=[];pick=None;score=np.inf
    for row in candidates:
        out,cap=physical_disk(ff,row,cfg,True)
        records.append(out)
        if out['physical_score']<score:
            pick=(row,cap);score=out['physical_score']
    rep['fine_positive_disks']=records
    push('fine-mean-and-caps',dict(maximum_angular_mean=rep['fine_all_mean'],
                    nested=rep['nested_error'],disks=records))
    if pick is None:
        rep['status']='complete independent grid; no eligible positive disk';return
    row,cp=pick;i=row['i'];R=row['R']
    pp=o.out/'new-positive-Robin-disk.npz'
    np.savez_compressed(pp,radius=R,alpha=row['alpha'],cut=row['cut'],modes=cp.modes,c=cp.c,
                         full_unit_rim_shear=cp.shear,control=ctrl)
    rep['chosen_disk_state']=meta(pp)
    rep['development']=world(bank,ff,i,cp,o.out)
    vv=next(q for q in records if q['i']==i)
    rep['physical_support']=support_read(o.out/'new-real-meridian-and-variable-cap-development.npz',
                max(vv['kappa'],vv['actual_disk']['maximum']/R,-vv['actual_disk']['minimum']/R))
    rep['chosen']=vv;rep['status']='completed true-rim free mean-Gauss shoot and whole spherical disk read'


def spread_mid(x):return (x[1:]+x[:-1])/2


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','old-summary','old-fields','rim-summary','rim','xyz','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    o=ap.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(o.config.read_bytes());start=time.perf_counter_ns()
    rep=dict(source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),status='entered',
             old_Cauchy_solves=0,old_positive_disk_solves=0,previous_33_24_7_8_4_fits=0,
             certified_true_cauchy_input=True,certified_closed_surface=False,
             scope='Rim polynomial has certified C0 error. New Volterra/Robin computations and the two spatial developments are finite diagnostics; no transfer of true root, full reach or same-g closure.')
    def push(name,payload):
        rep['science_ns']=time.perf_counter_ns()-start;dump(o.out/'summary.json',rep)
        print('GLOBAL_VOLTERRA_STAGE',name,json.dumps(clean(payload),allow_nan=False,separators=(',',':')),flush=True)
    try:
        run(o,cfg,rep,push);push('complete',rep.get('chosen',rep['status']))
        print('GLOBAL_VOLTERRA_RETURN',json.dumps(clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as e:
        rep.update(status='partial; available science saved',error=repr(e));push('error',repr(e));raise


if __name__=='__main__':main()
