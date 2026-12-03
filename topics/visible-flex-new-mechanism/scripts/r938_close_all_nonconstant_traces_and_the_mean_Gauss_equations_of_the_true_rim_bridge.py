"""Use the returned true-rim shoot and its actual positive cap, at new fixed bridge metrics.

The cap is read, rescaled and evaluated. No old Cauchy, Volterra shot, disk MA or fit is repeated.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly

import r938_shoot_the_true_J12_rim_with_mean_Gauss_and_a_free_spherical_Robin_cap as prior
from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import clean, digest, dump, spectrum


def integrals(y, f):
    """Cumulative Simpson with its same quadratic primitive at every midpoint."""
    shape = (-1,) + (1,) * (f.ndim-1)
    h = np.diff(y[::2]).reshape(shape)
    a, m, b = f[:-2:2], f[1::2], f[2::2]
    out = np.zeros_like(f)
    out[2::2] = np.cumsum(h*(a+4*m+b)/6, axis=0)
    out[1::2] = out[:-2:2] + h*(5*a+8*m-b)/24
    return out


def cut_bump(x, left, right, mode=0):
    q = np.clip((x-left)/(right-left), 0, 1)
    h = 64*(q*(1-q))**3
    dh = 192*q*q*(1-q)**2*(1-2*q)/(right-left)
    poly = np.polynomial.Legendre.basis(mode)
    return h*poly(2*q-1), dh*poly(2*q-1)+2*h*poly.deriv()(2*q-1)/(right-left)


def coefficients(samples):
    c = np.fft.rfft(samples, axis=-1) * (2/samples.shape[-1])
    c[...,0] /= 2
    return c


def roots(q, a, b):
    """Real roots of q*x*x+a*x+b, using the stable quadratic formula."""
    if abs(q) < 1e-14*max(1,abs(a),abs(b)):
        return [-b/a] if abs(a) > 1e-14 else ([0.] if abs(b) < 1e-11 else [])
    disc = a*a-4*q*b
    if disc < 0:
        return []
    z = -.5*(a+np.copysign(np.sqrt(disc),a))
    return [z/q,b/z] if z else [0.]


def packed(o, cfg):
    for key, value in cfg['input_sha256'].items():
        if digest(getattr(o,key)) != value:
            raise ValueError('changed input '+key)
    s = json.loads(o.shoot_summary.read_bytes())
    if (s.get('status') != 'completed true-rim free mean-Gauss shoot and whole spherical disk read'
            or s['fine_shoot_state']['sha256'] != digest(o.shoot)
            or s['chosen_disk_state']['sha256'] != digest(o.sphere)
            or s['source_sha256'] != cfg['shoot_source_sha256']):
        raise ValueError('different complete sixth result')
    pc = json.loads(o.previous_config.read_bytes())
    with np.load(o.shoot,allow_pickle=False) as f:
        st = {k:f[k].copy() for k in ('t','p','v','acc','l','m','n','control')}
    with np.load(o.sphere,allow_pickle=False) as f:
        capR, alpha, end = (float(f[x]) for x in ('radius','alpha','cut'))
        shear, dc, modes = (f[k].copy() for k in ('full_unit_rim_shear','c','modes'))
        if not np.array_equal(f['control'],st['control']):
            raise ValueError('different selected cap controls')
    bank = prior.Bank(o,pc,{})
    if st['t'][0] != bank.cut or st['l'].shape != (len(st['t']),1025):
        raise ValueError('wrong fixed bridge or angular band')
    hit=np.flatnonzero(st['t']==end)
    if len(hit)!=1:
        raise ValueError('selected cap is absent from the full returned meridian')
    for key in ('t','p','v','acc','l','m','n'):
        st[key]=st[key][:int(hit[0])+1]
    cap = prior.Positive(capR,alpha,shear/capR,pc)
    if not np.array_equal(cap.modes,modes):
        raise ValueError('different cap basis')
    cap.c = dc
    nu = cfg['full_angles']
    rim = coefficients(cap.field(np.array([1.]),nu,0.)[:,0])[:,:1025]
    # Reflection is exact for the specified real cap basis; record deletion of FFT roundoff.
    parity = max(abs(rim[[0,2]].imag).max(),abs(rim[1].real).max())
    if parity>1e-10:
        raise ValueError('unexpected meridian reflection at the physical cap')
    rim[[0,2]] = rim[[0,2]].real
    rim[1] = 1j*rim[1].imag
    # Dense old spans and fast true inlet end-layer breakpoints are retained. Each new
    # independent quadrature grid also has its own interior points in every such span.
    cgeom=s['chosen']['actual_disk']
    cap.sampled_shape_max=max(abs(cgeom['maximum']),abs(cgeom['minimum']))
    return bank,st,cap,rim,float(parity)


class Bridge:
    def __init__(self, bank, st, cap, rim, cfg, stretch, scale, refine, frozen=None):
        self.cfg,self.bank,self.st,self.cap = cfg,bank,st,cap
        self.scale,self.stretch = scale,stretch
        left,end = bank.cut,float(st['t'][-1])
        length = end-left
        source = st['t']
        fix = [0]
        for i in range(1,len(source)-1):
            if source[i]-source[fix[-1]] >= cfg['meridian_knot_spacing'] and end-source[i]>=cfg['meridian_knot_spacing']*.55:
                fix.append(i)
        fix.append(len(source)-1)
        knots=np.array([st[k][fix] for k in ('p','v','acc')]).T.copy()
        knots[0]=[bank.p0,bank.v0,3*bank.tstar**2/16]
        self.ps = BPoly.from_derivatives(source[fix],knots)
        self.profile_restore = [float(abs(self.ps(source,j)-st[key]).max()) for j,key in enumerate(('p','v','acc'))]
        origin = np.unique(np.r_[bank.old_grid,bank.Bfix,source[fix],source,
                  left+length*np.array([0,.05,.13,.18,.22,.25,.28,.36,.38,.4,.49,.5,.55,.58,.62,.7,.72,.76,.84,.87,.92,1]),
                  np.linspace(left,end,cfg['metric_radii']),left,end])
        origin = origin[(origin>=left)&(origin<=end)]
        # Remove roundoff-only separations between breakpoints, smaller than the stated
        # machine-level merge bound; report the number and still include exact endpoints.
        keep = np.r_[True,np.diff(origin)>1e-12]
        self.merged = int(len(origin)-keep.sum())
        origin=origin[keep];origin[0]=left;origin[-1]=end
        if refine==2:
            origin=np.sort(np.r_[origin,(origin[1:]+origin[:-1])/2])
        self.y=np.sort(np.r_[origin,(origin[1:]+origin[:-1])/2])
        y=self.y
        x=(y-left)/length
        c=2*(1-stretch)
        self.t=left+(1-c/2)*(y-left)+c*length*np.sin(2*np.pi*x)/(4*np.pi)
        self.speed=1-c*np.sin(np.pi*x)**2
        d2=-c*np.pi*np.sin(2*np.pi*x)/length
        if self.speed.min()<=0:
            raise ValueError('folded physical meridian')
        # Change the pole scale with zero first and second jets in the transfer term.
        g=x**3*(10-15*x+6*x*x)
        g1=30*x*x*(1-x)**2/length
        g2=60*x*(1-x)*(1-2*x)/length**2
        dP=(scale-1)*st['p'][-1]
        # Correct the terminal metric curvature to the actual sphere; distribute its
        # correction over the last 30% with a C2 ramp and unchanged terminal p,p'.
        a=np.clip((x-.7)/.3,0,1)
        u=a**3*(10-15*a+6*a*a)
        u1=30*a*a*(1-a)**2/(.3*length)
        u2=60*a*(1-a)*(1-2*a)/(.3*length)**2
        dA=-scale*st['p'][-1]/(scale*cap.R)**2-st['acc'][-1]
        d=y-end
        self.p=self.ps(y)+dP*g+dA*.5*d*d*u
        py=self.ps(y,1)+dP*g1+dA*(d*u+.5*d*d*u1)
        pyy=self.ps(y,2)+dP*g2+dA*(u+2*d*u1+.5*d*d*u2)
        self.v=py/self.speed
        self.acc=(pyy-self.v*d2)/self.speed**2
        if self.p.min()<.12 or not np.isfinite(self.acc).all():
            raise ValueError('invalid new positive metric')
        self.g=self.v/self.p
        self.A=self.p*self.acc-self.v**2
        self.rim=rim/scale
        self.R=scale*cap.R
        self.L0=bank.L0[0];self.M0=bank.M0
        self.target=self.p[-1]*self.rim[0,0].real
        if not (np.isfinite([self.L0,self.target]).all() and self.L0>0 and self.target>0):
            raise ValueError('positive signed endpoint branch required')
        self.nl=cfg['angular_controls']
        self.ids=np.unique(np.r_[0,np.searchsorted(y,np.linspace(left,end,cfg['observations'])),len(y)-1])
        kr=np.arange(1,1025)*2
        self.base_read=[np.zeros((len(self.ids),1025),complex) for _ in range(3)]
        # Low nonconstant modes are retained at all nodes for exact mean reconstruction
        # under any candidate. High frequencies enter the fixed contribution.
        self.low=np.zeros((3,len(y),self.nl),float)
        self.bmean=-self.acc+(self.M0**2)/self.p**3
        self.moment_shapes=[]
        for a0,a1 in ((.05,.38),(.18,.55),(.38,.76),(.62,.92),(.13,.87)):
            f,fp=cut_bump(x,a0,a1)
            self.moment_shapes.append((f,fp/length))
        # Read only the frozen scalar spline and already accepted controls in chunks.
        # The original Volterra solver is never called.
        vals=np.empty((len(y),1024)); diff=np.empty_like(vals)
        for j in range(0,len(y),32):
            a0,b0,_=bank.eval_layout(y[j:j+32],st['control'])
            vals[j:j+32]=a0[:,1:]
            diff[j:j+32]=b0[:,1:]*kr
        self.corr_choices=[];self.corr_weights=[]
        # Right Hermite correction to M and dM/dy, supported in the last quarter.
        right=.72; w=(1-right)*length
        q=np.clip((x-right)/(1-right),0,1)
        u=q**3*(10-15*q+6*q*q);u1=30*q*q*(1-q)**2/w
        h=(y-end)*u;h1=u+(y-end)*u1
        for j in range(0,1024,48):
            sl=slice(j,min(1024,j+48));ix=np.arange(1024)[sl];k=kr[sl]
            base=vals[:,sl];db=diff[:,sl]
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
            for region,(aa,bb) in enumerate(((.05,.49),(.28,.70),(.5,.92))):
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

    def nonzero(self,z):
        d=self.low.astype(complex)
        for zi,(j,a) in zip(z,self.columns,strict=True):
            if zi:d[:,:,j]+=zi*a
        return d

    def candidate_fields(self,z,full=False):
        L,B,N=self.nonzero(z)
        Lb,Bb,Nb=self.low
        mean=self.bmean+.5*((abs(B)**2-Bb**2)/self.p[:,None]**3-(L*N.conj()).real+Lb*Nb).sum(axis=1)
        w=self.L0**2+2*integrals(self.y,self.v*self.speed*mean)
        if not full:return w,mean
        if not np.isfinite(w).all() or w.min()<=1e-9:
            raise ArithmeticError('nonpositive or nonfinite squared mean at a quadrature node')
        ii=self.ids;p=self.p[ii,None]
        aa,bb,cc=[f.copy() for f in self.base_read]
        aa[:,1:1+self.nl]=L[ii]/p;bb[:,1:1+self.nl]=1j*B[ii]/p**2;cc[:,1:1+self.nl]=N[ii]
        aa[:,0]=np.sqrt(w[ii])/p[:,0];bb[:,0]=self.M0/p[:,0]**2;cc[:,0]=mean[ii]/np.sqrt(w[ii])
        return dict(t=self.t[ii],p=p[:,0],v=self.v[ii],acc=self.acc[ii],l=aa,m=bb,n=cc),float(w.min()),float(w[-1]-self.target**2)

    def end_polynomial(self):
        z=np.zeros(len(self.columns))
        const=self.candidate_fields(z)[0][-1]-self.target**2
        g=np.zeros(len(z));a=np.zeros((len(z),len(z)))
        factor=self.v*self.speed
        for i,(k,(L,B,N)) in enumerate(self.columns):
            l,b,n=self.low[:,:,k]
            g[i]=integrals(self.y,factor*(2*(b*B.conj()).real/self.p**3-(L*n+l*N.conj()).real))[-1]
            for j,(h,(dll,db,dn)) in enumerate(self.columns[:i+1]):
                if h!=k:continue
                t=((B*db.conj()).real/self.p**3-.5*(L*dn.conj()+dll*N.conj()).real)
                a[i,j]=a[j,i]=integrals(self.y,factor*t)[-1]
        return float(const),g,a


def quadratic(q,z):
    c,g,A=q
    return float(c+g@z+z@A@z)


def project(q,z):
    c,g,A=q
    r=quadratic(q,z)
    if abs(r)<2e-13:
        return z
    d=g+2*A@z
    v=np.linalg.norm(d)
    if v<1e-13:
        return None
    d/=v
    rr=roots(d@A@d,v,r)
    return z+min(rr,key=abs)*d if rr else None


def extremal_on_ball(A,g,radius):
    """A finite trust-region extremizer, including the singular hard case."""
    e,V=np.linalg.eigh(A)
    h=V.T@g*.5
    lo=max(0.,-float(e[0]))
    den=e+lo
    singular=abs(den)<1e-11*max(1.,abs(e).max(),lo)
    x=np.divide(-h,den,out=np.zeros_like(h),where=~singular)
    if (not singular.any() or np.linalg.norm(h[singular])<1e-10) and np.linalg.norm(x)<=radius:
        if lo>0:
            q=np.flatnonzero(singular)
            if len(q):x[q[0]]+=np.sqrt(max(0.,radius**2-x@x))
        return V@x
    hi=max(1.,2*lo+1.)
    while np.linalg.norm(h/(e+hi))>radius:
        hi*=2
    for _ in range(84):
        mid=(lo+hi)/2
        if mid==lo or mid==hi:break
        if np.linalg.norm(h/(e+mid))>radius:lo=mid
        else:hi=mid
    return V@(-h/(e+hi))


def root_bank(model):
    c,g,A=model.quad
    e,V=np.linalg.eigh(A);D=len(g)
    dirs=[g,np.linalg.lstsq(A,g,rcond=1e-9)[0],*V.T,*np.eye(D)]
    # The portion of the descent direction in each parity space is evaluated
    # independently. Mixed directions are necessary at a symmetric equilibrium.
    rng=np.random.default_rng(20261203)
    dirs.extend(rng.standard_normal((48,D)))
    ra=model.cfg['root_norm_limit']
    za=extremal_on_ball(A,g,ra);zb=extremal_on_ball(-A,-g,ra)
    va=quadratic(model.quad,za);vb=quadratic(model.quad,zb)
    line=zb-za
    bases=[za+t*line for t in roots(line@A@line,(g+2*A@za)@line,va) if 0<=t<=1]
    dirs.extend((za,zb))
    for row in dirs:
        length=np.linalg.norm(row)
        if length<1e-13:continue
        d=row/length
        for x in roots(d@A@d,g@d,c):
            z=x*d
            if np.linalg.norm(z)<=model.cfg['root_norm_limit'] and all(np.linalg.norm(z-v)>1e-8 for v in bases):
                bases.append(z)
    bases.sort(key=np.linalg.norm)
    return bases,dict(zero=c,linear_norm=np.linalg.norm(g),eigenvalues=e,
                      within_norm=len(bases),norm_limit=ra,finite_signed_ball_extrema=[va,vb],
                      extremizers=[za,zb])


class Work:
    def __init__(self,m):
        self.m=m
        n=m.cfg['work_angles']
        self.i=np.unique(np.r_[np.arange(0,len(m.ids),m.cfg['work_stride']),len(m.ids)-1])
        self.base=[prior.sample(c[self.i],n,.23) for c in m.base_read]
        self.Y=m.ids[self.i]
        angle=np.pi*(np.arange(n)+.23)/n
        self.phi=np.exp(2j*np.arange(1,m.nl+1)[:,None]*angle)
        self.radw=np.sqrt(np.gradient(m.t[self.Y])/(m.t[-1]-m.t[0]))
        self.radw/=np.linalg.norm(self.radw)
        self.n=n

    def work_field(self,z):
        m=self.m
        w,mean=m.candidate_fields(z)
        if not np.isfinite(w).all() or w.min()<=1e-9:
            return None
        Y=self.Y
        l,B,n=[a.copy() for a in self.base]
        # The array base_read contains the complete fixed nonzero spectrum and zero
        # for all three means; low-control increments and the newly solved means follow.
        l+=np.sqrt(w[Y,None])/m.p[Y,None];B+=m.M0/m.p[Y,None]**2;n+=mean[Y,None]/np.sqrt(w[Y,None])
        delta=np.zeros((3,len(Y),m.nl),complex)
        for v,(j,a) in zip(z,m.columns,strict=True):
            if v:delta[:,:,j]+=v*a[:,Y]
        l+=(delta[0]@self.phi).real/m.p[Y,None]
        B+=(1j*delta[1]@self.phi).real/m.p[Y,None]**2
        n+=(delta[2]@self.phi).real
        return w,mean,l,B,n

    def residual(self,z):
        m=self.m;state=self.work_field(z)
        if state is None:return None
        w,mean,l,B,n=state
        E=l*n-B*B+(m.acc[self.Y]/m.p[self.Y])[:,None]
        lo,hi=spectrum(l,B,n)
        weight=self.radw[:,None]/np.sqrt(self.n)
        return np.r_[ (E*weight).ravel(),(.16*np.maximum(0,np.maximum(abs(lo),abs(hi))-3.4)*weight).ravel() ]

    def jacobian(self,z):
        m=self.m;Y=self.Y
        w,mean,l,mix,n=self.work_field(z)
        L,B,N=m.nonzero(z)
        L0=np.sqrt(w)
        d=(l-n)/2;rad=np.hypot(d,mix);lo,hi=spectrum(l,mix,n)
        peak=np.maximum(abs(lo),abs(hi))
        weight=self.radw[:,None]/np.sqrt(self.n)
        rows=[]
        for j,(dl,db,dn) in m.columns:
            dmean=(B[:,j]*db.conj()).real/m.p**3-.5*(dl*N[:,j].conj()+L[:,j]*dn.conj()).real
            dmeanL=integrals(m.y,m.v*m.speed*dmean)/L0
            dmeanN=(dmean-mean*dmeanL/L0)/L0
            phase=self.phi[j,None,:]
            aa=((dl[Y,None]*phase).real+dmeanL[Y,None])/m.p[Y,None]
            bb=(1j*db[Y,None]*phase).real/m.p[Y,None]**2
            cc=(dn[Y,None]*phase).real+dmeanN[Y,None]
            de=n*aa+l*cc-2*mix*bb
            dr=np.divide(d*(aa-cc)/2+mix*bb,rad,out=np.zeros_like(rad),where=rad>1e-12)
            dc=(aa+cc)/2
            dp=np.where(abs(lo)>abs(hi),np.sign(lo)*(dc-dr),np.sign(hi)*(dc+dr))
            rows.append(np.r_[(de*weight).ravel(),(.16*(peak>3.4)*dp*weight).ravel()])
        return np.column_stack(rows)


def optimize(m,work,start):
    cfg=m.cfg
    z=start.copy();log=[];step=cfg['difference']
    for it in range(cfg['projected_steps']):
        r=work.residual(z);c,g,A=m.quad
        grad=g+2*A@z
        if np.linalg.norm(grad)<1e-10:
            log.append(dict(stop='scalar root is singular'));break
        # QR gives a reproducible tangent basis to the complete scalar quadric.
        Q=np.linalg.qr(grad[:,None],mode='complete')[0][:,1:]
        J=work.jacobian(z)@Q
        check=None
        if it==0 and Q.shape[1]:
            d=Q[:,0]
            zp,zm=(project(m.quad,z+pm*step*d) for pm in (1,-1))
            if zp is not None and zm is not None:
                rp,rm=work.residual(zp),work.residual(zm)
                if rp is not None and rm is not None:
                    fd=(rp-rm)/(2*step)
                    half=len(fd)//2
                    check=dict(Gauss_relative=np.linalg.norm(fd[:half]-J[:half,0])/max(1,np.linalg.norm(fd[:half])),
                               all_relative=np.linalg.norm(fd-J[:,0])/max(1,np.linalg.norm(fd)))
                    if check['Gauss_relative']>2e-4:raise ArithmeticError('actual tangent Gauss Jacobian mismatch')
        jj=np.linalg.norm(J,axis=0)
        S=1/np.maximum(jj,.005);JS=J*S
        dt=-np.linalg.solve(JS.T@JS+cfg['damping']**2*np.eye(len(S)),JS.T@r)*S
        direction=Q@dt
        direction/=max(1,np.linalg.norm(direction)/cfg['step_norm'])
        trials=[];best=z;val=np.linalg.norm(r)
        for h in (1.,.5,.25,.125):
            q=project(m.quad,z+h*direction)
            if q is None:continue
            rr=work.residual(q)
            if rr is None:continue
            score=np.linalg.norm(rr)
            trials.append(dict(h=h,score=score,endpoint=quadratic(m.quad,q)))
            if score<val-1e-8:best=q;val=score
        log.append(dict(i=it,before=np.linalg.norm(r),after=val,trials=trials,used_directions=Q.shape[1],Jacobian_check=check))
        if best is z:break
        z=best
    return z,log


def numerical_read(model,z):
    f,wm,res=model.candidate_fields(z,True)
    cfg=model.cfg
    br=prior.band_read(f,cfg['full_angles'])
    rleft=model.bank.rim;rr=model.rim
    def trace(side,target):
        diff=np.array([f[k][side]-target[j] for j,k in enumerate(('l','m','n'))])
        diffval=prior.fft_field(diff,cfg['full_angles'],.37)
        return dict(all_angles=np.max(abs(diffval),axis=1),DC=diff[:,0].real,
                    sum_nonconstant_coefficients=abs(diff[:,1:]).sum(axis=1))
    return f,dict(sampled_squared_mean_min=wm,direct_endpoint_squared=res,
                  analytic_quadratic_endpoint=quadratic(model.quad,z),
                  left=trace(0,rleft),right=trace(-1,rr),
                  endpoint_metric_curvature=[-f['acc'][0]/f['p'][0],-f['acc'][-1]/f['p'][-1],1/model.R**2],
                  angular_mean=br['max_abs_angular_mean'],Gauss_rms=br['rms_prefix'][-1],
                  Gauss_peak=br['gauss_peak_prefix'][-1],peak_t=float(f['t'][np.argmax(br['circle_peak'])]),
                  kappa=br['kappa_prefix'][-1],angular_energy_groups=br['power_prefix'][-1],
                  start_area=br['area_ratio'][0],end_area=br['area_ratio'][-1],
                  radial_nodes=len(f['t']),angular_nodes=cfg['full_angles'])


def record_stage(model,work,path):
    bases,qr=root_bank(model)
    trials=[]
    for z in bases[:model.cfg['max_root_reads']]:
        r=work.residual(z)
        if r is not None:
            trials.append((float(np.linalg.norm(r)),z))
    qr['positive_read_count']=len(trials)
    key=path/'scalar-root-proposals.npz'
    np.savez_compressed(key,all_proposed=np.asarray(bases).reshape((-1,len(model.columns))),
             positive_tested=np.asarray([z for score,z in trials]).reshape((-1,len(model.columns))),
             positive_scores=np.asarray([score for score,z in trials]))
    qr['saved_proposals']=prior.meta(key)
    if trials:
        trials.sort(key=lambda a:a[0]);z=trials[0][1]
        qr['initial_best_score']=trials[0][0]
        z,log=optimize(model,work,z)
        qr['projected_steps']=log
    else:
        z=np.zeros(len(model.columns))
        qr['scope']='No sampled eligible scalar root in proposal bank; unchanged zero-control diagnostic retained.'
    return z,qr


def cap_scaled(model,cap):
    cc=prior.Positive(model.R,cap.a,cap.shear/model.R,cap.cfg)
    cc.c=cap.c.copy()
    return cc


def run(o,cfg,report,push):
    bank,st,cap,rim,parity=packed(o,cfg)
    report['cap_transform_rim_symmetrization']=parity
    report['designs']=[]
    for idx,(stretch,scale) in enumerate(cfg['physical_bridges']):
        path=o.out/('fixed-meridian-'+str(idx));path.mkdir(exist_ok=True)
        record=dict(folder=path.name,stretch=stretch,cap_scale=scale,from_true_rim=True)
        report['designs'].append(record)
        coarse=Bridge(bank,st,cap,rim,cfg,stretch,scale,1)
        w=Work(coarse)
        z,qr=record_stage(coarse,w,path)
        record.update(quadric=qr,columns=coarse.fs,profile_restore=coarse.profile_restore,
                      merged_close_radii=coarse.merged,coarse_integral_nodes=len(coarse.y))
        np.savez_compressed(path/'complete-frozen-controls-and-scalar.npz',z=z,constant=coarse.quad[0],
                            linear=coarse.quad[1],quadratic=coarse.quad[2],mode_names=np.asarray(coarse.fs,dtype=str),
                            stretch=stretch,cap_scale=scale,profile_restore=coarse.profile_restore,**coarse.design)
        record['control_state']=prior.meta(path/'complete-frozen-controls-and-scalar.npz')
        try:
            _,rec=numerical_read(coarse,z);record['coarse']=rec
        except ArithmeticError as exc:
            record['coarse_error']=repr(exc)
        push('coarse',dict(index=idx,quadric=qr,read=record.get('coarse')))
        design=coarse.design
        del w,coarse
        held=Bridge(bank,st,cap,rim,cfg,stretch,scale,2,frozen=design)
        try:
            _,same=numerical_read(held,z);record['identical_physical_control_fine']=same
        except ArithmeticError as exc:record['identical_physical_control_fine_error']=repr(exc)
        del held
        fine=Bridge(bank,st,cap,rim,cfg,stretch,scale,2)
        record['rediscretized_space_change']=dict(bump_choice_count=int(np.count_nonzero(fine.design['which']!=design['which'])),
                    right_amplitude_max=abs(fine.design['weights']-design['weights']).max(),
                    colfac_max=abs(fine.design['colfac']-design['colfac']).max(),norm_max=abs(fine.design['norm']-design['norm']).max())
        delta=quadratic(fine.quad,z)
        record['rediscretized_same_z_scalar']=delta
        record['fine_integral_nodes']=len(fine.y)
        # First report the same archived coarse vector; a single scalar adjustment on
        # the independent quadrature is recorded separately, never hidden in refinement.
        if 'coarse' in record:
            try:
                _,frozen=numerical_read(fine,z);record['rediscretized_same_z_fine']=frozen
            except ArithmeticError as exc:record['rediscretized_same_z_fine_error']=repr(exc)
        root=project(fine.quad,z) if qr['positive_read_count'] else None
        admitted=root is not None
        if root is None:
            record['status']='no admitted whole scalar root; read unprojected archived controls'
            root=z.copy()
            push('held',dict(index=idx,status=record['status'],scalar=delta))
        try:
            f,rec=numerical_read(fine,root)
        except ArithmeticError as exc:
            record['status']='independent squared-mean test failed'
            push('held',dict(index=idx,status=record['status'],error=repr(exc)));continue
        rec['scalar_projection_move']=np.linalg.norm(root-z)
        record['fine']=rec
        if admitted and abs(rec['direct_endpoint_squared'])>2e-8:
            raise ArithmeticError('polarized scalar root disagrees with direct mean quadrature')
        cp=cap_scaled(fine,cap)
        np.savez_compressed(path/'hard-trace-all-mean-shapes.npz',**f,root=root,
                    y=fine.y[fine.ids],cap_R=cp.R,cap_alpha=cp.a,
                    radius_profile_knots=fine.ps.x,radius_profile_coefficients=fine.ps.c,
                    squared_terminal_target=fine.target**2,absolute_inlet=bank.rim_time,**fine.design)
        record['field_state']=prior.meta(path/'hard-trace-all-mean-shapes.npz')
        record['development']=prior.world(bank,f,len(f['t'])-1,cp,path)
        prior_cap=cap.sampled_shape_max
        record['support']=prior.support_read(path/'new-real-meridian-and-variable-cap-development.npz',
                                           max(rec['kappa'],prior_cap/cp.R))
        record['scalar_root_admitted']=admitted
        record['status']=('whole new finite geometry and registered spatial tracks read' if admitted else
                         'unprojected archived-control geometry read with unresolved endpoint scalar')
        push('geometry',dict(index=idx,status=record['status'],read=rec,
                             development=record['development'],support=record['support']))
    report['status']='finished every newly fixed hard-trace mean-Gauss bridge geometry'


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','previous-config','old-summary','old-fields','rim-summary','rim','xyz',
                'shoot-summary','shoot','sphere','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());o.out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    report=dict(source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),status='entered',
             old_cauchy_steps=0,old_volterra_integrations=0,old_disk_MA_solves=0,old_nonlinear_fits=0,
             scope='Finite quadrature, squared-mean positivity only on all quadrature nodes. Frozen physical M and reclosed fine controls are separate. No verified continuous closed carrier, reach or material macro result.')
    def push(name,payload):
        report['science_ns']=time.perf_counter_ns()-start;dump(o.out/'summary.json',report)
        print('FIXED_MEAN_STAGE',name,json.dumps(clean(payload),allow_nan=False,separators=(',',':')),flush=True)
    try:
        run(o,cfg,report,push);push('complete',report['status'])
        print('FIXED_MEAN_RETURN',json.dumps(clean(report),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as exc:
        report.update(status='partial; saved geometry and scalar states retained',error=repr(exc))
        push('error',repr(exc));raise


if __name__=='__main__':main()
