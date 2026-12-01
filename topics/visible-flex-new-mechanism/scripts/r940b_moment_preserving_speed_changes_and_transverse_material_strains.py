"""Finite moment-null speed changes and true transverse metric rows for positive spatial meridians."""
from math import comb
import numpy as np
from scipy.linalg import lstsq
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def primitive(u,v):
    h=np.diff(u).reshape((-1,)+(1,)*(v.ndim-1))
    return np.concatenate((np.zeros_like(v[:1]),np.cumsum((v[:-1]+v[1:])*(.5*h),axis=0)))


def at(cum,val,u,j,s):
    frac=s.reshape((-1,)+(1,)*(val.ndim-1));h=(u[j+1]-u[j]).reshape(frac.shape)
    dv=val[j+1]-val[j];value=val[j]+frac*dv
    integral=cum[j]+(frac*h)*(val[j]+.5*frac*dv)
    return value,dv/h,integral


def solve_curve(u,l,w,T,first,rates=None):
    H=primitive(u,w);target=np.clip(primitive(u,l),0.,H[-1])
    j=np.clip(np.searchsorted(H,target,side='right')-1,0,len(u)-2);h=u[j+1]-u[j]
    c=(target-H[j])/h;sg=w[j+1]-w[j];disc=w[j]**2+2.*sg*c
    if np.min(disc)<-3.e-11*float(np.max(w)**2):raise ArithmeticError('nonpositive scalar inverse discriminant')
    x=np.clip(2.*c/(w[j]+np.sqrt(np.maximum(0.,disc))),0.,1.)
    V=w[:,None]*T;vv,vu,Y=at(primitive(u,V),V,u,j,x);ww,wu,_=at(H,w,u,j,x)
    tau=vv/ww[:,None];Y=Y+first;Yu=l[:,None]*tau
    if rates is None:return Y,Yu
    U=rates[:,None,:]*T[:,:,None];ds,_,Q=at(primitive(u,rates),rates,u,j,x)
    dV,_,Z=at(primitive(u,U),U,u,j,x)
    dY=Z-tau[:,:,None]*Q[:,None,:]
    dt=(dV-tau[:,:,None]*ds[:,None,:])/ww[:,None,None]
    dt-=(vu-tau*wu[:,None])[:,:,None]*Q[:,None,:]/ww[:,None,None]**2
    return Y,Yu,dY,l[:,None,None]*dt


def angular(v):
    n=v.shape[1];a=np.fft.rfft(v,axis=1);k=np.arange(a.shape[1],dtype=float)
    if n%2==0:k[-1]=0.
    shape=(1,len(k))+(1,)*(v.ndim-2)
    return np.fft.irfft(a*(1j*k).reshape(shape),n=n,axis=1)


def score(rows,L):
    Y,Yu=rows;Yp=angular(Y)
    T=np.stack((Yu,Yp),axis=2)
    Z=L@T;G=Z@Z.swapaxes(-1,-2)-np.eye(2)
    peak=np.max(np.abs(np.linalg.eigvalsh(G)),axis=-1);rms=float(np.sqrt(np.mean(G**2)))
    return float(np.max(peak))+.5*rms,dict(angular_interpolant_peak=float(np.max(peak)),angular_interpolant_rms=rms),Z,G


@measured('B1_finite_nullspace_of_all_four_spatial_meridian_moments_and_true_transverse_Gram_control')
def relax(u,p,quad,l,X,full,solved):
    rd=9;count=rd+1
    B=np.column_stack([comb(rd,i)*u**i*(1.-u)**(rd-i) for i in range(count)])
    trig=np.column_stack((np.ones_like(p),np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p)))
    n=len(p);m=count*trig.shape[1]
    pos=np.stack([v[0] for v in full],axis=1);rad=np.stack([v[1] for v in full],axis=1)
    dp=np.zeros((*pos.shape,m));du=np.zeros_like(dp);fields={};strengths=[]
    for j,(T,w,rho,first) in solved.items():
        mass=float(quad@rho)
        if mass<=0.:continue
        M=np.column_stack((np.ones(len(u)),T));A=((quad*rho/mass)[:,None]*M).T@B
        _,sing,V=np.linalg.svd(A,full_matrices=True)
        if sing[-1]<=3.e-14*max(sing[0],1.e-20):continue
        det=float(np.prod(sing)**2);strength=det/(det+1.e-28)
        # Smooth exact filter away from rounding. A rank unresolved at this rule contributes no field.
        P=strength*(V[4:].T@V[4:]);R=(rho[:,None]*B)@P
        if np.max(abs(M.T@(quad[:,None]*R)))>2.e-10*mass:continue
        base,base_u,a,b=solve_curve(u,l[:,j],w,T,first,R)
        pos[:,j]=base;rad[:,j]=base_u
        dp[:,j]=(a[:,:,:,None]*trig[j]).reshape(len(u),3,m)
        du[:,j]=(b[:,:,:,None]*trig[j]).reshape(len(u),3,m)
        fields[j]=R;strengths.append(strength)
    if not fields:return full,dict(accepted=False,reason='no_resolved_four_row_moment_span')
    J=X[:,:,1:3];g=J@J.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(g))
    before,initial,Z,G=score((pos,rad),L);dv=angular(dp);Y=np.stack((du,dv),axis=2)
    dT=np.einsum('rpiu,rpuck->rpick',L,Y,optimize=True)
    half=np.einsum('rpic,rpjck->rpijk',Z,dT,optimize=True);dG=half+half.swapaxes(2,3)
    mask=np.array([j in fields for j in range(n)]);zone=(u>.015)&(u<.985)
    wt=np.sqrt((.1+np.minimum(2.5,np.max(abs(G),axis=(-1,-2))))*quad[:,None]/n)
    a=(dG*wt[:,:,None,None,None])[zone][:,mask].reshape(-1,m);b=-(G*wt[:,:,None,None])[zone][:,mask].ravel()
    scale=np.maximum(np.linalg.norm(a,axis=0),.001)
    q=lstsq(np.vstack((a/scale,.018*np.eye(m))),np.r_[b,np.zeros(m)],lapack_driver='gelsd')[0]/scale
    q=q.reshape(count,-1)
    # The triangle bound applies for every angular position, including between the sampled bearings.
    q*=min(1.,.92/max(np.linalg.norm(q,axis=0).sum(),1.e-24))
    report=dict(initial=initial,angular_targets=n,usable_four_moment_bases=len(fields),filter_strength_range=[min(strengths),max(strengths)],trials=[])
    best_score=before;best=full
    for step in (1.,.5,.2,.065):
        out=full.copy();err=0.;margin=1.
        for j,R in fields.items():
            T,w,rho,first=solved[j];delta=R@(q@trig[j])*step;new=w+delta
            err=max(err,float(np.max(abs(np.r_[quad@delta,(quad*delta)@T]))))
            ok=rho>0.
            if np.any(ok):margin=min(margin,float(np.min(1.+delta[ok]/rho[ok])))
            out[j]=solve_curve(u,l[:,j],new,T,first)
        yy=np.stack([v[0] for v in out],axis=1);yt=np.stack([v[1] for v in out],axis=1)
        s,brief,_,_=score((yy,yt),L);report['trials'].append(dict(step=step,residual_free_fraction=margin,maximum_moment_drift=err,**brief))
        if s<best_score and err<=2.e-9*max(1.,float(np.max(quad@l))) and margin>0.:
            best_score=s;best=out;report['accepted_step']=step
    report['accepted']=best is not full
    if report['accepted']:report['temporal_sample_angular_coefficients']=q.tolist()
    return best,report
