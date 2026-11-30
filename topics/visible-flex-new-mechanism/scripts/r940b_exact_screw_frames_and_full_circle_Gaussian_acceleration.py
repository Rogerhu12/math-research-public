"""Finite screw motion, rigid on each latitude, with the exact physical radial velocity cones."""
import numpy as np
from functools import lru_cache
from scipy.linalg import expm
from scipy.optimize import linprog
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def skew(x):
    a,b,c=x
    return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])


def pulse(t,left,right):
    span=right-left;x=np.clip((t-left)/span,0.,1.)
    w=64*x**3*(1-x)**3
    dw=192*x**2*(1-x)**2*(1-2*x)/span
    I=64*span*x**4*(.25+x*(-.6+x*(.5-x/7)))
    return I,w,dw


class Screw:
    def __init__(self,cuts,controls):
        self.cuts=np.asarray(cuts,float);self.controls=np.asarray(controls,float).reshape(-1,7)
        if len(self.cuts)!=len(self.controls)+1 or self.cuts[0]!=0 or self.cuts[-1]!=L or np.any(np.diff(self.cuts)<=0):
            raise ValueError('complete ordered screw partition')
        self.generators=[]
        for j,(v,w) in enumerate(zip(self.controls[:,:3],self.controls[:,3:6],strict=True)):
            pivot=np.array([0.,0.,-(self.cuts[j]+self.cuts[j+1])/2])
            G=np.zeros((4,4));G[:3,:3]=skew(w);G[:3,3]=v-np.cross(w,pivot)
            self.generators.append(G)

    @lru_cache(maxsize=32)
    def frames(self,data):
        t=np.frombuffer(data);n=len(t);F=np.broadcast_to(np.eye(4),(n,4,4)).copy()
        v=np.zeros((n,3));o=np.zeros_like(v);dv=np.zeros_like(v);do=np.zeros_like(v)
        beta=np.zeros(n);gamma=np.zeros(n);dg=np.zeros(n)
        for j,G in enumerate(self.generators):
            I,b,db=pulse(t,self.cuts[j],self.cuts[j+1])
            if np.any(G):
                us,inv=np.unique(I,return_inverse=True)
                transforms=np.stack([expm(x*G) if x else np.eye(4) for x in us])
                F=F@transforms[inv]
            w=self.controls[j,3:6];a=G[:3,3];spin=self.controls[j,6]
            v+=b[:,None]*a;o+=b[:,None]*w;dv+=db[:,None]*a;do+=db[:,None]*w
            beta+=I*spin;gamma+=b*spin;dg+=db*spin
        return F,v,o,dv,do,beta,gamma,dg

    def transport(self,surface,kind,t,p):
        t=np.asarray(t,float)
        at=t if kind=='tube' else (np.full_like(t,L) if kind.startswith('lower') else np.zeros_like(t))
        u,ix=np.unique(at,return_inverse=True)
        F,v,o,dv,do,beta,gamma,dg=(a[ix] for a in self.frames(np.ascontiguousarray(u).tobytes()))
        X,T,P,TT,TP,PP=np.moveaxis(surface.six(kind,t,p+beta),1,0)
        gam=gamma[:,None];gp=dg[:,None];old_t=T+gam*P
        S=old_t+v+np.cross(o,X)
        acc=TT+2*gam*TP+gam**2*PP+gp*P+dv+np.cross(do,X)+np.cross(o,old_t)+np.cross(o,S)
        H=np.stack((X,S,P,acc,TP+gam*PP+np.cross(o,P),PP),axis=1)
        result=np.einsum('nij,nkj->nki',F[:,:3,:3],H);result[:,0]+=F[:,:3,3]
        return result


class Moved:
    def __init__(self,original,screw):self.original,self.screw=original,screw
    def six(self,k,t,p):return self.screw.transport(self.original,k,t,p)


def cone_inputs(surface,blocks,cuts):
    rows=[]
    for k,t,p,g in blocks:
        if k!='tube':continue
        Y=surface.six(k,t,p);X=Y[:,0];Z=Y[:,1]/np.sqrt(g[:,0,None]);P=Y[:,2]
        speed=np.linalg.norm(P,axis=1);T=P/speed[:,None];zz=speed**2/g[:,1]
        N=Z-T*np.sum(Z*T,axis=1)[:,None];N/=np.linalg.norm(N,axis=1)[:,None]
        A=np.zeros((len(t),3,7*(len(cuts)-1)))
        for i,(lo,hi) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
            _,w,_=pulse(t,lo,hi);pivot=np.array([0.,0.,-(lo+hi)/2])
            mat=np.zeros((len(t),3,7));mat[:,:,:3]=np.eye(3)
            for a,axis in enumerate(np.eye(3)):
                mat[:,:,3+a]=np.cross(axis,X-pivot)
            mat[:,:,6]=P
            A[:,:,7*i:7*i+7]=mat*(w/np.sqrt(g[:,0]))[:,None,None]
        rows.append((Z,T,N,zz,A))
    return tuple(np.concatenate(v) for v in zip(*rows,strict=True))


def optim(data,eta,cap,initial=None):
    Z,T,N,zeta,A=data;a=1-eta;b=1+eta;n=A.shape[-1]
    if not 0<a<1 or np.any(zeta<=a+1e-8) or np.any(zeta>=b-1e-8):return None,dict(reason='frozen angular metric')
    ucoef=zeta/(b-zeta);lcoef=a/(zeta-a)
    hard=[];rhs=[];v=np.zeros(n) if initial is None else initial.copy()
    limits=np.tile([.65,.65,.65,.4,.4,.4,.27],n//7)*cap
    def eval(v,grad=False):
        H=Z+A@v;h=np.sum(H*T,axis=1);normal=np.sum(H*N,axis=1)
        hi=np.sqrt(np.sum(H*H,axis=1)+ucoef*h*h);lo=np.sqrt(a+lcoef*h*h)
        res=np.stack((hi-np.sqrt(b),lo-normal))
        if not grad:return res
        dh=(H+ucoef[:,None]*h[:,None]*T)/hi[:,None]
        dl=(lcoef*h/lo)[:,None]*T-N
        return res,np.stack((np.einsum('ni,nik->nk',dh,A),np.einsum('ni,nik->nk',dl,A)))
    for it in range(32):
        res,J=eval(v,True);peak=np.max(res)
        if peak<=1e-8:return v,dict(iterations=it,cone_residual=float(peak))
        for r in (0,1):
            ids=np.argsort(-res[r])[:18]
            for i in ids:
                if res[r,i]>0:
                    normal=J[r,i];hard.append(normal)
                    rhs.append(float(normal@v-res[r,i]))
        # The final variable is the common model slack. The stored candidate always gets its true cones read.
        sol=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[np.array(hard),-np.ones(len(rhs))],
            b_ub=rhs,bounds=[(-x,x) for x in limits]+[(0.,None)],method='highs')
        if not sol.success:return None,dict(reason=sol.message)
        v=sol.x[:-1]
        if sol.x[-1]>1e-7:return v,dict(reason='positive necessary cutting-plane slack',slack=float(sol.x[-1]),
            exact_sampled_cone_residual=float(np.max(eval(v))),sampled_cones_satisfied=False)
    return v,dict(reason='finite cut budget',residual=float(np.max(eval(v))),sampled_cones_satisfied=False)


@measured('nonlinear_full_Gram_over_complete_SE3_velocity_cones')
def proposal(surface,blocks,cuts,target,cap=1.):
    data=cone_inputs(surface,blocks,cuts);reports=[];best=None;compromise=None
    for eta in target:
        v,row=optim(data,eta,cap);row['target']=eta;reports.append(row)
        if v is not None and np.any(v):
            if row.get('sampled_cones_satisfied',True):best=v
            else:compromise=v
    return (best if best is not None else compromise),reports


def target_K(t):
    from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density,density_prime
    from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
    d,dp,dpp=target_radius(t,'tube');m=density(t);mp=density_prime(t)
    return -dpp/(d*m*m)+dp*mp/(d*m**3)


def second_data(surface,blocks):
    rows=[]
    for k,t,p,g in blocks:
        if k=='tube':
            Y=surface.six(k,t,p)
            rows.append((t,p,Y,target_K(t)))
    return tuple(np.concatenate(a) for a in zip(*rows,strict=True))


def second_model(data,cuts,control,details=False):
    t,p,Y,Kg=data;X,T,P,TT,TP,PP=np.moveaxis(Y,1,0)
    v=np.zeros_like(T);omega=np.zeros_like(T);dv=np.zeros_like(T);dw=np.zeros_like(T)
    for j,(_,w,d) in enumerate(pulse(t,lo,hi) for lo,hi in zip(cuts[:-1],cuts[1:],strict=True)):
        a=control[j,:3]-np.cross(control[j,3:6],[0.,0.,-(cuts[j]+cuts[j+1])/2])
        v+=w[:,None]*a;omega+=w[:,None]*control[j,3:6]
        dv+=d[:,None]*a;dw+=d[:,None]*control[j,3:6]
    U=T+v+np.cross(omega,X)
    N=np.cross(U,P);a2=np.sum(N*N,axis=1);N/=np.sqrt(a2)[:,None]
    def dot(a,b):return np.sum(a*b,axis=1)
    bpp=dot(N,PP);btp=dot(N,TP+np.cross(omega,P))
    A=TT+np.cross(omega,T)+np.cross(omega,U)
    need=Kg*a2+btp**2-bpp*dot(N,A)
    act=bpp*dot(N,dv+np.cross(dw,X))
    err=(act-need)/a2
    btt=dot(N,A+dv+np.cross(dw,X));det=bpp*btt-btp*btp
    tr=(dot(P,P)*btt+dot(U,U)*bpp-2*dot(U,P)*btp)/a2
    root=np.sqrt(np.maximum(0.,tr*tr-4*det/a2))
    kmax=(abs(tr)+root)/2
    if not details:return err,kmax
    rr=[]
    for a in np.unique(t):
        ix=t==a
        J=bpp[ix,None]*np.concatenate((N[ix],np.cross(X[ix],N[ix])),axis=1)
        J=J/a2[ix,None];rhs=need[ix]/a2[ix]
        vfit,_,_,sing=np.linalg.lstsq(J,rhs,rcond=1e-10)
        rr.append(dict(t=float(a),minimum_absolute_hoop_second_form=float(np.min(abs(bpp[ix]))),
            six_acceleration_singular_values=sing,absolute_unfittable_Gauss_max=float(np.max(abs(J@vfit-rhs)))))
    w=int(np.argmax(kmax))
    return dict(maximum_principal=float(kmax[w]),worst_label=[float(t[w]),float(p[w])],
        gauss_residual_max=float(np.max(abs(err))),acceleration_courses=rr)


@measured('signed_Gauss_acceleration_residual_and_true_curvature_restoration')
def gauss_offer(surface,blocks,cuts,rho):
    data=second_data(surface,blocks);n=7*(len(cuts)-1)
    zero=np.zeros((len(cuts)-1,7));err,k0=second_model(data,cuts,zero)
    def residual(v):
        d,k=second_model(data,cuts,v.reshape(-1,7))
        return np.r_[.35*d,3*np.maximum(k*rho-.94,0.)]
    value=residual(zero.ravel());j=[]
    for i in range(n):
        v=np.zeros(n);v[i]=2e-5;j.append((residual(v)-residual(-v))/(2*v[i]))
    J=np.stack(j,axis=1);reg=.015*np.eye(n)
    step=np.linalg.solve(J.T@J+reg,-J.T@value)
    scales=np.tile([.4,.4,.4,.22,.22,.22,.18],len(cuts)-1)
    step/=max(1.,np.max(abs(step)/scales))
    return step,second_model(data,cuts,zero,True)
