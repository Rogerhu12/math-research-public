"""Cartesian bridge fields and shared-frame strain steps in the original marked longitude."""
import math

import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor, cho_solve


ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
FIELDS=('X','Xt','Xu','Xtt','Xtu','Xuu')


def dot(a,b):
    return np.sum(a*b,axis=-1)


def cap_ball(J,r0,L):
    """One ambient C² position. Use its complex-linear local derivatives on active normal equations."""
    X=J[0]
    radius=np.sqrt(dot(X,X))
    sel=radius.real>r0
    if not sel.any():
        return J
    Y=J.copy()
    xx=X[sel];rr=radius[sel]
    gap=L-r0
    z=(rr-r0)/gap
    a=(1.+z**4)**(-.25)
    f=r0+gap*z*a
    fp=a**5
    fpp=-5*z**3*a**9/gap
    c=f/rr
    cp=(fp-c)/rr
    cpp=(fpp-2*cp)/rr
    q=J[:,sel]
    dt=dot(xx,q[1])/rr
    du=dot(xx,q[2])/rr
    Y[0,sel]=xx*c[:,None]
    for j,v in ((1,dt),(2,du)):
        Y[j,sel]=c[:,None]*q[j]+(cp*v)[:,None]*xx
    for i,j,k,d1,d2 in ((1,1,3,dt,dt),(1,2,4,dt,du),(2,2,5,du,du)):
        dd=(dot(q[i],q[j])+dot(xx,q[k])-d1*d2)/rr
        Y[k,sel]=(c[:,None]*q[k]+(cp*d1)[:,None]*q[j]+(cp*d2)[:,None]*q[i]
                    +(cp*dd+cpp*d1*d2)[:,None]*xx)
    return Y


def trig(axis,freq,theta,d):
    z=theta[...,None]*freq+d*np.pi/2
    return (np.sin(z) if axis==1 else np.cos(z))*freq**d


class DirectField:
    def __init__(self,opt):
        self.a=opt['left'];self.b=opt['right']
        self.width=self.b-self.a
        breaks=np.asarray(opt['radial_breaks'])
        if breaks[0]!=0 or breaks[-1]!=1 or np.any(np.diff(breaks)<=0):
            raise ValueError('Invalid radial spline nodes')
        self.knots=np.r_[np.zeros(3),breaks,np.ones(3)]
        size=len(self.knots)-4;self.nr=size-6
        self.bs=BSpline(self.knots,np.eye(size)[:,3:-3],3,extrapolate=False)
        f=opt['angular_count']
        self.ks=(1+2*np.arange(f),1+2*np.arange(f),2*np.arange(f+1))
        self.sizes=[self.nr*len(k) for k in self.ks]
        self.n=sum(self.sizes)
        self.radius=opt['reach'];self.L=opt['ball'];self.r0=opt['clip_start']
        if not 0<self.r0<self.L<=5*self.radius:
            raise ValueError('Inconsistent radius guard')

    def radial(self,t,d):
        x=(np.asarray(t)-self.a)/self.width
        return self.bs(np.clip(x,0,1),nu=d)*((x>0)&(x<1))[...,None]/self.width**d

    def evaluate(self,c,t,theta):
        tt=np.asarray(t)
        J=np.zeros((6,*theta.shape,3))
        for axis,(k,cs) in enumerate(zip(self.ks,np.split(c,np.cumsum(self.sizes)[:-1]),strict=True)):
            A=cs.reshape(self.nr,len(k))
            radial=[self.radial(tt,i)@A for i in range(3)]
            angular=[trig(axis,k,theta,j) for j in range(3)]
            for col,(i,j) in enumerate(ORDERS):
                J[col,...,axis]=np.sum(radial[i][:,None,:]*angular[j],axis=-1)
        return J

    def design(self,t,theta):
        # A single material coordinate pair per row in the work set.
        return [np.stack([(self.radial(t,i)[:,:,None]*trig(axis,k,theta,j)[:,None,:]).reshape(len(t),-1)
                          for i,j in ORDERS]) for axis,k in enumerate(self.ks)]


class Lift:
    def __init__(self,t0,t1,theta,old_rim,new_rim,max_mode,decay):
        self.a=t0;self.b=t1;self.width=t1-t0
        x=Polynomial([0.,1.]);z=1-x
        # Two exact right trace sets. Multiplying the order-two shape by x**decay
        # changes its interior scale while preserving its full endpoint two-jet.
        self.h=[10*x**3-15*x**4+6*x**5,
                self.width*(-4*x**3+7*x**4-3*x**5),
                .5*self.width**2*x**(3+decay)*z**2]
        self.coeff=[];self.rim_error=[]
        self.ks=(np.arange(1,max_mode+1,2),np.arange(1,max_mode+1,2),np.arange(0,max_mode+1,2))
        for axis,k in enumerate(self.ks):
            v=trig(axis,k,theta,0)
            d=(new_rim[[0,1,3],:,axis]-old_rim[[0,1,3],:,axis]).T
            co,_,rank,_=np.linalg.lstsq(v,d,rcond=1e-12)
            if rank<len(k):
                raise ValueError('Unresolved angular coefficients at the actual hard rim')
            self.coeff.append(co.T)
            self.rim_error.append(np.max(abs(v@co-d),axis=0).tolist())

    def evaluate(self,t,theta):
        x=(t-self.a)/self.width
        J=np.zeros((6,*theta.shape,3))
        for axis,(k,co) in enumerate(zip(self.ks,self.coeff,strict=True)):
            f=[trig(axis,k,theta,j)@co.T for j in range(3)]
            for q,(i,j) in enumerate(ORDERS):
                h=np.array([poly.deriv(i)(x)/self.width**i for poly in self.h]).T
                J[q,...,axis]=np.sum(h[:,None,:]*f[j],axis=-1)
        return J


def join(Y,D,t,a,b):
    x=(t-a)/(b-a)
    H=Polynomial([0.,0.,0.,10.,-15.,6.])
    w=H(x)[:,None,None];v=H.deriv()(x)[:,None,None]/(b-a)
    acc=H.deriv(2)(x)[:,None,None]/(b-a)**2
    Z=D-Y;K=Y+w[None,...]*Z
    K[1]+=v*Z[0];K[3]+=2*v*Z[1]+acc*Z[0];K[4]+=v*Z[2]
    return K


def material_to_source(J,clock):
    _,s,w,ss,sw,ww=clock
    col=lambda a:a[...,None]
    X,T,U,A,B,C=J
    return np.stack((X,T+col(s)*U,col(w)*U,A+2*col(s)*B+col(s*s)*C+col(ss)*U,
                     col(w)*B+col(s*w)*C+col(sw)*U,col(w*w)*C+col(ww)*U))


class Layout:
    def __init__(self,t,u,cl,P,disk,opt):
        self.t=t;self.u=u;self.clock=cl;self.th=cl[0];self.P=P
        self.a=opt['left'];self.b=opt['right'];self.seam=opt['hard_collar']
        self.free=(t>self.a)&(t<self.b)
        self.blend=(t>self.b-self.seam)&(t<self.b)
        self.hard=t>=self.b
        self.disk=np.zeros_like(P)
        sel=self.hard|self.blend
        if sel.any():self.disk[:,sel]=np.stack(disk.eval(t[sel],self.th[sel],opt['pole_time'],1.))

    def base(self,lift):
        Y=self.P.copy()
        active=self.free
        if active.any():Y[:,active]+=lift.evaluate(self.t[active],self.th[active])
        if self.blend.any():
            h=self.blend;Y[:,h]=join(Y[:,h],self.disk[:,h],self.t[h],self.b-self.seam,self.b)
        Y[:,self.hard]=self.disk[:,self.hard]
        return Y

    def moved(self,seed,model,c):
        Y=seed.copy()
        sel=self.free
        if sel.any():
            Y[:,sel]+=model.evaluate(c,self.t[sel],self.th[sel])
        # The perturbation vanishes with both derivatives exactly on either rim.
        return cap_ball(Y,model.r0,model.L)


def shape(J):
    X,T,U,TT,TU,UU=J
    w=np.cross(U,T);A=np.linalg.norm(w,axis=-1)
    if np.min(A)<1e-12:raise ValueError('Singular sampled Cartesian surface')
    N=w/A[...,None]
    g=np.stack((dot(T,T),dot(T,U),dot(T,U),dot(U,U)),axis=-1).reshape(*T.shape[:-1],2,2)
    b=np.stack((dot(N,TT),dot(N,TU),dot(N,TU),dot(N,UU)),axis=-1).reshape(*T.shape[:-1],2,2)
    C=np.linalg.inv(np.linalg.cholesky(g))
    ev,V=np.linalg.eigh(C@b@C.swapaxes(-1,-2))
    return N,A,g,ev,C.swapaxes(-1,-2)@V


def polar_rows(J,station):
    """Project independently rotated tangent frames onto their observed symmetric stretch.

    The two fractional target speeds are shared among every work observation at the same t.
    A per-station acceptance assessment separately recomputes the minimax diagonal metric.
    """
    n=len(station);ns=max(station)+1
    _,T,U=J[:3]
    counts=np.bincount(station,minlength=ns)
    ls=np.sqrt(np.bincount(station,weights=dot(T,T),minlength=ns)/counts)
    ps=np.sqrt(np.bincount(station,weights=dot(U,U),minlength=ns)/counts)
    lam=ls[station];p=ps[station]
    A=np.stack((T/lam[:,None],U/p[:,None]),axis=-1)
    w,s,v=np.linalg.svd(A,full_matrices=False)
    Q=w@v
    P=Q.swapaxes(-1,-2)@A
    rays=[]
    for i,j in ((0,0),(1,1),(0,1)):
        grad=np.zeros((n,6,3));row=np.zeros((n,2*ns))
        if i==j:
            speed=lam if i==0 else p
            grad[:,1+i]=Q[:,:,i]/speed[:,None]
            row[np.arange(n),i*ns+station]=-1.
            residual=P[:,i,i]-1.
        else:
            grad[:,1]=Q[:,:,1]/(np.sqrt(2.)*lam[:,None])
            grad[:,2]=Q[:,:,0]/(np.sqrt(2.)*p[:,None])
            residual=(P[:,0,1]+P[:,1,0])/np.sqrt(2.)
        rays.append((grad,row,residual))
    return rays,ls,ps,s


def coefficient_rows(design,grad):
    return np.concatenate([np.einsum('nq,qnk->nk',grad[:,:,d],A,optimize=True)
                           for d,A in enumerate(design)],axis=1)


def shape_rows(J,model):
    X,T,U,A,B,C=J
    N,area,G,ev,V=shape(J);n=len(X);r=model.radius;axis=np.array([1.,1.,.23])
    rows=[]
    for branch in (0,1):
        k=ev[:,branch];a,b=V[:,0,branch],V[:,1,branch]
        q=a[:,None]*T+b[:,None]*U
        sec=a[:,None]**2*A+2*(a*b)[:,None]*B+b[:,None]**2*C
        h=(sec-dot(sec,N)[:,None]*N)/area[:,None]
        gr=np.zeros((n,6,3))
        gr[:,1]=np.cross(h,U)-2*(k*a)[:,None]*q
        gr[:,2]=np.cross(T,h)-2*(k*b)[:,None]*q
        gr[:,3]=a[:,None]**2*N
        gr[:,4]=2*(a*b)[:,None]*N
        gr[:,5]=b[:,None]**2*N
        sign=np.where(k<0,-1.,1.)
        rows.append((gr*(r*sign)[:,None,None],r*abs(k),'curvature'))
    support=dot(N,(X-r*N)*axis)
    grad=np.zeros((n,6,3));grad[:,0]=axis*N
    h=axis*(X-2*r*N);h=(h-dot(h,N)[:,None]*N)/area[:,None]
    grad[:,1]=np.cross(h,U);grad[:,2]=np.cross(T,h)
    rows.append((-grad,-support,'support'))
    return rows


def clipped_gradients(J,mask,model):
    """Local pullback only where the analytic radial cap is active."""
    if not mask.any():return None
    sel=J[:,mask];n=sel.shape[1]
    jac=np.empty((n,18,18));eps=1.e-25
    for j in range(18):
        V=sel.astype(complex);V[j//3,:,j%3]+=1j*eps
        jac[:,:,j]=cap_ball(V,model.r0,model.L).imag.transpose(1,0,2).reshape(n,18)/eps
    return jac


def pullback(d,mask,local):
    if local is None:return d
    grad=d.copy()
    grad[mask]=np.einsum('ni,nij->nj',grad[mask].reshape(-1,18),local).reshape(-1,6,3)
    return grad


def compute_step(raw,model,c,station,t,theta,design,opt,stage):
    J=cap_ball(raw,model.r0,model.L)
    mask=np.linalg.norm(raw[0],axis=-1)>model.r0
    local=clipped_gradients(raw,mask,model)
    rays,ls,ps,singular=polar_rows(J,station);ns=len(ls);n=len(station)
    mats=[];rhs=[]
    def append(gr,value,weight,extras=None,site=None):
        if site is None:site=np.arange(n)
        # Apply the derivative of the same globally capped position used in validation.
        A=coefficient_rows(design,pullback(gr,mask,local))[site]
        B=np.zeros((len(site),2*ns)) if extras is None else extras[site]
        w=np.broadcast_to(weight,(len(site),))/math.sqrt(len(site))
        mats.append(np.c_[A,B]*w[:,None]);rhs.append(-value[site]*w)
    mt,kt,pt=opt['stage_weights'][stage]
    for g,e,v in rays:
        w=mt*(1+np.minimum(4.,abs(v)/(np.mean(abs(v))+1e-5)))
        append(g,v,w,e)
    for grad,val,name in shape_rows(J,model):
        threshold=opt['working_curvature'] if name=='curvature' else -opt['support_buffer']
        keep=np.flatnonzero(val>threshold)
        if not len(keep):continue
        excess=val-threshold
        weights=kt*(1+np.minimum(5.,excess[keep]/max(.03,excess[keep].mean())))
        if name=='support':weights=weights*4
        append(grad,excess,weights,site=keep)
    # Select the actual extreme ordered material pair independently at each sampled t.
    shapeN,ar,G,ev,V=shape(J)
    p_rows=[];p_rhs=[];pair_info=[]
    for i in range(ns):
        ids=np.flatnonzero(station==i)
        gs=G[ids];e,f,g=gs[:,0,0],gs[:,0,1],gs[:,1,1]
        det=e*g-f*f
        tr=(g[:,None]*e+e[:,None]*g-2*f[:,None]*f)/det[:,None]
        lam=.5*(tr+np.sqrt(np.maximum(0.,tr**2-4*det[None,:]/det[:,None])))
        j,k=np.unravel_index(lam.argmax(),lam.shape)
        if j==k or lam[j,k]<=1+1e-9:continue
        ij,ik=ids[j],ids[k]
        C=np.linalg.inv(np.linalg.cholesky(G[ij]))
        vals,vects=np.linalg.eigh(C@G[ik]@C.T)
        l=vals[-1];v=C.T@vects[:,-1]
        # d(log lambda) remains accurate at large deviations and treats both matrix roles.
        rg=np.zeros((2,6,3))
        for u,(idx,fac) in enumerate([(ij,-1.),(ik,1./l)]):
            q=v[0]*J[1,idx]+v[1]*J[2,idx]
            rg[u,1]=2*fac*v[0]*q;rg[u,2]=2*fac*v[1]*q
        id2=np.array([ij,ik]);act=mask[id2]
        if act.any():
            lookup=np.searchsorted(np.flatnonzero(mask),id2[act])
            rg[act]=np.einsum('ni,nij->nj',rg[act].reshape(-1,18),local[lookup]).reshape(-1,6,3)
        sub=[D[:,id2,:] for D in design]
        row=coefficient_rows(sub,rg).sum(axis=0)
        p_rows.append(row);p_rhs.append(-math.log(l));pair_info.append([float(t[ij]),int(ij),int(ik),float(l)])
    if p_rows:
        pp=np.asarray(p_rows);rr=np.asarray(p_rhs);w=pt*(1+np.minimum(4.,abs(rr)/(abs(rr).mean()+1e-5)))/math.sqrt(len(rr))
        mats.append(np.c_[pp,np.zeros((len(pp),2*ns))]*w[:,None]);rhs.append(rr*w)
    # Discourage moving the raw free field against the hard ball cap.
    rr=np.linalg.norm(raw[0],axis=-1);sel=np.flatnonzero(rr>opt['raw_room_target'])
    if len(sel):
        grad=np.zeros((n,6,3));grad[:,0]=raw[0]/rr[:,None]
        A=coefficient_rows(design,grad)[sel]
        mats.append(np.c_[A,np.zeros((len(sel),2*ns))]*3/math.sqrt(len(sel)))
        rhs.append(-3*(rr[sel]-opt['raw_room_target'])/math.sqrt(len(sel)))
    A=np.vstack(mats);b=np.concatenate(rhs)
    scale=1/np.maximum(np.linalg.norm(A,axis=0),opt['column_floor'])
    AS=A*scale;mu=opt['damping'][stage]
    H=AS.T@AS+np.eye(AS.shape[1])*mu**2
    sol=cho_solve(cho_factor(H,lower=True,check_finite=True),AS.T@b)
    physical=scale*sol
    d=physical[:model.n]
    dg=AS.T@(AS@sol-b)+mu**2*sol
    return d,dict(original_rows=A.shape[0],position_columns=model.n,shared_speed_columns=2*ns,
        raw_l2=float(np.linalg.norm(b)),predicted_l2=float(np.linalg.norm(A@physical-b)),
        unmodified_gradient_linf=float(np.max(abs(dg))),damped_gap_bound=float(dg@dg/(2*mu**2)),
        max_SPD_speed_fraction=float(np.max(abs(physical[model.n:]))),
        clipped_working_sites=int(mask.sum()),minmax_normalized_old_stretch=[float(singular.min()),float(singular.max())],
        max_log_phase_pair=max(pair_info,key=lambda z:z[-1]) if pair_info else None,
        current_ls=ls,current_ps=ps,direction_speed_fractions=physical[model.n:])
