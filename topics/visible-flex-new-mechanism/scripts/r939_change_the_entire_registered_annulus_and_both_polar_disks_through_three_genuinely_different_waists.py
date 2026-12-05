"""Move both true polar disks and the registered Cartesian annulus while fitting a single radial metric."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.spatial import cKDTree

import r939_develop_two_genuinely_widened_negative_shoulders_and_join_them_to_the_same_polar_caps_by_one_complete_spatial_field as parent

import r939_recover_all_six_cartesian_derivatives_of_the_widened_shoulders_by_two_exact_periodic_integrals_in_original_material_arclength as arc

G=parent.graph
PER=2*np.pi
AXES=((1,1),(1,2),(2,2))


def product(f,g):
    """Product of real six-jets, allowing a separate vector or coefficient dimension."""
    a,b,c,d,e,h=f
    A,B,C,D,E,H=g
    return np.stack((a*A,b*A+a*B,c*A+a*C,d*A+2*b*B+a*D,
                     e*A+b*C+c*B+a*E,h*A+2*c*C+a*H))


def pulled(w,p,a):
    """Full symmetric two-jet of a scalar, vector or linear trial after changing both coordinates."""
    w=np.asarray(w)
    tail=(1,)*(w.ndim-2)
    def expand(t):
        return t.reshape((len(t),)+tail)
    qx,qu,qxx,qxu,quu=map(expand,p[1:])
    ax,au,axx,axu,auu=map(expand,a[1:])
    y,t,u,tt,tu,uu=w
    def second(q1,a1,q2,a2,qq,aa):
        return tt*q1*q2+tu*(q1*a2+a1*q2)+uu*a1*a2+t*qq+u*aa
    return np.stack((y,t*qx+u*ax,t*qu+u*au,
                     second(qx,ax,qx,ax,qxx,axx),second(qx,ax,qu,au,qxu,axu),
                     second(qu,au,qu,au,quu,auu)))


class Family:
    def __init__(self,leg,clock,options,tau,fit):
        self.leg=leg;self.clock=clock;self.options=options;self.tau=tau;self.fit=fit
        lo,hi=fit['unchanged_parameter_collars']
        breaks=np.array(fit['interior_knots'])
        if not 0<lo<breaks[0]<breaks[-1]<hi<1:raise ValueError('Disordered radial support')
        self.knots=np.r_[[lo]*6,breaks,[hi]*6]
        n=len(self.knots)-6
        self.raw=BSpline(self.knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.nrad=n-6
        self.cf=np.array(fit['even_frequencies'])
        self.sf=self.cf[self.cf>0]
        self.terms=[(self.cf,False)]*4+[(self.sf,True)]
        self.sections=[];k=0
        for freq,_ in self.terms:
            q=self.nrad*len(freq);self.sections.append(slice(k,k+q));k+=q
        self.size=k
        self.R=float(fit['containing_radius'])

    def basis(self,x,u,which):
        freq,sine=self.terms[which]
        rot=u[:,None]*freq
        v=np.sin(rot) if sine else np.cos(rot)
        d=(np.cos(rot) if sine else -np.sin(rot))*freq
        radial=[np.nan_to_num(self.raw(x,order),nan=0.) for order in (0,1,2)]
        out=[]
        for rr,aa in ((0,v),(1,v),(0,d),(2,v),(1,d),(0,-freq**2*v)):
            out.append((radial[rr][:,:,None]*aa[:,None,:]).reshape(len(x),-1))
        return np.stack(out)

    def bounds(self,c):
        coeff=[];value=[]
        for k,(freq,_) in enumerate(self.terms):
            raw=c[self.sections[k]].reshape(self.nrad,len(freq))
            t=np.pad(raw,((3,3),(0,0)))
            coeff.append(t);value.append(abs(t).sum(axis=1).max())
        cc=coeff[3];n=len(cc);idx=np.arange(n-1)
        den=self.knots[idx+6]-self.knots[idx+1]
        derivative=np.divide(5*np.diff(cc,axis=0),den[:,None],
                             out=np.zeros_like(cc[:-1]),where=den[:,None]>0)
        qmin=float(min(1.,np.min(1+derivative[:,0]-abs(derivative[:,1:]).sum(axis=1))))
        amin=float(np.min(1-abs(coeff[4]*self.sf).sum(axis=1)))
        norm=float(np.hypot(max(value[0],value[1]),value[2]))
        return qmin,amin,norm

    def world(self,q,u,c,linear):
        X,gate=self.leg.field(q,u)
        b=self.basis(q,u,0)
        m=-sum(product(X[:,:,k],X[:,:,k]) for k in range(3))/(2*self.R)
        m[0]+=self.R/2
        velocity=np.stack((product(m,X[:,:,0])/self.R,
                           self.tau*product(m,X[:,:,1])/self.R,m),axis=-1)
        Y=X.copy();columns=[] if linear else None
        for k in range(3):
            a=b@c[self.sections[k]]
            Y[:,:,k]+=product(velocity[:,:,k],a)
            if linear:
                columns.append(product(velocity[:,:,k,None],b))
        return Y,columns,gate

    def material(self,x,u,c,linear=False):
        radial=self.basis(x,u,3);identq=G.Jet(x,1.,0.).a;identa=G.Jet(u,0.,1.).a
        p=identq+radial@c[self.sections[3]]
        angular=self.basis(p[0],u,4);vpre=angular@c[self.sections[4]]
        a=identa+pulled(vpre,p,identa)
        Y,Z,gate=self.world(p[0],a[0],c,linear)
        W=pulled(Y,p,a)
        jt=p[1]*a[2]-p[2]*a[1]
        if not linear:return W,jt
        n=len(x);J=np.zeros((2,n,3,self.size))
        for k,z in enumerate(Z):
            col=pulled(z,p,a)
            J[:,:,k,self.sections[k]]=col[1:3]
        Dq=radial[:3];Da=np.zeros_like(Dq)
        Da[0]=vpre[1,:,None]*Dq[0]
        for j in (1,2):
            Da[j]=(vpre[3]*p[j]+vpre[4]*identa[j])[:,None]*Dq[0]+vpre[1,:,None]*Dq[j]
        aCol=pulled(angular,p,identa)
        for j in (1,2):
            qt=(Y[3]*p[j,:,None]+Y[4]*a[j,:,None])
            at=(Y[4]*p[j,:,None]+Y[5]*a[j,:,None])
            rcol=(qt[:,:,None]*Dq[0,:,None,:]+at[:,:,None]*Da[0,:,None,:]+
                  Y[1,:,:,None]*Dq[j,:,None,:]+Y[2,:,:,None]*Da[j,:,None,:])
            J[j-1,:,:,self.sections[3]]=rcol
            J[j-1,:,:,self.sections[4]]=at[:,:,None]*aCol[0,:,None,:]+Y[2,:,:,None]*aCol[j,:,None,:]
        return W,jt,J

    def metric(self,x,u,c,linear):
        value=self.material(x,u,c,linear);W=value[0]
        L=self.options['bridge_length'];b,h,q,H=self.options['cap']
        P,_=parent.clock_values(self.clock,b/h,h*q,L,x)
        T=W[1:3].transpose(1,0,2)/np.stack((np.full_like(P,L),P),axis=1)[:,:,None]
        Gmat=T@T.transpose(0,2,1);mu,V=np.linalg.eigh(Gmat)
        if mu.min()<=0:raise ArithmeticError('Nonregular material frame')
        residual=np.log(mu)
        if not linear:return residual,W,value[1]
        dT=value[2].transpose(1,0,2,3)/np.stack((np.full_like(P,L),P),axis=1)[:,:,None,None]
        rays=np.einsum('nri,nrd->nid',V,T)
        moved=np.einsum('nri,nrdk->nidk',V,dT)
        J=2*np.einsum('nid,nidk->nik',rays,moved)/mu[:,:,None]
        return residual,W,value[1],J

    def geometry(self,x,u,c,linear):
        Y,Z,_=self.world(x,u,c,linear)
        T=Y[1:3].transpose(1,0,2);g=T@T.transpose(0,2,1)
        n=parent.normal(Y);ii=np.zeros_like(g)
        ii[:,0,0]=-np.sum(n*Y[3],axis=1);ii[:,0,1]=ii[:,1,0]=-np.sum(n*Y[4],axis=1)
        ii[:,1,1]=-np.sum(n*Y[5],axis=1);li=np.linalg.inv(np.linalg.cholesky(g))
        k,V=np.linalg.eigh(li@ii@li.transpose(0,2,1));A=li.transpose(0,2,1)@V
        if not linear:return Y,n,k
        J=np.zeros((len(x),2,self.size))
        for d,z in enumerate(Z):
            dncoef=-np.einsum('nij,njk->nik',np.linalg.inv(g),
                              z[1:3].transpose(1,0,2)*n[:,None,d,None])
            dn=np.einsum('nrd,nrk->ndk',T,dncoef)
            for i in (0,1):
                p,a=A[:,0,i],A[:,1,i]
                y2=p[:,None]**2*Y[3]+2*(p*a)[:,None]*Y[4]+a[:,None]**2*Y[5]
                dz2=p[:,None]**2*z[3]+2*(p*a)[:,None]*z[4]+a[:,None]**2*z[5]
                t1=p*T[:,0,d]+a*T[:,1,d]
                dt1=p[:,None]*z[1]+a[:,None]*z[2]
                J[:,i,self.sections[d]]=(-np.einsum('nd,ndk->nk',y2,dn)-n[:,d,None]*dz2-
                                            2*(k[:,i]*t1)[:,None]*dt1)
        return Y,n,k,J

def grid(nr,nu,phase,extra):
    xs=np.unique(np.r_[(np.arange(nr)+.25+.2*phase)/nr,extra,0.,1.])
    us=PER*(np.arange(nu)+.137+.31*phase)/nu
    x,u=np.meshgrid(xs,us,indexing='ij')
    return x.ravel(),u.ravel()


def contacts(Y,N,hard,r,per_sign):
    X=np.concatenate((Y[0],hard[0]));n=np.concatenate((N,hard[1]))
    npair=len(X);X=np.vstack((X,-X));n=np.vstack((n,-n));tree=cKDTree(X)
    pairs=[];peaks=[]
    for sg in (-1,1):
        dist,target=tree.query(X[:npair]+sg*r*n[:npair],k=min(32,len(X)))
        chord=np.linalg.norm(X[target]-X[:npair,None,:],axis=2)
        dist=np.where((chord>.055)&((np.arange(npair)<len(Y[0]))[:,None]|
                      (target%npair<len(Y[0]))),dist,np.inf)
        best=np.argmin(dist,axis=1);source=np.arange(npair);near=dist[source,best]
        peaks.append(float(max(0.,r-near.min())))
        # Take genuinely distinct source/target pairs. Very close neighboring material samples are held separately.
        selected=[];spos=[]
        for i in np.argsort(near):
            if not np.isfinite(near[i]) or near[i]>r+.008:break
            if spos and np.linalg.norm(np.asarray(spos)-X[i],axis=1).min()<.045:continue
            j=int(target[i,best[i]]);selected.append((int(i),j,sg));spos.append(X[i])
            if len(selected)==per_sign:break
        pairs+=selected
    return X,n,npair,pairs,peaks


def shape_rows(f,x,u,c,hard,want):
    fit=f.fit;r=fit['tube_radius']
    val=f.geometry(x,u,c,want);Y,n,k=val[:3];X,N,npair,pairs,peaks=contacts(Y,n,hard,r,fit['contact_count'])
    # The geometry is sampled on the physical parametrization before either material change.
    penalty=np.maximum(0.,np.log(np.maximum(abs(k)*r,1e-16)))
    near=abs(k)>1/r
    residuals=[penalty.ravel()/np.sqrt(len(x))];mats=[]
    if want:mats.append((np.where(near,1/np.where(near,k,1.),0.)[:,:,None]*val[3]).reshape(-1,f.size)/np.sqrt(len(x)))
    # Retain a separated log-curvature envelope in addition to the integrated excess.
    for i in np.argsort(penalty.max(axis=1))[-fit['curvature_peaks']:]:
        j=int(penalty[i].argmax());residuals.append(np.array([penalty[i,j]/np.sqrt(fit['curvature_peaks'])]))
        if want:mats.append((val[3][i,j]/k[i,j] if near[i,j] else np.zeros(f.size))[None,:]/np.sqrt(fit['curvature_peaks']))
    unique=np.unique(np.array([k%npair for ij in pairs for k in ij[:2] if k%npair<len(x)],dtype=int))
    if want and len(unique):
        W,z,_=f.world(x[unique],u[unique],c,True)
        tt=W[1:3].transpose(1,0,2);g=tt@tt.transpose(0,2,1)
        nn=parent.normal(W)
        dx=np.zeros((len(unique),3,f.size));dn=np.zeros_like(dx)
        for d,a in enumerate(z):
            dx[:,d,f.sections[d]]=a[0]
            dual=-(np.linalg.inv(g)@(a[1:3].transpose(1,0,2)*nn[:,None,d,None]))
            dn[:,:,f.sections[d]]=np.einsum('nrd,nrk->ndk',tt,dual)
        pos={j:i for i,j in enumerate(unique)}
        def D(arr,k):
            i=k%npair;sg=1 if k<npair else -1
            return sg*arr[pos[i]] if i in pos else np.zeros((3,f.size))
    denom=r*np.sqrt(max(1,2*fit['contact_count']))
    for i,j,sg in pairs:
        d=X[i]+sg*r*N[i]-X[j];length=np.linalg.norm(d)
        if length<1e-12:raise ArithmeticError('Coincident normal center and target')
        depth=(r-length)/denom
        residuals.append(np.array([fit['ball_weight']*max(depth,0.)]))
        if want:
            grad=np.zeros(f.size)
            if depth>0 and len(unique):
                grad=-(d/length)@(D(dx,i)+sg*r*D(dn,i)-D(dx,j))/denom
            mats.append(fit['ball_weight']*grad[None,:])
    return np.concatenate(residuals),np.vstack(mats) if want else None,dict(k=float(abs(k).max()),ball=peaks,
        R=float(np.linalg.norm(X,axis=1).max()),y=float(abs(X[:,1]).max()),rows=len(pairs))


def loss(f,x,u,c,hard,want,shape_layout):
    a=f.metric(x,u,c,want);l=a[0];Jmat=a[3] if want else None
    kkeep=f.fit['stretch_peaks'];idx=np.argsort(abs(l).ravel())[-kkeep:]
    r=np.r_[l.ravel()/np.sqrt(len(x)),l.ravel()[idx]/np.sqrt(kkeep)]
    if want:
        jq=Jmat.reshape(-1,f.size)
        J=np.vstack((jq/np.sqrt(len(x)),jq[idx]/np.sqrt(kkeep)))
    sh,js,meas=shape_rows(f,*shape_layout,c,hard,want)
    w=f.fit['bend_weight']
    v=np.r_[r,w*sh]
    stats=dict(**meas,energy=float(v@v),gram=float(np.max(abs(np.exp(l)-1))),
               log=float(np.max(abs(l))),min_jac=float(a[2].min()))
    return v,np.vstack((J,w*js)) if want else None,stats


def admissible_step(f,c,step):
    groups=[np.arange(f.sections[2].stop),np.arange(f.size)[f.sections[3]],np.arange(f.size)[f.sections[4]]]
    answer=np.zeros_like(c);fractions=[]
    for group,index in zip(groups,(2,0,1)):
        def legal(t):
            d=c.copy();d[group]+=t*step[group];b=f.bounds(d)
            return b[index]<.994 if index==2 else b[index]>.016
        if legal(1.):lam=1.
        else:
            lo,hi=0.,1.
            for _ in range(26):
                mid=(lo+hi)/2
                if legal(mid):lo=mid
                else:hi=mid
            lam=.95*lo
        answer[group]=lam*step[group];fractions.append(lam)
    return answer,fractions


def optimize(f,c,hard,path,report):
    spec=f.fit
    train=grid(*spec['work_grid'],0,spec['extra_stations'])
    shape=grid(*spec['shape_grid'],1,spec['extra_stations'])
    ridge=spec['start_ridge'];history=[];fd=None
    for iteration in range(spec['iterations']):
        v,A,old=loss(f,*train,c,hard,True,shape)
        if fd is None:
            rng=np.random.default_rng(541);probe=rng.standard_normal(f.size)
            # A separate check of smooth complete metric and curvature rows at their actual points.
            probe/=max(np.linalg.norm(probe),1.);eps=1e-7
            xp,up=train[0][::9],train[1][::9]
            a=f.metric(xp,up,c,True);g=f.geometry(xp,up,c,True)
            p=f.metric(xp,up,c+eps*probe,False)[0];m=f.metric(xp,up,c-eps*probe,False)[0]
            gp=f.geometry(xp,up,c+eps*probe,False)[2];gm=f.geometry(xp,up,c-eps*probe,False)[2]
            slope=(p-m)/(2*eps);ks=(gp-gm)/(2*eps)
            fd=dict(metric=float(np.max(abs(a[3]@probe-slope))/max(1,np.max(abs(slope)))),
                    curvature=float(np.max(abs(g[3]@probe-ks))/max(1,np.max(abs(ks)))))
            if max(fd.values())>.008:raise ArithmeticError('Real six-jet variation failed '+str(fd))
        ata=A.T@A;scale=np.maximum(np.diag(ata),1e-6)
        raw=solve(ata+np.diag(ridge*scale),-A.T@v,assume_a='pos')
        step,block_fraction=admissible_step(f,c,raw)
        attempts=[];success=False
        for factor in spec['amplitudes']:
            trial=c+factor*step;qmin,amin,mag=f.bounds(trial)
            if min(qmin,amin)<=.015 or mag>=.995:
                attempts.append(dict(factor=factor,guard='coefficient bounds',q=qmin,a=amin,size=mag));continue
            try:
                _,_,actual=loss(f,*train,trial,hard,False,shape)
            except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as error:
                attempts.append(dict(factor=factor,guard='singular physical trial',detail=str(error)));continue
            if actual['energy']<old['energy']-1.e-10 and actual['min_jac']>.001:
                c=trial;success=True
                attempts.append(dict(factor=factor,accepted=True,actual=actual));break
            attempts.append(dict(factor=factor,actual=actual))
        ridge=max(2e-6,ridge*.76) if success else min(1.e7,ridge*6.)
        history.append(dict(index=iteration,old=old,ridge=ridge,block_fraction=block_fraction,accepted=success,trials=attempts))
        np.savez_compressed(path,controls=c,fd=np.array(list(fd.values())),stage=iteration)
        report(history,c,fd)
        if iteration>5 and not any(h['accepted'] for h in history[-5:]):break
    return c,history,fd



class NativeRim:
    """One periodic quintic in original material angle for each native radial primary."""
    def __init__(self,u,r,rt,primary):
        self.u=np.r_[u,u[0]+PER];n=len(u);k=np.arange(n//2+1);ik=1j*k;ik[-1]=0.
        f=np.fft.rfft(primary,axis=1)
        dt=np.fft.irfft(f*ik[None,:,None],n=n,axis=1)
        dtt=np.fft.irfft(f*(-k*k)[None,:,None],n=n,axis=1)
        self.cols=np.stack((primary,dt/r[None,:,None],
                  dtt/r[None,:,None]**2-dt*(rt/r**3)[None,:,None]),axis=1)

    def at(self,u):
        q=self.u[0]+(u-self.u[0])%PER
        ix=np.clip(np.searchsorted(self.u,q,side='right')-1,0,len(self.u)-2)
        w=self.u[ix+1]-self.u[ix];v=(q-self.u[ix])/w
        out=np.zeros((3,3,len(u),3))
        for derivative in range(3):
            for side,t in enumerate((v,1-v)):
                knots=(ix+side)%(len(self.u)-1)
                for j,card in enumerate(parent.card):
                    coef=parent.polyval(t,parent.polyder(card,derivative))*w**(j-derivative)
                    if side:coef*=(-1)**(j+derivative)
                    out[:,derivative]+=self.cols[:,j,knots]*coef[None,:,None]
        return out


class RestoredLeg:
    def __init__(self,core,rim,S,h,H,alpha,tau,fit):
        self.core=core;self.rim=rim;self.S=S;self.h=h;self.H=H;self.alpha=alpha
        self.tau=tau;self.fit=fit

    def field(self,x,u):
        W,g=self.core.field(x,u);L=self.core.L
        xjet=G.Jet(x,1.,0.)
        for side in (0,1):
            a,b=self.fit['true_spatial_collars'][side];dist=x if side==0 else 1-x
            ix=np.where(dist<b)[0]
            if not len(ix):continue
            z=xjet.a[:,ix]
            d=G.Jet.array(z) if side==0 else 1-G.Jet.array(z)
            blend=G.smooth(G.clipjet((d-a)/(b-a),0.,1.)).a
            if side==0:
                cols=self.rim.at(u[ix])
                Y=np.zeros((6,len(ix),3));s=L*x[ix]
                for k,(r,j) in enumerate(parent.orders):
                    if r==0:Y[k]=cols[0,j]+s[:,None]*(cols[1,j]+.5*s[:,None]*cols[2,j])
                    if r==1:Y[k]=L*(cols[1,j]+s[:,None]*cols[2,j])
                    if r==2:Y[k]=L*L*cols[2,j]
            else:
                Y=G.cap_six(self.S,self.h,self.H,self.alpha+(1-x[ix])*L/self.S,u[ix])
                Y=Y*np.array([1.,L,1.,L*L,L,1.])[:,None,None]
            W[:,ix]=Y+product(blend[:,:,None],W[:,ix]-Y)
        # A globally monotone C2 map in the physical y-coordinate. Both true donor mouths lie in its identity strip.
        R=self.fit['containing_radius'];cut=self.fit['ball_identity'];width=R-cut
        components=[G.Jet.array(W[:,:,j]) for j in range(3)]
        ss=sum(part*part for part in components);d0=np.sqrt(ss.a[0])
        radius=ss.chain(d0,.5/d0,-.25/d0**3)
        t=np.maximum(d0-cut,0.)/width;b=1+t*t
        clipped=radius.chain(np.where(d0>cut,cut+width*t/np.sqrt(b),d0),np.where(d0>cut,b**-1.5,1.),
                              np.where(d0>cut,-3*t*b**-2.5/width,0.))
        ratio=clipped/radius
        W=np.stack([(part*ratio).a for part in components],axis=-1)
        base=.554+self.fit['slab_release']*self.tau;w=.006;yy=W[0,:,1];t=np.maximum(abs(yy)-base,0.)/w
        if np.any(t>0):
            h=t/np.sqrt(1+t*t);tail=abs(yy)>base;d1=np.where(tail,(1+t*t)**-1.5,1.)
            d2=np.where(tail,-3*np.sign(yy)*t*(1+t*t)**-2.5/w,0.)
            value=np.where(tail,np.sign(yy)*(base+w*h),yy)
            W[:,:,1]=G.Jet.array(W[:,:,1]).chain(value,d1,d2).a
        return W,g


def load_hard(src,beta):
    with np.load(src/f'whole-parent-hard-{beta:.3f}.npz') as d:
        return d['u'].copy(),d['rho'].copy(),d['rhot'].copy(),d['primary'].copy(),(d['X'].copy(),d['N'].copy())


def hard_sample(f,cloud,options,az,alpha):
    b,h,q,H=options['cap'];S=b/h
    theta=np.r_[np.linspace(.006,alpha,15),alpha]
    cap=G.cap_six(S,h,H,theta[:,None],az[None,:]).reshape(6,-1,3)
    return (np.vstack((cloud[0],cap[0],[0.,0.,H])),np.vstack((cloud[1],parent.normal(cap),[0.,0.,1.])))



def recover_new_shoulders(src,out,book,options,clock):
    recovered={}
    for phase in book['phase']:
        beta=phase['beta']
        if beta<=0:continue
        previous=None;comparisons=[]
        for lev in phase['levels']:
            with np.load(src/lev['restart']['name']) as labels:
                theta,u,r,rt=[labels[key] for key in ('theta','u','rho','rhot')]
            stations=[];S=[];M=[]
            for record in lev['stations']:
                with np.load(src/record['name']) as st:
                    source,dc=arc.data(theta,u,r,rt,st,clock)
                    stations.append(float(st['s']));S.append(source);M.append(dc)
            S=np.array(S);M=np.array(M);world=arc.ReconstructedShoulder(u,stations,S,M)
            # These two traces are evaluated afresh in the same original material arclength at both resolutions.
            marks=PER*(np.arange(697)+.311)/697
            finegrid=PER*(np.arange(431)+.127)/431
            X=[];N=[];gram=0.;curv=0.;close=np.zeros(3);rows=[]
            for t in np.unique(np.r_[stations,(np.array(stations[1:])+stations[:-1])/2]):
                field=world.traces(float(t))
                W=field.at(finegrid);W=np.stack([W[i,j] for i,j in parent.orders])
                normals,read=parent.inlet.rim_measures(W,clock.data(float(t))[0])
                X.append(W[0]);N.append(normals);gram=max(gram,read['gram']);curv=max(curv,read['curvature'])
                close=np.maximum(close,field.closure_error)
                if float(t) in stations:
                    pts=field.at(marks);rows.append(np.stack([pts[i,j] for i,j in parent.orders]))
            rows=np.stack(rows)
            if previous is not None:
                diff=np.linalg.norm(rows-previous,axis=-1)
                comparisons.append(dict(all_six=np.max(diff,axis=(0,2)).tolist(),
                    terminal_six=np.max(diff[-1],axis=1).tolist(),
                    end_Xuu_site=float(marks[diff[-1,-1].argmax()])))
            previous=rows
            last=world.traces(float(stations[-1]))
            name=f'original-arclength-double-primitive-shoulder-{beta:.3f}-{len(u)}.npz'
            np.savez_compressed(out/name,source=S,means=M,u=u,rho=r,rhot=rt,theta=theta,stations=stations,
                                rise=options['rise'],beta=beta)
            info=dict(native_resolution=len(u),gram=gram,curvature=curv,angular_seam_six=close.tolist(),
                      angular_acceleration_mean=float(np.linalg.norm(last.closure[0])),
                      definition=parent.inlet.file_info(out/name),cross=comparisons)
            print('VARYING_CAP_AND_WAIST shoulder',json.dumps(dict(beta=beta,**info),allow_nan=False),flush=True)
        recovered[beta]=(last,u,r,rt,(np.concatenate(X),np.concatenate(N)),info)
    return recovered

def plan_length(definitions,options,fit):
    """Pay the finite hard meridian chord and both true endpoint headings before fixing the one metric."""
    b,h0,q,H=options['cap'];S=b/h0;alpha=h0*q;B=1/fit['tube_radius'];rows=[]
    for beta,lower,u in definitions:
        tau=beta/max(options['beta']);h=h0+tau*(fit['terminal_h']-h0)
        right=G.cap_six(S,h,H,alpha,u);D=right[0]-lower[0]
        chords=np.linalg.norm(D,axis=1);ray=D/chords[:,None]
        tl=lower[1]/np.linalg.norm(lower[1],axis=1)[:,None]
        tr=right[1]/np.linalg.norm(right[1],axis=1)[:,None]
        a=np.arccos(np.clip((tl*ray).sum(1),-1,1));b1=np.arccos(np.clip((tr*ray).sum(1),-1,1))
        gate=chords+(a-np.sin(a)+b1-np.sin(b1))/B
        i=int(gate.argmax())
        rows.append(dict(beta=beta,chord=float(chords.max()),arc_charge=float(gate[i]),charge_site=float(u[i]),
                         two_full_turn_times=float((a[i]+b1[i])/B),max_two_turn_times=float(np.max(a+b1)/B)))
    # The last positive allowance is design freedom. This endpoint check is not a global distance proof.
    L=np.ceil(100*max(options['bridge_length'],max(v['arc_charge'] for v in rows)+fit['meridian_allowance']))/100
    return float(L),rows


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    options=cfg['operator'];fit=cfg['joint_step'];time0=time.perf_counter_ns()
    clock=parent.inlet.Clock(options);b,h0,q,H=options['cap'];S=b/h0;alpha=h0*q
    def emit(k,v):print('VARYING_CAP_AND_WAIST',k,json.dumps(parent.inlet.plain(v),allow_nan=False),flush=True)
    def file(name,**z):p=out/name;np.savez_compressed(p,**z);return parent.inlet.file_info(p)
    sourcebook=json.loads((src/'widened-source-summary.json').read_text())
    corrected=recover_new_shoulders(src,out,sourcebook,options,clock)
    definitions=[]
    for v in cfg['parent_definitions']:
        with np.load(src/v['name']) as z:
            beta=float(z['beta']);u=z['edge_u'].copy();lower=z['lower'].copy()
            if beta in corrected:
                hard=corrected[beta][0].at(u);lower=np.stack([hard[i,j] for i,j in parent.orders])
            definitions.append((beta,lower,u))
    L,ends=plan_length(definitions,options,fit);options['bridge_length']=L
    pref,pc=parent.clock_values(clock,S,alpha,L,np.linspace(0,1,1001))
    book=dict(length=L,meridians=ends,reference_bernstein=pc.tolist(),phases=[])
    def save():
        book['inner_ns']=time.perf_counter_ns()-time0
        p=out/'progress.tmp';p.write_text(json.dumps(parent.inlet.plain(book),allow_nan=False)+'\n');p.replace(out/'summary.json')
    emit('reference',dict(length=L,meridians=ends,radius_controls=pc.tolist()));save()
    for idx,(beta,low,u) in enumerate(definitions):
        tau=beta/max(options['beta']);h=(1-tau)*h0+tau*fit['terminal_h']
        opt={**options,'cap':[S*h,h,alpha/h,H]}
        if beta in corrected:
            rim,uq,r,rt,cloud,info=corrected[beta]
            primary=rim.at(uq)[:,0]
        else:
            uq,r,rt,primary,cloud=load_hard(src,beta)
            rim=NativeRim(uq,r,rt,primary);info=None
        true_az=np.linspace(0,PER,173,endpoint=False);right=G.cap_six(S,h,H,alpha,u)
        core=parent.ConvexLeg(G.Edge(u,low),G.Edge(u,right),L,fit['new_shape_widths'],options['phase_widths'],options['density_widths'])
        leg=RestoredLeg(core,rim,S,h,H,alpha,tau,fit);f=Family(leg,clock,opt,tau,fit)
        hard=hard_sample(f,cloud,opt,true_az,alpha)
        sx=np.arange(len(hard[0]))[::max(1,len(hard[0])//fit['work_hard_points'])]
        wh=(hard[0][sx],hard[1][sx]);c=np.zeros(f.size)
        row=dict(beta=beta,cap=opt['cap'],sizes=[f.nrad,f.size],layouts=[],shoulder=info)
        book['phases'].append(row)
        held=PER*(np.arange(311)+.282)/311
        xy=np.ones_like(held)
        native=rim.at(held);lt=np.stack([native[d,i] for d,i in parent.orders])
        rtgt=G.cap_six(S,h,H,alpha,held)
        normscale=np.array([1.,L,1.,L*L,L,1.])[:,None,None]
        row['restored_mouths']=[]
        for e,tgt in ((0,lt),(1,rtgt)):
            W,_=f.material(e*xy,held,c)
            row['restored_mouths'].append(np.linalg.norm(W/normscale-tgt,axis=2).max(axis=1).tolist())
        def log(history,c,fd):
            row['history']=history;row['fd']=fd;save()
            if len(history) in (1,5,10,15,20,25,30):
                emit('update',dict(beta=beta,step=len(history),before=history[-1]['old'],accepted=history[-1]['accepted'],fd=fd))
        outc=out/f'checkpoint-varying-spatial-medium-{idx}.npz'
        c,hist,fd=optimize(f,c,wh,outc,log)
        phase=tau*np.pi/2
        for j,layout in enumerate(fit['held_layouts']):
            xx,uu=grid(*layout,j,fit['held_extra'])
            Wm=[];J=[]
            for i0 in range(0,len(xx),fit['read_chunk']):
                sl=slice(i0,i0+fit['read_chunk'])
                ww,jj=f.material(xx[sl],uu[sl]+phase,c);Wm.append(ww);J.append(jj)
            W=np.concatenate(Wm,axis=1);jac=np.concatenate(J)
            ms,(mu,k,normal)=parent.entire(W,xx,uu,clock,opt,cloud)
            Xh=W[0,:,:2];wp=W[1:3,:,:2]
            phid=(Xh[:,0]*wp[:,:,1]-Xh[:,1]*wp[:,:,0])/(Xh*Xh).sum(1)
            cyl=W[1,:,2]*phid[1]-W[2,:,2]*phid[0]
            ms.update(chart_jacobian=float(jac.min()),physical_height_bearing_jacobian=float(cyl.min()),bounds=f.bounds(c))
            ms['field']=file(f'new-waist-and-cap-{idx}-{j}.npz',x=xx,u=uu,world_six=W,normal=normal,eigen=mu,k=k,
                     label_jac=jac,cyl_jac=cyl,spatial_controls=c,phase=phase,reference=pc)
            row['layouts'].append(ms);save();emit('geometry',dict(beta=beta,layout=j,**ms))
        row['definition']=file(f'complete-variable-waist-cap-and-cartesian-shape-{idx}.npz',
            edge_u=u,lower=low,upper=right,native_u=uq,rho=r,rhot=rt,native_primary=primary,ingoing_type='original-arclength-primitive' if info else 'native-quintic',
            ingoing_source_sha=info['definition']['sha256'] if info else '',spatial_controls=c,knots=f.knots,cosine_frequency=f.cf,cap=opt['cap'],reference=pc,length=L,beta=beta,phase=phase)
        save()
    emit('complete',dict(inner_ns=book['inner_ns'],length=L,phases=[dict(beta=r['beta'],
        layouts=r['layouts'],accepted=sum(x['accepted'] for x in r['history']),fd=r['fd'],
        definition=r['definition'],restored_mouths=r['restored_mouths']) for r in book['phases']]))


if __name__=='__main__':main()
